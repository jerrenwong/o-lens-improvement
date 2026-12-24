"""Post hoc: completed prompts whose unrelated bridge (Bshuf) has the SAME descriptor type as the prompt (same family, same side), last token."""
import sys, torch
from collections import defaultdict
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/t6")
from t6_common import R, pair_match
D = torch.load(f"{R}/.hf27/t6v3/readout_all.pt", weights_only=False); P = D["pairs"]
side = defaultdict(set)
for i, p in enumerate(P):
    for s in "AB": side[(p["family"], frozenset(D[f"group{s}"][i].tolist()))].add(p[s]["first_relation"])
for a in ("jpp", "A", "jpp+A", "jlens"):
    r = []
    for i, p in enumerate(P):
        t = side[(p["family"], frozenset(D["group_shuf"][i].tolist()))]
        for s, o in ("AB", "BA"):
            if t == {p[s]["first_relation"]} and pair_match(p, p["gen"][f"twohop{s}"], p[s]["answer_aliases"], True):
                h = lambda x: float(((D["ranks"][a][f"twohop{s}.last.B{x}"][i] > 0) & (D["ranks"][a][f"twohop{s}.last.B{x}"][i] <= 10)).any())
                r.append((h(s), h(o), h("shuf")))
    print(a, len(r), "needed %.3f associated %.3f unrelated same type %.3f" % tuple(sum(c) / len(r) for c in zip(*r)))
