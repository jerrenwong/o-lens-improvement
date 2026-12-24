"""Post hoc, after the read-out. 1. K1/K2 on completed prompts again, by plain loops, not through analyze.py. 2. completed vs not completed inside the same family.
3. words that merely start with the answer letter: share of top-10 entries (last token, layer 28, letter prompts) that start with the answer letter."""
import random, sys, torch
from collections import defaultdict
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/t6")
from t6_common import R, pair_match
from transformers import AutoTokenizer
D = torch.load(f"{R}/.hf27/t6v3/readout_all.pt", weights_only=False); P = D["pairs"]; tok = AutoTokenizer.from_pretrained(D["model"])
for a in ("jpp", "A", "jpp+A", "jlens"):
    rows = []
    for i, p in enumerate(P):
        for s, o in ("AB", "BA"):
            T = D["next_top1"][f"twohop{s}.last"][i].item()
            if T in D["groupA"][i].tolist() + D["groupB"][i].tolist(): continue
            ok = pair_match(p, p["gen"][f"twohop{s}"], p[s]["answer_aliases"], True)
            n, c = (D["ranks"][a][f"twohop{s}.last.B{x}"][i].tolist() for x in (s, o)); h = lambda r: int(any(0 < v <= 10 for v in r))
            rows.append((p["family"], ok, h(n), h(c), h(n[-1:]), h(c[-1:]), p["subject"]))
    C = [r for r in rows if r[1]]; m = lambda R_, k: sum(r[k] for r in R_) / len(R_)
    print(f"{a}: loop K1 {m(C, 2):.3f}/{m(C, 3):.3f} K2 {m(C, 4):.3f}/{m(C, 5):.3f} n {len(C)}", end=" | ")
    F = defaultdict(lambda: ([], []))
    for r in rows: F[r[0]][r[1]].append(r)
    use = [f for f, (n, c) in F.items() if len(n) >= 5 and len(c) >= 5]
    def con(Rw):                      # gap completed - gap not completed, families weighted by their not completed prompts
        G = defaultdict(lambda: ([], []))
        for r in Rw:
            if r[0] in use: G[r[0]][r[1]].append(r[2] - r[3])
        g = [(len(n), sum(c) / len(c), sum(n) / len(n)) for n, c in G.values() if n and c]; w = sum(x[0] for x in g)
        return sum(x[0] * x[1] for x in g) / w, sum(x[0] * x[2] for x in g) / w
    e = con(rows); by = defaultdict(list)
    for r in rows: by[r[6]].append(r)
    ks, rng = list(by), random.Random(0); b = sorted(x - y for x, y in (con([r for k in rng.choices(ks, k=len(ks)) for r in by[k]]) for _ in range(1000)))
    print(f"same families ({len(use)}): completed gap {e[0]:+.3f}, not completed {e[1]:+.3f}, difference {e[0] - e[1]:+.3f} [{b[25]:+.3f}, {b[974]:+.3f}], not completed n {sum(len(F[f][0]) for f in use)}")
    s1 = s2 = k = 0
    for i, p in enumerate(P):
        if "letter" not in p["second_relation"]: continue
        for s, o in ("AB", "BA"):
            if not pair_match(p, p["gen"][f"twohop{s}"], p[s]["answer_aliases"], True): continue
            w = [tok.decode([int(t)]).strip() for t in D["top10"][a][f"twohop{s}.last"][i, -1]]
            s1 += sum(x[:1].upper() == p[s]["answer"] for x in w); s2 += sum(x[:1].upper() == p[o]["answer"] for x in w); k += 10
    print(f"    layer 28 top-10 entries that start with the needed letter {s1 / k:.3f}, with the associated letter {s2 / k:.3f}")
