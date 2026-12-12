"""o8 POST HOC: text-only reader rows. Spans have no AR ranking, so per (key, seed): h = number of the 16 spans that name
the target; k=1 -> h/16 (one random span), k=4 -> 1 - C(16-h,4)/C(16,4) (4 random spans), k=16 -> h>0. Same naming rule,
exclusion, P1 and bootstrap as o8_twohop_tables.py; bench rows as o8_bench_tables.py. Appends to step0_twohop.md / step0_bench.md."""
import json, random, sys
from math import comb
from collections import defaultdict
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names, word_forms
R = "/workspace/o-lens-improvement"
which = sys.argv[1]
ek = lambda h, k: h / 16 if k == 1 else (1 - comb(16 - h, 4) / comb(16, 4) if k == 4 else float(h > 0))  # noqa: E731


def boot(v, n=2000):
    subs = list(v); rng = random.Random(0); out = []
    for _ in range(n):
        xs = [x for s in (rng.choice(subs) for _ in subs) for x in v[s]]
        out.append(sum(xs) / len(xs))
    out.sort(); return out[int(.025 * n)], out[int(.975 * n) - 1]


if which == "twohop":
    pairs = [p for p in json.load(open(f"{R}/probes/twohop_pairs_v1_27b.json")) if p["half"] == "A"]
    P = {p["id"]: p for p in pairs}
    B = json.load(open(f"{R}/.hf27/o8/twohop_base.json"))
    H = {}
    for line in open(sys.argv[2] if len(sys.argv) > 2 else f"{R}/.hf27/o8/textonly_twohop.jsonl"):
        r = json.loads(line); pid = r["key"].split("|")[0]
        wf = [word_forms(s) for s in r["spans"]]
        for t in "AB":
            H[(r["key"], t, r["seed"])] = sum(names(s, P[pid][t]["scorable_nfs"], w) for s, w in zip(r["spans"], wf))
    # O-lens WITHOUT its AR ranking (same random-span expectation as the text-only rows), single read layers 44 and 56
    HO = {}
    for line in open(f"{R}/.hf27/o8/pool_twohop_scored.jsonl"):
        r = json.loads(line); pid = r["key"].split("|")[0]
        if r["layer"] not in (44, 56):
            continue
        wf = [word_forms(x) for x in r["spans"]]
        for t in "AB":
            HO[(r["key"], t, r["seed"], r["layer"])] = sum(names(x, P[pid][t]["scorable_nfs"], w) for x, w in zip(r["spans"], wf))
    excl = lambda key, t: B["next1"][key] in B["groups"][f"{key.split('|')[0]}|{t}"]  # noqa: E731
    old = json.load(open(f"{R}/runs/o8/step0_twohop.json"))
    md = ["\n## POST HOC control (added after the tables above were read): text-only reader\n",
          "The plain 27B base model continues the prompt TEXT cut at the read position (no activation, no adapter): 16 samples x "
          "<= 128 tokens, temperature 1, template ban, 3 seeds (scripts/o8/o8_textonly.py). No AR ranking: k=1 = expected hit of "
          "one random span, k=4 = of 4 random spans, k=16 = any of the 16. Same hit rule, exclusion, P1 and bootstrap. "
          "O-lens rows repeated from above (any of 5 layers, AR-ranked).\n"]
    for pos in ("desc", "last"):
        md += [f"\n### {'end of descriptor' if pos == 'desc' else 'last token of prompt'}\n",
               "| reader | n | needed | associated | P1 [95%] {seed range} | share of the O-lens gap reproduced |", "|---|---|---|---|---|---|"]
        for k in (1, 4, 16):
            p1, nd, na, ps = defaultdict(list), [], [], [[], [], []]
            for p in pairs:
                for s, o in (("A", "B"), ("B", "A")):
                    key = f"{p['id']}|twohop{s}|{pos}"
                    if excl(key, s) or excl(key, o):
                        continue
                    hn = [ek(H[(key, s, sd)], k) for sd in (0, 1, 2)]; ha = [ek(H[(key, o, sd)], k) for sd in (0, 1, 2)]
                    p1[p["subject"]].append(sum(hn) / 3 - sum(ha) / 3); nd.append(sum(hn) / 3); na.append(sum(ha) / 3)
                    for sd in range(3):
                        ps[sd].append(hn[sd] - ha[sd])
            allv = [x for v in p1.values() for x in v]; m = sum(allv) / len(allv); ci = boot(p1); sr = [sum(x) / len(x) for x in ps]
            ol = old[f"{pos}|O-lens k={k}, any of 5 layers"]
            for L in (44, 56):
                q = defaultdict(list)
                for p in pairs:
                    for s_, o_ in (("A", "B"), ("B", "A")):
                        key = f"{p['id']}|twohop{s_}|{pos}"
                        if excl(key, s_) or excl(key, o_):
                            continue
                        q[p["subject"]].append(sum(ek(HO[(key, s_, sd, L)], k) - ek(HO[(key, o_, sd, L)], k) for sd in (0, 1, 2)) / 3)
                qa = [x for v in q.values() for x in v]; qc = boot(q)
                md.append(f"| O-lens L{L}, unranked (random spans), k={k} | {len(qa)} | | | {sum(qa) / len(qa):+.3f} [{qc[0]:+.3f}, {qc[1]:+.3f}] | |")
            md.append(f"| text-only continuation, k={k} | {len(allv)} | {sum(nd) / len(nd):.3f} | {sum(na) / len(na):.3f} | {m:+.3f} "
                      f"[{ci[0]:+.3f}, {ci[1]:+.3f}] {{{min(sr):+.3f}, {max(sr):+.3f}}} | {m / ol['p1']:.0%} of {ol['p1']:+.3f} |")
            md.append(f"| O-lens k={k}, any of 5 layers | {ol['n']} | {ol['needed']:.3f} | {ol['assoc']:.3f} | {ol['p1']:+.3f} "
                      f"[{ol['p1_ci'][0]:+.3f}, {ol['p1_ci'][1]:+.3f}] | |")
    open(f"{R}/runs/o8/step0_twohop.md", "a").write("\n".join(md) + "\n"); print("\n".join(md))
else:
    base = json.load(open(f"{R}/.hf27/o8/base_bench.json")); G = base["groups"]
    sp = json.load(open(f"{R}/auto/split_27b.json")); where = {f"{t}|{n}": s for s in ("dev", "test") for t, n in sp[s]}
    gs = json.load(open(f"{R}/runs/o8/step0_bench.json"))["guessable"]
    H = {}
    for line in open(sys.argv[2] if len(sys.argv) > 2 else f"{R}/.hf27/o8/textonly_bench.jsonl"):
        r = json.loads(line); wf = [word_forms(s) for s in r["spans"]]
        for c, f in G[r["key"]].items():
            H[(r["key"], c, r["seed"])] = sum(names(s, f, w) for s, w in zip(r["spans"], wf))
    SUBS = {"pooled": list(where), "dev": [k for k in where if where[k] == "dev"], "test": [k for k in where if where[k] == "test"],
            "guessable": [k for k in where if gs[k]], "not guessable": [k for k in where if not gs[k]]}
    T = ("association", "multihop", "multilingual", "poetry", "typo")

    def sc(k, sd, keys):
        per = defaultdict(list)
        for key in keys:
            cs = G[key]; per[key.split("|")[0]].append(sum(ek(H[(key, c, sd)], k) for c in cs) / len(cs))
        pt = {t: sum(v) / len(v) for t, v in per.items()}; return sum(pt.values()) / len(pt), pt
    fm = lambda v: f"{100 * sum(v) / 3:.1f} [{100 * min(v):.1f}, {100 * max(v):.1f}]"  # noqa: E731
    md = ["\n## POST HOC control (added after the tables above were read): text-only reader on the benchmark\n",
          "Plain 27B base model continuing the prompt text cut at the bench readout position; 16 samples x <= 128 tokens, temperature 1, "
          "template ban, 3 seeds. No AR ranking: k=1 = expected hit of one random span, k=4 = of 4 random spans, k=16 = any. "
          "Compare with the O-lens rows of the main table (k spans ranked by AR; best over layers there, a single read here).\n",
          "| row | pooled | dev | test | guessable | not guessable | " + " | ".join(T) + " |", "|---|" + "---|" * 10]
    for k in (1, 4, 16):
        res = {s: [sc(k, sd, ks) for sd in (0, 1, 2)] for s, ks in SUBS.items()}
        md.append(f"| text-only continuation k={k} | " + " | ".join(fm([x[0] for x in res[s]]) for s in SUBS) + " | "
                  + " | ".join(fm([x[1][t] for x in res["pooled"]]) for t in T) + " |")
    open(f"{R}/runs/o8/step0_bench.md", "a").write("\n".join(md) + "\n"); print("\n".join(md))
