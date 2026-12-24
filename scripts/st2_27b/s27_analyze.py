"""hub: python3 s27_analyze.py -> markdown tables on stdout. Bootstrap = st2_analyze.boot (clusters = subjects, 2,000, seed 0)."""
import json, os, random
R = "/workspace/o-lens-improvement"; src = open(f"{R}/scripts/st2/st2_analyze.py").read(); exec(src[src.index("def boot"):src.index("def cell")])
AR = ("OWN", "OTHER", "DECOY"); NM = {"jpp": "J++", "logit": "LOGIT"}; mean = lambda v: sum(v) / max(1, len(v))  # noqa: E731
for F, title in (("v2", "Main set, 3-shot prompts (v2)"), ("v1", "Second set, \"Fact: \" prompts (v1), descriptive")):
    f = f"{R}/.hf27/st2_27b/ablate_{F}.json"
    if not os.path.exists(f): continue
    D = json.load(open(f)); M, res = D["rows"], D["res"]; n = len(M); I_ = {"pooled": range(n), "letter": [i for i in range(n) if M[i]["letter"]], "fact": [i for i in range(n) if not M[i]["letter"]]}
    P = {p["id"]: p for p in json.load(open(f"{R}/probes/twohop_pairs_v3_27b{'' if F == 'v2' else '_v1fmt'}.json"))}
    pre = lambda m: P[m["id"]]["prompts"]["pre_twohop"].lower()  # noqa: E731
    print(f"\n## {title}\n\npairs {n // 2}, prompts {n} (letter {len(I_['letter'])}, fact {len(I_['fact'])}), subjects {len({m['subject'] for m in M})}, with decoy {sum(bool(m['dec_bridge']) for m in M)}, distinct decoys {len({m['dec_bridge'] for m in M if m['dec_bridge']})}, decoy name in the solved lines {sum(bool(m['dec_bridge']) and m['dec_bridge'].lower() in pre(m) for m in M)}; tokens in P_span {min(m['ntok_span'] for m in M)}-{max(m['ntok_span'] for m in M)}")
    import collections; print("second hops:", dict(collections.Counter(m["rel"] for m in M)))

    def iv(terms, k, idx, sign=False):
        idx = [i for i in idx if all(res[q][i]["ok"] and k in res[q][i] for _, q in terms)]
        if not idx: return "-", 0
        m, lo, hi = boot([sum(s * float(res[q][i][k]) for s, q in terms) for i in idx], [M[i]["subject"] for i in idx]); s = "+" if sign else ""; return f"{m:{s}.3f} [{lo:{s}.3f}, {hi:{s}.3f}]", len(idx)
    for pos in ("span", "last"):
        print(f"\n### P_{pos}, {F}\n\n| lens | arm | KEEP, pooled | n | KEEP, letter | n | KEEP, fact | n | pair's other answer | change of log p, own letter | share of h removed, 32/40/48/56 |\n|" + "---|" * 11)
        for lab, a, q in [("-", "not ablated", "NONE"), ("-", "RANDOM", f"{pos}|rand|RANDOM")] + [(NM[k], a, f"{pos}|{k}|{a}") for k in NM for a in AR]:
            c = [x for g in I_ for x in iv([(1, q)], "keep", I_[g])]; S = [x for x in res[q] if x["ok"]]
            print(f"| {lab} | {a} | " + " | ".join(map(str, c)) + f" | {mean([x['flip'] for x in S]):.3f} | " + ("0 | - |" if q == "NONE" else f"{iv([(1, q)], 'dlp', I_['letter'])[0]} | " + " / ".join(f"{mean([x['rem'][j] for x in S]):.3f}" for j in range(4)) + " |"))
        print("\n| contrast | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |\n|" + "---|" * 5); q = lambda k, a: f"{pos}|rand|RANDOM" if a == "RANDOM" else f"{pos}|{k}|{a}"  # noqa: E731
        Cs = [(f"{NM[k]}: {a} - OWN", [(1, q(k, a)), (-1, q(k, "OWN"))]) for k in NM for a in ("OTHER", "DECOY", "RANDOM")] + [("LOGIT - J++, KEEP(OWN)", [(1, q("logit", "OWN")), (-1, q("jpp", "OWN"))]), ("J++ - LOGIT, (OTHER - OWN)", [(1, q("jpp", "OTHER")), (-1, q("jpp", "OWN")), (-1, q("logit", "OTHER")), (1, q("logit", "OWN"))])]
        for nm, t in Cs: print(f"| {nm} | " + " | ".join([iv(t, "keep", I_[g], True)[0] for g in I_] + [iv(t, "dlp", I_["letter"], True)[0]]) + " |")
    print("\nmean cosines, layers 32/40/48/56:", {k: [round(mean([m["cos"][k][j] for m in M if m["dec_bridge"] or "DECOY" not in k]), 3) for j in range(4)] for k in M[0]["cos"]})
    S = res["span|jpp|OWN"]; w = collections.Counter(S[i]["text"].strip(" '\"").split("\n")[0][:2].strip(" .'") for i in I_["letter"] if not S[i]["keep"]); print("wrong first characters, letter prompts, J++ OWN, P_span:", w.most_common(12), "of", sum(w.values()), "| names a pair's other letter:", sum(S[i]["flip"] for i in I_["letter"]), "| other answer, fact:", sum(S[i]["flip"] for i in I_["fact"]), "| both", sum(S[i]["flip"] and S[i]["keep"] for i in range(n)))
    for lens in NM:
        both = [i for i in range(n)]; t = [res[f"span|{lens}|OWN"][i]["keep"] for i in both]; ln = sorted(M[i]["ntok_span"] for i in both)[n // 2]
        print(lens, "OWN KEEP by family:", {f_: (round(mean([t[i] for i in both if M[i]["family"] == f_]), 3), sum(M[i]["family"] == f_ for i in both)) for f_ in sorted({m["family"] for m in M})})
    print(f"\n### 8 examples, {F} (P_span, first line)\n\n| prompt | needed, answer | not ablated | J++ OWN | J++ OTHER | J++ DECOY | RANDOM | LOGIT OWN | LOGIT OTHER |\n|" + "---|" * 9)
    for i in random.Random(0).sample(range(n), 8):
        m = M[i]; g = lambda k: "`" + res[k][i]["text"].split("\n")[0] + "`" + ("" if res[k][i]["keep"] else " (x)")  # noqa: E731,B023
        print(f"| {m['prompt']} | {m['own_bridge']}, {m['own']} | {g('NONE')} | {g('span|jpp|OWN')} | {g('span|jpp|OTHER')} ({m['oth_bridge']}) | {g('span|jpp|DECOY')} ({m['dec_bridge']}) | {g('span|rand|RANDOM')} | {g('span|logit|OWN')} | {g('span|logit|OTHER')} |")
    if F == "v1":
        N9 = {}
        for fn, k in (("ablate_test", "span|{}"), ("ablate2_half2", "span|jpp|{}")):
            d = json.load(open(f"{R}/.hf27/st2/{fn}.json"))
            for i, m in enumerate(d["rows"]): N9[m["id"], m["side"]] = dict(NONE=d["res"]["NONE"][i]["keep"], **{a: d["res"][k.format(a)][i]["keep"] for a in ("OWN", "OTHER")})
        idx = [i for i in range(n) if (M[i]["id"], M[i]["side"]) in N9]; print(f"\n### Same prompts, same format, both models (J++, P_span): {len(idx)} prompts, letter {sum(M[i]['letter'] for i in idx)}\n\n| model | not ablated | OWN | OTHER | OTHER - OWN |\n|---|---|---|---|---|")
        cl = [M[i]["subject"] for i in idx]; fm = lambda v, s="": "{:{s}.3f} [{:{s}.3f}, {:{s}.3f}]".format(*boot(v, cl), s=s)  # noqa: E731
        k9 = {a: [float(N9[M[i]["id"], M[i]["side"]][a]) for i in idx] for a in ("NONE", "OWN", "OTHER")}; k27 = {a: [float(res[q][i]["keep"]) for i in idx] for a, q in (("NONE", "NONE"), ("OWN", "span|jpp|OWN"), ("OTHER", "span|jpp|OTHER"))}
        for nm, k in (("9B", k9), ("27B", k27)): print(f"| {nm} | {fm(k['NONE'])} | {fm(k['OWN'])} | {fm(k['OTHER'])} | {fm([x - y for x, y in zip(k['OTHER'], k['OWN'])], '+')} |")
        print("27B minus 9B:", "OWN", fm([x - y for x, y in zip(k27["OWN"], k9["OWN"])], "+"), "| OTHER - OWN", fm([a - b - c + d for a, b, c, d in zip(k27["OTHER"], k27["OWN"], k9["OTHER"], k9["OWN"])], "+"))
