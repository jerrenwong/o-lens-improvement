"""o8b side job E (hub, numpy): guessable / not-guessable re-cut of existing 9B runs (full filter f4, held-out 309 items).
Guesser: .hf27/o8b/guess_9b.json (o8 wording and parsing). Metric = auto/evaluate.py pass@k (best rank over layers per
(item, concept); item = share; task mean; macro). Bootstrap = r2_boot scheme (within task, 5,000, default_rng(0)).
-> runs/x1/guessable_split_9b.md"""
import csv, json, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names
R = "/workspace/o-lens-improvement"
TASKS = ("association", "multihop", "multilingual", "poetry", "typo")
RUNS = [("logit lens", "x1_9b_ref_logit"), ("released J++", "x1_9b_ref_jpp"),
        ("J++ 8 experts own horizon (next_all, 256)", "x1_9b_jpp_experts__next_all__n256"),
        ("J++ 8 experts one target (next_end, 256)", "x1_9b_jpp_experts__next_end__n256"),
        ("J++ single one target (next_end, 256)", "x1_9b_jpp_single__next_end__n256"),
        ("AJ++ single (asked, 256)", "x1_9b_jpp_single__asked__n256"), ("AJ++ 8 experts (asked, 256)", "x1_9b_jpp_experts__asked__n256"),
        ("label control 'Next word:' 8 experts (256)", "x1_9b_jpp_experts__asked_nextword__n256"),
        ("label control 'Reply:' 8 experts (256)", "x1_9b_jpp_experts__asked_reply__n256"),
        ("trained A-lens (map asked all, CE)", "x1_9b_map__asked__nall__ce"), ("trained A-lens, last-token inputs", "x1_9b_map__asked__nall__ce_last"),
        ("old 98k A-lens (w9)", "x1_9b_ref_alens98k"), ("tuned lens (identity start, all)", "x1_9b_map__next_same__nall__ident"),
        ("passage-words map (T7)", "t7_9b_map__prefwords__nall__ce"), ("J++ + A-lens constant (T7)", "t7_9b_t7_jpp_plus_aconst")]
gj = json.load(open(f"{R}/.hf27/o8b/guess_9b.json")); G = gj["groups"]
sp = json.load(open(f"{R}/auto/split_9b.json")); where = {f"{t}|{n}": s for s in ("dev", "test") for t, n in sp[s]}
keys = sorted(where)
gc = {}
for k in keys:
    parts = [p.strip() for p in gj["items"][k]["guess"].replace("\n", ",").split(",") if p.strip()][:3]
    gc[k] = {c: any(names(p, f) for p in parts) for c, f in G[k].items()}
gbl = {k: any(gc[k].values()) for k in keys}


def load(run):
    best = {}
    for r in csv.DictReader(open(f"{R}/auto/runs/{run}_f4_heldout/readout_filtered.csv")):
        key = (f"{r['eval']}|{r['item']}", r["intermediate"]); best[key] = min(best.get(key, 10 ** 9), int(r["rank"]))
    return best


def items(best, kk):
    out = {}
    for k in keys:
        cs = [c for (kk2, c) in best if kk2 == k] if best is not None else None
        out[k] = np.mean([best[(k, c)] <= kk for c in cs]) if cs else None
    return out


SC = {}
for nm, run in RUNS:
    b = load(run)
    byk = defaultdict(list)
    for (k, c), v in b.items(): byk[k].append(v)
    for kk in (10, 1):
        SC[(nm, kk)] = {k: np.mean([v <= kk for v in byk[k]]) for k in keys}
    summ = json.load(open(f"{R}/auto/runs/{run}_f4_heldout/summary.json"))
    chk = np.mean([np.mean([SC[(nm, 10)][k] for k in keys if k.split("|")[0] == t]) for t in TASKS])
    assert abs(chk - summ["pass10"]) < 1e-9, (run, chk, summ["pass10"])
for kk in (10, 1):
    SC[("prompt-only guesser (3 guesses)", kk)] = {k: np.mean(list(gc[k].values())) for k in keys}
SUBS = {"all": keys, "guessable": [k for k in keys if gbl[k]], "not guessable": [k for k in keys if not gbl[k]]}
SUBS["not guess., assoc+multiling"] = [k for k in SUBS["not guessable"] if k.split("|")[0] in ("association", "multilingual")]
task = lambda k: k.split("|")[0]  # noqa: E731


def macro(sc, ks):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(sc[k])
    return 100 * np.mean([np.mean(v) for v in per.values()]), {t: 100 * np.mean(v) for t, v in per.items()}


def boot(a, b, ks, n=5000):
    per = defaultdict(list)
    for k in ks: per[task(k)].append(a[k] - b[k])
    per = {t: np.array(v) for t, v in per.items()}; rng = np.random.default_rng(0)
    bs = [np.mean([v[rng.integers(0, len(v), len(v))].mean() for v in per.values()]) for _ in range(n)]
    return 100 * np.mean([v.mean() for v in per.values()]), 100 * np.percentile(bs, 2.5), 100 * np.percentile(bs, 97.5)


rows = [nm for nm, _ in RUNS] + ["prompt-only guesser (3 guesses)"]
md = ["# 9B benchmark split by 'guessable from the prompt alone' (held-out 309 items, full filter f4)\n",
      "Guesser: Qwen/Qwen3.5-9B, chat turn, thinking off, greedy, 32 tokens, exact wording and parsing of runs/o8/SPEC.md "
      "(scripts/o8b/o8b_guess9b.py, CPU). Item guessable = at least one accepted concept among the 3 guesses (o8 naming rule). "
      "Lens numbers re-cut from existing run folders (no new runs); 'all' equals each run's summary.json (asserted). Cells top-10 / top-1, %.\n"]
cnt = defaultdict(lambda: [0, 0])
for k in keys: cnt[task(k)][0] += gbl[k]; cnt[task(k)][1] += 1
md.append("Guessable items: " + ", ".join(f"{t} {a}/{b}" for t, (a, b) in sorted(cnt.items())) + f"; total {sum(gbl.values())}/{len(keys)} "
          f"(dev {sum(gbl[k] for k in keys if where[k] == 'dev')}/156, test {sum(gbl[k] for k in keys if where[k] == 'test')}/153). "
          "Note the not-guessable column averages only the tasks that have not-guessable items.\n")
md += ["\n## Main table (macro over tasks)\n", "| lens | " + " | ".join(SUBS) + " |", "|---|" + "---|" * len(SUBS)]
ORD = {}
for nm in rows:
    cells = []
    for s, ks in SUBS.items():
        a10, b1 = macro(SC[(nm, 10)], ks)[0], macro(SC[(nm, 1)], ks)[0]; cells.append(f"{a10:.1f} / {b1:.1f}"); ORD[(nm, s)] = a10
    md.append(f"| {nm} | " + " | ".join(cells) + " |")
for s in ("all", "guessable", "not guessable"):
    md += [f"\n## Per task, {s} (top-10 / top-1; n items per task in header)\n"]
    n = {t: sum(task(k) == t for k in SUBS[s]) for t in TASKS}
    md += ["| lens | " + " | ".join(f"{t} (n={n[t]})" for t in TASKS) + " |", "|---|" + "---|" * 5]
    for nm in rows:
        p10, p1 = macro(SC[(nm, 10)], SUBS[s])[1], macro(SC[(nm, 1)], SUBS[s])[1]
        md.append(f"| {nm} | " + " | ".join(f"{p10[t]:.1f} / {p1[t]:.1f}" if t in p10 else "-" for t in TASKS) + " |")
md += ["\n## Paired contrasts (within-task bootstrap, 5,000 draws; pooled and test half)\n",
       "| contrast | k | " + " | ".join(f"{s} pooled | {s} test" for s in ("all", "guessable", "not guessable")) + " | not guess. assoc+multiling |",
       "|---|---|" + "---|" * 7]
for b in ("released J++", "J++ 8 experts own horizon (next_all, 256)"):
    for kk in (10, 1):
        a = "trained A-lens (map asked all, CE)"; cells = []
        for s in ("all", "guessable", "not guessable"):
            for half in ("pooled", "test"):
                ks = [k for k in SUBS[s] if half == "pooled" or where[k] == "test"]
                p, lo, hi = boot(SC[(a, kk)], SC[(b, kk)], ks); cells.append(f"{p:+.1f} [{lo:+.1f}, {hi:+.1f}]")
        p, lo, hi = boot(SC[(a, kk)], SC[(b, kk)], SUBS["not guess., assoc+multiling"]); cells.append(f"{p:+.1f} [{lo:+.1f}, {hi:+.1f}]")
        md.append(f"| trained A-lens - {b} | top-{kk} | " + " | ".join(cells) + " |")
lr = [nm for nm, _ in RUNS]
for s in ("all", "guessable", "not guessable"):
    md.append(f"\nOrder by top-10, {s}: " + " > ".join(f"{nm} {ORD[(nm, s)]:.1f}" for nm in sorted(lr, key=lambda x: -ORD[(x, s)])))
open(f"{R}/.hf27/o8b/split9b_body.md", "w").write("\n".join(md) + "\n")
print("\n".join(md))
