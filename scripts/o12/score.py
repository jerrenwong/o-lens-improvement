"""o9 scoring (runs/o9/SPEC.md). CPU. score.py -> runs/o9/results.{json,md}. Readers = the gen_*.jsonl present in .hf27/o9."""
import json, os, re, sys
from collections import defaultdict
import numpy as np
R = "/workspace/o-lens-improvement"; D = f"{R}/.hf27/o9"; OUT = os.path.join(os.environ.get("O9_OUT", "."), "")
sys.path.insert(0, f"{R}/scripts/o8")
from o8_name import names, normal_form, _nonlatin  # noqa: E402
G = json.load(open(f"{R}/.hf27/o8/base_bench.json"))["groups"]; gs = json.load(open(f"{R}/runs/o8/step0_bench.json"))["guessable"]
stop = set(json.load(open(f"{R}/.hf27/o8b/stop_forms.json"))); keys = sorted(G); ND = 100
task = {k: k.split("|")[0] for k in keys}
SUB = {"all": keys, "guessable": [k for k in keys if gs[k]], "not guessable": [k for k in keys if not gs[k]],
       "primary": [k for k in keys if not gs[k] and task[k] in ("association", "multilingual")]}
COL = ["k1", "k4", "k16", "M1"]


def content(s):
    return [f for f in (normal_form(w) for w in re.findall(r"[^\W_]+", s)) if f and f not in stop]


def m1(cl, forms):
    return any(f and (f in cl or (_nonlatin(f) and any(f in c for c in cl))) for f in forms)


def cell(spans, k, rng):
    """[ND, 4, nconcept] hits under random sample orders."""
    cs = list(G[k].values()); nm = np.array([[names(s, f) for f in cs] for s in spans]); cl = [content(s) for s in spans]
    memo = {}; out = np.zeros((ND, 4, len(cs)), bool)
    for d in range(ND):
        o = rng.permutation(len(spans)); first = []
        for j in o:
            first += [w for w in dict.fromkeys(cl[j]) if w not in first]
            if len(first) >= 10:
                break
        t = tuple(first[:10])
        if t not in memo:
            memo[t] = [m1(t, f) for f in cs]
        h = nm[o]; out[d] = (h[0], h[:4].any(0), h.any(0), memo[t])
    return out


def load(fn, seeds=(0, 1, 2)):
    c = {}
    for l in open(fn):
        r = json.loads(l)
        if r["key"] in G and r["layer"] in (0, 40, 48, 56) and r["seed"] in seeds:
            c[(r["key"], r["seed"], r["layer"])] = r["spans"]
    return c


def items(c):
    """-> {variant: array [items, 4]}: item score averaged over seeds, draws, concepts."""
    rng = np.random.default_rng(0); L = sorted({x[2] for x in c}); S = sorted({x[1] for x in c}); res = defaultdict(list)
    for k in keys:
        acc = defaultdict(list)
        for s in S:
            H = {l: cell(c[(k, s, l)], k, rng) for l in L}
            for l in L:
                acc[f"L{l}"].append(H[l].mean((0, 2)))
            acc["best"].append(np.any([H[l] for l in L], 0).mean((0, 2)))
        for v in acc:
            res[v].append(np.mean(acc[v], 0))
    return {v: np.array(x) for v, x in res.items()}


ix = {s: {t: [keys.index(k) for k in ks if task[k] == t] for t in sorted({task[k] for k in ks})} for s, ks in SUB.items()}


def macro(a, s):
    return 100 * np.mean([a[i].mean(0) for i in ix[s].values()], 0)


def boot(d, s, n=5000):
    rng = np.random.default_rng(0)
    b = np.mean([d[np.array(i)[rng.integers(0, len(i), (n, len(i)))]].mean(1) for i in ix[s].values()], 0) * 100
    return np.percentile(b, [2.5, 97.5], axis=0)


def main():
    rd = [f[4:-6] for f in sorted(os.listdir(D)) if f.startswith("gen_") and f.endswith(".jsonl")]
    part = [r for r in rd if sum(1 for _ in open(f"{D}/gen_{r}.jsonl")) % 327]; rd = [r for r in rd if r not in part and r != "P3long"]; print("skipped, incomplete:", part)
    I = {r: items(load(f"{D}/gen_{r}.jsonl")) for r in rd if r != "gate"}; res = dict(bench={}, contrast={}, cut={}, gate=None)
    I["released (stored)"] = items(load(f"{R}/.hf27/o8/pool_bench_scored.jsonl"))
    for arm in sorted({r[:-3] for r in rd if re.search(r"_s\d$", r)}):  # arm = mean over its training seeds (item scores)
        ss = [r for r in rd if re.fullmatch(arm + r"_s\d", r)]; res.setdefault("seeds", {})[arm] = ss
        I[arm] = {v: np.mean([I[r][v] for r in ss], 0) for v in I[ss[0]]}
    if "gate" in rd:
        g = items(load(f"{D}/gen_gate.jsonl", (0,)))["best"]
        res["gate"] = dict(new=macro(g, "all").tolist(), stored=[macro(items(load(f"{R}/.hf27/o8/pool_bench_scored.jsonl", (s,)))["best"], "all").tolist() for s in (0, 1, 2)])
    for r, v in I.items():
        res["bench"][r] = {x: {s: macro(a, s).tolist() for s in SUB} | {t: (100 * a[ix["all"][t]].mean(0)).tolist() for t in ix["all"]} for x, a in v.items()}
    for a, b in (("ASKED", "NEXT"), ("ASKED", "NEXTLEN"), ("ASKED", "SHUFFLED"), ("NEXTLEN", "inverter"), ("ASKED", "inverter"), ("NEXT", "inverter"), ("ASKED", "QUOTED"), ("ASKED", "released (stored)"), ("SHUFFLED", "NEXT")):
        if a in I and b in I:
            d = I[a]["best"] - I[b]["best"]
            res["contrast"][f"{a} - {b}"] = {s: dict(diff=macro(d, s).tolist(), lo=boot(d, s)[0].tolist(), hi=boot(d, s)[1].tolist()) for s in SUB}
    cf = f"{D}/cuts.json"
    if os.path.exists(cf):
        C = json.load(open(cf)); A = {i: (set(content(e)), set(content(l))) for i, e, l in zip(C["id"], C["early"], C["late"])}
        A = {i: x for i, x in A.items() if x[0] and x[1] and not x[0] & x[1]}; res["cut_n"] = len(A); raw = {}
        for r in rd:
            fn = f"{D}/cut_{r}.jsonl"
            if not os.path.exists(fn):
                continue
            per = {0: {}, 1: {}}
            for l in open(fn):
                x = json.loads(l)
                if x["id"] in A:
                    W = [set(content(s)) for s in x["spans"]]
                    per[x["cut"]][x["id"]] = (np.mean([bool(w & A[x["id"]][x["cut"]]) for w in W]), np.mean([bool(w & A[x["id"]][1 - x["cut"]]) for w in W]))
            raw[r] = per
        for arm, ss in res.get("seeds", {}).items():
            ss = [r for r in ss if r in raw]
            if ss:
                raw[arm] = {c: {i: tuple(np.mean([raw[r][c][i] for r in ss], 0)) for i in A} for c in (0, 1)}
        for r, per in raw.items():
            for c in (0, 1):
                m = 100 * np.array([per[c][i] for i in sorted(A)]); e = m[:, 0] - m[:, 1]; rng = np.random.default_rng(0)
                b = e[rng.integers(0, len(e), (5000, len(e)))].mean(1)
                res["cut"].setdefault(r, {})[["early", "late"][c]] = dict(own=m[:, 0].mean(), other=m[:, 1].mean(), diff=e.mean(), lo=np.percentile(b, 2.5), hi=np.percentile(b, 97.5))
    json.dump(res, open(OUT + "results.json", "w"), indent=1)
    f = lambda x: " | ".join(f"{v:.1f}" for v in x)  # noqa: E731
    md = ["# o9 results (generated by scripts/o9/score.py; definitions in SPEC.md)", "", f"Gate (M1 etc., released decoding): {res['gate']}", ""]
    for j, c in enumerate(COL):
        md += [f"## {c}", "| reader | layers | " + " | ".join(SUB) + " | " + " | ".join(ix["all"]) + " |", "|---|---|" + "---|" * (len(SUB) + len(ix["all"]))]
        for r, v in res["bench"].items():
            for x in v:
                md.append(f"| {r} | {x} | " + f([v[x][s][j] for s in v[x]]) + " |")
        md += ["", "| contrast (best layer) | " + " | ".join(SUB) + " |", "|---|" + "---|" * len(SUB)]
        md += [f"| {n} | " + " | ".join(f"{q[s]['diff'][j]:+.1f} [{q[s]['lo'][j]:+.1f}, {q[s]['hi'][j]:+.1f}]" for s in SUB) + " |" for n, q in res["contrast"].items()] + [""]
    md += [f"## Cut test ({res.get('cut_n')} passages with disjoint answers)", "| reader | cut | own answer named | other cut's answer named | own - other |", "|---|---|---|---|---|"]
    md += [f"| {r} | {c} | {q['own']:.1f} | {q['other']:.1f} | {q['diff']:+.1f} [{q['lo']:+.1f}, {q['hi']:+.1f}] |" for r, v in res["cut"].items() for c, q in v.items()]
    open(OUT + "results.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))


if __name__ == "__main__":
    main()
