import os, re, json, glob, sys
from collections import Counter
from konvo_style import *

# KIRUPAWWW: a kirupaWWW checkout (bylines come from here).
# KIRUPAWWW_SNAPSHOT: an extracted copy of its first commit, the pristine pre-Nightowl backup:
#   git -C $KIRUPAWWW archive $(git -C $KIRUPAWWW rev-list --max-parents=0 HEAD) | tar -x -C www_init
CUR = os.path.abspath(os.environ.get("KIRUPAWWW", "../kirupaWWW")) + "/"
R = os.path.abspath(os.environ.get("KIRUPAWWW_SNAPSHOT", "www_init")) + "/"
SKIP_DIRS = {"quizzes", "frontpage", "ssi", "new_layout", "newdesign", "newdesign_bits", "test", "contests", "contest",
             "podcast", "shopping", "forumGuide", "dashboard", "tools", "me", "about", "konvo", "modular", "swf",
             "chat", "gallery", "resources", "sotw", "interviews", "Projects", "Abkiya", "Indivo", "HWA", "urop",
             "paperboy", "examples", "_notes", "codingexercises"}

old_urls = set()
for f in ["sitemap.xml-old", "sitemap.xml-old2", "sitemap.xml-old3"]:
    for u in re.findall(r"<loc>([^<]+)", open(R + f, errors="ignore").read()):
        old_urls.add(re.sub(r"^https?://(www\.)?kirupa\.com/", "", u.strip()).lower())

first_seen = {}
for f in glob.glob("cdx/*.txt"):
    for line in open(f, errors="ignore"):
        p = line.split()
        if len(p) == 2 and p[0].startswith("com,kirupa)/"):
            path = p[0].split(")/", 1)[1].split("?")[0]
            ts = p[1]
            if path not in first_seen or ts < first_seen[path]:
                first_seen[path] = ts

NAME_BY = re.compile(r"\b(?:written|tutorial|article|created|authored|posted|contributed)\s+by\s*:?\s*([A-Za-z][\w\.\-]+(?:\s+[A-Za-z][\w\.\-]+)?)", re.I)
TOP_BY = re.compile(r"^(?:.{0,120}?)\bby\s*:?\s*([A-Za-z][\w\.\-]+(?:\s+[A-Za-z][\w\.\-]+)?)", re.I)


def author_of(html, blocks):
    m = re.search(r'class="tutorialInfo">\s*by\s*<a[^>]*>\s*([^<]+)', html, re.I)
    if m:
        return m.group(1).strip().lower()
    m = re.search(r'"author"\s*:\s*\{[^}]*"name"\s*:\s*"([^"]+)"', html)
    jsonld = m.group(1).lower() if m else None
    text = " ".join((b.get("text") or "") for b in blocks[:6])[:1500]
    m = NAME_BY.search(text)
    if m:
        return m.group(1).lower()
    for b in blocks[:3]:
        if b["type"] == "para" and len(b["text"].split()) <= 25:
            m = TOP_BY.search(b["text"])
            if m:
                return m.group(1).lower()
    return jsonld or "unknown"


rows = []
authors = Counter()
for path in glob.glob(R + "**/*.htm*", recursive=True):
    rel = path[len(R):]
    top = rel.split("/")[0]
    if "/" not in rel or top in SKIP_DIRS or "/examples/" in rel or rel.endswith(("index.htm", "index.html")):
        continue
    if re.search(r"_(lab|cheatsheet|quiz)|lab\.htm|errata|toc|fullindex|tutorials\.htm|legacy\.htm", rel):
        continue
    html = open(path, errors="ignore").read()
    try:
        blocks = trim_article(html_to_blocks(html))
    except Exception as e:
        print("ERR", rel, e, file=sys.stderr)
        continue
    cur = CUR + rel
    if os.path.exists(cur):
        chtml = open(cur, errors="ignore").read()
        auth = author_of(chtml, trim_article(html_to_blocks(chtml)))
        if auth == "unknown":
            auth = author_of(html, blocks)
    else:
        auth = author_of(html, blocks)
    authors[auth] += 1
    f = article_features(blocks)
    key = rel.lower()
    ts = first_seen.get(key) or first_seen.get(key.replace(".htm", ".html"))
    rows.append({"path": rel, "author": auth, "pre_ai_sitemap": key in old_urls, "first_seen": ts,
                 "features": f, "blocks": blocks})

print(authors.most_common(40))
json.dump(rows, open("corpus_all.json", "w"))
print(len(rows), "pages")
