"""Compare phrase use in published kirupa.com pages against Kirupa's own tutorials.

    KIRUPAWWW=/path/to/kirupaWWW .venv/bin/python phrase_rates.py ai_fundamentals/foo.htm ...

For each phrase: the share of pages that use it and its rate per 1,000 prose words, for the pages given, the 23
book-era DSA tutorials, and the 436-tutorial archive. This produced the crutch and signature tables in SKILL.md
(Crutches and Signatures (Measured)) and the lists in scripts/voice_check.py.
"""
import os, re, sys
from score import load_reference
from konvo_style import html_to_blocks, prose_text, trim_article, words

PHRASES = {
    "each one": r"\beach one\b", "comes/came from": r"\b(?:comes|came) from\b", "every one of": r"\bevery one of\b",
    "none of": r"\bnone of\b", "a real": r"\ba real\b", "at the time of writing": r"\btime of writing\b",
    "the job": r"\bthe job\b", "kind of": r"\bkind of\b", "shows up": r"\bshow(?:s|ed)? up\b",
    "on its own": r"\bon (?:its|their) own\b", "the whole": r"\bthe whole\b", "pile of": r"\bpiles? of\b",
    "lands": r"\blands?\b", "is/are called": r"\b(?:is|are|it's) called\b", "every": r"\bevery\b",
    "same": r"\bsame\b", "which": r"\bwhich\b", "was/were": r"\b(?:was|were)\b", "after": r"\bafter\b",
    "instead": r"\binstead\b", "nothing": r"\bnothing\b", "actually": r"\bactually\b", "exactly": r"\bexactly\b",
    "the following/as follows": r"\bthe following\b|\bas follows\b", "let's": r"\blet's\b", "all of": r"\ball of\b",
    "a bunch of": r"\ba bunch of\b", "go ahead": r"\bgo ahead\b", "for example": r"\bfor example\b",
    "just/really/pretty/simply": r"\b(?:just|really|pretty|simply)\b",
    "kinda/sorta/ginormous/bestest/rathole/ftw/hoot": r"\b(?:kinda|sorta|ginormous|bestest|rathole|ftw|hoot)\b",
}
root = os.environ["KIRUPAWWW"]
pages = []
for path in sys.argv[1:]:
    text = prose_text(trim_article(html_to_blocks(open(os.path.join(root, path), errors="ignore").read())))
    if len(text.split()) >= 400:
        pages.append(text)
sets = {"pages": pages, "dsa": [prose_text(r["blocks"]) for r in load_reference(kind="dsa")],
        "archive": [prose_text(r["blocks"]) for r in load_reference(kind="all")]}


def stat(docs, pattern):
    rx = re.compile(pattern, re.I)
    counts = [len(rx.findall(d.replace("\u2019", "'"))) for d in docs]
    return 100 * sum(1 for c in counts if c) / len(docs), 1000 * sum(counts) / sum(len(words(d)) for d in docs)


print(f"{len(pages)} pages\n{'phrase':46s}" + "".join(f"{k:>18s}" for k in sets))
for label, pattern in PHRASES.items():
    cells = "".join("{:>9.0f}% {:>6.2f}/k".format(*stat(docs, pattern)) for docs in sets.values())
    print(f"{label:46s}{cells}")
