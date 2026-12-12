"""Keep scripts/voice_check.py measuring the same things as konvo_style.py.

    .venv/bin/python test_voice_check.py
"""
import glob, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
import voice_check
from konvo_style import md_to_blocks, article_features

PAIRS = {"words": "total_words", "intro": "intro_words", "images": "visuals_per_k", "breaks": "breaks_per_k",
         "run_p90": "run_words_p90", "colon": "colon_para_pct", "single": "single_sent_para_pct",
         "para_words": "para_words_median", "we": "we_per_k", "you": "you_per_k", "contractions": "contractions_per_k",
         "hinges": "hinge_per_k", "questions": "question_pct", "exclaim": "exclaim_pct", "parens": "paren_per_k",
         "bold": "bold_per_k", "sent_median": "sent_len_median", "short": "short_sent_pct", "long": "long_sent_pct",
         "abs_start": "and_but_so_start_pct", "lists": "lists_per_k", "titlecase": "title_case_heading_pct"}
drafts = sorted(glob.glob("runs/*/*.md"))
assert drafts, "no drafts under runs/"
bad = []
for path in drafts:
    md = open(path, encoding="utf-8").read()
    ours, _, _ = voice_check.measure(voice_check.blocks_of(md))
    ref = article_features(md_to_blocks(md))
    for a, b in PAIRS.items():
        tol = max(0.02 * abs(ref[b]), 0.15)
        if abs(ours[a] - ref[b]) > tol:
            bad.append(f"{path}: {a} {ours[a]:.2f} vs {b} {ref[b]:.2f}")
print("\n".join(bad) or f"ok: {len(drafts)} drafts, {len(PAIRS)} features agree")
sys.exit(1 if bad else 0)
