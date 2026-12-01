import sys, glob, statistics
from collections import Counter
from score import *
run=sys.argv[1]
s=Scorer(load_reference(kind="dsa"))
c=Counter(); n=0
for f in glob.glob(f"runs/{run}/*.md"):
    ws=[w.lower() for w in words(prose_text(md_to_blocks(open(f).read())))]
    c.update(ws); n+=len(ws)
rows=[]
for w,m,sd in zip(s.mfw,s.mu,s.sd):
    ai=c[w]/n
    rows.append(((ai-m)/sd, w, ai*1000, m*1000))
rows.sort()
print("UNDER-used by AI (per 1k):"); [print(f"  {w:10s} AI {a:6.2f}  Kirupa {k:6.2f}  z {z:5.2f}") for z,w,a,k in rows[:18]]
print("OVER-used by AI:"); [print(f"  {w:10s} AI {a:6.2f}  Kirupa {k:6.2f}  z {z:5.2f}") for z,w,a,k in rows[-18:]]
