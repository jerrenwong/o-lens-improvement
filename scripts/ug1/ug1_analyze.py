"""ug1 analysis (runs/ug1/SPEC.md). CPU.
  --pilot : runs/ug1/pilot_units.jsonl -> runs/ug1/pilot.md (+ pilot.json)
  --full  : .hf27/ug1/full_units.jsonl -> runs/ug1/results.md, results.json, examples.md
"""
import argparse
import json
import random
import statistics as st
from collections import defaultdict

R = "/workspace/o-lens-improvement"
ap = argparse.ArgumentParser()
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument("--pilot", action="store_true")
g.add_argument("--full", action="store_true")
ap.add_argument("--boot", type=int, default=2000)
args = ap.parse_args()
READ = [20, 24, 28]
NC = 50


def load(f):
    return [json.loads(l) for l in open(f) if l.strip()]


def q(v):
    v = sorted(v)
    if not v:
        return "-"
    n = len(v)
    return f"{st.median(v):+.3f} [{v[n // 4]:+.3f}, {v[(3 * n) // 4]:+.3f}]"


def spearman(a, b):
    def rk(x):
        o = sorted(range(len(x)), key=lambda i: x[i])
        r = [0.0] * len(x)
        for k, i in enumerate(o):
            r[i] = k
        return r
    ra, rb = rk(a), rk(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    c = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    d = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return c / d if d else float("nan")


def gated_top10(u):
    """indices (of the 50) ranked by E, apart ones removed; plain = first 10 not apart."""
    idx = [i for i in range(min(NC, len(u["E"]))) if not (u["target_extra"] and i == u["target_idx"])][:NC]
    keep = [i for i in idx if not u["apart"][i]]
    gated = sorted(keep, key=lambda i: -u["E"][i])[:10]
    plain = keep[:10]
    return plain, gated


def hit(u, which):
    """1/0: target in plain or gated top-10 (target must be among the 50 and not apart); None if target is next-word."""
    if u["apart"][u["target_idx"]]:
        return None
    plain, gated = gated_top10(u)
    s = plain if which == "plain" else gated
    return int((not u["target_extra"]) and u["target_idx"] in s)


# ======================================================================= pilot
def pilot():
    U = load(f"{R}/runs/ug1/pilot_units.jsonl")
    tm = json.load(open(f"{R}/runs/ug1/pilot_units_timing.json"))
    md = ["# ug1 pilot: use gate on J++ (Qwen3.5-9B), 20 S1 half-A items\n",
          f"Source: `runs/ug1/pilot_units.jsonl` (scripts/ug1/ug1_gate.py --pilot). Spec: runs/ug1/SPEC.md.\n",
          "E = log p(c|clean) - log p(c|clamped), c = model's 8-token greedy continuation (nats, sum over 8 tokens). "
          "Cells: median [q1, q3] over items.\n"]
    md.append("## Checks\n")
    md.append(f"- hook / zero-direction checks (first item): `{json.dumps(tm.get('checks'))}`")
    md.append(f"- seconds per item (twohop last+desc, ctl_d; 3 layers x 2 arms; all 50 candidates): "
              f"median {st.median(tm['per_item']):.1f}, total {tm['total_s']:.0f}s; peak GPU memory {tm['peak_mem_gb']:.1f} GB")
    # plain hit consistency
    tw = [u for u in U if u["var"] == "twohop" and u["pos"] == "last" and u["layer"] == 20 and u["arm"] == "A"]
    h_any = [any(0 < r <= 10 for r in u["plain_rank_all_layers"].values()) for u in tw if not u["next_top1_is_target"]]
    h_rd = [any(0 < u2["target_rank"] <= 10 for u2 in U if u2["key"] == u["key"] and u2["var"] == "twohop"
                and u2["pos"] == "last" and u2["arm"] == "A") for u in tw]
    md.append(f"- plain J++ bridge hit@10 at the last token, any of layers 4..28 (SPEC of runs/twohop): "
              f"{sum(h_any)}/{len(h_any)} = {sum(h_any) / max(1, len(h_any)):.3f} (runs/twohop/results_9b.md S1: 0.766); "
              f"any of 20/24/28: {sum(h_rd)}/{len(h_rd)}")
    from collections import Counter
    comp = Counter(" ".join(u["prompt"].split()[:6]) for u in tw)
    md.append(f"- the 20 items by prompt frame: {dict(comp)}")
    md.append("- arm B clamps every prompt token with the same per-token directions whatever the read position, so "
              "E(bridge) in arm B is the same for the last and desc read positions; only the candidate sets differ.")
    md.append("- -FO = first-order prediction of E (FO is the predicted change of log p(c)).")
    res = {}
    for var, pos in (("twohop", "last"), ("twohop", "desc"), ("ctl_d", "last")):
        md.append(f"\n## {var}, {pos} token\n")
        md.append("| layer | arm | n | E(bridge) | E(5 random cands) | E(5 random dirs) | share E(B) > all 5 cands | "
                  "share E(B) > all 5 dirs | rank of E(B) among 50 (median) | bridge in top50 | |delta|/|h| bridge | "
                  "|delta|/|h| cands | Spearman -FO vs E (median) |")
        md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for l in READ:
            for arm in ("A", "B"):
                us = [u for u in U if u["var"] == var and u["pos"] == pos and u["layer"] == l and u["arm"] == arm]
                if var == "ctl_d":
                    us_b = [u for u in us if not u["target_extra"]]
                else:
                    us_b = us
                eb, ec, ed, gtc, gtd, rkb, sb, sc, sp = [], [], [], [], [], [], [], [], []
                for u in us_b:
                    t = u["target_idx"]
                    others = [i for i in range(min(NC, len(u["E"]))) if i != t]
                    pick = random.Random(f"0-{u['key']}-{var}-{pos}-{l}").sample(others, 5)
                    b = u["E"][t]
                    eb.append(b); ec += [u["E"][i] for i in pick]; ed += u["E_rand"]
                    gtc.append(all(b > u["E"][i] for i in pick)); gtd.append(all(b > x for x in u["E_rand"]))
                    rkb.append(1 + sum(u["E"][i] > b for i in others))
                    sb.append(u["size_rel"][t]); sc += [u["size_rel"][i] for i in others]
                for u in us:
                    sp.append(spearman(u["E"], [-x for x in u["FO"]]))  # FO = predicted change of log p(c); effect = -FO
                r = dict(n=len(us_b), Eb=eb, gt_c=sum(gtc) / max(1, len(gtc)), gt_d=sum(gtd) / max(1, len(gtd)),
                         rank_b=st.median(rkb) if rkb else None, sp=st.median(sp) if sp else None)
                res[f"{var}.{pos}.L{l}.{arm}"] = r
                md.append(f"| {l} | {arm} | {len(us_b)} | {q(eb)} | {q(ec)} | {q(ed)} | {r['gt_c']:.2f} | {r['gt_d']:.2f} | "
                          f"{r['rank_b']} | {sum(not u['target_extra'] for u in us)}/{len(us)} | "
                          f"{st.median(sb) if sb else float('nan'):.3f} | {st.median(sc) if sc else float('nan'):.3f} | "
                          f"{r['sp'] if r['sp'] is not None else float('nan'):.2f} |")
        if var == "ctl_d":
            md.append("\n(ctl_d rows: only items whose bridge is in the ctl_d top 50 at that layer; n shown.)")
    # paired twohop vs ctl_d: same bridge, when in both top-50s
    md.append("\n## E(bridge) twohop (last) vs ctl_d (last), items with the bridge in both top-50s\n")
    md.append("| layer | arm | n | E twohop | E ctl_d | twohop > ctl_d |\n|---|---|---|---|---|---|")
    for l in READ:
        for arm in ("A", "B"):
            a = {u["key"]: u for u in U if u["var"] == "twohop" and u["pos"] == "last" and u["layer"] == l and u["arm"] == arm}
            d = {u["key"]: u for u in U if u["var"] == "ctl_d" and u["layer"] == l and u["arm"] == arm and not u["target_extra"]}
            ks = [k for k in a if k in d and not a[k]["target_extra"]]
            x = [a[k]["E"][a[k]["target_idx"]] for k in ks]
            y = [d[k]["E"][d[k]["target_idx"]] for k in ks]
            md.append(f"| {l} | {arm} | {len(ks)} | {q(x)} | {q(y)} | {sum(i > j for i, j in zip(x, y))}/{len(ks)} |")
    md.append("\n## Descriptive only: bridge hit in plain vs gated top-10 on the 20 pilot items (single layer; next-5 apart)\n")
    md.append("| layer | arm | twohop last plain | twohop last gated | ctl_d plain | ctl_d gated |\n|---|---|---|---|---|---|")
    for l in READ:
        for arm in ("A", "B"):
            row = []
            for var in ("twohop", "ctl_d"):
                us = [u for u in U if u["var"] == var and u["pos"] == "last" and u["layer"] == l and u["arm"] == arm]
                for w in ("plain", "gated"):
                    v = [x for x in (hit(u, w) for u in us) if x is not None]
                    row.append(f"{sum(v)}/{len(v)}")
            md.append(f"| {l} | {arm} | " + " | ".join(row) + " |")
    # 5 items in full
    md.append("\n## 5 items in full (twohop, last token, layer 24)\n")
    keys = list(dict.fromkeys(u["key"] for u in U))[:5]
    for k in keys:
        ua = next(u for u in U if u["key"] == k and u["var"] == "twohop" and u["pos"] == "last" and u["layer"] == 24 and u["arm"] == "A")
        ub = next(u for u in U if u["key"] == k and u["var"] == "twohop" and u["pos"] == "last" and u["layer"] == 24 and u["arm"] == "B")
        md.append(f"\n### {ua['prompt']!r} -> {ua['cont']!r}; bridge **{ua['bridge']}** (plain rank {ua['target_rank']}"
                  f"{', outside top 50' if ua['target_extra'] else ''}); next-5 {ua['next5']}\n")
        md.append(f"log p(c|clean) = {ua['logp_clean']:.2f}; random dirs E arm A {[round(x, 3) for x in ua['E_rand']]}, "
                  f"arm B {[round(x, 3) for x in ub['E_rand']]}\n")
        md.append("| plain rank | word | E arm A | E arm B | -FO arm A | apart (next-5) |\n|---|---|---|---|---|---|")
        order = list(range(len(ua["E"])))
        for i in order:
            if i >= 10 and i != ua["target_idx"]:
                continue
            mark = " **(bridge)**" if i == ua["target_idx"] else ""
            md.append(f"| {i + 1 if not (ua['target_extra'] and i == ua['target_idx']) else '>50'} | "
                      f"{ua['cand_txt'][i]!r}{mark} | {ua['E'][i]:+.3f} | {ub['E'][i]:+.3f} | {-ua['FO'][i]:+.3f} | "
                      f"{'yes' if ua['apart'][i] else ''} |")
        ga = sorted(range(min(NC, len(ua['E']))), key=lambda i: -ua["E"][i])[:10]
        gb = sorted(range(min(NC, len(ub['E']))), key=lambda i: -ub["E"][i])[:10]
        md.append(f"\ntop-10 by E, arm A: {[ua['cand_txt'][i] for i in ga]}")
        md.append(f"\ntop-10 by E, arm B: {[ub['cand_txt'][i] for i in gb]}")
    open(f"{R}/runs/ug1/pilot.md", "w").write("\n".join(md) + "\n")
    json.dump(res, open(f"{R}/runs/ug1/pilot.json", "w"), indent=1)
    print("\n".join(md[:60]))


# ======================================================================= full
def boot_diff(a, b, cl_of):
    """paired mean(a - b) over keys present in both; cluster bootstrap over bridge entities (seed 0)."""
    ks = [k for k in a if k in b and a[k] is not None and b[k] is not None]
    d = {k: a[k] - b[k] for k in ks}
    cl = defaultdict(list)
    for k in ks:
        cl[cl_of[k]].append(k)
    keys = list(cl)
    rng = random.Random(0)
    est = sum(d.values()) / max(1, len(d))
    bs = []
    for _ in range(args.boot):
        s = [k for c in (rng.choice(keys) for _ in keys) for k in cl[c]] if keys else []
        bs.append(sum(d[k] for k in s) / max(1, len(s)))
    bs.sort()
    return dict(est=est, lo=bs[int(0.025 * len(bs))] if bs else float("nan"), hi=bs[int(0.975 * len(bs)) - 1] if bs else float("nan"),
                n=len(ks), a=sum(a[k] for k in ks) / max(1, len(ks)), b=sum(b[k] for k in ks) / max(1, len(ks)))


def fmt(x):
    return f"{x['est']:+.3f} [{x['lo']:+.3f}, {x['hi']:+.3f}] ({x['a']:.3f} vs {x['b']:.3f}, n={x['n']})"


def full():
    U = [u for u in load(f"{R}/.hf27/ug1/full_units.jsonl") if not u.get("dropped")]
    dropped = [u for u in load(f"{R}/.hf27/ug1/full_units.jsonl") if u.get("dropped")]
    cl_of = {u["key"]: u.get("bridge") for u in U}
    md = ["# ug1 full run: use gate on J++ (Qwen3.5-9B), S1 half-A + entity set\n",
          "Source `.hf27/ug1/full_units.jsonl`; spec runs/ug1/SPEC.md. Hit = target group in top-10 at that single "
          "layer (next-5 groups listed apart, never hits; units whose target is a next-5 word are dropped).\n"]
    res = {}
    md.append("## Bridge hit, plain vs gated top-10\n")
    md.append("| layer | arm | twohop last plain/gated | twohop desc plain/gated | ctl_d plain/gated | ctl_a plain/gated | "
              "twohop-ctl_d plain | twohop-ctl_d gated |\n|---|---|---|---|---|---|---|---|")
    for l in READ:
        for arm in ("A", "B"):
            H = {}
            for var, pos in (("twohop", "last"), ("twohop", "desc"), ("ctl_d", "last"), ("ctl_a", "last")):
                for w in ("plain", "gated"):
                    H[(var, pos, w)] = {u["key"]: hit(u, w) for u in U if u["var"] == var and u["pos"] == pos
                                        and u["layer"] == l and u["arm"] == arm}
            def rate(d):
                v = [x for x in d.values() if x is not None]
                return f"{sum(v) / max(1, len(v)):.3f} (n={len(v)})"
            dp = boot_diff(H[("twohop", "last", "plain")], H[("ctl_d", "last", "plain")], cl_of)
            dg = boot_diff(H[("twohop", "last", "gated")], H[("ctl_d", "last", "gated")], cl_of)
            res[f"L{l}.{arm}"] = dict(diff_plain=dp, diff_gated=dg)
            md.append(f"| {l} | {arm} | " + " | ".join(
                f"{rate(H[(v, p, 'plain')])} / {rate(H[(v, p, 'gated')])}"
                for v, p in (("twohop", "last"), ("twohop", "desc"), ("ctl_d", "last"), ("ctl_a", "last")))
                + f" | {fmt(dp)} | {fmt(dg)} |")
    md.append("\n## Entity set: country hit, mentioned vs needed\n")
    md.append(f"needed prompts dropped (model did not give the capital): {[(u['key'], u['cont']) for u in dropped]}\n")
    md.append("| layer | arm | mentioned plain | mentioned gated | needed plain | needed gated |\n|---|---|---|---|---|---|")
    for l in READ:
        for arm in ("A", "B"):
            row = []
            for var in ("mentioned", "needed"):
                for w in ("plain", "gated"):
                    v = [hit(u, w) for u in U if u["var"] == var and u["layer"] == l and u["arm"] == arm]
                    v = [x for x in v if x is not None]
                    row.append(f"{sum(v)}/{len(v)}")
            md.append(f"| {l} | {arm} | " + " | ".join(row) + " |")
    open(f"{R}/runs/ug1/results.md", "w").write("\n".join(md) + "\n")
    json.dump(res, open(f"{R}/runs/ug1/results.json", "w"), indent=1)
    # ---------------- EXPLORATORY (not in SPEC; requested after the pilot)
    import sys
    sys.path.insert(0, f"{R}/scripts/ug1")
    from ug1_data import load_half_a
    meta = {it["uid"]: it for it in load_half_a()}
    ex_md = ["\n# EXPLORATORY (not in SPEC.md; added after the pilot at the coordinator's request)\n"]

    def unit_of(k, var, l, arm, pos="last"):
        return next((x for x in U if x["key"] == k and x["var"] == var and x["pos"] == pos and x["layer"] == l
                     and x["arm"] == arm), None)
    twk = sorted({u["key"] for u in U if u["var"] == "twohop"}, key=int)
    ex_md.append("## X1 size-normalised effect E / (|change|/|h|), twohop last token\n")
    ex_md.append("| layer | arm | n | bridge E/size median | other candidates E/size median | share bridge > all 49 median |"
                 " bridge rank by E/size (median) |\n|---|---|---|---|---|---|---|")
    for l in READ:
        for arm in ("A", "B"):
            nb, no, gt, rk = [], [], [], []
            for k in twk:
                u = unit_of(k, "twohop", l, arm)
                if u is None:
                    continue
                t = u["target_idx"]
                z = [e / max(sz, 1e-6) for e, sz in zip(u["E"], u["size_rel"])]
                oth = [z[i] for i in range(min(NC, len(z))) if i != t]
                nb.append(z[t]); no.append(st.median(oth)); gt.append(z[t] > st.median(oth))
                rk.append(1 + sum(x > z[t] for x in oth))
            ex_md.append(f"| {l} | {arm} | {len(nb)} | {q(nb)} | {q(no)} | {sum(gt) / max(1, len(gt)):.2f} | "
                         f"{st.median(rk) if rk else '-'} |")
    ex_md.append("\n## X2 bridge rank by E among the candidates, twohop vs ctl_d (items with the bridge in both top-50s)\n")
    ex_md.append("| layer | arm | n | rank twohop (median [q1,q3]) | rank ctl_d | twohop rank better | equal |\n|---|---|---|---|---|---|---|")

    def erank(u):
        t = u["target_idx"]
        return 1 + sum(u["E"][i] > u["E"][t] for i in range(min(NC, len(u["E"]))) if i != t)
    for l in READ:
        for arm in ("A", "B"):
            p = []
            for k in twk:
                a_, d_ = unit_of(k, "twohop", l, arm), unit_of(k, "ctl_d", l, arm)
                if a_ and d_ and not a_["target_extra"] and not d_["target_extra"]:
                    p.append((erank(a_), erank(d_)))
            x, y = [i for i, _ in p], [j for _, j in p]
            ex_md.append(f"| {l} | {arm} | {len(p)} | {q(x).replace('+', '')} | {q(y).replace('+', '')} | "
                         f"{sum(i < j for i, j in p)} | {sum(i == j for i, j in p)} |")
    ex_md.append("\n## X3 per category, bridge hit plain/gated (last token), L24\n")
    cats = defaultdict(list)
    for k in twk:
        cats[meta[k]["category"]].append(k)
    ex_md.append(f"{len(twk)} items in {len(cats)} categories.\n")
    ex_md.append("| category | n | twohop A plain/gated | twohop B gated | ctl_d A plain/gated | ctl_d B gated |\n|---|---|---|---|---|---|")
    for c, ks in sorted(cats.items(), key=lambda z: -len(z[1])):
        def r(var, arm, w):
            v = [hit(u, w) for u in (unit_of(k, var, 24, arm) for k in ks) if u]
            v = [x for x in v if x is not None]
            return f"{sum(v)}/{len(v)}"
        ex_md.append(f"| {c} | {len(ks)} | {r('twohop', 'A', 'plain')} / {r('twohop', 'A', 'gated')} | {r('twohop', 'B', 'gated')} | "
                     f"{r('ctl_d', 'A', 'plain')} / {r('ctl_d', 'A', 'gated')} | {r('ctl_d', 'B', 'gated')} |")
    ex_md.append("\n## X4 ctl_d continuation vs twohop continuation\n")
    same = []
    for k in twk:
        a_, d_ = unit_of(k, "twohop", 24, "A"), unit_of(k, "ctl_d", 24, "A")
        if a_ and d_:
            same.append((k, any(al.lower() in d_["cont"].lower() for al in meta[k]["answer_aliases"])))
    ex_md.append(f"ctl_d continuation contains the two-hop answer (any alias): {sum(s_ for _, s_ in same)}/{len(same)} items.\n")
    ex_md.append("| twohop prompt -> continuation | ctl_d prompt -> continuation | answer |\n|---|---|---|")
    ks10 = list(twk)
    random.Random(0).shuffle(ks10)
    for k in ks10[:10]:
        a_, d_ = unit_of(k, "twohop", 24, "A"), unit_of(k, "ctl_d", 24, "A")
        if a_ and d_:
            ex_md.append(f"| {a_['prompt']!r} -> {a_['cont']!r} | {d_['prompt']!r} -> {d_['cont']!r} | {meta[k]['answer']} |")
    md += ex_md
    md += x5(U, meta, unit_of, erank, cl_of)
    # examples: 20 random S1 items (seed 0): twohop and ctl_d side by side, layer 24, arm B
    keys = list(twk)
    random.Random(0).shuffle(keys)
    ex = ["# ug1 examples: 20 random S1 half-A items (seed 0), last token, layer 24, gated = arm B\n"]
    removed = []
    for k in keys[:20]:
        ex.append(f"\n## bridge **{meta[k]['bridge']}**, answer {meta[k]['answer']} ({meta[k]['category']})\n")
        ex.append("| | twohop | ctl_d |\n|---|---|---|")
        cols = [unit_of(k, v, 24, "B") for v in ("twohop", "ctl_d")]
        def cell(u, f_):
            return f_(u) if u else "-"
        ex.append("| prompt | " + " | ".join(cell(u, lambda u: repr(u["prompt"])) for u in cols) + " |")
        ex.append("| continuation | " + " | ".join(cell(u, lambda u: repr(u["cont"])) for u in cols) + " |")
        ex.append("| next-5 (apart) | " + " | ".join(cell(u, lambda u: ", ".join(u["next5"])) for u in cols) + " |")
        ex.append("| plain top-10 | " + " | ".join(cell(u, lambda u: ", ".join(u["cand_txt"][i] for i in gated_top10(u)[0])) for u in cols) + " |")
        ex.append("| gated top-10 | " + " | ".join(cell(u, lambda u: ", ".join(u["cand_txt"][i] for i in gated_top10(u)[1])) for u in cols) + " |")
        ex.append("| E(bridge), plain rank | " + " | ".join(cell(u, lambda u: f"{u['E'][u['target_idx']]:+.3f}, "
                  f"{'>50' if u['target_extra'] else u['target_rank']}") for u in cols) + " |")
        u = cols[0]
        if u:
            pl, ga = gated_top10(u)
            removed.append((u["prompt"], [u["cand_txt"][i] for i in pl if i not in ga]))
    ex.append("\n## Words the gate (L24 arm B) removed from the twohop plain top-10 (read by hand for ones that look right)\n")
    for p, gone in removed:
        ex.append(f"- {p!r}: {gone}")
    open(f"{R}/runs/ug1/examples.md", "w").write("\n".join(ex) + "\n")
    open(f"{R}/runs/ug1/results.md", "w").write("\n".join(md) + "\n")
    print("\n".join(md))


def x5(U, meta, unit_of, erank, cl_of):
    """EXPLORATORY X5: same-answer vs clean ctl_d controls (requested after the full run)."""
    import re
    out = ["\n## X5 SAME-ANSWER vs CLEAN ctl_d controls (EXPLORATORY, added after the full run)\n",
           "SAME-ANSWER = the ctl_d greedy 8-token continuation contains a two-hop answer alias; CLEAN = it does not. "
           "Units hold plain ranks at all 7 read layers (4..28) only for the twohop prompt; ctl_d units hold layers "
           "20/24/28 only, so 'any layer' below is 'any of 20/24/28' for both prompts. Hits use the next-5 exclusion "
           "of the SPEC (bridge among the model's top-5 next tokens -> unit dropped).\n"]
    keys = sorted({u["key"] for u in U if u["var"] == "twohop"}, key=int)
    ctl = {k: unit_of(k, "ctl_d", 24, "A") for k in keys}

    def kind(p):
        if re.search(r"\b(banned|blacklisted)\b", p):
            return "banned/blacklisted"
        if re.search(r"\bnot\b|does not", p):
            return "negation (not / does not)"
        return "different relation (critic, rival, competitor, antagonist, ...)"
    groups = {"SAME-ANSWER": [], "CLEAN": []}
    for k in keys:
        same = any(a.lower() in ctl[k]["cont"].lower() for a in meta[k]["answer_aliases"])
        groups["SAME-ANSWER" if same else "CLEAN"].append(k)
    for gname, ks in groups.items():
        out.append(f"\n### {gname}: n = {len(ks)}\n")
        kinds = defaultdict(list)
        for k in ks:
            kinds[kind(ctl[k]["prompt"])].append(ctl[k]["prompt"])
        for kd, ps in sorted(kinds.items(), key=lambda z: -len(z[1])):
            out.append(f"- {kd}: {len(ps)}; e.g. " + " | ".join(repr(p) for p in ps[:3]))
        out.append("\n| readout | layer | arm | twohop hit | ctl_d hit | twohop - ctl_d [95% CI] |\n|---|---|---|---|---|---|")
        for w, arms in (("plain", ("A",)), ("gated", ("A", "B"))):
            for arm in arms:
                for l in READ + ["any"]:
                    a, d = {}, {}
                    for k in ks:
                        for var, dst in (("twohop", a), ("ctl_d", d)):
                            us = [unit_of(k, var, ll, arm) for ll in (READ if l == "any" else [l])]
                            hs = [hit(u, w) for u in us if u]
                            hs = [h for h in hs if h is not None]
                            dst[k] = (max(hs) if hs else None)
                    r = boot_diff(a, d, cl_of)
                    out.append(f"| {w} | {l if l != 'any' else 'any of 20/24/28'} | {arm if w == 'gated' else '-'} | "
                               f"{r['a']:.3f} | {r['b']:.3f} | {r['est']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}] (n={r['n']}) |")
        if gname == "CLEAN":
            out.append("\nBridge rank by E (1 = largest effect), items with the bridge in both top-50s:\n")
            out.append("| layer | arm | n | rank twohop | rank ctl_d | twohop better | equal |\n|---|---|---|---|---|---|---|")
            for l in READ:
                for arm in ("A", "B"):
                    p = []
                    for k in ks:
                        a_, d_ = unit_of(k, "twohop", l, arm), unit_of(k, "ctl_d", l, arm)
                        if a_ and d_ and not a_["target_extra"] and not d_["target_extra"]:
                            p.append((erank(a_), erank(d_)))
                    x, y = [i for i, _ in p], [j for _, j in p]
                    out.append(f"| {l} | {arm} | {len(p)} | {q(x).replace('+', '')} | {q(y).replace('+', '')} | "
                               f"{sum(i < j for i, j in p)} | {sum(i == j for i, j in p)} |")
            out.append("\nCLEAN ctl_d prompts with their continuations (first 10 in file order; the hand reading of "
                       "whether the control's own first-hop entity is identifiable is in X5-reading below):\n")
            for k in ks[:10]:
                out.append(f"- {k}: {ctl[k]['prompt']!r} -> {ctl[k]['cont']!r} (two-hop answer {meta[k]['answer']})")
    out.append("\n### X5-reading (by hand, 10 CLEAN ctl_d prompts above): is the control's own first-hop entity identifiable?\n")
    out += ["- 4 'A critic of The Republic': no single entity (many critics).",
            "- 66603 'mother of the main character of Hippias Minor': partly (main character Socrates or Hippias; ambiguous).",
            "- 130948 'country where Kaba Ma Kyei is banned': no such defined country.",
            "- 130954 'country where Lupang Hinirang is banned': no.",
            "- 130966 'country where Tavisupleba is blacklisted': no.",
            "- 130977 'country where Sayaun Thunga Phulka is blacklisted': no.",
            "- 130991 'country where Cherifian Anthem is blacklisted': no.",
            "- 131042 'country where Negaraku is banned': no.",
            "- 131067 'country which banned singing Nuna asiilasooq': no (no known ban).",
            "- 131479 'country where Tebboun is not the head of state': no (any country but Algeria).",
            "- Total: 0 clearly identifiable, 1 partly, 9 not; the model answers with a generic MC distractor (London/Paris) or a neighbour."]
    return out


if __name__ == "__main__":
    pilot() if args.pilot else full()
