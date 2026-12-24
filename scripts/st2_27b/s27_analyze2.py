"""hub: python3 s27_analyze2.py [_check] -> markdown tables of part 2. Bootstrap = st2_analyze.boot."""
import collections, json, random, sys
R = "/workspace/o-lens-improvement"; src = open(f"{R}/scripts/st2/st2_analyze.py").read(); exec(src[src.index("def boot"):src.index("def cell")])
D = json.load(open(f"{R}/.hf27/st2_27b/ablate2{sys.argv[1] if len(sys.argv) > 1 else ''}.json")); M, res = D["rows"], D["res"]; n = len(M); mean = lambda v: sum(v) / max(1, len(v))  # noqa: E731
P = {p["id"]: p for p in json.load(open(f"{R}/probes/twohop_pairs_v3_27b.json"))}; I_ = {"pooled": list(range(n)), "symbol": [i for i in range(n) if not M[i]["letter"]], "letter": [i for i in range(n) if M[i]["letter"]]}
A = [("not ablated", "NONE")] + [(a, "span|" + b) for a, b in (("RANDOM", "rand|RANDOM"), ("J++ OWN", "jpp|OWN"), ("J++ OTHER", "jpp|OTHER"), ("J++ DECOY", "jpp|DECOY"), ("J++ WORD", "jpp|WORD"), ("LOGIT OWN", "logit|OWN"), ("LOGIT OTHER", "logit|OTHER"))]; Q = dict(A)
ps = sorted(m["pool"] for m in M); dn = collections.Counter(m["dec_bridge"] for m in M if m["dec_bridge"])
print(f"prompts {n}, subjects {len({m['subject'] for m in M})}, families {dict(collections.Counter(m['family'] for m in M))}, second hops {dict(collections.Counter(m['rel'] for m in M))}")
print(f"decoy: with {sum(dn.values())}, distinct {len(dn)} (symbol {len({M[i]['dec_bridge'] for i in I_['symbol']} - {None})}, letter {len({M[i]['dec_bridge'] for i in I_['letter']} - {None})}), most used {dn.most_common(4)}, pool median {ps[n // 2]}, in the solved lines {sum(bool(m['dec_bridge']) and m['dec_bridge'].lower() in P[m['id']]['prompts']['pre_twohop'].lower() for m in M)}; WORDS used {len({m['word'] for m in M})}; tokens {min(m['ntok_span'] for m in M)}-{max(m['ntok_span'] for m in M)}")


def iv(terms, k, idx, sign=False):
    idx = [i for i in idx if all(res[q][i]["ok"] and k in res[q][i] for _, q in terms)]
    if not idx: return "-", 0
    m, lo, hi = boot([sum(s * float(res[q][i][k]) for s, q in terms) for i in idx], [M[i]["subject"] for i in idx]); s = "+" if sign else ""; return f"{m:{s}.3f} [{lo:{s}.3f}, {hi:{s}.3f}]", len(idx)


print("\n### KEEP\n\n| arm | pooled | n | symbol | n | letter | n | pair's other answer: symbol / letter | change of log p, own letter |\n|" + "---|" * 9)
for a, q in A: print(f"| {a} | " + " | ".join(str(x) for g in I_ for x in iv([(1, q)], "keep", I_[g])) + " | " + " / ".join(f"{mean([res[q][i]['flip'] for i in I_[g] if res[q][i]['ok']]):.3f}" for g in ("symbol", "letter")) + f" | {iv([(1, q)], 'dlp', I_['letter'])[0] if q != 'NONE' else 0} |")
print("\n### Contrasts\n\n| contrast | pooled | symbol | letter | change of log p, own letter |\n|" + "---|" * 5)
for nm, t in [(f"{a} - J++ OWN", [(1, Q[a]), (-1, Q["J++ OWN"])]) for a in ("J++ OTHER", "J++ WORD", "J++ DECOY", "RANDOM", "LOGIT OWN")] + [("LOGIT OTHER - LOGIT OWN", [(1, Q["LOGIT OTHER"]), (-1, Q["LOGIT OWN"])]), ("J++ minus LOGIT, (OTHER - OWN)", [(1, Q["J++ OTHER"]), (-1, Q["J++ OWN"]), (-1, Q["LOGIT OTHER"]), (1, Q["LOGIT OWN"])])]:
    print(f"| {nm} | " + " | ".join([iv(t, "keep", I_[g], True)[0] for g in I_] + [iv(t, "dlp", I_["letter"], True)[0]]) + " |")
print("\n### % of |h|^2 removed (mean over the edited prompt tokens)\n\n| arm | layer 32 | 40 | 48 | 56 | sum | sum, symbol | sum, letter |\n|" + "---|" * 8)
for a, q in A[1:]:
    r = lambda idx: [100 * mean([res[q][i]["rem"][j] for i in idx if res[q][i]["ok"]]) for j in range(4)]  # noqa: E731,B023
    print(f"| {a} | " + " | ".join(f"{x:.3f}" for x in r(I_["pooled"])) + f" | {sum(r(I_['pooled'])):.3f} | {sum(r(I_['symbol'])):.3f} | {sum(r(I_['letter'])):.3f} |")
print("\ncosines with OWN:", {k: [round(mean([m["cos"][k][j] for m in M if m["dec_bridge"] or "DECOY" not in k]), 3) for j in range(4)] for k in M[0]["cos"]})
print("J++ OWN / OTHER / WORD KEEP by family:", {f: [round(mean([res[Q[a]][i]["keep"] for i in range(n) if M[i]["family"] == f]), 3) for a in ("J++ OWN", "J++ OTHER", "J++ WORD")] for f in sorted({m["family"] for m in M})})
S = res[Q["J++ OWN"]]; print("wrong, J++ OWN, symbol:", sum(not S[i]["keep"] for i in I_["symbol"]), "other answer", sum(S[i]["flip"] for i in I_["symbol"]), collections.Counter(S[i]["text"].split("\n")[0].strip(" .") for i in I_["symbol"] if not S[i]["keep"]).most_common(8), "| letter:", sum(not S[i]["keep"] for i in I_["letter"]), "other", sum(S[i]["flip"] for i in I_["letter"]))
print("\n### Examples\n\n| prompt | needed, answer | not ablated | J++ OWN | J++ OTHER | J++ DECOY | J++ WORD | RANDOM | LOGIT OWN | LOGIT OTHER |\n|" + "---|" * 10)
for i in random.Random(0).sample(I_["symbol"], min(6, len(I_["symbol"]))):
    m = M[i]; g = lambda a: "`" + res[Q[a]][i]["text"].split("\n")[0] + "`" + ("" if res[Q[a]][i]["keep"] else " (x)")  # noqa: E731,B023
    print(f"| {m['prompt']} | {m['own_bridge']}, {m['own']} | {g('not ablated')} | {g('J++ OWN')} | {g('J++ OTHER')} ({m['oth_bridge']}) | {g('J++ DECOY') if m['dec_bridge'] else '-'} ({m['dec_bridge']}) | {g('J++ WORD')} ({m['word']}) | {g('RANDOM')} | {g('LOGIT OWN')} | {g('LOGIT OTHER')} |")
