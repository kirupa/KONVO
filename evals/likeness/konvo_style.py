"""Stylometric measurement of Kirupa-style technical writing.

Turns kirupa.com HTML pages or generated Markdown articles into the same block
stream (heading, paragraph, image, code, list, media, table, note), then
computes tone, rhythm, spacing, visual-pacing, and length features.
"""
import re, statistics, math
from collections import Counter
from bs4 import BeautifulSoup, NavigableString, Comment

# ---------------------------------------------------------------- blocks

BLOCK_TAGS = {"p", "div", "td", "th", "tr", "li", "section", "article", "main",
              "center", "blockquote", "dd", "dt", "form", "body", "table", "tbody",
              "ul", "ol", "dl", "header", "footer", "aside", "figure", "figcaption", "hr"}
HEAD_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
CODE_TAGS = {"pre", "textarea", "code"}
MEDIA_TAGS = {"iframe", "object", "embed", "video", "canvas", "svg"}
SKIP_TAGS = {"script", "style", "noscript", "head", "nav", "select", "option", "button", "input", "map"}
BAD_IMG = re.compile(r"spacer|mini_icons|new_layout|/ssi/|logo|button|icon|navigation|bullet|arrow_|"
                     r"kirupa_me|blank\.|pixel|header|footer|banner|\bad|ads/|badge|share|twitter|facebook", re.I)


def _is_code_div(el):
    cls = " ".join(el.get("class", [])) if el.name else ""
    return bool(re.search(r"code|syntax|prettyprint|highlight|language-", cls, re.I))


def html_to_blocks(html):
    soup = BeautifulSoup(html, "lxml")
    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()
    for t in soup.find_all(list(SKIP_TAGS)):
        t.decompose()
    root = soup.find("article", id="tutorialInformation") or soup.find("main") or soup.body or soup
    blocks, buf, state = [], [], {"strong": 0, "links": 0}

    def flush():
        text = re.sub(r"\s+", " ", "".join(buf)).strip()
        buf.clear()
        if text:
            blocks.append({"type": "para", "text": text, "strong": state["strong"], "links": state["links"]})
        state["strong"] = 0
        state["links"] = 0

    def walk(el):
        for ch in el.children:
            if isinstance(ch, NavigableString):
                buf.append(str(ch))
                continue
            name = ch.name
            if name is None:
                continue
            if name in HEAD_TAGS:
                flush()
                blocks.append({"type": "heading", "text": ch.get_text(" ", strip=True)})
                continue
            if name in ("pre", "textarea") or (name == "div" and _is_code_div(ch)):
                flush()
                blocks.append({"type": "code", "text": ch.get_text("\n")})
                continue
            if name == "code" and "\n" in ch.get_text():
                flush()
                blocks.append({"type": "code", "text": ch.get_text("\n")})
                continue
            if name == "img":
                src = ch.get("src", "")
                w = ch.get("width", "")
                h = ch.get("height", "")
                try:
                    small = (w and int(re.sub(r"\D", "", w) or 999) < 80) or (h and int(re.sub(r"\D", "", h) or 999) < 40)
                except ValueError:
                    small = False
                if not BAD_IMG.search(src) and not small:
                    flush()
                    blocks.append({"type": "image", "src": src, "alt": ch.get("alt", "")})
                continue
            if name in MEDIA_TAGS:
                flush()
                blocks.append({"type": "media", "src": ch.get("src", "") or ch.get("data", "")})
                continue
            if name == "br":
                # double <br> acts as a paragraph break in old layouts
                nxt = ch.next_sibling
                while isinstance(nxt, NavigableString) and not nxt.strip():
                    nxt = nxt.next_sibling
                if getattr(nxt, "name", None) == "br" or (buf and "".join(buf).endswith("\n\n")):
                    flush()
                else:
                    buf.append(" ")
                continue
            if name in ("strong", "b"):
                state["strong"] += 1
            if name == "a":
                state["links"] += len(ch.get_text(" ", strip=True).split())
            if name in ("ul", "ol"):
                flush()
                items = [li.get_text(" ", strip=True) for li in ch.find_all("li", recursive=False)]
                imgs_inside = ch.find_all("img")
                code_inside = ch.find_all(["pre", "textarea"])
                if imgs_inside or code_inside:
                    walk(ch)  # step lists that carry images/code: keep their inner structure
                    flush()
                    continue
                blocks.append({"type": "list", "items": [i for i in items if i]})
                continue
            if name == "blockquote":
                flush()
                blocks.append({"type": "note", "text": ch.get_text(" ", strip=True)})
                continue
            if name == "table" and ch.find("table") is None and len(ch.find_all("tr")) > 1 \
                    and len(ch.get_text(" ", strip=True).split()) < 400 and not ch.find(["p", "img"]):
                flush()
                blocks.append({"type": "table", "text": ch.get_text(" ", strip=True)})
                continue
            if name in BLOCK_TAGS:
                flush()
                walk(ch)
                flush()
            else:
                walk(ch)
    walk(root)
    flush()
    return clean_blocks(blocks)


def clean_blocks(blocks):
    out = []
    for b in blocks:
        if b["type"] == "para":
            t = b["text"].replace("\xa0", " ").strip()
            t = re.sub(r"\s+", " ", t)
            if not t or len(t.split()) < 1:
                continue
            if re.search(r"AI assistant or robotic overlord|available in both Markdown and Plain Text", t):
                continue
            b["text"] = t
            if looks_like_code(t):
                b = {"type": "code", "text": t}
        out.append(b)
    return out


def looks_like_code(t):
    if len(t) < 15:
        return False
    sym = len(re.findall(r"[;{}=<>\(\)\[\]_\.]", t))
    words = len(t.split())
    return (sym / max(1, len(t)) > 0.08 and not re.search(r"[a-z]{3,}[\.\?!]\s+[A-Z]", t)) or \
        bool(re.match(r"^\s*(var|let|const|function|import|class|def|public|private|if\s*\(|for\s*\(|<\w+[\s>]|\.|#\w+\s*\{|_root|on\s*\()", t)) and sym > 4


# ---------------------------------------------------------------- markdown

MARKER = re.compile(r"^\s*\[(Diagram|Levity|Image|Figure|Interactive|Example|Video|Screenshot)\s*:", re.I)


def md_to_blocks(md):
    lines = md.replace("\r\n", "\n").split("\n")
    blocks, para, i = [], [], 0

    def flush():
        if para:
            t = " ".join(x.strip() for x in para).strip()
            para.clear()
            if t:
                strong = len(re.findall(r"\*\*[^*]+\*\*|__[^_]+__", t))
                links = sum(len(m.split()) for m in re.findall(r"\[([^\]]+)\]\([^)]+\)", t))
                blocks.append({"type": "para", "text": strip_md(t), "strong": strong, "links": links})
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("```") or s.startswith("~~~"):
            flush()
            fence = s[:3]
            code = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(fence):
                code.append(lines[i])
                i += 1
            blocks.append({"type": "code", "text": "\n".join(code)})
            i += 1
            continue
        if not s:
            flush()
            i += 1
            continue
        if re.match(r"^#{1,6}\s", s):
            flush()
            blocks.append({"type": "heading", "text": strip_md(s.lstrip("#").strip())})
            i += 1
            continue
        if MARKER.match(s) or re.match(r"^!\[[^\]]*\]\([^)]+\)", s):
            flush()
            kind = "levity" if s.lower().startswith("[levity") else "image"
            # marker may span multiple lines until closing bracket
            j = i
            txt = s
            while not txt.rstrip().endswith("]") and j + 1 < len(lines) and lines[j + 1].strip():
                j += 1
                txt += " " + lines[j].strip()
            blocks.append({"type": "image", "src": txt, "alt": "", "levity": kind == "levity"})
            i = j + 1
            continue
        if re.match(r"^(\s*[-*+]\s|\s*\d+[.)]\s)", ln):
            flush()
            items = []
            while i < len(lines) and (re.match(r"^(\s*[-*+]\s|\s*\d+[.)]\s)", lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                if re.match(r"^(\s*[-*+]\s|\s*\d+[.)]\s)", lines[i]):
                    items.append(strip_md(re.sub(r"^(\s*[-*+]\s|\s*\d+[.)]\s)", "", lines[i])))
                else:
                    items[-1] += " " + strip_md(lines[i].strip())
                i += 1
            blocks.append({"type": "list", "items": items})
            continue
        if s.startswith(">"):
            flush()
            q = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append({"type": "note", "text": strip_md(" ".join(q))})
            continue
        if s.startswith("|"):
            flush()
            t = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                t.append(lines[i])
                i += 1
            blocks.append({"type": "table", "text": " ".join(t)})
            continue
        if s in ("---", "***", "___"):
            flush()
            i += 1
            continue
        para.append(ln)
        i += 1
    flush()
    if blocks and blocks[0]["type"] == "heading" and md.lstrip().startswith("# "):
        blocks = blocks[1:]  # the H1 title is not part of the article body
    return clean_blocks(blocks)


def strip_md(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"\*\*|__", "", t)
    t = re.sub(r"(?<!\w)[*_](?=\S)|(?<=\S)[*_](?!\w)", "", t)
    t = t.replace("`", "")
    return t.strip()


# ---------------------------------------------------------------- trimming

def trim_article(blocks):
    """Keep blocks between the first and last prose paragraph (drops nav/footer debris)."""
    idx = [i for i, b in enumerate(blocks) if b["type"] == "para" and is_prose(b)]
    if not idx:
        return []
    return blocks[idx[0]: idx[-1] + 1 + _tail_visual(blocks, idx[-1])]


def _tail_visual(blocks, last):
    n = 0
    for b in blocks[last + 1: last + 3]:
        if b["type"] in ("image", "code", "media"):
            n += 1
        else:
            break
    return n


def is_prose(b):
    t = b["text"]
    words = t.split()
    if len(words) < 6:
        return False
    if b.get("links", 0) / max(1, len(words)) > 0.5:
        return False
    return bool(re.search(r"[a-z][\.\?!:)]['\")]?\s*$|[a-z][\.\?!]\s", t))


# ---------------------------------------------------------------- features

ABBR = r"(?:e\.g|i\.e|etc|vs|Mr|Mrs|Dr|approx|v)\."
SENT_SPLIT = re.compile(r"(?<!\be\.g)(?<!\bi\.e)(?<=[\.\?!])['\")\]]?\s+(?=[\"'(\[]?[A-Z0-9])")
WORD = re.compile(r"[A-Za-z][A-Za-z'\u2019\-]*|\d+(?:\.\d+)?")


def sentences(text):
    text = re.sub(r"\.{3,}", "\u2026", text)
    parts = SENT_SPLIT.split(text)
    return [p.strip() for p in parts if p.strip() and WORD.search(p)]


def words(text):
    return WORD.findall(text)


WE = re.compile(r"\b(we|we're|we've|we'll|we'd|our|ours|us|let's|ourselves)\b", re.I)
YOU = re.compile(r"\b(you|you're|you've|you'll|you'd|your|yours|yourself)\b", re.I)
I_ = re.compile(r"\b(I|I'm|I've|I'll|I'd|me|my|mine|myself)\b")
CONTRACTION = re.compile(r"\b\w+['\u2019](s|re|ve|ll|d|t|m)\b", re.I)
HINGES = [r"\bby now\b", r"\bwhat we (?:are going to|will) do\b", r"\bas it turns out\b", r"\bso basically\b",
          r"\bthis means that\b", r"\bwhat's noteworthy\b", r"\bat this (?:moment|point)\b", r"\bin our case\b",
          r"\bfor example\b", r"\bfor now\b", r"\bkeep in mind\b", r"\bbefore we\b", r"\bnow that we\b",
          r"\bin the following\b", r"\blet's\b", r"\bgo ahead\b", r"\bright\?", r"\bonwards\b", r"\bnotice\b",
          r"\bwhat this means\b", r"\bthe reason\b", r"\bwhat we just did\b", r"\bthat's it\b", r"\bin other words\b",
          r"\bremember\b", r"\bbasically\b", r"\bsimply\b", r"\bjust\b", r"\bpretty\b", r"\breally\b",
          r"\bok\b|\bokay\b", r"\bnow,", r"\bwith that said\b", r"\bat first\b", r"\bin a nutshell\b"]
HINGE = re.compile("|".join(HINGES), re.I)
AI_VOCAB = re.compile(r"\b(delve|tapestry|leverag\w*|multifaceted|nuanced|pivotal|transformative|underscor\w*|whilst|"
                      r"embark|intricate|meticulous\w*|paramount|innovative|synergy|holistic|paradigm|enduring|fosters?|"
                      r"fostering|garner|intricacies|vibrant|profound|renowned|breathtaking|boasts?|serves as|stands as|"
                      r"testament|seamless\w*|robust|crucial|realm|landscape|showcas\w*|harness\w*|streamlin\w*|"
                      r"elevat\w*|empower\w*|unleash\w*|myriad|plethora|game-changing|cutting-edge|moreover|furthermore|"
                      r"additionally|in conclusion|it's important to note|key takeaway|quietly)\b", re.I)
AI_CONSTRUCT = [
    re.compile(r",\s+not\s+(?:a|an|the)?\s*\w+[\.\!]\s*$", re.I),         # X, not Y.
    re.compile(r"\bnot (?:just|only|merely)\b.*\b(?:but|it's|it is)\b", re.I),
    re.compile(r"^(?:Now|Time|The short version|Fine|Same|One|Two|Three|Four)\b[^.]{0,30}[\.:]$"),  # stage dirs
    re.compile(r"\b(?:does|do) all the (?:work|heavy lifting)\b", re.I),
    re.compile(r"\bis (?:the|where) (?:real|whole|entire)\b", re.I),
    re.compile(r", (?:highlighting|underscoring|showcasing|ensuring|emphasizing|reflecting)\b", re.I),
]
CAPS_OK = {"CSS", "HTML", "API", "DOM", "SVG", "XML", "JSON", "URL", "HTTP", "HTTPS", "PHP", "SQL", "GPU", "CPU",
           "RAM", "UI", "UX", "AJAX", "ASP", "NET", "WPF", "XAML", "SWF", "FLA", "AS3", "AS2", "MX", "IDE", "PNG", "JPG",
           "GIF", "MP3", "RGB", "RGBA", "HSL", "FPS", "PDF", "USB", "NPM", "JSX", "ES6", "MVC", "MVVM", "IIS", "LINQ",
           "BFS", "DFS", "LLM", "AI", "GPT", "SDK", "REST", "CDN", "DNS", "TCP", "IP", "SEO", "ID", "IDS", "XHR", "FIFO",
           "LIFO", "OOP", "UTF", "ASCII", "ECMA", "TODO", "NULL", "NAN", "MSDN", "IE", "SDL", "WWW", "FAQ", "KIRUPA", "VS",
           "OK", "THE", "AND", "NOT", "FOR", "CTRL", "ALT", "TAB", "ESC", "SHIFT", "ENTER", "RSS", "SSD", "LCD", "NPM", "CLI"}
EMDASH = re.compile("\u2014")
SPACED_HYPHEN = re.compile(r"\s-\s")
PAREN = re.compile(r"\([^)]{2,}\)")


def article_features(blocks):
    blocks = [b for b in blocks]
    paras = [b for b in blocks if b["type"] == "para" and len(words(b["text"])) >= 3]
    prose = " ".join(b["text"] for b in paras)
    W = words(prose)
    nw = max(1, len(W))
    k = 1000.0 / nw
    sents_by_para = [sentences(b["text"]) for b in paras]
    sents = [s for ss in sents_by_para for s in ss]
    slen = [len(words(s)) for s in sents if words(s)]
    sd_within = [statistics.pstdev([len(words(s)) for s in ss]) for ss in sents_by_para if len(ss) >= 2]
    psent = [len(ss) for ss in sents_by_para if ss]
    pwords = [len(words(b["text"])) for b in paras]
    visual_types = ("image", "code", "media", "table")
    # prose runs between visual breaks (also headings don't break the column visually)
    runs, cur = [], 0
    for b in blocks:
        if b["type"] == "para":
            cur += len(words(b["text"]))
        elif b["type"] in ("list", "note"):
            cur += sum(len(words(x)) for x in b.get("items", [b.get("text", "")]))
        elif b["type"] in visual_types:
            runs.append(cur)
            cur = 0
    runs.append(cur)
    # which visual breaks are introduced by a colon-ending paragraph
    intro_ok, intro_tot = 0, 0
    for i, b in enumerate(blocks):
        if b["type"] in ("image", "code", "media") and i > 0:
            prev = blocks[i - 1]
            if prev["type"] in ("image", "code", "media"):
                continue
            intro_tot += 1
            if prev["type"] == "para" and prev["text"].rstrip().endswith(":"):
                intro_ok += 1
    first_head = next((i for i, b in enumerate(blocks) if b["type"] == "heading"), len(blocks))
    intro_words = sum(len(words(b["text"])) for b in blocks[:first_head] if b["type"] == "para")
    n_img = sum(1 for b in blocks if b["type"] in ("image", "media"))
    n_code = sum(1 for b in blocks if b["type"] == "code")
    n_head = sum(1 for b in blocks if b["type"] == "heading")
    n_list = sum(1 for b in blocks if b["type"] == "list")
    hs = [b["text"] for b in blocks if b["type"] == "heading" and len(b["text"].split()) >= 2]
    minor = {"a", "an", "the", "of", "and", "or", "to", "in", "on", "for", "with", "vs", "is", "at", "by", "from", "as"}
    def _title(h):
        ws = [w for w in h.split()[1:] if w[:1].isalpha() and w.lower() not in minor]
        return bool(ws) and sum(w[0].isupper() for w in ws) > len(ws) / 2
    sent_starts = Counter((s.split()[0].strip("\"'(").lower() if s.split() else "") for s in sents)
    ns = max(1, len(sents))
    q = lambda xs, p: (sorted(xs)[min(len(xs) - 1, int(p * len(xs)))] if xs else 0)
    f = {
        # tone / voice
        "we_per_k": len(WE.findall(prose)) * k,
        "you_per_k": len(YOU.findall(prose)) * k,
        "i_per_k": len(I_.findall(prose)) * k,
        "contractions_per_k": len(CONTRACTION.findall(prose.replace("\u2019", "'"))) * k,
        "question_pct": 100 * sum(1 for s in sents if s.rstrip("\"')").endswith("?")) / ns,
        "exclaim_pct": 100 * sum(1 for s in sents if s.rstrip("\"')").endswith("!")) / ns,
        "paren_per_k": len(PAREN.findall(prose)) * k,
        "emdash_per_k": len(EMDASH.findall(prose)) * k,
        "spaced_hyphen_per_k": len(SPACED_HYPHEN.findall(prose)) * k,
        "hinge_per_k": len(HINGE.findall(prose)) * k,
        "ai_vocab_per_k": len(AI_VOCAB.findall(prose)) * k,
        "ai_construct_pct": 100 * sum(1 for s in sents if any(r.search(s) for r in AI_CONSTRUCT)) / ns,
        "and_but_so_start_pct": 100 * sum(sent_starts[w] for w in ("and", "but", "so", "because")) / ns,
        "bold_per_k": sum(b.get("strong", 0) for b in paras) * k,
        "ellipsis_per_k": len(re.findall(r"\.\.\.|\u2026", prose)) * k,
        "caps_emphasis_per_k": len([w for w in re.findall(r"\b[A-Z]{3,}\b", prose) if w not in CAPS_OK]) * k,
        # rhythm / sentence length
        "sent_len_median": statistics.median(slen) if slen else 0,
        "sent_len_iqr": (q(slen, .75) - q(slen, .25)) if slen else 0,
        "sent_len_sd_within_para": statistics.mean(sd_within) if sd_within else 0,
        "short_sent_pct": 100 * sum(1 for x in slen if x <= 5) / max(1, len(slen)),
        "long_sent_pct": 100 * sum(1 for x in slen if x >= 30) / max(1, len(slen)),
        # spacing / paragraphs
        "para_sents_mean": statistics.mean(psent) if psent else 0,
        "single_sent_para_pct": 100 * sum(1 for x in psent if x == 1) / max(1, len(psent)),
        "para_words_median": statistics.median(pwords) if pwords else 0,
        "title_case_heading_pct": 100 * sum(_title(h) for h in hs) / len(hs) if hs else 100.0,
        "colon_para_pct": 100 * sum(1 for b in paras if b["text"].rstrip().endswith(":")) / max(1, len(paras)),
        # visual pacing
        "visuals_per_k": n_img * k,
        "code_per_k": n_code * k,
        "breaks_per_k": (n_img + n_code + sum(1 for b in blocks if b["type"] == "table")) * k,
        "run_words_median": statistics.median(runs) if runs else nw,
        "run_words_p90": q(runs, .9),
        "visual_intro_colon_pct": 100 * intro_ok / intro_tot if intro_tot else 0,
        "headings_per_k": n_head * k,
        "lists_per_k": n_list * k,
        # length
        "total_words": len(W),
        "intro_words": intro_words,
    }
    f["_n_sents"] = len(sents)
    return f


GROUPS = {
    "Tone & voice": ["we_per_k", "you_per_k", "i_per_k", "contractions_per_k", "question_pct", "exclaim_pct",
                      "paren_per_k", "emdash_per_k", "spaced_hyphen_per_k", "hinge_per_k", "ai_vocab_per_k",
                      "ai_construct_pct", "and_but_so_start_pct", "bold_per_k", "ellipsis_per_k",
                      "caps_emphasis_per_k"],
    "Sentence length": ["sent_len_median", "sent_len_iqr", "sent_len_sd_within_para", "short_sent_pct", "long_sent_pct"],
    "Paragraph spacing": ["para_sents_mean", "single_sent_para_pct", "para_words_median", "colon_para_pct",
                          "title_case_heading_pct"],
    "Visual pacing": ["visuals_per_k", "code_per_k", "breaks_per_k", "run_words_median", "run_words_p90",
                       "visual_intro_colon_pct", "headings_per_k", "lists_per_k"],
    "Length": ["total_words", "intro_words"],
}
LOG_FEATURES = {"total_words", "intro_words", "run_words_median", "run_words_p90"}


def prose_text(blocks):
    return " ".join(b["text"] for b in blocks if b["type"] == "para")
