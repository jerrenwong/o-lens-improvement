"""hub: python3 st2_ablate2_analyze.py half2 | v2 | check -> markdown tables"""
import json, random, sys, os
which = sys.argv[1]; R = "/workspace/o-lens-improvement"; D = json.load(open(f"{R}/.hf27/st2/ablate2_{which}.json")); M, res = D["rows"], D["res"]; KEYS = {(m["id"], m["side"]): m for m in M}
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "st2_analyze.py")).read(); exec(src[src.index("def boot"):src.index("print(f\"pairs")])
sym = lambda x: "symbol" in KEYS[x["id"], x["side"]]["rel"]; isl = lambda x: KEYS[x["id"], x["side"]]["letter"]  # noqa: E731
SUB = [("pooled", lambda x: True), ("letter", isl), ("fact", lambda x: not isl(x))] if which != "v2" else [("not symbols", lambda x: not sym(x)), ("chemical symbols", sym)]
SUB = [(n, f) for n, f in SUB if any(map(f, res["NONE"]))]
NAME = {"jpp": "J++", "jlens": "J-lens", "A": "A-lens", "logit": "LOGIT", "jpp+A": "J++ + A", "random": "plain random"}
mean = lambda S, k: sum(float(x[k]) for x in S if k in x) / max(1, sum(k in x for x in S))  # noqa: E731
rem = lambda S: " / ".join(f"{100 * sum(x['rem'][i] for x in S) / len(S):.3f}" for i in range(4))  # noqa: E731


def table(keys, first):
    print(f"\n| {first} | arm | " + " | ".join(f"KEEP, {n} (n {sum(map(f, res['NONE']))})" for n, f in SUB) + " | change of log p, own letter | pair's other answer | % of h^2 removed, 16/20/24/28 |\n|" + "---|" * (len(SUB) + 5))
    for k, nm, a in keys:
        S = res[k]; print(f"| {nm} | {a} | " + " | ".join(cell([x for x in S if f(x)], "keep") for _, f in SUB) + f" | {cell(S, 'dlp')} | {mean(S, 'flip'):.3f} | {'-' if k == 'NONE' else rem(S)} |")


def contrast(rows, first):
    """rows: name, list of (sign, key): signed sum per prompt"""
    print(f"\n| {first} | " + " | ".join(f"KEEP, {n}" for n, _ in SUB) + " | change of log p, own letter |\n|" + "---|" * (len(SUB) + 2))
    for nm, terms in rows:
        c = []
        for f, k in [(f, "keep") for _, f in SUB] + [(isl, "dlp")]:
            I = [i for i, x in enumerate(res["NONE"]) if f(x) and k in x]
            if not I: c.append("-"); continue
            m, lo, hi = boot([sum(s * float(res[q][i][k]) for s, q in terms) for i in I], [KEYS[res["NONE"][i]["id"], res["NONE"][i]["side"]]["subject"] for i in I]); c.append(f"{m:+.3f} [{lo:+.3f}, {hi:+.3f}]")
        print(f"| {nm} | " + " | ".join(c) + " |")


print(f"prompts {len(M)}, subjects {len({m['subject'] for m in M})}")
LN = [k for k in ("jpp", "jlens", "A", "logit", "jpp+A") if f"span|{k}|OWN" in res]
print("\n### A tables"); table([("NONE", "-", "not ablated"), ("span|random|RANDOM", "plain random", "RANDOM")] + [(f"span|{k}|{a}", NAME[k], a) for k in LN for a in ("OWN", "OTHER", "RANDOM")], "lens")
contrast([(f"{NAME[k]}: {a} - OWN", [(1, f"span|{k}|{a}"), (-1, f"span|{k}|OWN")]) for k in LN for a in ("OTHER", "RANDOM")], "within a lens")
if len(LN) > 1:
    contrast([(f"{NAME[k]} - J++, KEEP(OWN)", [(1, f"span|{k}|OWN"), (-1, "span|jpp|OWN")]) for k in LN[1:]] + [(f"J++ - {NAME[k]}, (OTHER - OWN)", [(1, "span|jpp|OTHER"), (-1, "span|jpp|OWN"), (-1, f"span|{k}|OTHER"), (1, f"span|{k}|OWN")]) for k in LN[1:]], "between lenses")
print("\ncosine with the J++ OWN direction, layers 16/20/24/28:", {NAME[k]: v for k, v in D["cos_jpp"].items()}); print("cosine OWN-OTHER within a lens:", {NAME[k]: v for k, v in D["cos_other"].items()})
if "desc|jpp|OWN" in res:
    PS = [("desc", "P_desc"), ("mid", "P_mid"), ("prompt", "P_prompt = P_desc + P_mid (extra)"), ("gen", "P_gen"), ("span", "P_span, all layers")] + [(f"span@{l}", f"P_span, layer {l} alone") for l in (16, 20, 24, 28)]
    print("\n### B tables"); table([(f"{p}|jpp|{a}", n, a) for p, n in PS for a in ("OWN", "OTHER")], "where"); contrast([(n, [(1, f"{p}|jpp|OTHER"), (-1, f"{p}|jpp|OWN")]) for p, n in PS], "OTHER - OWN")
if which == "v2":
    print("\n### all prompts\n\n| prompt | needed, answer | not ablated | OWN | OTHER | RANDOM |\n|" + "---|" * 6)
    for i, m in enumerate(M):
        g = lambda k: "`" + res[k][i]["text"].split("\n")[0] + "`" + ("" if res[k][i]["keep"] else " (x)")  # noqa: E731,B023
        print(f"| {m['prompt'][6:]} | {m['own_bridge']}, {m['own']} | {g('NONE')} | {g('span|jpp|OWN')} | {g('span|jpp|OTHER')} ({m['oth_bridge']}) | {g('span|jpp|RANDOM')} |")
