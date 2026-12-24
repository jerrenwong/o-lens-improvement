"""o8hb tables (hub, stdlib): C1-C4 of runs/o8/SPEC_halfB.md. Hit rule, exclusions, cluster bootstrap copied from
scripts/o8/o8_twohop_tables.py and o8_textonly_tables.py. A dataset = (pairs, base.json, scored pool, text-only pool).
usage: hb_tables.py selfcheck | halfB | v2"""
import json, random, sys
from collections import defaultdict
from math import comb
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names, word_forms
R = "/workspace/o-lens-improvement"
TL = [40, 48, 56]
OTH = {"A": "B", "B": "A"}
ek = lambda h, k: h / 16 if k == 1 else (1 - comb(16 - h, 4) / comb(16, 4) if k == 4 else float(h > 0))  # noqa: E731
mean = lambda x: sum(x) / len(x)  # noqa: E731


def load(pairs, basef, scoredf, textf):
    P = {p["id"]: p for p in pairs}
    B = json.load(open(basef)); D = dict(pairs=pairs, B=B, first={}, cnt={}, txt={}, spans={}, tspans={})
    for line in open(scoredf):
        r = json.loads(line); pid = r["key"].split("|")[0]
        if pid not in P or r["layer"] not in TL:
            continue
        assert len(r["spans"]) == 16
        o = sorted(range(16), key=lambda j: -r["scores"][j]); wf = [word_forms(s) for s in r["spans"]]
        D["spans"][(r["key"], r["layer"], r["seed"])] = [r["spans"][j] for j in o]
        for t in "AB":
            hit = [names(r["spans"][j], P[pid][t]["scorable_nfs"], wf[j]) for j in o]
            D["first"][(r["key"], t, r["layer"], r["seed"])] = next((i + 1 for i, h in enumerate(hit) if h), 99)
            D["cnt"][(r["key"], t, r["layer"], r["seed"])] = sum(hit)
    for line in open(textf):
        r = json.loads(line); pid = r["key"].split("|")[0]
        if pid not in P:
            continue
        assert len(r["spans"]) == 16
        wf = [word_forms(s) for s in r["spans"]]; D["tspans"][(r["key"], r["seed"])] = r["spans"]
        for t in "AB":
            D["txt"][(r["key"], t, r["seed"])] = sum(names(s, P[pid][t]["scorable_nfs"], w) for s, w in zip(r["spans"], wf))
    D["seeds"] = sorted({k[2] for k in D["spans"]}); D["tseeds"] = sorted({k[1] for k in D["tspans"]})
    want = {f"{p['id']}|twohop{s}|{q}" for p in pairs for s in "AB" for q in ("desc", "last")}
    assert {(k, l, s) for k in want for l in TL for s in D["seeds"]} == set(D["spans"]), "pool incomplete"
    assert {(k, s) for k in want for s in D["tseeds"]} == set(D["tspans"]), "text pool incomplete"
    return D


# per-seed hit functions (key, target) -> value, given a dataset
def olens(D, layers, k):
    return [lambda key, t, s=s: float(any(D["first"][(key, t, L, s)] <= k for L in layers)) for s in D["seeds"]]


def orate(D, layers, k=1):  # unranked: expectation over random spans, mean over the layers (one read each)
    return [lambda key, t, s=s: mean([ek(D["cnt"][(key, t, L, s)], k) for L in layers]) for s in D["seeds"]]


def text(D, k):
    return [lambda key, t, s=s: ek(D["txt"][(key, t, s)], k) for s in D["tseeds"]]


def tokl(D, a, layers):
    return [lambda key, t: float(any(D["B"]["ranks"][f"{a}|{key}|{t}|{L}"] <= 10 for L in layers))]


def boot(v, n=2000):
    subs = list(v); rng = random.Random(0); out = []
    for _ in range(n):
        xs = [x for s in (rng.choice(subs) for _ in subs) for x in v[s]]
        out.append(sum(xs) / len(xs))
    out.sort(); return out[int(.025 * n)], out[int(.975 * n) - 1]


def stat(Ds, mk, pos, mk2=None):
    """Ds: datasets (pooled when several); mk(D) -> per-seed fns. P1 = needed - associated; with mk2: d_needed = needed(mk) -
    needed(mk2) paired per prompt, and d_gap = gap(mk) - gap(mk2)."""
    p1, p2, dn, dg = defaultdict(list), defaultdict(list), defaultdict(list), defaultdict(list); nd, na, ps = [], [], None
    for D in Ds:
        fns = mk(D); f2 = mk2(D) if mk2 else None; B = D["B"]
        ps = ps or [[] for _ in fns]
        for p in D["pairs"]:
            for s in "AB":
                key = f"{p['id']}|twohop{s}|{pos}"; o = OTH[s]
                ko = f"{p['id']}|twohop{o}|{pos}"; g = B["groups"][f"{p['id']}|{s}"]  # P2: bridge s where needed vs where associated
                if B["next1"][key] not in g and B["next1"][ko] not in g:
                    p2[p["subject"]].append(mean([f(key, s) - f(ko, s) for f in fns]))
                if B["next1"][key] in B["groups"][f"{p['id']}|{s}"] or B["next1"][key] in B["groups"][f"{p['id']}|{o}"]:
                    continue
                hn, ha = [f(key, s) for f in fns], [f(key, o) for f in fns]
                nd.append(mean(hn)); na.append(mean(ha)); p1[p["subject"]].append(mean(hn) - mean(ha))
                for j in range(min(len(ps), len(fns))):
                    ps[j].append(hn[j] - ha[j])
                if f2:
                    n2, a2 = mean([f(key, s) for f in f2]), mean([f(key, o) for f in f2])
                    dn[p["subject"]].append(mean(hn) - n2); dg[p["subject"]].append(mean(hn) - mean(ha) - n2 + a2)
    fl = lambda v: [x for y in v.values() for x in y]  # noqa: E731
    sd = [mean(x) for x in ps]
    r = dict(n=len(nd), subjects=len(p1), needed=mean(nd), assoc=mean(na), p1=mean(fl(p1)), ci=boot(p1), seed=[min(sd), max(sd)] if len(sd) > 1 else None)
    r.update(p2=mean(fl(p2)), p2_ci=boot(p2), n2=len(fl(p2)))
    if mk2:
        r.update(dn=mean(fl(dn)), dn_ci=boot(dn), dg=mean(fl(dg)), dg_ci=boot(dg))
    return r


J = (("jpp", "J++"), ("A", "A-lens"), ("jpp+A", "J++ + A-lens"))
ci = lambda m, c: f"{m:+.3f} [{c[0]:+.3f}, {c[1]:+.3f}]"  # noqa: E731
cell = lambda s: f"{s['needed']:.3f} / {s['assoc']:.3f} | {ci(s['p1'], s['ci'])}" + (f" {{{s['seed'][0]:+.3f}, {s['seed'][1]:+.3f}}}" if s["seed"] else "")  # noqa: E731
POSN = {"desc": "end of descriptor", "last": "last token"}


def conf_rows():
    r = []
    for pos, c in (("desc", "C1"), ("last", "C2")):
        r.append((f"{c} O-lens top span (k=1), any of 40/48/56, {POSN[pos]}", pos, lambda D: olens(D, TL, 1)))
    for pos in ("desc", "last"):
        r += [(f"C3 text-only, per span, {POSN[pos]}", pos, lambda D: text(D, 1)),
              (f"C3 text-only, pooled over 16 spans, {POSN[pos]}", pos, lambda D: text(D, 16)),
              (f"C3 O-lens, per span (unranked, mean of 40/48/56), {POSN[pos]}", pos, lambda D: orate(D, TL))]
    for pos in ("desc", "last"):
        r += [(f"C4 {nm} top-10, any of 40/48/56, {POSN[pos]}", pos, lambda D, a=a: tokl(D, a, TL)) for a, nm in J]
    return r


def desc_rows():
    r = []
    for pos in ("desc", "last"):
        r += [(f"O-lens k={k}, any of 40/48/56, {POSN[pos]}", pos, lambda D, k=k: olens(D, TL, k)) for k in (4, 16)]
        for L in TL:
            r += [(f"O-lens k=1, L{L}, {POSN[pos]}", pos, lambda D, L=L: olens(D, [L], 1)),
                  (f"O-lens per span (unranked), L{L}, {POSN[pos]}", pos, lambda D, L=L: orate(D, [L])),
                  (f"O-lens k=16, L{L}, {POSN[pos]}", pos, lambda D, L=L: olens(D, [L], 16))]
        r += [(f"text-only, k=4, {POSN[pos]}", pos, lambda D: text(D, 4))]
        r += [(f"{nm} top-10, L{L}, {POSN[pos]}", pos, lambda D, a=a, L=L: tokl(D, a, [L])) for a, nm in J for L in TL]
    return r


def table(cols, rows, out):
    md = ["| statistic | " + " | ".join(f"{c}: needed / assoc. | {c}: gap [95%] {{seed range}}" for c, _ in cols) + " |", "|---|" + "---|---|" * len(cols)]
    for nm, pos, mk in rows:
        ss = [stat(Ds, mk, pos) for _, Ds in cols]
        for (c, _), s in zip(cols, ss):
            out[f"{c}|{nm}"] = s
        md.append(f"| {nm} | " + " | ".join(cell(s) for s in ss) + " |")
    return md


def diff_table(cols, out):
    md = ["| O-lens minus text-only, per span | " + " | ".join(f"{c}: needed person named | {c}: gap" for c, _ in cols) + " |", "|---|" + "---|---|" * len(cols)]
    for pos in ("desc", "last"):
        for nm, ls in [("mean of 40/48/56 (C3)", TL)] + [(f"L{L} (descriptive)", [L]) for L in TL]:
            ss = [stat(Ds, lambda D: orate(D, ls), pos, lambda D: text(D, 1)) for _, Ds in cols]
            for (c, _), s in zip(cols, ss):
                out[f"{c}|diff {nm}, {POSN[pos]}"] = s
            md.append(f"| {nm}, {POSN[pos]} | " + " | ".join(f"{ci(s['dn'], s['dn_ci'])} | {ci(s['dg'], s['dg_ci'])}" for s in ss) + " |")
    return md


def sizes(cols):
    return ["| set | pairs | prompts | subjects | n desc | n last | strict pairs |", "|---|---|---|---|---|---|---|"] + [
        f"| {c} | {sum(len(D['pairs']) for D in Ds)} | {2 * sum(len(D['pairs']) for D in Ds)} | {len({p['subject'] for D in Ds for p in D['pairs']})} | "
        + " | ".join(str(stat(Ds, lambda D: tokl(D, 'jpp', TL), q)["n"]) for q in ("desc", "last")) + f" | {sum(p['strict'] for D in Ds for p in D['pairs'])} |" for c, Ds in cols]


def halfA():
    pr = [p for p in json.load(open(f"{R}/probes/twohop_pairs_v1_27b.json")) if p["half"] == "A"]
    return load(pr, f"{R}/.hf27/o8/twohop_base.json", f"{R}/.hf27/o8/pool_twohop_scored.jsonl", f"{R}/.hf27/o8/textonly_twohop.jsonl")


if __name__ == "__main__":
    mode = sys.argv[1]; out = {}
    if mode == "selfcheck":  # half-A numbers must equal runs/o8/step0_twohop.{json,md}
        A = halfA(); old = json.load(open(f"{R}/runs/o8/step0_twohop.json"))
        for pos in ("desc", "last"):
            for nm, mk in [(f"O-lens k={k}, any of 40/48/56", lambda D, k=k: olens(D, TL, k)) for k in (1, 4, 16)] + \
                          [(f"{n} top-10, any of 40/48/56", lambda D, a=a: tokl(D, a, TL)) for a, n in J]:
                s, o = stat([A], mk, pos), old[f"{pos}|{nm}"]
                same = abs(s["needed"] - o["needed"]) + abs(s["assoc"] - o["assoc"]) + abs(s["ci"][0] - o["p1_ci"][0]) + abs(s["ci"][1] - o["p1_ci"][1]) < 1e-9
                print("SAME" if same else "DIFF", pos, nm, cell(s))
            for k in (1, 16):
                print(pos, "text k", k, cell(stat([A], lambda D: text(D, k), pos)))
        cols = [("half A", [A])]; print("\n".join(sizes(cols) + table(cols, conf_rows(), out) + diff_table(cols, out)))
    elif mode == "halfB":
        d = f"{R}/.hf27/o8hb/halfB"; A = halfA()
        B = load([p for p in json.load(open(f"{R}/probes/twohop_pairs_v1_27b.json")) if p["half"] == "B"], f"{d}/base.json", f"{d}/pool_scored.jsonl", f"{d}/text.jsonl")
        c2 = [("half A", [A]), ("half B", [B])]; c3 = [("A+B", [A, B])]
        md = ["## Sets\n"] + sizes(c2 + c3) + ["\n## C1-C4, half A and half B\n"] + table(c2, conf_rows(), out) + [""] + diff_table(c2, out)
        md += ["\n## C1-C4, pooled A + B\n"] + table(c3, conf_rows(), out) + [""] + diff_table(c3, out)
        md += ["\n## Descriptive (not confirmatory)\n"] + table(c2, desc_rows(), out)
        open(f"{R}/runs/o8/halfB_body.md", "w").write("\n".join(md) + "\n"); json.dump(out, open(f"{R}/runs/o8/step0_twohop_halfB.json", "w"), indent=1); print("\n".join(md))
    elif mode == "v2":
        d = f"{R}/.hf27/o8v2"; pr = json.load(open(f"{R}/probes/twohop_pairs_v2_27b.json"))

        def cap(ps, m=5):  # sensitivity set: pairs in id order, kept while both bridges have been used < m times
            c, k = defaultdict(int), []
            for p in sorted(ps, key=lambda p: p["id"]):
                b = [p[s]["bridge"].lower() for s in "AB"]
                if all(c[x] < m for x in b):
                    k.append(p)
                    for x in b:
                        c[x] += 1
            return k
        st, ns = [p for p in pr if p["strict"]], [p for p in pr if not p["strict"]]
        cols = [(nm, [load(ps, f"{d}/base.json", f"{d}/pool_scored.jsonl", f"{d}/text.jsonl")]) for nm, ps in
                (("STRICT", st), ("STRICT, max 5 pairs per bridge", cap(st)), ("not strict", ns), ("not strict, max 5 per bridge", cap(ns)))]
        md = ["## Sets\n"] + sizes(cols)
        for two in (cols[:2], cols[2:]):
            md += [f"\n## C1-C4: {two[0][0]}\n"] + table(two, conf_rows(), out) + [""] + diff_table(two, out)
        md += ["\n## P2 (the same bridge where it is needed vs where it is associated)\n", "| statistic | " + " | ".join(f"{c} (n)" for c, _ in cols[:3]) + " |", "|---|---|---|---|"]
        md += [f"| {nm} | " + " | ".join(f"{ci(s['p2'], s['p2_ci'])} ({s['n2']})" for s in (stat(Ds, mk, pos) for _, Ds in cols[:3])) + " |" for nm, pos, mk in conf_rows()]
        md += ["\n## Descriptive\n"] + table([cols[0], cols[2]], desc_rows(), out)
        open(f"{R}/runs/o8v2/body.md", "w").write("\n".join(md) + "\n"); json.dump(out, open(f"{R}/runs/o8v2/results.json", "w"), indent=1); print("\n".join(md))
