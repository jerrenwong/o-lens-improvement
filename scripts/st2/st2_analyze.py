"""hub (needs torch? no): python3 st2_analyze.py dev | test  -> markdown on stdout. 95% cluster bootstrap over subjects (2,000, seed 0)."""
import json, random, sys
R = "/workspace/o-lens-improvement"; D = json.load(open(f"{R}/.hf27/st2/{sys.argv[1]}.json")); M, res = D["rows"], D["res"]
KEYS = {(m["id"], m["side"]): m for m in M}


def boot(v, cl):
    """v list of floats, cl clusters -> mean, lo, hi"""
    g = {}
    for x, c in zip(v, cl): a = g.setdefault(c, [0.0, 0]); a[0] += x; a[1] += 1
    G = [g[k] for k in sorted(g)]; rng = random.Random(0); b = []
    for _ in range(2000):
        s = [G[int(rng.random() * len(G))] for _ in G]; b.append(sum(x[0] for x in s) / sum(x[1] for x in s))
    b.sort(); return sum(v) / len(v), b[50], b[1949]


def cell(rows, k): 
    r = [x for x in rows if k in x]
    if not r: return "-"
    m, lo, hi = boot([float(x[k]) for x in r], [KEYS[x["id"], x["side"]]["subject"] for x in r]); return f"{m:.3f} [{lo:.3f}, {hi:.3f}]"


def diff(A, B, k):
    b = {(x["id"], x["side"]): x for x in B if x["ok"] and k in x}; p = [(x, b[x["id"], x["side"]]) for x in A if x["ok"] and k in x and (x["id"], x["side"]) in b]
    if not p: return "-", 0
    m, lo, hi = boot([float(x[k]) - float(y[k]) for x, y in p], [KEYS[x["id"], x["side"]]["subject"] for x, _ in p]); return f"{m:+.3f} [{lo:+.3f}, {hi:+.3f}]", len(p)


let = lambda S: [x for x in S if KEYS[x["id"], x["side"]]["letter"]]  # noqa: E731
mean = lambda S, k: sum(float(x[k]) for x in S if k in x) / max(1, sum(k in x for x in S))  # noqa: E731
print(f"pairs {len(M) // 2}, prompts {len(M)}, letter prompts {sum(m['letter'] for m in M)}, subjects {len({m['subject'] for m in M})}, distinct decoys {len({m['dec_bridge'] for m in M if m['dec_bridge']})}, without decoy {sum(not m['dec_bridge'] for m in M)}")
if sys.argv[1] == "dev":
    for c in ("last", "quote"):
        b = res[f"{c}|base"]; print(f"\n**Context `{c}`** (n {len(b)}; unsteered: KEEP {mean(b, 'keep'):.3f}, FLIP {mean(b, 'flip'):.3f}; forced letter KEEP {mean(b, 'fkeep'):.3f}, FLIP {mean(b, 'fflip'):.3f})\n")
        print("| L | s | FLIP | KEEP | writes the target's name | forced letter: FLIP | forced letter: KEEP |\n|" + "---|" * 7); best = None
        for l in (16, 20, 24, 28):
            for s in (0.5, 1.0, 2.0, 4.0):
                S = res[f"{c}|{l}|{s}"]; r = [mean(S, k) for k in ("flip", "keep", "named", "fflip", "fkeep")]; print(f"| {l} | {s:g} | " + " | ".join(f"{x:.3f}" for x in r) + " |")
                if best is None or (r[0], -s) > best[0]: best = ((r[0], -s), l, s)
        print("\nchosen (highest FLIP, ties to smaller s):", best[1:], best[0][0])
    sys.exit()
ARM = ["SWAP", "DECOY", "RANDOM", "WORD", "WORDCAP", "SWAP_A"]
for c in ("last", "quote"):
    b = res[f"{c}|base"]; print(f"\n## Context `{c}` (unsteered: n {len(b)}, KEEP {mean(b, 'keep'):.3f}, FLIP {mean(b, 'flip'):.3f}; forced letter KEEP {mean(b, 'fkeep'):.3f})")
    for key in dict.fromkeys("|".join(k.split("|")[:3]) for k in res if k.startswith(c) and k.count("|") == 3):
        _, l, s = key.split("|"); T = {a: res[f"{key}|{a}"] for a in ARM}
        for nm, sel in (("all strict prompts", lambda S: S), ("letter prompts", let)) + ((("fact prompts", lambda S: [x for x in S if x not in let(S)]),) if c == "last" else ()):
            if c == "quote" and nm.startswith("all"): continue
            print(f"\n**L {l}, s {float(s):g}, {nm}**\n\n| arm | n | FLIP to target | KEEP own | writes target's name | goes to the pair's other answer | forced letter FLIP | forced letter KEEP | d log p target | d log p own |\n|" + "---|" * 10)
            for a in ARM:
                S = [x for x in sel(T[a]) if x["ok"]]
                if not S: continue
                print(f"| {a} | {len(S)} | {cell(S, 'flip')} | {cell(S, 'keep')} | {mean(S, 'named'):.3f} | {mean(S, 'oth'):.3f} | {cell(S, 'fflip')} | {cell(S, 'fkeep') } | " + (f"{mean(S, 'dlp_t'):+.2f} | {mean(S, 'dlp_o'):+.2f} |" if any('dlp_t' in x for x in S) else "- | - |"))
            print("\n| SWAP minus | n | FLIP | KEEP | forced letter FLIP |\n|" + "---|" * 5)
            for a in ARM[1:]:
                q = [diff(sel(T["SWAP"]), sel(T[a]), k) for k in ("flip", "keep", "fflip")]
                if q[0][1]: print(f"| {a} | {q[0][1]} | " + " | ".join(x[0] for x in q) + " |")
        md = lambda S, k: sorted(x[k] for x in S)[len(S) // 2]  # noqa: E731
        print(f"\nLens check after the edit, L {l} (median full-vocabulary rank, before -> after): " + "; ".join(f"{a}: target {md(T[a], 'rk_t_pre')} -> {md(T[a], 'rk_t_post')}, own {md(T[a], 'rk_o_pre')} -> {md(T[a], 'rk_o_post')}" for a in ARM))
    # examples: 10 letter prompts, first by a fixed shuffle
rng = random.Random(0); L = [m for m in M if m["letter"]]; ex = rng.sample(L, 10); print("\n## Examples")
for c in ("last", "quote"):
    ks = list(dict.fromkeys("|".join(k.split("|")[:3]) for k in res if k.startswith(c) and k.count("|") == 3)); key = ks[0]
    print(f"\n**`{c}`, L {key.split('|')[1]}, s {key.split('|')[2]}** (first line of the 6 tokens; target letter in brackets)\n\n| prompt | own | SWAP | DECOY | RANDOM | WORD | A-lens SWAP |\n|" + "---|" * 7)
    for m in ex:
        g = lambda a: next(x for x in res[f"{key}|{a}"] if (x["id"], x["side"]) == (m["id"], m["side"]))  # noqa: E731,B023
        h = lambda a, n=None: f"`{g(a)['text'].split(chr(10))[0].replace('|', '/')}` ({(g(a)['tname'] + ', ') if g(a)['ok'] else 'no decoy, '}{g(a)['tgt']})"  # noqa: E731,B023
        print(f"| {m['prompt'][6:]} | {m['own_bridge']}, {m['own']} | " + " | ".join(h(a) for a in ("SWAP", "DECOY", "RANDOM", "WORD", "SWAP_A")) + " |")
