"""o8b step 1 PART B (hub, numpy): selection / fusion rules on the step 0 benchmark pool (runs/o8/SPEC2.md).
env -u PYTHONPATH python3 scripts/o8b/o8b_select.py  -> runs/o8/step1_selection.md, .hf27/o8b/step1_selection.json"""
import json, re, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names, normal_form, word_forms, _nonlatin
R = "/workspace/o-lens-improvement"
TASKS = ("association", "multihop", "multilingual", "poetry", "typo")
OL, TL, SEEDS = [36, 40, 44, 48, 56], [40, 48, 56], [0, 1, 2]
LENSES = ("jpp", "A", "jpp+A")
split = json.load(open(f"{R}/auto/split_27b.json"))
where = {f"{t}|{n}": s for s in ("dev", "test") for t, n in split[s]}
keys = sorted(where)
base = json.load(open(f"{R}/.hf27/o8/base_bench.json")); G = base["groups"]
tok = json.load(open(f"{R}/.hf27/o8/toklens_bench.json"))
FR = json.load(open(f"{R}/.hf27/o8b/formranks_bench.json"))["ranks"]
STOP = set(json.load(open(f"{R}/.hf27/o8b/stop_forms.json")))
pool = {}
for line in open(f"{R}/.hf27/o8/pool_bench_scored.jsonl"):
    r = json.loads(line); pool[(r["key"], r["layer"], r["seed"])] = r
PF = {k: word_forms(base["items"][k]["prompt"]) for k in keys}
guess = {}
for k in keys:
    parts = [p.strip() for p in base["items"][k]["guess"].replace("\n", ",").split(",") if p.strip()][:3]
    guess[k] = any(names(p, f) for p in parts for f in G[k].values())
WRE = re.compile(r"[^\W_]+")


def content(text):
    out, seen = [], set()
    for w in WRE.findall(text):
        f = normal_form(w)
        if f and f not in STOP and f not in seen:
            seen.add(f); out.append(f)
    return out


def in_list(forms, lst):
    s = set(lst)
    return any(f in s or (_nonlatin(f) and any(f in w for w in lst)) for f in forms if f)


def merged(lists, n, drop=()):
    out, seen = [], set()
    for lst in lists:
        for f in lst:
            if f not in seen and f not in drop:
                seen.add(f); out.append(f)
                if len(out) == n:
                    return out
    return out


# per-cell precompute
CELL = {}
for (k, L, s), r in pool.items():
    sp = r["spans"]; ar = np.array(r["scores"], float)
    cont = [content(t) for t in sp]
    wf = [word_forms(t) for t in sp]
    nnamed = [sum(names(t, f, w) for f in G[k].values()) for t, w in zip(sp, wf)]
    CELL[(k, L, s)] = dict(sp=sp, ar=ar, cont=cont, wf=wf, nnamed=nnamed)


def support(k, L, lens, cont):
    d = FR[f"{lens}|{k}|{L}"]; c = cont[:10]
    return sum(1.0 / d[f] for f in c if f in d) / len(c) if c else 0.0


def z(x):
    x = np.asarray(x, float); sd = x.std()
    return (x - x.mean()) / sd if sd > 0 else np.zeros_like(x)


def order_by(primary, ar):
    return sorted(range(len(ar)), key=lambda j: (-primary[j], -ar[j], j))


RULES = ["S1 AR score", "S2 length", "S3 content"] + [f"S4 support {l}" for l in LENSES] + [f"S5 fusion {l}" for l in LENSES] + ["S6 oracle"]


def order(rule, k, L, s):
    c = CELL[(k, L, s)]; ar = c["ar"]
    if rule == "S1 AR score": return order_by(ar, ar)
    if rule == "S2 length": return order_by([len(x) for x in c["cont"]], ar)
    if rule == "S3 content": return order_by([len([f for f in x if f not in PF[k]]) >= 2 for x in c["cont"]], ar)
    if rule.startswith("S4"):
        if L not in TL: return None
        return order_by([support(k, L, rule.split()[-1], x) for x in c["cont"]], ar)
    if rule.startswith("S5"):
        if L not in TL: return None
        sup = [support(k, L, rule.split()[-1], x) for x in c["cont"]]
        return order_by(z(ar) + z(sup), ar)
    if rule == "S6 oracle": return order_by(c["nnamed"], ar)


MEAS = ("M1", "M1-novel", "M1-30", "M2 k=1", "M2 k=4")


def measures(k, L, s, o):
    """o = ordering -> {meas: {concept: bool}}"""
    c = CELL[(k, L, s)]
    lists = [c["cont"][j] for j in o]
    m10, m30, mnov = merged(lists, 10), merged(lists, 30), merged(lists, 10, PF[k])
    out = {m: {} for m in MEAS}
    for cn, f in G[k].items():
        out["M1"][cn] = in_list(f, m10); out["M1-30"][cn] = in_list(f, m30); out["M1-novel"][cn] = in_list(f, mnov)
        out["M2 k=1"][cn] = names(c["sp"][o[0]], f, c["wf"][o[0]])
        out["M2 k=4"][cn] = any(names(c["sp"][j], f, c["wf"][j]) for j in o[:4])
    return out


# H[(rowname, meas)][(k, s, L)] = {concept: float}; s = -1 for seedless rows
H = defaultdict(dict)
for rule in RULES:
    for (k, L, s) in CELL:
        o = order(rule, k, L, s)
        if o is None: continue
        for m, d in measures(k, L, s, o).items():
            H[(rule, m)][(k, s, L)] = {cn: float(v) for cn, v in d.items()}
# S0: expected value over 200 random orders; best-of-layers expectation computed jointly per draw
rng = np.random.default_rng(0)
S0 = {m: {} for m in MEAS}; S0best = {m: {} for m in MEAS}
for k in keys:
    for s in SEEDS:
        acc = {m: {L: defaultdict(float) for L in OL} for m in MEAS}; accb = {m: defaultdict(float) for m in MEAS}
        for _ in range(200):
            per = {L: measures(k, L, s, list(rng.permutation(16))) for L in OL}
            for m in MEAS:
                for cn in G[k]:
                    for L in OL: acc[m][L][cn] += per[L][m][cn] / 200
                    accb[m][cn] += any(per[L][m][cn] for L in TL) / 200
        for m in MEAS:
            for L in OL: H[("S0 random", m)][(k, s, L)] = dict(acc[m][L])
            S0best[m][(k, s)] = dict(accb[m])
RULES = ["S0 random"] + RULES


def item_scores(row, m, layers):
    """-> {k: [score per seed]} (best over the layer set)."""
    out = {}
    for k in keys:
        vals = []
        for s in SEEDS:
            if row == "S0 random" and layers == TL:
                d = S0best[m][(k, s)]
            else:
                ds = [H[(row, m)].get((k, s, L)) for L in layers]
                if any(x is None for x in ds): return None
                d = {cn: max(x[cn] for x in ds) for cn in G[k]}
            vals.append(sum(d.values()) / len(d))
        out[k] = vals
    return out


# token-lens rows (seedless) and UNION rows
def tok_scores(lens, meas, layers):
    out = {}
    for k in keys:
        d = {}
        for cn, f in G[k].items():
            hit = False
            for L in layers:
                if meas in ("M1", "M1-30"):
                    hit |= tok["ranks"][f"{lens}|{k}|{cn}|{L}"] <= (10 if meas == "M1" else 30)
                else:  # novel
                    lst = merged([[normal_form(t) for _, t in tok["top50"][f"{lens}|{k}|{L}"]]], 10, PF[k])
                    hit |= in_list(f, lst)
            d[cn] = hit
        out[k] = [sum(d.values()) / len(d)] * 3
    return out


def union_scores(a, layers):
    out = {}
    for k in keys:
        vals = []
        for s in SEEDS:
            d = {cn: False for cn in G[k]}
            for L in layers:
                c = CELL[(k, L, s)]; o = order("S1 AR score", k, L, s)
                ol = merged([c["cont"][j] for j in o], a)
                tl = [normal_form(t) for _, t in tok["top50"][f"jpp+A|{k}|{L}"]]
                lst = merged([ol, tl], 10)
                for cn, f in G[k].items(): d[cn] |= in_list(f, lst)
            vals.append(sum(d.values()) / len(d))
        out[k] = vals
    return out


SUBS = {"pooled": keys, "dev": [k for k in keys if where[k] == "dev"], "test": [k for k in keys if where[k] == "test"],
        "guessable": [k for k in keys if guess[k]], "not guessable": [k for k in keys if not guess[k]]}
SUBS["not guessable, assoc+multiling"] = [k for k in SUBS["not guessable"] if k.split("|")[0] in ("association", "multilingual")]
task = lambda k: k.split("|")[0]  # noqa: E731


def macro(sc, ks, s=None):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(sc[k][s] if s is not None else np.mean(sc[k]))
    return np.mean([np.mean(v) for v in per.values()]), {t: np.mean(v) for t, v in per.items()}


def fmt(sc, ks, t=None):
    vals = []
    for s in SEEDS:
        a, pt = macro(sc, ks, s); vals.append(pt.get(t, np.nan) if t else a)
    vals = np.array(vals) * 100
    return f"{vals[0]:.1f}" if np.ptp(vals) == 0 else f"{vals.mean():.1f} [{vals.min():.1f}, {vals.max():.1f}]"


def boot(sa, sb, ks, n=5000):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(np.mean(sa[k]) - np.mean(sb[k]))
    per = {t: np.array(v) for t, v in per.items()}
    rng = np.random.default_rng(0)
    pt = np.mean([v.mean() for v in per.values()])
    bs = np.array([np.mean([v[rng.integers(0, len(v), len(v))].mean() for v in per.values()]) for _ in range(n)])
    return 100 * pt, 100 * np.percentile(bs, 2.5), 100 * np.percentile(bs, 97.5)


def seed_range(sa, sb, ks):
    d = [100 * (macro(sa, ks, s)[0] - macro(sb, ks, s)[0]) for s in SEEDS]
    return min(d), max(d)


md = ["# o8 step 1: read-time selection and fusion on the O-lens benchmark pool (27B, held-out)\n",
      "SPEC: runs/o8/SPEC2.md. Points; macro over tasks; best of layers 40/48/56 unless noted; O-lens rows mean [min, max] over 3 seeds.\n"]
# gate
s0 = json.load(open(f"{R}/runs/o8/step0_bench.json"))["rows"]
gate_ok = True; gl = []
for kk, m in ((1, "M2 k=1"), (4, "M2 k=4")):
    for nm, layers in ([(f"O-lens k={kk}, best of 40/48/56", TL)] + [(f"O-lens k={kk}, L{L}", [L]) for L in OL]):
        sc = item_scores("S1 AR score", m, layers)
        for sub in ("pooled", "dev", "test", "guessable", "not guessable"):
            mine = [macro(sc, SUBS[sub], s)[0] for s in SEEDS]
            ok = all(abs(a - b) < 1e-12 for a, b in zip(mine, s0[nm][sub])); gate_ok &= ok
            if not ok: gl.append(f"MISMATCH {nm} {sub} {mine} {s0[nm][sub]}")
GATE = f"GATE (S1 M2 k=1/4, 6 layer sets x 5 subsets x 3 seeds equal to runs/o8/step0_bench.json): {'PASS' if gate_ok else 'FAIL'}"
print(GATE, *gl[:10], sep="\n")
SC = {}
for rule in RULES:
    for m in MEAS: SC[(rule, m)] = item_scores(rule, m, TL)
for lens, nm in zip(LENSES, ("J++", "A-lens", "J++ + A-lens")):
    for m in ("M1", "M1-novel", "M1-30"): SC[(f"{nm} top-10", m)] = tok_scores(lens, m, TL)
for a in (5, 3, 7):
    SC[(f"UNION O-lens {a} + J++A {10 - a}", "M1")] = union_scores(a, TL)
COLS = list(SUBS)
summary_rows = []


def table(title, rows):
    out = [f"\n## {title}\n", "| row | " + " | ".join(COLS) + " | " + " | ".join(TASKS) + " |", "|---|" + "---|" * (len(COLS) + len(TASKS))]
    for nm, sc in rows:
        out.append(f"| {nm} | " + " | ".join(fmt(sc, SUBS[c]) for c in COLS) + " | " + " | ".join(fmt(sc, keys, t) for t in TASKS) + " |")
    return out


body = []
body += table("M1: first 10 content words (PRIMARY), best of 40/48/56",
              [(r, SC[(r, "M1")]) for r in RULES] + [(f"{n} top-10", SC[(f"{n} top-10", "M1")]) for n in ("J++", "A-lens", "J++ + A-lens")]
              + [(f"UNION O-lens {a} + J++A {10 - a}", SC[(f"UNION O-lens {a} + J++A {10 - a}", "M1")]) for a in (5, 3, 7)])
body += table("M1-novel: first 10 content words not in the prompt (token lenses: top-50 minus prompt words, first 10)",
              [(r, SC[(r, "M1-novel")]) for r in RULES] + [(f"{n} top-10 novel", SC[(f"{n} top-10", "M1-novel")]) for n in ("J++", "A-lens", "J++ + A-lens")])
body += table("M1-30: first 30 content words (token lenses: top-30)",
              [(r, SC[(r, "M1-30")]) for r in RULES] + [(f"{n} top-30", SC[(f"{n} top-10", "M1-30")]) for n in ("J++", "A-lens", "J++ + A-lens")])
body += table("M2 k=1: named in the top span", [(r, SC[(r, "M2 k=1")]) for r in RULES])
body += table("M2 k=4: named in the top 4 spans", [(r, SC[(r, "M2 k=4")]) for r in RULES])
# differences
diff = ["\n## Differences from S1 (paired bootstrap within task, 5,000 draws, seed-averaged item scores; [per-seed range])\n",
        "| rule | measure | all pooled | all test | guessable pooled | guessable test | not guess. pooled | not guess. test | not guess. assoc+multiling | per-seed range (all pooled) | oracle headroom recovered |",
        "|---|---|---|---|---|---|---|---|---|---|---|"]
RES = {}
for m in ("M1", "M2 k=4"):
    b1 = SC[("S1 AR score", m)]; orc = macro(SC[("S6 oracle", m)], keys)[0] - macro(b1, keys)[0]
    rows = [r for r in RULES if r != "S1 AR score"] + ([f"UNION O-lens {a} + J++A {10 - a}" for a in (5, 3, 7)] + ["J++ top-10", "A-lens top-10", "J++ + A-lens top-10"] if m == "M1" else [])
    for r in rows:
        sa = SC[(r, m)]; cells = []
        for sub in ("pooled", "guessable", "not guessable"):
            for half in ("pooled", "test"):
                ks = [k for k in SUBS[sub] if half == "pooled" or where[k] == "test"]
                p, lo, hi = boot(sa, b1, ks); cells.append(f"{p:+.1f} [{lo:+.1f}, {hi:+.1f}]")
                RES[(r, m, sub, half)] = (p, lo, hi)
        p, lo, hi = boot(sa, b1, SUBS["not guessable, assoc+multiling"]); cells.append(f"{p:+.1f} [{lo:+.1f}, {hi:+.1f}]")
        sr = seed_range(sa, b1, keys); RES[(r, m, "seedrange")] = sr
        hr = (macro(sa, keys)[0] - macro(b1, keys)[0]) / orc if orc else float("nan")
        diff.append(f"| {r} | {m} | " + " | ".join(cells) + f" | [{sr[0]:+.1f}, {sr[1]:+.1f}] | {100 * hr:.0f}% |")
diff += ["\n### Per task, all items pooled (rule - S1, 95% within-task bootstrap)\n", "| rule | measure | " + " | ".join(TASKS) + " |", "|---|---|" + "---|" * 5]
for m in ("M1", "M2 k=4"):
    for r in [r for r in RULES if r != "S1 AR score"]:
        cells = []
        for t in TASKS:
            p, lo, hi = boot(SC[(r, m)], SC[("S1 AR score", m)], [k for k in keys if task(k) == t]); cells.append(f"{p:+.1f} [{lo:+.1f}, {hi:+.1f}]")
        diff.append(f"| {r} | {m} | " + " | ".join(cells) + " |")
# per layer M1
pl = ["\n## M1 per layer (pooled, all items; S4/S5 only at 40/48/56)\n", "| rule | " + " | ".join(f"L{L}" for L in OL) + " |", "|---|" + "---|" * 5]
for r in RULES:
    cells = []
    for L in OL:
        sc = item_scores(r, "M1", [L]); cells.append(fmt(sc, keys) if sc else "n/a")
    pl.append(f"| {r} | " + " | ".join(cells) + " |")
for lens, nm in zip(LENSES, ("J++", "A-lens", "J++ + A-lens")):
    pl.append(f"| {nm} top-10 | " + " | ".join(fmt(tok_scores(lens, "M1", [L]), keys) if L in TL else "" for L in OL) + " |")


def beyond(r, m, sub):
    p, lo, hi = RES[(r, m, sub, "pooled")]; sr = RES[(r, m, "seedrange")]
    return (lo > 0 or hi < 0) and (sr[0] > 0 or sr[1] < 0) if sub == "pooled" else (lo > 0 or hi < 0)


json.dump({"|".join(map(str, k)): v for k, v in RES.items()}, open(f"{R}/.hf27/o8b/step1_selection.json", "w"), indent=0)
pooled = lambda r, m, sub="pooled": 100 * macro(SC[(r, m)], SUBS[sub])[0]  # noqa: E731
summ = ["\n## Summary table (M1 = first 10 content words; M2 k=4; best of 40/48/56; seed means; diff vs S1 [95%])\n",
        "| row | M1 all | M1 not guess. | M1 - S1 all | M1 - S1 not guess. | M2 k=4 all | M2 k=4 - S1 all |", "|---|---|---|---|---|---|---|"]
for r in RULES + [f"UNION O-lens {a} + J++A {10 - a}" for a in (5, 3, 7)] + ["J++ top-10", "A-lens top-10", "J++ + A-lens top-10"]:
    d1 = RES.get((r, "M1", "pooled", "pooled")); d1n = RES.get((r, "M1", "not guessable", "pooled")); d4 = RES.get((r, "M2 k=4", "pooled", "pooled"))
    f = lambda d: f"{d[0]:+.1f} [{d[1]:+.1f}, {d[2]:+.1f}]" if d else "-"  # noqa: E731
    m4 = f"{pooled(r, 'M2 k=4'):.1f}" if (r, "M2 k=4") in SC else "-"
    summ.append(f"| {r} | {pooled(r, 'M1'):.1f} | {pooled(r, 'M1', 'not guessable'):.1f} | {f(d1)} | {f(d1n)} | {m4} | {f(d4)} |")
open(f"{R}/.hf27/o8b/step1_body.md", "w").write("\n".join([GATE] + summ + body + diff + pl) + "\n")
print("\n".join([GATE] + summ))
beat = {sub: [r for r in RULES[1:] if r != "S1 AR score" and r != "S6 oracle" and beyond(r, "M1", sub) and RES[(r, "M1", sub, "pooled")][0] > 0] for sub in ("pooled", "not guessable")}
print("BEYOND M1 all:", beat["pooled"], "| not guessable:", beat["not guessable"])
