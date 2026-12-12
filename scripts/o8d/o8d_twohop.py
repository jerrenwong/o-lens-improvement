"""o8d POST HOC copy of scripts/o8b/o8b_twohop.py: argv[1] = 16 (per seed, as step 1) or 48 (3 seeds pooled into one read); rules S0, S1, S4 jpp+A. o8b PART C (hub, numpy): SPEC2 selection rules on the two-hop pool, HALF A only (runs/o8/SPEC2.md, step0 rules of
scripts/o8/o8_twohop_tables.py). Hit = bridge scorable_nfs form among the first 10 content groups (M1) or named in the
top-4 spans (M2), any of layers 40/48/56, seed-mean. P1 = needed - associated (top-1 next-token exclusion), cluster
bootstrap over subjects (2,000, seed 0); and P1(rule) - P1(S1) with the same bootstrap.
-> runs/o8/step1_twohop.md"""
import glob, json, random, re, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names, normal_form, word_forms, _nonlatin
R = "/workspace/o-lens-improvement"
TL, SEEDS, LENSES = [40, 48, 56], [0, 1, 2], ("jpp", "A", "jpp+A")
pairs = [p for p in json.load(open(f"{R}/probes/twohop_pairs_v1_27b.json")) if p["half"] == "A"]
P = {p["id"]: p for p in pairs}
B = json.load(open(f"{R}/.hf27/o8/twohop_base.json"))
FR = json.load(open(f"{R}/.hf27/o8b/formranks_twohop.json"))["ranks"]
STOP = set(json.load(open(f"{R}/.hf27/o8b/stop_forms.json")))
WRE = re.compile(r"[^\W_]+")
pool = {}
for fn in sorted(glob.glob(f"{R}/.hf27/o8/pool_twohop_*.jsonl")):
    if "scored" not in fn: continue
    for line in open(fn):
        r = json.loads(line)
        if r["key"].split("|")[0] in P and r["layer"] in TL: pool[(r["key"], r["layer"], r["seed"])] = r
NPOOL = int(sys.argv[1])
if NPOOL == 48:
    m = {}
    for (k, L, s), r in sorted(pool.items(), key=lambda x: x[0][2]):
        q = m.setdefault((k, L, 0), {"key": k, "layer": L, "seed": 0, "spans": [], "scores": []})
        q["spans"] = q["spans"] + r["spans"]; q["scores"] = q["scores"] + r["scores"]
    pool = {kk: v for kk, v in m.items() if len(v["spans"]) == 48}; SEEDS = [0]


def content(t):
    out, seen = [], set()
    for w in WRE.findall(t):
        f = normal_form(w)
        if f and f not in STOP and f not in seen: seen.add(f); out.append(f)
    return out


def merged(lists, n):
    out, seen = [], set()
    for l in lists:
        for f in l:
            if f not in seen:
                seen.add(f); out.append(f)
                if len(out) == n: return out
    return out


in_list = lambda forms, lst: any(f in lst or (_nonlatin(f) and any(f in w for w in lst)) for f in forms if f)  # noqa: E731
FORMS = {pid: {t: P[pid][t]["scorable_nfs"] for t in "AB"} for pid in P}
z = lambda x: (np.asarray(x, float) - np.mean(x)) / np.std(x) if np.std(x) > 0 else np.zeros(len(x))  # noqa: E731
RULES = ["S0 random", "S1 AR score", "S4 support jpp+A", "S6 oracle"]
rng = np.random.default_rng(0)
hit = {}  # (rule, meas, key, t, L, s) -> float
for (key, L, s), r in pool.items():
    pid, X, pos = key.split("|"); sp = r["spans"]; ar = np.array(r["scores"], float)
    cont = [content(x) for x in sp]; wf = [word_forms(x) for x in sp]
    PF = word_forms(P[pid][X[-1]]["twohop"])
    nn = [sum(names(x, FORMS[pid][t], w) for t in "AB") for x, w in zip(sp, wf)]
    sup = {l: [sum(1 / FR[f"{l}|{key}|{L}"][f] for f in c[:10] if f in FR[f"{l}|{key}|{L}"]) / len(c[:10]) if c else 0.0 for c in cont] for l in LENSES}
    ob = lambda prim: sorted(range(len(sp)), key=lambda j: (-prim[j], -ar[j], j))  # noqa: E731
    orders = {"S1 AR score": ob(ar), "S2 length": ob([len(c) for c in cont]), "S3 content": ob([len([f for f in c if f not in PF]) >= 2 for c in cont]),
              "S6 oracle": ob(nn)}
    for l in LENSES:
        orders[f"S4 support {l}"] = ob(sup[l]); orders[f"S5 fusion {l}"] = ob(z(ar) + z(sup[l]))
    def ev(o):
        m10 = merged([cont[j] for j in o], 10)
        return {t: (float(in_list(FORMS[pid][t], m10)), float(any(names(sp[j], FORMS[pid][t], wf[j]) for j in o[:4]))) for t in "AB"}
    for nm, o in orders.items():
        if nm not in RULES: continue
        for t, (a, b) in ev(o).items(): hit[(nm, "M1", key, t, L, s)] = a; hit[(nm, "M2", key, t, L, s)] = b
    acc = {t: [0.0, 0.0] for t in "AB"}
    for _ in range(200):
        for t, (a, b) in ev(list(rng.permutation(len(sp)))).items(): acc[t][0] += a / 200; acc[t][1] += b / 200
    for t in "AB": hit[("S0 random", "M1", key, t, L, s)] = acc[t][0]; hit[("S0 random", "M2", key, t, L, s)] = acc[t][1]
# NB: for S0, "any layer" uses per-layer expectations combined as 1 - prod(1 - p) (independent draws per layer)


def h(rule, m, key, t, s):
    ps = [hit[(rule, m, key, t, L, s)] for L in TL]
    return 1 - np.prod([1 - p for p in ps]) if rule == "S0 random" else max(ps)


mh = lambda rule, m, key, t: np.mean([h(rule, m, key, t, s) for s in SEEDS])  # noqa: E731
excl = lambda key, t: B["next1"][key] in B["groups"][f"{key.split('|')[0]}|{t}"]  # noqa: E731


def boot(d, n=2000):
    subs = list(d); rg = random.Random(0); out = []
    for _ in range(n):
        xs = [v for s in (rg.choice(subs) for _ in subs) for v in d[s]]; out.append(sum(xs) / len(xs))
    out.sort(); return out[int(.025 * n)], out[int(.975 * n) - 1]


def stats(rule, m, pos):
    p1, dv = defaultdict(list), defaultdict(list); nd, na = [], []
    for p in pairs:
        for s in "AB":
            o = "B" if s == "A" else "A"; key = f"{p['id']}|twohop{s}|{pos}"
            if excl(key, s) or excl(key, o) or (key, TL[0], 0) not in pool: continue
            a, b = mh(rule, m, key, s), mh(rule, m, key, o)
            a1, b1 = mh("S1 AR score", m, key, s), mh("S1 AR score", m, key, o)
            p1[p["subject"]].append(a - b); dv[p["subject"]].append((a - b) - (a1 - b1)); nd.append(a); na.append(b)
    allp = [v for vs in p1.values() for v in vs]; alld = [v for vs in dv.values() for v in vs]
    return len(allp), np.mean(nd), np.mean(na), np.mean(allp), boot(p1), np.mean(alld), boot(dv)


md = ["# o8d POST HOC two-hop, n = " + str(NPOOL) + ": selection rules on the two-hop pool (27B, half A only; half B never read)\n",
      "SPEC: runs/o8/SPEC2.md; step 0: runs/o8/step0_twohop.md. Any of layers 40/48/56; seed mean. M1 = bridge among the first 10 "
      "content words; M2 = bridge named in the top 4 spans. P1 = needed - associated; diff = P1(rule) - P1(S1); 95% cluster bootstrap "
      "over subjects (2,000, seed 0). S0 any-layer = 1 - prod(1 - p_L) over per-layer expectations. Prompt words for S3 = the two-hop prompt.\n"]
for pos in ("desc", "last"):
    for m in ("M1", "M2"):
        md += [f"\n## {'end of descriptor' if pos == 'desc' else 'last token'}, {m}\n", "| rule | n | needed | associated | P1 [95%] | P1 - P1(S1) [95%] |", "|---|---|---|---|---|---|"]
        for r in RULES:
            n, a, b, p, ci, d, dci = stats(r, m, pos)
            md.append(f"| {r} | {n} | {a:.3f} | {b:.3f} | {p:+.3f} [{ci[0]:+.3f}, {ci[1]:+.3f}] | " + ("-" if r == "S1 AR score" else f"{d:+.3f} [{dci[0]:+.3f}, {dci[1]:+.3f}]") + " |")
open(f"{R}/.hf27/o8d/twohop_n{NPOOL}_body.md", "w").write("\n".join(md) + "\n")
print("\n".join(md))
