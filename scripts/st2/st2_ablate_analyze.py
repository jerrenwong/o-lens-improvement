"""hub: python3 st2_ablate_analyze.py [test|dev] -> markdown. Same bootstrap as st2_analyze.py."""
import json, random, sys, os
which = sys.argv[1] if len(sys.argv) > 1 else "test"; R = "/workspace/o-lens-improvement"; D = json.load(open(f"{R}/.hf27/st2/ablate_{which}.json")); M, res = D["rows"], D["res"]
KEYS = {(m["id"], m["side"]): m for m in M}
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "st2_analyze.py")).read(); exec(src[src.index("def boot"):src.index("print(f\"pairs")])
fact = lambda S: [x for x in S if not KEYS[x["id"], x["side"]]["letter"]]; allp = lambda S: S  # noqa: E731
ARM = ["OWN", "OTHER", "DECOY", "RANDOM", "SAME"]; mean = lambda S, k: sum(float(x[k]) for x in S if k in x) / max(1, sum(k in x for x in S))  # noqa: E731
print(f"prompts {len(M)}, letter {sum(m['letter'] for m in M)}, distinct decoys {len({m['dec_bridge'] for m in M if m['dec_bridge']})}, distinct SAME bridges {len({m['same_bridge'] for m in M if m['same_bridge']})}")
print("mean cosine with OWN, layers 16/20/24/28: " + "; ".join(f"{a} " + " / ".join(f"{sum(m['cos'][a][i] for m in M) / len(M):.2f}" for i in range(4)) for a in ("OTHER", "DECOY", "RANDOM")) + "; SAME " + " / ".join(f"{sum(m['cos']['SAME'][i] for m in M if m['same_bridge']) / sum(bool(m['same_bridge']) for m in M):.2f}" for i in range(4)))
N = res["NONE"]
for pos in ("last", "span"):
    T = {a: res[f"{pos}|{a}"] for a in ARM}
    print(f"\n### P_{pos}\n\n| arm | KEEP, pooled | n | KEEP, letter | n | KEEP, fact | n | gives the pair's other answer | change of log p, own letter | own bridge in top 10, layer 28 | share of h removed, 16/20/24/28 |\n|" + "---|" * 11)
    for a in ["NONE"] + ARM:
        S = [x for x in (N if a == "NONE" else T[a]) if x["ok"]]; L_, F_ = let(S), fact(S)
        print(f"| {'not ablated' if a == 'NONE' else a} | {cell(S, 'keep')} | {len(S)} | {cell(L_, 'keep')} | {len(L_)} | {cell(F_, 'keep')} | {len(F_)} | {mean(S, 'flip'):.3f} | {cell(L_, 'dlp') if a != 'NONE' else '0'} | {sum(x['rk'] <= 10 for x in S) / len(S):.3f} | " + ("- |" if a == "NONE" else " / ".join(f"{sum(x['rem'][i] for x in S) / len(S):.3f}" for i in range(4)) + " |"))
    print("\n| minus OWN | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |\n|" + "---|" * 5)
    for a in ARM[1:]:
        q = [diff(f(T[a]), f(T["OWN"]), k) for f, k in ((allp, "keep"), (let, "keep"), (fact, "keep"), (let, "dlp"))]; print(f"| {a} | " + " | ".join(f"{x[0]} (n {x[1]})" if x[1] else "-" for x in q) + " |")
print("\n### Post hoc splits (P_span)\n\n| prompts | n | OWN | OTHER | DECOY | RANDOM |\n|" + "---|" * 6)
inlens = {(x["id"], x["side"]) for x in N if x["rk"] <= 10}
for nm, f in (("own bridge in the lens's top 10 unablated (layer 28, last token)", lambda x: (x["id"], x["side"]) in inlens), ("not in the top 10", lambda x: (x["id"], x["side"]) not in inlens),
              ("cosine OWN-OTHER at layer 20 below the median", lambda x: KEYS[x["id"], x["side"]]["cos"]["OTHER"][1] < med), ("at or above the median", lambda x: KEYS[x["id"], x["side"]]["cos"]["OTHER"][1] >= med)):
    med = sorted(m["cos"]["OTHER"][1] for m in M)[len(M) // 2]; c = [cell([x for x in res[f"span|{a}"] if x["ok"] and f(x)], "keep") for a in ("OWN", "OTHER", "DECOY", "RANDOM")]; print(f"| {nm} | {sum(map(f, N))} | " + " | ".join(c) + " |")
print("\n### Examples (P_span; first line of the 6 tokens)\n\n| prompt | needed, answer | not ablated | OWN | OTHER | DECOY | RANDOM |\n|" + "---|" * 7)
for m in random.Random(0).sample(M, 8):
    g = lambda k: "`" + next(x for x in res[k] if (x["id"], x["side"]) == (m["id"], m["side"]))["text"].split("\n")[0] + "`"  # noqa: E731,B023
    print(f"| {m['prompt'][6:]} | {m['own_bridge']}, {m['own']} | {g('NONE')} | {g('span|OWN')} | {g('span|OTHER')} ({m['oth_bridge']}) | {g('span|DECOY')} ({m['dec_bridge']}) | {g('span|RANDOM')} |")
