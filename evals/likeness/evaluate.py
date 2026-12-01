import sys, json, glob, os, statistics
from score import *

run = sys.argv[1]
kind = sys.argv[2] if len(sys.argv) > 2 else "dsa"
ref = load_reference(kind=kind)
s = Scorer(ref)
self_raw = [s.likeness(r["features"], prose_text(r["blocks"]))[0] for r in ref]
NORM = statistics.mean(self_raw)  # Kirupa's average own article == 100%


def norm(x):
    return min(100.0, 100.0 * x / NORM)


GNORM = {g: statistics.mean(s.likeness(r["features"], prose_text(r["blocks"]))[1][g] for r in ref)
         for g in list(GROUPS) + ["Word choice"]}
res = {"run": run, "articles": {}}
feats_all = []
for f in sorted(glob.glob(f"runs/{run}/*.md")):
    md = open(f).read()
    overall, groups, feat, blocks = score_markdown(s, md)
    name = os.path.basename(f)[:-3]
    res["articles"][name] = {"likeness": norm(overall), "groups": {g: v for g, v in groups.items()},
                             "features": feat, "report": s.feature_report(feat)}
    feats_all.append(feat)
res["likeness"] = statistics.mean(a["likeness"] for a in res["articles"].values())
res["groups"] = {g: min(100.0, 100 * statistics.mean(a["groups"][g] for a in res["articles"].values()) / GNORM[g])
                 for g in list(GROUPS) + ["Word choice"]}
# Kirupa's own same-topic articles, for reference
res["kirupa_same_topic"] = {}
for r in ref:
    if r["path"] in HOLDOUT:
        res["kirupa_same_topic"][r["path"]] = norm(s.likeness(r["features"], prose_text(r["blocks"]))[0])
res["kirupa_self"] = {"p75": 100 * sorted(self_raw)[3 * len(self_raw) // 4] / NORM, "p25": 100 * sorted(self_raw)[len(self_raw) // 4] / NORM,
                      "mean": 100.0}
os.makedirs("results", exist_ok=True)
res["norm"] = NORM
res["reference"] = kind
res["n_ref"] = len(ref)
json.dump(res, open(f"results/{run}.{kind}.json", "w"), indent=1)

print(f"== {run} [{kind}, {len(ref)} refs]: likeness {res['likeness']:.1f}%   (Kirupa self: mean {res['kirupa_self']['mean']:.1f}, p25 {res['kirupa_self']['p25']:.1f})")
for n, a in res["articles"].items():
    print(f"  {n:18s} {a['likeness']:5.1f}%  words {a['features']['total_words']:5d}  " +
          "  ".join(f"{g.split()[0]}:{v:.0f}" for g, v in a["groups"].items()))
print("  group means:", "  ".join(f"{g}: {v:.0f}" for g, v in res["groups"].items()))
print(f"\n{'feature':26s} {'AI mean':>8s} {'Kirupa med':>10s} {'mean z':>7s}")
rows = []
for g, names in GROUPS.items():
    for n in names:
        vals = [a["report"][n]["value"] for a in res["articles"].values()]
        zs = [a["report"][n]["z"] for a in res["articles"].values()]
        med = next(iter(res["articles"].values()))["report"][n]["kirupa_median"]
        rows.append((abs(statistics.mean(zs)), n, statistics.mean(vals), med, statistics.mean(zs)))
for _, n, v, med, z in sorted(rows, reverse=True):
    flag = " <<" if abs(z) >= 1.5 else (" <" if abs(z) >= 0.8 else "")
    print(f"{n:26s} {v:8.2f} {med:10.2f} {z:7.2f}{flag}")
