"""w27 fit table: per layer val KL (init -> best), train KL, a10, steps, plus the chat / mid val groups (w27_fit.py),
and the A2 grid (w27_d2fit.py, runs/w27/d2fits/27b_<out>.json).  python3 w27_table.py"""
import glob
import json
import os

R = "/workspace/o-lens-improvement"
for f in sorted(glob.glob(f"{R}/runs/w27/fits/*.json")):
    d = json.load(open(f))
    print(f"\n### {os.path.basename(f)[:-5]}\n")
    print("| layer | val KL init -> best | plain / chat-tail / mid val KL (best) | at init | train KL | a10 | step/stopped | tau | ridge c |")
    print("|---|---|---|---|---|---|---|---|---|")
    for l, r in d["layers"].items():
        g = r["val_groups"]; g0 = r["val_groups0"]
        fmt = lambda x: " / ".join(f"{x[k]:.3f}" for k in ("plain", "chat", "mid") if k in x)  # noqa: E731
        print(f"| {l} | {r['val0']:.3f} -> {r['val']:.3f} | {fmt(g)} | {fmt(g0)} | {r['train']:.3f} | {r['a10']:.3f} | "
              f"{r['step']}/{r['stopped']} | {r['tau']:.1f} | {r.get('c', '-')} |")
for f in sorted(glob.glob(f"{R}/runs/w27/d2fits/*.json")):
    d = json.load(open(f))
    print(f"\n### {os.path.basename(f)[:-5]} (A2 grid)\n")
    print("| setting | " + " | ".join(f"L{l}" for l in next(iter(d["fits"].values()))) + " | mean val |")
    print("|---|" + "---|" * (len(next(iter(d["fits"].values()))) + 1))
    for k, v in d["fits"].items():
        print(f"| {k} | " + " | ".join(f"{r['val0']:.3f}->{r['val']:.3f} (|D|rel {r['rel_norm']:.2f}, s{r['step']})" for r in v.values())
              + f" | {sum(r['val'] for r in v.values()) / len(v):.3f} |")
