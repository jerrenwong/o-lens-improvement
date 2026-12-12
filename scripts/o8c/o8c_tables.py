"""o8c step 2 tables (hub, numpy): E1-E5 + reading (runs/o8/SPEC3.md).
env -u PYTHONPATH python3 scripts/o8c/o8c_tables.py  -> .hf27/o8c/step2_body.md, runs/o8/reading/step2_{open,blind}.md, step2_key.json
Reuses the SPEC2 cell / measure code of scripts/o8b/o8b_select.py (executed from its source, as o8b_reading.py does)."""
import glob, hashlib, json, random, re, sys
from collections import defaultdict
import numpy as np
sys.argv = ["x"]
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/o8")
src = open(f"{R}/scripts/o8b/o8b_select.py").read().split("# S0: expected value")[0]
ns = {"__name__": "o8b_sel"}; exec(compile(src, "o8b_select_head", "exec"), ns)
from o8_name import names, normal_form, word_forms, _nonlatin  # noqa: E402
CELL, G, keys, merged, in_list, PF = ns["CELL"], ns["G"], ns["keys"], ns["merged"], ns["in_list"], ns["PF"]
TL, SEEDS, TASKS = [40, 48, 56], [0, 1, 2], ns["TASKS"]
where, guessable = ns["where"], ns["guess"]
ARMS = ("CONTROL", "READPOS", "ASKED", "WORDS")
E = f"{R}/.hf27/o8c/eval"
SC = {}
for fn in glob.glob(f"{E}/score_*.json"):
    d = json.load(open(fn)); SC[d["name"]] = d
print("scores", sorted(SC))
import os
if os.environ.get("O8C_FAKE"):  # code test only: every AR = step 0 stored scores (+ noise for arms), word ranks of step 0
    pb = {f'{r["key"]}|{r["layer"]}|{r["seed"]}': r["scores"] for r in map(json.loads, open(f"{R}/.hf27/o8/pool_bench_scored.jsonl"))}
    aw = json.load(open(f"{R}/.hf27/o8/arwords_bench.json"))
    th = {}
    for fn in glob.glob(f"{R}/.hf27/o8/pool_twohop_p*.jsonl"):
        for line in open(fn):
            if "|twohopA|" in line[:120]:
                r = json.loads(line); th[f'{r["key"]}|{r["layer"]}|{r["seed"]}'] = list(np.random.default_rng(1).random(16))
    for nm in ["released"] + [f"{a}_s{x}" for a in ARMS for x in (0, 1)]:
        rg = np.random.default_rng(len(nm))
        SC[nm] = dict(name=nm, bench={k: (list(np.array(v) + (0 if nm == "released" else rg.normal(0, .02, 16)))) for k, v in pb.items()},
                      twohop=th, ranks=aw["ranks"], top50=aw["top50"], val={a: dict(mean=.5) for a in ARMS})
REL = SC["released"]
task = lambda k: k.split("|")[0]  # noqa: E731

# ---------- E1 / E2 orderings
base = ns["base"]["items"]
GU = {}
for k in keys:
    parts = [p.strip() for p in base[k]["guess"].replace("\n", ",").split(",") if p.strip()][:3]
    GU[k] = [word_forms(p) for p in parts]


def contains(span_wf, low, gf):
    return bool(gf) and all(f in span_wf or (_nonlatin(f) and f in low) for f in gf)


def order_scores(sc):
    return sorted(range(len(sc)), key=lambda j: (-sc[j], j))


def runs_for(name):
    """list of (score-dict name, pool seed)"""
    if name in ARMS:
        return [(f"{name}_s{a}", s) for a in (0, 1) if f"{name}_s{a}" in SC for s in SEEDS]
    return [(name, s) for s in SEEDS]


def ordering(row, k, L, s):
    c = CELL[(k, L, s)]
    if row == "E2 text-only (guesses)":
        rel = REL["bench"][f"{k}|{L}|{s}"]
        cnt = [sum(contains(c["wf"][j], c["sp"][j].lower(), gf) for gf in GU[k]) for j in range(16)]
        return sorted(range(16), key=lambda j: (-cnt[j], -rel[j], j))
    if row in ("S4 support jpp+A", "S6 oracle"):
        return ns["order"](row, k, L, s)
    return order_scores(SC[row]["bench"][f"{k}|{L}|{s}"])


MEAS = ("M1", "M2 k=1", "M2 k=4")


def item_scores(row, layers=TL):
    rs = runs_for(row) if row in ARMS or row in SC else [(row, s) for s in SEEDS]
    out = {}
    for k in keys:
        acc = {m: [] for m in MEAS}
        for nm, s in rs:
            per = [ns["measures"](k, L, s, ordering(nm, k, L, s)) for L in layers]
            for m in MEAS:
                d = {cn: max(p[m][cn] for p in per) for cn in G[k]}
                acc[m].append(sum(d.values()) / len(d))
        for m in MEAS: out.setdefault(m, {})[k] = float(np.mean(acc[m]))
    return out


SUBS = {"pooled": keys, "dev": [k for k in keys if where[k] == "dev"], "test": [k for k in keys if where[k] == "test"],
        "guessable": [k for k in keys if guessable[k]], "not guessable": [k for k in keys if not guessable[k]]}
SUBS["not guessable, assoc+multiling"] = [k for k in SUBS["not guessable"] if task(k) in ("association", "multilingual")]


def macro(sc, ks):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(sc[k])
    return 100 * np.mean([np.mean(v) for v in per.values()])


def boot(sa, sb, ks, n=5000):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(sa[k] - sb[k])
    per = {t: np.array(v) for t, v in per.items()}
    rng = np.random.default_rng(0)
    pt = np.mean([v.mean() for v in per.values()])
    bs = np.array([np.mean([v[rng.integers(0, len(v), len(v))].mean() for v in per.values()]) for _ in range(n)])
    return f"{100 * pt:+.1f} [{100 * np.percentile(bs, 2.5):+.1f}, {100 * np.percentile(bs, 97.5):+.1f}]"


ROWS = ["released"] + [f"{a}_s{x}" for a in ARMS for x in (0, 1)] + list(ARMS) + ["E2 text-only (guesses)", "S4 support jpp+A", "S6 oracle"]
ROWS = [r for r in ROWS if r in SC or r in ARMS or not r.endswith(("_s0", "_s1"))]
IS = {r: item_scores(r) for r in ROWS}
COLS = list(SUBS)
md = ["# o8 step 2 body (generated by scripts/o8c/o8c_tables.py)\n",
      f"Gate: released AR re-scored on the pod vs step 0 stored span scores, max |diff| = {REL.get('gate_maxdiff')}.\n",
      "Arm rows without a seed = item scores averaged over 2 AR seeds x 3 pool seeds; seed rows over 3 pool seeds. Released AR = step 1's S1.",
      "S0 random (step 1): M1 pooled 36.8, not guessable 28.7, ng assoc+multiling 14.0; M2 k=4 pooled 67.2.\n"]
for m in MEAS:
    md += [f"\n## E1/E2 {m}, best of 40/48/56\n", "| row | " + " | ".join(COLS) + " | " + " | ".join(TASKS) + " |", "|---|" + "---|" * (len(COLS) + len(TASKS))]
    for r in ROWS:
        sc = IS[r][m]
        md.append(f"| {r} | " + " | ".join(f"{macro(sc, SUBS[c]):.1f}" for c in COLS) + " | "
                  + " | ".join(f"{macro(sc, [k for k in keys if task(k) == t]):.1f}" for t in TASKS) + " |")
CMP = [(a, "released") for a in ARMS] + [("ASKED", "CONTROL"), ("ASKED", "WORDS"), ("ASKED", "E2 text-only (guesses)"),
       ("READPOS", "CONTROL"), ("WORDS", "CONTROL"), ("E2 text-only (guesses)", "released")]
for m in ("M1", "M2 k=4"):
    md += [f"\n## Differences, {m} (paired bootstrap within task, 5,000 draws)\n",
           "| a - b | all pooled | all test | not guess. | ng assoc+multiling | guessable |", "|---|---|---|---|---|---|"]
    for a, b in CMP:
        sa, sb = IS[a][m], IS[b][m]
        md.append(f"| {a} - {b} | {boot(sa, sb, keys)} | {boot(sa, sb, SUBS['test'])} | {boot(sa, sb, SUBS['not guessable'])} | "
                  f"{boot(sa, sb, SUBS['not guessable, assoc+multiling'])} | {boot(sa, sb, SUBS['guessable'])} |")

# ---------- E3 word lens
md += ["\n## E3: AR as a word lens (30,000 space-led words), best of 40/48/56\n", "| AR | k | " + " | ".join(COLS) + " |", "|---|---|" + "---|" * len(COLS)]
for nm in ["released"] + [f"{a}_s{x}" for a in ARMS for x in (0, 1)]:
    if nm not in SC: continue
    for kk in (10, 1):
        sc = {}
        for k in keys:
            d = {cn: any((SC[nm]["ranks"].get(f"{k}|{cn}|{L}") or 10**9) <= kk for L in TL) for cn in G[k]}
            sc[k] = sum(d.values()) / len(d)
        md.append(f"| {nm} | top-{kk} | " + " | ".join(f"{macro(sc, SUBS[c]):.1f}" for c in COLS) + " |")
md.append("\nTop-10 words, item association|" + "(first association item), L56:")
k0 = [k for k in keys if task(k) == "association"][0]
for nm in ["released"] + [f"{a}_s0" for a in ARMS]:
    if nm in SC: md.append(f"- {nm} ({k0}): {', '.join(SC[nm]['top50'][f'{k0}|56'][:10])}")

# ---------- E4 two-hop half A
pairs = [p for p in json.load(open(f"{R}/probes/twohop_pairs_v1_27b.json")) if p["half"] == "A"]
P = {p["id"]: p for p in pairs}
B = json.load(open(f"{R}/.hf27/o8/twohop_base.json"))
STOP = set(json.load(open(f"{R}/.hf27/o8b/stop_forms.json")))
WRE = re.compile(r"[^\W_]+")
content = lambda t: list(dict.fromkeys(f for f in (normal_form(w) for w in WRE.findall(t)) if f and f not in STOP))  # noqa: E731
tpool = {}
for fn in sorted(glob.glob(f"{R}/.hf27/o8/pool_twohop_*.jsonl")):
    if "scored" in fn: continue
    for line in open(fn):
        if "|twohopA|" not in line[:120]: continue
        r = json.loads(line)
        if r["key"].split("|")[0] in P and r["layer"] in TL: tpool[(r["key"], r["layer"], r["seed"])] = r
FORMS = {pid: {t: P[pid][t]["scorable_nfs"] for t in "AB"} for pid in P}
TC = {kk: ([content(x) for x in r["spans"]], [word_forms(x) for x in r["spans"]]) for kk, r in tpool.items()}


def th_hit(nm, m, key, t, s):
    pid = key.split("|")[0]; best = 0.0
    for L in TL:
        r = tpool.get((key, L, s))
        if r is None: return None
        cont, wf = TC[(key, L, s)]
        o = order_scores(SC[nm]["twohop"][f"{key}|{L}|{s}"])
        if m == "M1": h = in_list(FORMS[pid][t], merged([cont[j] for j in o], 10))
        else: h = any(names(r["spans"][j], FORMS[pid][t], wf[j]) for j in o[:4])
        best = max(best, float(h))
    return best


excl = lambda key, t: B["next1"][key] in B["groups"][f"{key.split('|')[0]}|{t}"]  # noqa: E731


def tboot(d, n=2000):
    subs = list(d); rg = random.Random(0); out = []
    for _ in range(n):
        xs = [v for s in (rg.choice(subs) for _ in subs) for v in d[s]]; out.append(sum(xs) / len(xs))
    out.sort(); return out[int(.025 * n)], out[int(.975 * n) - 1]


def th_stats(row, m, pos):
    p1 = defaultdict(list); nd, na = [], []
    rs = runs_for(row)
    for p in pairs:
        for s in "AB":
            o = "B" if s == "A" else "A"; key = f"{p['id']}|twohop{s}|{pos}"
            if excl(key, s) or excl(key, o) or (key, TL[0], 0) not in tpool: continue
            a = np.mean([th_hit(nm, m, key, s, ps) for nm, ps in rs]); b = np.mean([th_hit(nm, m, key, o, ps) for nm, ps in rs])
            p1[p["subject"]].append(a - b); nd.append(a); na.append(b)
    allp = [v for vs in p1.values() for v in vs]
    return len(allp), np.mean(nd), np.mean(na), np.mean(allp), tboot(p1)


md += ["\n## E4: two-hop half A (needed - associated bridge hit, any of 40/48/56, seed means, cluster bootstrap over subjects)\n",
       "| position | measure | AR | n | needed | associated | P1 [95%] |", "|---|---|---|---|---|---|---|"]
for pos in ("desc", "last"):
    for m in ("M1", "M2"):
        for row in ["released"] + list(ARMS):
            n, a, b, p, ci = th_stats(row, m, pos)
            md.append(f"| {pos} | {m} | {row} | {n} | {a:.3f} | {b:.3f} | {p:+.3f} [{ci[0]:+.3f}, {ci[1]:+.3f}] |")

# ---------- E5
md += ["\n## E5: mean validation cosine (rows = AR, columns = held-out pairs of each arm)\n", "| AR | " + " | ".join(ARMS) + " |", "|---|" + "---|" * 4]
for nm in ["released"] + [f"{a}_s{x}" for a in ARMS for x in (0, 1)]:
    if nm in SC: md.append(f"| {nm} | " + " | ".join(f"{SC[nm]['val'][a]['mean']:.4f}" for a in ARMS) + " |")
md += ["\nTraining curves (end points): see .hf27/o8c/ar/*.json"]
for fn in sorted(glob.glob(f"{R}/.hf27/o8c/ar/*_s?.json")):
    lg = json.load(open(fn))
    md.append(f"- {lg['arm']} s{lg['seed']}: train loss first {lg['train'][0][1]:.4f} last {lg['train'][-1][1]:.4f}; own val cos "
              f"{lg['val'][0][1]:.4f} -> {lg['val_final']:.4f}; peak {lg['peak_gb']:.1f} GB; {lg['time_s'] / 60:.0f} min")
open(f"{R}/.hf27/o8c/step2_body.md" if not os.environ.get("O8C_FAKE") else "/dev/shm/o8c_fake_body.md", "w").write("\n".join(md) + "\n")

# ---------- reading
items = json.load(open(f"{R}/runs/o8/reading/items.json"))["items"]
clean = lambda s: s.replace("\n", " ⏎ ").replace("|", "/")[:400]  # noqa: E731
RD = ["released"] + [f"{a}_s0" for a in ARMS]
op = ["# o8 step 2 reading (open): top span per AR, pool seed 0, layers 44 and 56\n"]
bl = ["# o8 step 2 reading (blind): top span per AR under codes re-drawn per item\n"]; key = {}
for k in items:
    b = base[k]; head = [f"\n## {k}\n", f"Prompt: {clean(b['prompt'])}", f"Accepted: {b['accepted']}", ""]
    op += head; bl += head; rng = random.Random(hashlib.sha1(k.encode()).hexdigest() + "o8c"); key[k] = {}
    for L in (44, 56):
        c = CELL[(k, L, 0)]; tops = {nm: order_scores(SC[nm]["bench"][f"{k}|{L}|0"])[0] for nm in RD}
        op.append(f"**L{L}**")
        for nm, j in tops.items(): op.append(f"- {nm}: [span {j}] {clean(c['sp'][j])}")
        av = list(RD); rng.shuffle(av); codes = rng.sample("VWXYZ", len(av))
        bl.append(f"**L{L}**")
        for cd, nm in sorted(zip(codes, av)):
            key[k][f"L{L}{cd}"] = nm; bl.append(f"- {cd}: {clean(c['sp'][tops[nm]])}")
        op.append(""); bl.append("")
if os.environ.get("O8C_FAKE"): sys.exit(0)
open(f"{R}/runs/o8/reading/step2_open.md", "w").write("\n".join(op) + "\n")
open(f"{R}/runs/o8/reading/step2_blind.md", "w").write("\n".join(bl) + "\n")
json.dump(key, open(f"{R}/runs/o8/reading/step2_key.json", "w"), indent=1)
print("\n".join(md))
