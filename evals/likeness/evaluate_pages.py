"""Score published kirupa.com pages (HTML in a kirupaWWW checkout) for likeness, the way evaluate.py scores drafts.

    KIRUPAWWW=/path/to/kirupaWWW .venv/bin/python evaluate_pages.py <name> <dsa|all> ai_fundamentals/foo.htm ...

Writes results/<name>.<kind>.json and prints the least-alike pages plus the features that drift the most.
"""
import json, os, statistics, sys
from score import GROUPS, Scorer, load_reference
from konvo_style import article_features, html_to_blocks, prose_text, trim_article

name, kind, paths = sys.argv[1], sys.argv[2], sys.argv[3:]
root = os.environ["KIRUPAWWW"]
ref = load_reference(kind=kind)
s = Scorer(ref)
norm = statistics.mean(s.likeness(r["features"], prose_text(r["blocks"]))[0] for r in ref)
pages = {}
for path in paths:
    blocks = trim_article(html_to_blocks(open(os.path.join(root, path), errors="ignore").read()))
    feat = article_features(blocks)
    if feat["total_words"] < 400:
        continue
    overall, groups = s.likeness(feat, prose_text(blocks))[:2]
    pages[path] = {"likeness": min(100.0, 100 * overall / norm), "groups": groups, "report": s.feature_report(feat),
                   "words": feat["total_words"]}
mean = statistics.mean(p["likeness"] for p in pages.values())
print(f"== {name} [{kind}]: {len(pages)} pages, mean likeness {mean:.1f}%")
for path, p in sorted(pages.items(), key=lambda x: x[1]["likeness"])[:8]:
    print(f"  {p['likeness']:5.1f}%  {p['words']:5d} words  {path}")
rows = []
for names in GROUPS.values():
    for n in names:
        zs = [p["report"][n]["z"] for p in pages.values()]
        vals = [p["report"][n]["value"] for p in pages.values()]
        med = next(iter(pages.values()))["report"][n]["kirupa_median"]
        rows.append((abs(statistics.mean(zs)), n, statistics.mean(vals), med, statistics.mean(zs)))
print(f"\n{'feature':26s} {'pages':>8s} {'Kirupa':>8s} {'z':>6s}")
for _, n, v, med, z in sorted(rows, reverse=True)[:20]:
    print(f"{n:26s} {v:8.2f} {med:8.2f} {z:6.2f}{' <<' if abs(z) >= 1.5 else (' <' if abs(z) >= .8 else '')}")
os.makedirs("results", exist_ok=True)
json.dump({"name": name, "reference": kind, "likeness": mean,
           "pages": {k: {"likeness": v["likeness"], "groups": v["groups"]} for k, v in pages.items()}},
          open(f"results/{name}.{kind}.json", "w"), indent=1)
