"""o8d PARTS B + C (hub): sampling variety pools vs reference T 1.0, diversity, junk, practical recipe (runs/o8/SPEC4.md).
python3 scripts/o8d/o8d_partBC.py -> .hf27/o8d/partBC.json, .hf27/o8d/partBC_body.md"""
import json, re, sys
from itertools import combinations
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8d")
import o8d_lib as L
R = L.R
FR = json.load(open(f"{R}/.hf27/o8b/formranks_bench.json"))["ranks"]
FRn = json.load(open(f"{R}/.hf27/o8d/formranks_new.json"))["ranks"]
for kk, d in FRn.items(): FR.setdefault(kk, {}).update(d)
CONDS = {"T1.0": f"{R}/.hf27/o8/pool_bench_scored.jsonl", "b1 T1.3": f"{R}/.hf27/o8d/pool_b1_scored.jsonl",
         "b2 T0.7": f"{R}/.hf27/o8d/pool_b2_scored.jsonl", "b3 T1.0 norep": f"{R}/.hf27/o8d/pool_b3_scored.jsonl"}
RAW = {c: {} for c in CONDS}
for c, p in CONDS.items():
    for line in open(p):
        r = json.loads(line)
        if r["layer"] in L.TL: RAW[c][(r["key"], r["layer"], r["seed"])] = r
RULES = ["S0", "S1", "S4", "S6"]
# variants: (cond, n) -> list of reads; each read = seeds pooled
VARS = [(c, 16) for c in CONDS] + [(c, 32) for c in CONDS] + [("T1.0", 48)]
READS = {16: [[0], [1]], 32: [[0, 1]], 48: [[0, 1, 2]]}
REF16 = [[0], [1], [2]]  # released default: 3-seed mean
CJK = re.compile(r"[぀-ヿ㐀-鿿]")
QUIZ = re.compile(r"Options?:|Which of the following|_{3,}|(^|\s)[A-D]\)\s")


def item(k):
    rng = np.random.default_rng(abs(hash(k)) % 2**32)  # S0 expectation: 50 random orders per read (seed per item)
    rng = np.random.default_rng(L.keys.index(k))
    sp = {}
    for c in CONDS:
        for Ly in L.TL:
            for s in (0, 1, 2):
                r = RAW[c].get((k, Ly, s))
                if r: sp[(c, Ly, s)] = L.make_spans(k, Ly, r["spans"], r["scores"], FR)
    out = {}
    for c, n in VARS + [("T1.0", "16x3")]:
        reads = REF16 if n == "16x3" else READS[n]
        for rule in RULES:
            acc = {}
            for rd in reads:
                spl = {Ly: sum((sp[(c, Ly, s)] for s in rd), []) for Ly in L.TL}
                perms = 50 if rule == "S0" else 1
                for _ in range(perms):
                    vb = {Ly: L.measures(k, spl[Ly], list(rng.permutation(len(spl[Ly]))) if rule == "S0" else L.order(rule, spl[Ly])) for Ly in L.TL}
                    for mi, m in enumerate(("M1", "M2")):
                        acc[(m, "best")] = acc.get((m, "best"), 0) + np.any([vb[Ly][mi] for Ly in L.TL], 0).mean() / perms / len(reads)
                        acc[(m, "L56")] = acc.get((m, "L56"), 0) + vb[56][mi].mean() / perms / len(reads)
            for (m, ls), v in acc.items(): out[f"{c}|{n}|{rule}|{m}|{ls}"] = v
    # diversity and junk per condition (seeds 0, 1; reads of 16)
    cjk_item = bool(CJK.search(L.base["items"][k]["prompt"]))
    for c in CONDS:
        jac, cj, qz, ns = [], 0, 0, 0
        for Ly in L.TL:
            for s in (0, 1):
                ss = sp[(c, Ly, s)]
                sets = [set(x.cont[:10]) for x in ss]
                jac.append(np.mean([len(a & b) / len(a | b) if a | b else 1.0 for a, b in combinations(sets, 2)]))
                for x in ss:
                    ns += 1; cj += bool(CJK.search(x.text)); qz += bool(QUIZ.search(x.text))
        out[f"{c}|div"] = float(np.mean(jac)); out[f"{c}|quiz"] = qz / ns
        out[f"{c}|cjk"] = None if cjk_item else cj / ns
    return k, out


if __name__ == "__main__":
    with Pool(4) as p: res = dict(p.map(item, L.keys))
    json.dump(res, open(f"{R}/.hf27/o8d/partBC.json", "w"))
    sc = lambda row: {k: res[k][row] for k in L.keys}  # noqa: E731
    COLS = ["all", "dev", "test", "not guess.", "primary"]
    md = ["\n### B: diversity and junk (reads of 16, layers 40/48/56, seeds 0-1)\n",
          "| condition | mean pairwise Jaccard of first-10 content words (lower = more varied) | spans with CJK (non-CJK items) | spans with quiz scaffolding |", "|---|---|---|---|"]
    for c in CONDS:
        cj = [res[k][f"{c}|cjk"] for k in L.keys if res[k][f"{c}|cjk"] is not None]
        md.append(f"| {c} | {np.mean([res[k][f'{c}|div'] for k in L.keys]):.3f} | {100 * np.mean(cj):.1f}% | {100 * np.mean([res[k][f'{c}|quiz'] for k in L.keys]):.1f}% |")
    for ls, lab in (("best", "best of 40/48/56"), ("L56", "layer 56")):
        md += [f"\n### B: M1 / M2 k=4 by condition, {lab} (n=16: mean of seeds 0, 1; n=32: seeds 0+1 pooled)\n",
               "| condition | n | rule | " + " | ".join(f"M1 {c}" for c in COLS) + " | M2k4 all | M2k4 primary |", "|---|---|---|" + "---|" * (len(COLS) + 2)]
        for c, n in VARS:
            for rule in RULES:
                md.append(f"| {c} | {n} | {rule} | " + " | ".join(f"{L.macro(sc(f'{c}|{n}|{rule}|M1|{ls}'), L.SUBS[x]):.1f}" for x in COLS)
                          + " | " + " | ".join(f"{L.macro(sc(f'{c}|{n}|{rule}|M2|{ls}'), L.SUBS[x]):.1f}" for x in ("all", "primary")) + " |")
    md += ["\n### B: condition minus reference T1.0, same rule and n, M1 best of 40/48/56 (paired bootstrap)\n", "| condition | n | rule | all | primary |", "|---|---|---|---|---|"]
    for c in list(CONDS)[1:]:
        for n in (16, 32):
            for rule in RULES:
                md.append(f"| {c} | {n} | {rule} | " + " | ".join(L.boot(sc(f"{c}|{n}|{rule}|M1|best"), sc(f"T1.0|{n}|{rule}|M1|best"), L.SUBS[x]) for x in ("all", "primary")) + " |")
    # C
    cands = [(c, n, r) for c in CONDS for n in (16, 32, 48) if (c, n) in VARS for r in ("S0", "S1", "S4")]
    dev = {cd: L.macro(sc(f"{cd[0]}|{cd[1]}|{cd[2]}|M1|best"), L.SUBS["dev"]) for cd in cands}
    best = max(cands, key=lambda cd: (round(dev[cd], 10), -cd[1], -cands.index(cd)))
    rec, dfl = sc(f"{best[0]}|{best[1]}|{best[2]}|M1|best"), sc("T1.0|16x3|S1|M1|best")
    md += ["\n### C: candidates by DEV M1 (best of 40/48/56)\n", "| condition | n | rule | dev M1 |", "|---|---|---|---|"]
    md += [f"| {c} | {n} | {r} | {dev[(c, n, r)]:.1f} |" for c, n, r in sorted(cands, key=lambda cd: -dev[cd])]
    md += [f"\n### C: recipe = {best[0]}, n {best[1]}, {best[2]} (chosen on dev) vs released default T1.0, n 16, S1 (3-seed mean)\n",
           "| subset | default | recipe | recipe - default [95%] |", "|---|---|---|---|"]
    for x in ("test", "all", "dev", "primary test", "primary"):
        md.append(f"| {x} | {L.macro(dfl, L.SUBS[x]):.1f} | {L.macro(rec, L.SUBS[x]):.1f} | {L.boot(rec, dfl, L.SUBS[x])} |")
    json.dump({"recipe": best}, open(f"{R}/.hf27/o8d/recipe.json", "w"))
    open(f"{R}/.hf27/o8d/partBC_body.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
