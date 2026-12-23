#!/usr/bin/env python3
"""Check a Markdown draft against Kirupa's measured long-form fingerprint.

    python3 scripts/voice_check.py draft.md            # report
    python3 scripts/voice_check.py draft.md --strict   # also exit 1 when anything is out of range
    cat draft.md | python3 scripts/voice_check.py -

The draft is the KONVO long-form format: Markdown prose, `[Diagram: ...]` / `[Levity: ...]` markers or
Markdown images, fenced code, lists, tables, and blockquote notes. Only prose paragraphs are counted.

Every band is the 10th to 90th percentile of Kirupa's 23 book-era data structures and algorithms
tutorials, the same reference evals/likeness uses. Sentence, paragraph, and visual-break definitions mirror
evals/likeness/konvo_style.py so this report and the likeness score agree. The crutch phrases were measured
on 115 KONVO-written kirupa.com articles: each shows up in 35 to 55 percent of them and in almost none of
Kirupa's own tutorials. Standard library only, so it runs wherever the skill is installed.

Read the report as a warning light. Run it once on a finished draft, and look at the rows that are far outside
their band. Don't rewrite sentences to move a number: Kirupa's own quicksort and Bloom filter tutorials are out
of range on a few rows each, and drafts tuned to these numbers taught worse in a blind test. A clean report
doesn't mean the draft teaches well, that a person wrote it, or that an AI detector will pass it.
"""
import argparse
import re
import statistics
import sys

MARKER = re.compile(r"^\s*\[(Diagram|Levity|Image|Figure|Interactive|Example|Video|Screenshot)\s*:", re.I)
LIST_ITEM = re.compile(r"^(\s*[-*+]\s|\s*\d+[.)]\s)")
SENT_SPLIT = re.compile(r"(?<!\be\.g)(?<!\bi\.e)(?<=[\.\?!])['\")\]]?\s+(?=[\"'(\[]?[A-Z0-9])")
WORD = re.compile(r"[A-Za-z][A-Za-z'\u2019\-]*|\d+(?:\.\d+)?")
WE = re.compile(r"\b(we|we're|we've|we'll|we'd|our|ours|us|let's|ourselves)\b", re.I)
YOU = re.compile(r"\b(you|you're|you've|you'll|you'd|your|yours|yourself)\b", re.I)
CONTRACTION = re.compile(r"\b\w+'(s|re|ve|ll|d|t|m)\b", re.I)
PAREN = re.compile(r"\([^)]{2,}\)")
HINGE = re.compile("|".join([
    r"\bby now\b", r"\bwhat we (?:are going to|will) do\b", r"\bas it turns out\b", r"\bso basically\b",
    r"\bthis means that\b", r"\bwhat's noteworthy\b", r"\bat this (?:moment|point)\b", r"\bin our case\b",
    r"\bfor example\b", r"\bfor now\b", r"\bkeep in mind\b", r"\bbefore we\b", r"\bnow that we\b",
    r"\bin the following\b", r"\blet's\b", r"\bgo ahead\b", r"\bright\?", r"\bonwards\b", r"\bnotice\b",
    r"\bwhat this means\b", r"\bthe reason\b", r"\bwhat we just did\b", r"\bthat's it\b", r"\bin other words\b",
    r"\bremember\b", r"\bbasically\b", r"\bsimply\b", r"\bjust\b", r"\bpretty\b", r"\breally\b",
    r"\bok\b|\bokay\b", r"\bnow,", r"\bwith that said\b", r"\bat first\b", r"\bin a nutshell\b"]), re.I)
MINOR = {"a", "an", "the", "of", "and", "or", "to", "in", "on", "for", "with", "vs", "is", "at", "by", "from", "as"}

# (label, low, high, hint). low/high are the p10 and p90 of Kirupa's book-era tutorials.
BANDS = {
    "words": ("Prose words", 896, 2327, "teach one mechanism and cut side quests"),
    "intro": ("Intro words before the first heading", 68, 207, "two short paragraphs, then Onwards!"),
    "images": ("Image markers per 1k words", 6.3, 12.4, "give nearly every step its own picture"),
    "breaks": ("Visual breaks per 1k words", 8.9, 14.9, "break the column with an image, code, or table"),
    "run_p90": ("Longest prose stretches (p90 words)", 136, 265, "no stretch should run far past 180 words"),
    "colon": ("Paragraphs ending in a colon (%)", 51.6, 63.4, "hand off to the next picture with a colon"),
    "single": ("One-sentence paragraphs (%)", 17.0, 38.7, "most are colon handoffs into a figure"),
    "para_words": ("Median paragraph words", 31.5, 49.0, "two or three sentences per paragraph"),
    "we": ("we / our / us per 1k words", 43.1, 86.6, "say our heap, our code, our 24 node"),
    "you": ("you / your per 1k words", 0.8, 10.0, "use you only when the reader acts alone"),
    "will": ("will / going to / 'll per 1k words", 8.3, 15.2, "narrate ahead: we will, we are going to"),
    "contractions": ("Contractions per 1k words", 9.0, 15.8, "mix it is and we are in with it's"),
    "hinges": ("Spoken hinges per 1k words", 6.3, 15.6, "This means that, For now, In our case, let's"),
    "questions": ("Questions (% of sentences)", 0.0, 4.6, "one question per decision, not rapid fire"),
    "exclaim": ("Exclamations (% of sentences)", 1.2, 7.8, "a few real reactions: We are done!"),
    "parens": ("Parenthetical asides per 1k words", 2.2, 5.7, "(aka head), (and swapping, if needed!)"),
    "bold": ("Bold terms or values per 1k words", 3.9, 15.7, "bold the new term and the values in play"),
    "sent_median": ("Median sentence words", 15, 18, "let longer sentences carry a whole condition"),
    "short": ("Sentences of 5 words or fewer (%)", 3.1, 8.1, "short reactions: We are done!"),
    "long": ("Sentences of 30+ words (%)", 3.3, 12.1, "a few long sentences with a condition and consequence"),
    "abs_start": ("Sentences starting And/But/So (%)", 0.0, 4.2, "keep contrast inside the sentence"),
    "lists": ("Bulleted lists per 1k words", 0.9, 5.0, "short plain lists for rules and properties"),
    "titlecase": ("Title Case headings (%)", 80, 100, "every heading in Title Case"),
    "emdash": ("Em dashes", 0, 0, "use parentheses, commas, or a spaced hyphen"),
}

# Phrases from measuring 115 KONVO-written articles against Kirupa's tutorials: % of AI articles vs % of his.
CRUTCHES = [
    ("each one", r"\beach one\b", "55% vs 0%"),
    ("comes from / came from", r"\b(?:comes|came) from\b", "54% vs 0%"),
    ("every one of", r"\bevery one of\b", "41% vs 0%"),
    ("none of", r"\bnone of\b", "40% vs 0%"),
    ("a real", r"\ba real\b", "40% vs 0%"),
    ("at the time of writing", r"\btime of writing\b", "37% vs 0%"),
    ("the job", r"\bthe job\b", "35% vs 0%"),
    ("kind of", r"\bkind of\b", "65% vs 4%"),
    ("shows up / show up", r"\bshow(?:s|ed)? up\b", "58% vs 4%"),
    ("on its own / on their own", r"\bon (?:its|their) own\b", "46% vs 4%"),
    ("the whole", r"\bthe whole\b", "68% vs 9%"),
    ("pile of", r"\bpiles? of\b", "37% vs 9%"),
    ("lands / land", r"\blands?\b", "38% vs 9%"),
    ("is called / are called", r"\b(?:is|are|it's) called\b", "84% vs 17%"),
]
# (label, pattern, ceiling per 1k words): the p90 of Kirupa's own rate.
OVERUSED = [
    ("every", r"\bevery\b", 3.2), ("same", r"\bsame\b", 2.5), ("instead", r"\binstead\b", 1.1),
    ("exactly", r"\bexactly\b", 0.8), ("nothing", r"\bnothing\b", 1.1), ("actually", r"\bactually\b", 1.1),
    ("was / were", r"\b(?:was|were)\b", 1.9), ("after", r"\bafter\b", 1.3), ("which", r"\bwhich\b", 2.5),
]
# (label, pattern, floor per 1k words): the p10 of Kirupa's own rate.
SIGNATURES = [
    ("the following / as follows", r"\bthe following\b|\bas follows\b", 1.8,
     "hand off into figures: looks as follows:"),
    ("all of", r"\ball of\b", 0.85, "all of our numbers, all of this"),
    ("let's", r"\blet's\b", 1.7, "let's look at, let's talk about this for a brief moment"),
    ("just / really / pretty / very / simply", r"\b(?:just|really|pretty|very|simply)\b", 1.9,
     "plain spoken intensifiers"),
]


def strip_md(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"\*\*|__", "", t)
    t = re.sub(r"(?<!\w)[*_](?=\S)|(?<=\S)[*_](?!\w)", "", t)
    return t.replace("`", "").strip()


def looks_like_code(t):
    if len(t) < 15:
        return False
    sym = len(re.findall(r"[;{}=<>\(\)\[\]_\.]", t))
    return (sym / max(1, len(t)) > 0.08 and not re.search(r"[a-z]{3,}[\.\?!]\s+[A-Z]", t)) or \
        bool(re.match(r"^\s*(var|let|const|function|import|class|def|public|private|if\s*\(|for\s*\(|<\w+[\s>]|\.|"
                      r"#\w+\s*\{|_root|on\s*\()", t)) and sym > 4


def blocks_of(md):
    """Markdown -> blocks, with the first source line of each paragraph for pointing at problems."""
    lines = md.replace("\r\n", "\n").split("\n")
    blocks, para, start, i = [], [], 0, 0

    def flush():
        if para:
            raw = " ".join(x.strip() for x in para).strip()
            para.clear()
            if raw:
                text = re.sub(r"\s+", " ", strip_md(raw).replace("\xa0", " "))
                if looks_like_code(text):
                    blocks.append({"type": "code", "text": text})
                else:
                    strong = len(re.findall(r"\*\*[^*]+\*\*|__[^_]+__", raw))
                    blocks.append({"type": "para", "text": text, "strong": strong, "line": start})

    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("```") or s.startswith("~~~"):
            flush()
            fence, i = s[:3], i + 1
            while i < len(lines) and not lines[i].strip().startswith(fence):
                i += 1
            blocks.append({"type": "code"})
            i += 1
        elif not s or s in ("---", "***", "___"):
            flush()
            i += 1
        elif re.match(r"^#{1,6}\s", s):
            flush()
            blocks.append({"type": "heading", "text": strip_md(s.lstrip("#").strip()), "h1": s.startswith("# ")})
            i += 1
        elif MARKER.match(s) or re.match(r"^!\[[^\]]*\]\([^)]+\)", s):
            flush()
            text = s
            while not text.rstrip().endswith("]") and i + 1 < len(lines) and lines[i + 1].strip():
                i += 1
                text += " " + lines[i].strip()
            blocks.append({"type": "image"})
            i += 1
        elif LIST_ITEM.match(lines[i]):
            flush()
            items = []
            while i < len(lines) and (LIST_ITEM.match(lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                if LIST_ITEM.match(lines[i]):
                    items.append(strip_md(LIST_ITEM.sub("", lines[i])))
                else:
                    items[-1] += " " + strip_md(lines[i].strip())
                i += 1
            blocks.append({"type": "list", "items": items})
        elif s.startswith(">"):
            flush()
            note = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                note.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append({"type": "note", "text": strip_md(" ".join(note))})
        elif s.startswith("|"):
            flush()
            while i < len(lines) and lines[i].strip().startswith("|"):
                i += 1
            blocks.append({"type": "table"})
        else:
            if not para:
                start = i + 1
            para.append(lines[i])
            i += 1
    flush()
    if blocks and blocks[0]["type"] == "heading" and blocks[0]["h1"]:
        blocks = blocks[1:]
    return blocks


def sentences(text):
    parts = SENT_SPLIT.split(re.sub(r"\.{3,}", "\u2026", text))
    return [p.strip() for p in parts if p.strip() and WORD.search(p)]


def words(text):
    return WORD.findall(text)


def measure(blocks):
    paras = [b for b in blocks if b["type"] == "para" and len(words(b["text"])) >= 3]
    prose = " ".join(b["text"] for b in paras).replace("\u2019", "'")
    nw = max(1, len(words(prose)))
    k = 1000.0 / nw
    by_para = [sentences(b["text"]) for b in paras]
    sents = [s for ss in by_para for s in ss]
    ns = max(1, len(sents))
    slen = [len(words(s)) for s in sents if words(s)]
    runs, cur = [], 0
    for b in blocks:
        if b["type"] == "para":
            cur += len(words(b["text"]))
        elif b["type"] in ("list", "note"):
            cur += sum(len(words(x)) for x in b.get("items", [b.get("text", "")]))
        elif b["type"] in ("image", "code", "table"):
            runs.append(cur)
            cur = 0
    runs.append(cur)
    first_head = next((i for i, b in enumerate(blocks) if b["type"] == "heading"), len(blocks))
    heads = [b["text"] for b in blocks if b["type"] == "heading" and len(b["text"].split()) >= 2]

    def title_case(h):
        ws = [w for w in h.split()[1:] if w[:1].isalpha() and w.lower() not in MINOR]
        return bool(ws) and sum(w[0].isupper() for w in ws) > len(ws) / 2

    starts = [s.split()[0].strip("\"'(").lower() for s in sents if s.split()]
    q90 = sorted(runs)[min(len(runs) - 1, int(0.9 * len(runs)))]
    count = lambda kind: sum(1 for b in blocks if b["type"] == kind)
    return {
        "words": nw,
        "intro": sum(len(words(b["text"])) for b in blocks[:first_head] if b["type"] == "para"),
        "images": count("image") * k,
        "breaks": (count("image") + count("code") + count("table")) * k,
        "run_p90": q90,
        "colon": 100 * sum(1 for b in paras if b["text"].rstrip().endswith(":")) / max(1, len(paras)),
        "single": 100 * sum(1 for ss in by_para if len(ss) == 1) / max(1, sum(1 for ss in by_para if ss)),
        "para_words": statistics.median([len(words(b["text"])) for b in paras]) if paras else 0,
        "we": len(WE.findall(prose)) * k,
        "you": len(YOU.findall(prose)) * k,
        "will": len(re.findall(r"\bwill\b|\bgoing to\b|\b\w+'ll\b", prose, re.I)) * k,
        "contractions": len(CONTRACTION.findall(prose)) * k,
        "hinges": len(HINGE.findall(prose)) * k,
        "questions": 100 * sum(1 for s in sents if s.rstrip("\"')").endswith("?")) / ns,
        "exclaim": 100 * sum(1 for s in sents if s.rstrip("\"')").endswith("!")) / ns,
        "parens": len(PAREN.findall(prose)) * k,
        "bold": sum(b["strong"] for b in paras) * k,
        "sent_median": statistics.median(slen) if slen else 0,
        "short": 100 * sum(1 for x in slen if x <= 5) / max(1, len(slen)),
        "long": 100 * sum(1 for x in slen if x >= 30) / max(1, len(slen)),
        "abs_start": 100 * sum(1 for w in starts if w in ("and", "but", "so", "because")) / ns,
        "lists": count("list") * k,
        "titlecase": 100 * sum(title_case(h) for h in heads) / len(heads) if heads else 100.0,
        "emdash": prose.count("\u2014"),
    }, prose, nw


def prose_lines(md):
    """(line number, text) for lines outside fenced code, so findings point at the draft."""
    out, fence = [], None
    for n, line in enumerate(md.replace("\r\n", "\n").split("\n"), 1):
        s = line.strip()
        if fence:
            if s.startswith(fence):
                fence = None
            continue
        if s.startswith("```") or s.startswith("~~~"):
            fence = s[:3]
            continue
        out.append((n, line.replace("\u2019", "'")))
    return out


def fmt(v):
    return f"{v:,.0f}" if abs(v) >= 100 or float(v).is_integer() else f"{v:.1f}"


def report(md, name="draft"):
    blocks = blocks_of(md)
    values, prose, nw = measure(blocks)
    k = 1000.0 / nw
    out, problems = [f"KONVO voice check: {name} ({nw:,} prose words)", "",
                     "Fingerprint (band = 10th to 90th percentile of Kirupa's book-era tutorials)"], 0
    for key, (label, low, high, hint) in BANDS.items():
        v = values[key]
        flag = "ok  " if low <= v <= high else ("LOW " if v < low else "HIGH")
        problems += flag != "ok  "
        band = f"{fmt(low)} to {fmt(high)}" if low != high else fmt(low)
        line = f"  {flag} {label:40s} {fmt(v):>7s}   {band}"
        out.append(line + (f"   (his habit: {hint})" if flag != "ok  " else ""))

    lines = prose_lines(md)
    out += ["", "Crutch phrases (common in KONVO drafts, almost absent from Kirupa's tutorials)"]
    crutch_hits = 0
    for label, pattern, measured in CRUTCHES:
        rx = re.compile(pattern, re.I)
        hits = [(n, t) for n, t in lines for _ in rx.finditer(t)]
        if len(hits) > 1:
            crutch_hits += 1
            seen = sorted({n for n, _ in hits})
            where = ", ".join(str(n) for n in seen[:6]) + (" ..." if len(seen) > 6 else "")
            out.append(f"  OVER {label:28s} {len(hits)}x  (AI articles vs Kirupa's: {measured})  lines {where}")
    for label, pattern, ceiling in OVERUSED:
        rate = len(re.findall(pattern, prose, re.I)) * k
        if rate > ceiling:
            crutch_hits += 1
            out.append(f"  OVER {label:28s} {rate:.1f} per 1k  (Kirupa stays under {ceiling})")
    if not crutch_hits:
        out.append("  none over the limit")

    out += ["", "Signature phrases (Kirupa's own small words that drafts drop)"]
    missing = 0
    for label, pattern, floor, example in SIGNATURES:
        rate = len(re.findall(pattern, prose, re.I)) * k
        if rate < floor:
            missing += 1
            out.append(f"  LOW  {label:38s} {rate:.1f} per 1k  (Kirupa: at least {floor})   e.g. {example}")
    if not missing:
        out.append("  all present")

    out += ["", f"Summary: {problems} fingerprint checks out of range, {crutch_hits} crutch phrases over the limit, "
                f"{missing} signature phrases underused.",
            "This is a warning light. Kirupa's own articles are out on a few rows, so look only at what is far off."]
    return "\n".join(out), problems + crutch_hits + missing


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("draft", help="Markdown draft, or - for stdin")
    parser.add_argument("--strict", action="store_true", help="exit 1 when anything is out of range")
    args = parser.parse_args(argv)
    md = sys.stdin.read() if args.draft == "-" else open(args.draft, encoding="utf-8").read()
    text, issues = report(md, "stdin" if args.draft == "-" else args.draft)
    print(text)
    return 1 if args.strict and issues else 0


if __name__ == "__main__":
    sys.exit(main())
