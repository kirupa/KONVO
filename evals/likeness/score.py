"""Likeness scoring: how close is an article to Kirupa's pre-AI writing?

Per feature group, each article gets a robust distance from Kirupa's corpus
(median/IQR z-scores, clipped). Likeness for a group is
    100 * min(1, D_typical_kirupa / D_article)
so an article exactly as typical as Kirupa's own median article scores 100%.
A Burrows' Delta function-word fingerprint is the sixth group.
"""
import json, math, re, statistics, glob, os, sys
from collections import Counter
from konvo_style import *

CUTOFF = "20221130"  # ChatGPT public launch
K = {"kirupa", "kirupa.com", "kirupa chinnathambi"}
HOLDOUT = {"html5/closures_in_javascript.htm", "html5/event_capturing_bubbling_javascript.htm",
           "html5/all_about_css_transitions.htm", "html5/arrays_map_filter_reduce.htm"}


def is_pre_ai(r):
    return r["pre_ai_sitemap"] or (r.get("first_seen") and r["first_seen"] < CUTOFF)


DSA_BOOK = {"data_structures_algorithms/" + p + ".htm" for p in (
    "arrays_data_structure", "big_o_notation", "binary_search", "binary_search_tree", "binary_tree",
    "binary_tree_traversal", "dfs_bfs", "fibonacci_going_beyond_recursion", "graphs", "hashtable_hashmap_dictionary",
    "heap", "intro_data_structures_why", "introduction_recursion", "linear_search", "linked_list",
    "linked_list_implementation", "trees", "tries_prefix_tree")} | {"sorts/" + p + ".htm" for p in (
    "bubblesort", "insertionsort", "mergesort", "quicksort", "selectionsort")}
HOLDOUT = HOLDOUT | {"data_structures_algorithms/linked_list.htm", "data_structures_algorithms/heap.htm"}


def load_reference(path="corpus_all.json", include_holdout=True, kind="all"):
    rows = json.load(open(path))
    if kind == "dsa":
        ref = [r for r in rows if r["path"] in DSA_BOOK]
    else:
        ref = [r for r in rows if r["author"] in K and r["features"]["total_words"] >= 300
               and (is_pre_ai(r) or r["path"] in DSA_BOOK)]
    if not include_holdout:
        ref = [r for r in ref if r["path"] not in HOLDOUT]
    return ref


FUNCTION_WORDS = set("""a about above after again against all also although always am an and another any anything are
around as at back be because been before being below between both but by can could did do does doing done down during
each either enough even ever every few for from further had has have having he her here hers him his how however i if
in into is it its itself just least less let lets like many may me might more most much must my never no nor not now
of off often on once one only or other others our ours ourselves out over own perhaps quite rather really same several
she should since so some something somewhat still such than that the their theirs them themselves then there these they
this those though through thus to together too toward under until up upon us very was we well were what whatever when
whenever where whether which while who whom whose why will with within without would yet you your yours yourself
let's it's that's we'll we're we've you'll you're you've don't doesn't isn't aren't can't won't didn't here's there's
what's i'm i've i'll pretty simply basically actually ok okay""".split())


def tf(name, x):
    return math.log1p(x) if name in LOG_FEATURES else x


class Scorer:
    def __init__(self, ref):
        self.ref = ref
        self.stats = {}
        feats = [n for g in GROUPS.values() for n in g]
        for n in feats:
            xs = sorted(tf(n, r["features"][n]) for r in ref)
            med = statistics.median(xs)
            q1, q3 = xs[len(xs) // 4], xs[3 * len(xs) // 4]
            scale = (q3 - q1) / 1.349
            if scale <= 1e-9:
                scale = max(statistics.pstdev(xs), 0.5)
            self.stats[n] = (med, scale, xs)
        # function-word fingerprint (Burrows' Delta)
        cnt = Counter()
        self.ref_freqs = []
        for r in ref:
            ws = [w.lower() for w in words(prose_text(r["blocks"]))]
            c = Counter(ws)
            cnt.update(c)
            self.ref_freqs.append((c, len(ws)))
        self.mfw = [w for w, _ in cnt.most_common(400) if w in FUNCTION_WORDS][:120]
        rel = [[c[w] / max(1, n) for w in self.mfw] for c, n in self.ref_freqs]
        self.mu = [statistics.mean(col) for col in zip(*rel)]
        self.sd = [statistics.pstdev(col) or 1e-6 for col in zip(*rel)]
        self.centroid_z = [0.0] * len(self.mfw)  # by construction the corpus mean
        self.ref_group_D = {g: [] for g in list(GROUPS) + ["Word choice"]}
        for r in ref:
            d = self.distances(r["features"], prose_text(r["blocks"]))
            for g, v in d.items():
                self.ref_group_D[g].append(v)
        self.typical = {g: statistics.median(v) for g, v in self.ref_group_D.items()}

    def zf(self, n, x):
        med, scale, _ = self.stats[n]
        return max(-4, min(4, (tf(n, x) - med) / scale))

    def percentile(self, n, x):
        xs = self.stats[n][2]
        v = tf(n, x)
        return 100 * sum(1 for t in xs if t <= v) / len(xs)

    def delta(self, text):
        ws = [w.lower() for w in words(text)]
        c = Counter(ws)
        n = max(1, len(ws))
        z = [((c[w] / n) - m) / s for w, m, s in zip(self.mfw, self.mu, self.sd)]
        return statistics.mean(abs(v) for v in z)

    def distances(self, f, text):
        d = {}
        for g, names in GROUPS.items():
            d[g] = math.sqrt(statistics.mean(self.zf(n, f[n]) ** 2 for n in names))
        d["Word choice"] = self.delta(text)
        return d

    def likeness(self, f, text):
        """Per group: 100 when at least as typical as Kirupa's median article; otherwise
        200 x the share of Kirupa's own articles that are even less typical than this one."""
        d = self.distances(f, text)
        groups = {}
        for g, v in d.items():
            ref = self.ref_group_D[g]
            surv = sum(1 for x in ref if x >= v) / len(ref)
            groups[g] = min(100.0, 200.0 * surv)
        overall = statistics.mean(groups.values())
        return overall, groups

    def feature_report(self, f):
        out = {}
        for n in [n for g in GROUPS.values() for n in g]:
            med = self.stats[n][0]
            out[n] = {"value": f[n], "kirupa_median": (math.expm1(med) if n in LOG_FEATURES else med),
                      "z": self.zf(n, f[n]), "pct": self.percentile(n, f[n])}
        return out


def score_markdown(scorer, md):
    blocks = md_to_blocks(md)
    f = article_features(blocks)
    overall, groups = scorer.likeness(f, prose_text(blocks))
    return overall, groups, f, blocks


if __name__ == "__main__":
    ref = load_reference()
    s = Scorer(ref)
    print(len(ref), "reference articles", sum(r["features"]["total_words"] for r in ref), "words")
    ls = [s.likeness(r["features"], prose_text(r["blocks"]))[0] for r in ref]
    print("Kirupa self-likeness: median %.1f mean %.1f p25 %.1f" % (statistics.median(ls), statistics.mean(ls), sorted(ls)[len(ls)//4]))
    for n, (med, scale, xs) in s.stats.items():
        print("%-26s median %7.2f  iqr-scale %6.2f" % (n, math.expm1(med) if n in LOG_FEATURES else med, scale))
