import json, glob, re, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

runs = sorted({re.match(r"results/(run\d+)\.", f).group(1) for f in glob.glob("results/run*.dsa.json")},
              key=lambda r: int(r[3:]))
load = lambda r, k: json.load(open(f"results/{r}.{k}.json"))
dsa = [load(r, "dsa") for r in runs]
allr = [load(r, "all") for r in runs if glob.glob(f"results/{r}.all.json")]
x = list(range(len(runs)))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 5.5))
a1.axhspan(dsa[0]["kirupa_self"]["p25"], 100, color="#2da44e", alpha=0.12, label="Kirupa's own book-era articles (p25 to mean)")
a1.axhline(100, color="#2da44e", lw=1, ls="--")
a1.plot(x, [d["likeness"] for d in dsa], "o-", color="#0969da", lw=2.5, label="AI vs book-era DSA Kirupa (primary)")
if len(allr) == len(dsa):
    a1.plot(x, [d["likeness"] for d in allr], "s--", color="#8250df", lw=1.8, label="AI vs full 28-year archive")
for i, d in enumerate(dsa):
    a1.annotate(f"{d['likeness']:.0f}%", (i, d["likeness"]), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
labels = [r.replace("run", "Run ") for r in runs]
hx = len(runs) + 0.4
import os
if os.path.exists("results/holdout_base.dsa.json") and os.path.exists("results/holdout_final.dsa.json"):
    hb, hf = load("holdout_base", "dsa"), load("holdout_final", "dsa")
    a1.plot([hx], [hb["likeness"]], "o", mfc="white", mec="#cf222e", ms=9, label="Holdout topics (Stacks, Queues): original skill")
    a1.plot([hx], [hf["likeness"]], "o", color="#cf222e", ms=9, label="Holdout topics: revised skill (rev 4)")
    a1.annotate(f"{hb['likeness']:.0f}%", (hx, hb["likeness"]), textcoords="offset points", xytext=(14, -4), fontsize=9)
    a1.annotate(f"{hf['likeness']:.0f}%", (hx, hf["likeness"]), textcoords="offset points", xytext=(14, -4), fontsize=9)
    a1.set_xticks(x + [hx], labels + ["Holdout"])
else:
    a1.set_xticks(x, labels)
a1.set_ylim(0, 105)
a1.set_ylabel("Likeness to Kirupa (%)")
a1.set_title("KONVO output likeness to Kirupa's writing, per revision")
a1.legend(loc="lower right", fontsize=8)
a1.grid(alpha=.3)

groups = list(dsa[0]["groups"].keys())
for g in groups:
    a2.plot(x, [d["groups"][g] for d in dsa], "o-", label=g)
a2.set_xticks(x, [r.replace("run", "Run ") for r in runs])
a2.set_ylim(0, 105)
a2.set_title("Per-dimension likeness (vs book-era DSA)")
a2.legend(fontsize=8, loc="lower right")
a2.grid(alpha=.3)
plt.tight_layout()
out = sys.argv[1] if len(sys.argv) > 1 else "../likeness_progress.png"
plt.savefig(out, dpi=140)
print("saved", out)
