"""o8d POST HOC (hub): text-only pool (27B plain continuations, .hf27/o8/textonly_bench_hub.jsonl) under S0/S4/S6 vs the O-lens
pool (T 1.0) under the same rules; n = 16 (mean of 3 seeds) and 48 (pooled); layer 56 alone and best of 40/48/56 (for text-only,
each layer's token lens orders the same text). Text-only spans have no AR score (ties -> span index). -> .hf27/o8d/posthoc_body.md"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8d")
import o8d_lib as L
R = L.R
FR = json.load(open(f"{R}/.hf27/o8b/formranks_bench.json"))["ranks"]
for p in ("formranks_new", "formranks_txt"):
    for kk, d in json.load(open(f"{R}/.hf27/o8d/{p}.json"))["ranks"].items(): FR.setdefault(kk, {}).update(d)
TXT, OL = {}, {}
for line in open(f"{R}/.hf27/o8/textonly_bench_hub.jsonl"):
    r = json.loads(line); TXT[(r["key"], r["seed"])] = r["spans"]
for line in open(f"{R}/.hf27/o8/pool_bench_scored.jsonl"):
    r = json.loads(line)
    if r["layer"] in L.TL: OL[(r["key"], r["layer"], r["seed"])] = r
RULES = ["S0", "S4", "S6"]


def item(k):
    rng = np.random.default_rng(L.keys.index(k)); out = {}
    for src in ("O-lens", "text-only"):
        sp = {}
        for Ly in L.TL:
            for s in (0, 1, 2):
                if src == "O-lens": r = OL[(k, Ly, s)]; sp[(Ly, s)] = L.make_spans(k, Ly, r["spans"], r["scores"], FR)
                else: t = TXT[(k, s)]; sp[(Ly, s)] = L.make_spans(k, Ly, t, [0.0] * len(t), FR)
        for n, reads in ((16, [[0], [1], [2]]), (48, [[0, 1, 2]])):
            for rule in RULES:
                acc = {}
                for rd in reads:
                    spl = {Ly: sum((sp[(Ly, s)] for s in rd), []) for Ly in L.TL}
                    perms = 50 if rule == "S0" else 1
                    for _ in range(perms):
                        if rule == "S0" and src == "text-only":
                            o = list(rng.permutation(len(spl[56]))); vb = {Ly: L.measures(k, spl[Ly], o) for Ly in L.TL}
                        else:
                            vb = {Ly: L.measures(k, spl[Ly], list(rng.permutation(len(spl[Ly]))) if rule == "S0" else L.order(rule, spl[Ly])) for Ly in L.TL}
                        for mi, m in enumerate(("M1", "M2")):
                            w = 1 / perms / len(reads)
                            acc[(m, "best")] = acc.get((m, "best"), 0) + np.any([vb[Ly][mi] for Ly in L.TL], 0).mean() * w
                            acc[(m, "L56")] = acc.get((m, "L56"), 0) + vb[56][mi].mean() * w
                for (m, ls), v in acc.items(): out[f"{src}|{n}|{rule}|{m}|{ls}"] = v
    return k, out


if __name__ == "__main__":
    with Pool(4) as p: res = dict(p.map(item, L.keys))
    json.dump(res, open(f"{R}/.hf27/o8d/posthoc_text.json", "w"))
    sc = lambda row: {k: res[k][row] for k in L.keys}  # noqa: E731
    COLS = ["all", "dev", "test", "not guess.", "primary"]
    md = []
    for ls, lab in (("L56", "layer 56 alone (one read vs one read)"), ("best", "best of 40/48/56")):
        md += [f"\n### Text-only pool vs O-lens pool, {lab}\n", "| pool | n | rule | " + " | ".join(f"M1 {c}" for c in COLS) + " | " + " | ".join(f"M2k4 {c}" for c in COLS) + " |", "|---|---|---|" + "---|" * 10]
        for src in ("O-lens", "text-only"):
            for n in (16, 48):
                for rule in RULES:
                    md.append(f"| {src} | {n} | {rule} | " + " | ".join(f"{L.macro(sc(f'{src}|{n}|{rule}|M1|{ls}'), L.SUBS[c]):.1f}" for c in COLS)
                              + " | " + " | ".join(f"{L.macro(sc(f'{src}|{n}|{rule}|M2|{ls}'), L.SUBS[c]):.1f}" for c in COLS) + " |")
        if ls == "best":
            md += ["| J++ top-10 (step 1) | - | - | 56.6 | 59.6 | 53.6 | 50.5 | 48.7 | - | - | - | - | - |",
                   "| A-lens top-10 (step 1) | - | - | 61.7 | 60.5 | 62.9 | 42.1 | 55.3 | - | - | - | - | - |",
                   "| J++ + A-lens top-10 (step 1) | - | - | 66.4 | 67.3 | 65.4 | 54.9 | 57.2 | - | - | - | - | - |"]
    md += ["\n### O-lens S4 minus text-only S4, M1 (paired bootstrap, items within task, 5,000 draws)\n", "| layers | n | all | test | primary |", "|---|---|---|---|---|"]
    for ls in ("L56", "best"):
        for n in (16, 48):
            md.append(f"| {ls} | {n} | " + " | ".join(L.boot(sc(f"O-lens|{n}|S4|M1|{ls}"), sc(f"text-only|{n}|S4|M1|{ls}"), L.SUBS[c]) for c in ("all", "test", "primary")) + " |")
    open(f"{R}/.hf27/o8d/posthoc_body.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
