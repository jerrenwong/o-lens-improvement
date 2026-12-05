"""lam_: analysis for runs/mp1/lambda_rule.md (stdlib only).
  python3 scripts/mp1/lam_analyze.py pair <tag> <slug_a> <slug_b>   # a minus b: summary (weighted) + item-level bootstrap
  python3 scripts/mp1/lam_analyze.py desc <tag> <slug> ...          # weighted dev p@10/p@1, v1, v2 per slug
  python3 scripts/mp1/lam_analyze.py stab <fit json> [n=500]        # bootstrap fit-split prompts, count chosen lam
Item-level bootstrap = mp1_table.boot (same code path: bench-dev items of the qual dump, best-layer hit, unweighted
mean over items, 2000 resamples, seed 0). Weighted = evaluator summary.json (task-macro, item-weighted pass@k)."""
import json
import random
import sys

sys.path.insert(0, "/workspace/o-lens-improvement/scripts/mp1")
import mp1_table as T  # noqa: E402

P2 = json.load(open(f"{T.R}/probes/probes_v2.json"))
P2 = {p["id"]: p for p in (P2["probes"] if isinstance(P2, dict) else P2)}


def pair(tag, a, b):
    sa, sb = T.d2_table.stats(tag, a, P2), T.d2_table.stats(tag, b, P2)
    da, va = T.items(tag, a)
    db, vb = T.items(tag, b)
    ids = sorted(set(da) & set(db))
    unw = lambda d, k: 100 * sum(bool(T.Q.hit(d[i], k)) for i in ids) / len(ids)
    h10, h1 = T.boot(da, db, 10), T.boot(da, db, 1)
    com = set(va) & set(vb)
    v1p, v1m = sum(bool(va[i] and not vb[i]) for i in com), sum(bool(vb[i] and not va[i]) for i in com)
    Ha, Hb = sa["H"], sb["H"]
    c2 = set(Ha) & set(Hb)
    v2p, v2m = sum(bool(Ha[i] and not Hb[i]) for i in c2), sum(bool(Hb[i] and not Ha[i]) for i in c2)
    print(json.dumps(dict(tag=tag, a=a, b=b, n_dev_items=len(ids),
        weighted=dict(a=(100 * sa["p10"], 100 * sa["p1"]), b=(100 * sb["p10"], 100 * sb["p1"]),
                      diff=(100 * (sa["p10"] - sb["p10"]), 100 * (sa["p1"] - sb["p1"]))),
        item=dict(a=(unw(da, 10), unw(da, 1)), b=(unw(db, 10), unw(db, 1)), hit10=h10, hit1=h1),
        v1=dict(a=sa["v1"], b=sb["v1"], n=sa["v1_n"], n_b=sb["v1_n"], plus=v1p, minus=v1m),
        v2=dict(a=sa["v2"], b=sb["v2"], n=sa["v2_n"], plus=v2p, minus=v2m))))


def desc(tag, slugs):
    for s in slugs:
        x = T.d2_table.stats(tag, s, P2)
        print(json.dumps(dict(tag=tag, slug=s, p10=100 * x.get("p10", float("nan")), p1=100 * x.get("p1", float("nan")),
                              v1=x.get("v1"), v1_n=x.get("v1_n"), v2=x.get("v2"), v2_n=x.get("v2_n"))))


def stab(path, n=500):
    d = json.load(open(path))
    grid, slugs = d["grid"], d["slugs"]
    P = [p for p in range(len(slugs)) if d["f10"][str(grid[0])][p] is not None]

    def score(sample, w):
        per10, per1 = {}, {}
        for p in sample:
            per10.setdefault(slugs[p], []).append(d["f10"][str(w)][p]); per1.setdefault(slugs[p], []).append(d["f1"][str(w)][p])
        m = lambda D: sum(sum(v) / len(v) for v in D.values()) / len(D)
        return m(per10) + m(per1)

    def choose(sample):  # fm27_lib.choose: max round(p1+p10, 6), ties -> earlier (smaller) lam
        sc = [round(score(sample, w), 6) for w in grid]
        return grid[max(range(len(grid)), key=lambda i: (sc[i], -i))]
    full = choose(P)
    rng = random.Random(0)
    cnt = {w: 0 for w in grid}
    for _ in range(n):
        cnt[choose([rng.choice(P) for _ in P])] += 1
    print(json.dumps(dict(path=path, n_prompts=len(P), n_tasks=len(set(slugs[p] for p in P)), chosen_full=full,
                          chosen_logged=d["chosen"], summary=d["summary"], counts=cnt, resamples=n)))


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pair":
        pair(*sys.argv[2:5])
    elif c == "desc":
        desc(sys.argv[2], sys.argv[3:])
    else:
        stab(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 500)
