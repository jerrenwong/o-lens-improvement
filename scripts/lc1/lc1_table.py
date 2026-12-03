"""lc1 table (hub python3, stdlib only): learning curve of the U CE A-lens map on Qwen3.5-9B.
Per size: fit val KL per layer (runs/lc1/fits), dev f4 top-10 / top-1 for A-lens alone and J++ + A-lens (lam chosen on
the fit split, parsed from the dump log), probes v1 not-next hits and v2 hits (scripts/d2/d2_table.stats), paired
bootstrap (scripts/w7/w7_boot.boot: 2000 draws, dev items resampled within task) of each size vs "all", and the
reproduction check of "all" against the w9 98k fit. Writes <out>/table.md and <out>/curve.json.
    python3 scripts/lc1/lc1_table.py [--labels 3k,10k,30k,60k,all] [--slug '{row}_u_ce_lc1_{lab}'] [--out runs/lc1]"""
import argparse
import json
import os
import re
import sys

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/d2")
sys.path.insert(0, f"{R}/scripts/w7")
import d2_table as D  # noqa: E402
import w7_boot as B  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tag", default="9b")
ap.add_argument("--labels", default="3k,10k,30k,60k,all")
ap.add_argument("--fits", default=f"{R}/runs/lc1/fits")
ap.add_argument("--ref", default=f"{R}/runs/w9/fits/E_9b_spec_lin_ce_98k.json")
ap.add_argument("--slug", default="{row}_u_ce_lc1_{lab}")
ap.add_argument("--refslug", default="{row}_u_ce_98k", help="existing dumps of the w9 98k map (reference row)")
ap.add_argument("--logs", default=f"{R}/runs/lc1/logs")
ap.add_argument("--out", default=f"{R}/runs/lc1")
args = ap.parse_args()
LABS = args.labels.split(",")
ROWS = {"alone": "a_lens", "jpp": "jpp_a_lens"}
P2 = json.load(open(f"{R}/probes/probes_v2.json"))
P2 = {p["id"]: p for p in (P2["probes"] if isinstance(P2, dict) else P2)}
out, lines = {"sizes": {}}, []


def P(s=""):
    print(s); lines.append(s)


def lam(slug):
    p = f"{args.logs}/{slug}_v1.log"
    m = re.findall(r"chosen lam ([0-9.]+)", open(p).read()) if os.path.exists(p) else []
    return float(m[-1]) if m else None


def lens(slug, row):
    s = D.stats(args.tag, slug, P2)
    r = {k: s.get(k) for k in ("p10", "p1", "tasks", "v1", "v1_n", "v2", "v2_n")}
    r["slug"] = slug
    if row == "jpp":
        r["lam"] = lam(slug)
    return r


def fit(path):
    if not os.path.exists(path):
        return None
    f = json.load(open(path))
    L = f["layers"]
    return dict(n_train=f.get("n_train"), val={l: v["val"] for l, v in L.items()}, step={l: v["step"] for l, v in L.items()},
                train={l: v["train"] for l, v in L.items()}, a10={l: v["a10"] for l, v in L.items()},
                val_mean=sum(v["val"] for v in L.values()) / len(L))


def boot(a, b):
    try:
        (d10, l10, h10), (d1, l1, h1) = B.boot(f"qual_{args.tag}_{a}", f"qual_{args.tag}_{b}")
    except (FileNotFoundError, AssertionError):
        return None
    return dict(d10=d10, lo10=l10, hi10=h10, d1=d1, lo1=l1, hi1=h1)


ref = fit(args.ref)
for lab in LABS:
    e = dict(fit=fit(f"{args.fits}/E_{args.tag}_spec_lin_ce_{lab}.json"))
    for row, pre in ROWS.items():
        e[row] = lens(args.slug.format(row=pre, lab=lab), row)
    out["sizes"][lab] = e
out["ref_98k_w9"] = dict(fit=ref, **{row: lens(args.refslug.format(row=pre), row) for row, pre in ROWS.items()})
for lab in LABS:
    for row, pre in ROWS.items():
        out["sizes"][lab][row]["boot_vs_all"] = None if lab == "all" else \
            boot(args.slug.format(row=pre, lab="all"), args.slug.format(row=pre, lab=lab))
    for row, pre in ROWS.items():  # lc1 "all" re-fit vs the existing w9 98k dumps (should be ~0)
        out["ref_98k_w9"][row]["boot_all_minus_ref"] = boot(args.refslug.format(row=pre), args.slug.format(row=pre, lab="all"))

# ---------------------------------------------------------------- reproduction check
fa = out["sizes"].get("all", {}).get("fit")
P(f"# lc1: learning curve of the U CE A-lens map ({args.tag}), dev split only\n")
P("## Reproduction: lc1 'all' fit vs the w9 98k fit (runs/w9/fits/E_9b_spec_lin_ce_98k.json)\n")
if fa and ref:
    P("| layer | val KL w9 98k | val KL lc1 all | diff | best step w9 / lc1 |"); P("|---|---|---|---|---|")
    diffs = []
    for l in ref["val"]:
        dv = fa["val"][l] - ref["val"][l]; diffs.append(abs(dv))
        P(f"| {l} | {ref['val'][l]:.4f} | {fa['val'][l]:.4f} | {dv:+.5f} | {ref['step'][l]} / {fa['step'][l]} |")
    out["repro"] = dict(max_abs_val_diff=max(diffs), n_train_ref=97991, n_train_all=fa["n_train"])
    P(f"\nmax |diff| {max(diffs):.5f}; n_train lc1 all = {fa['n_train']} (w9: 97991)\n")
else:
    P("(missing)\n")

# ---------------------------------------------------------------- fit val loss per layer
layers = list((fa or ref or {"val": {}})["val"])
P("## Fit: validation KL per layer (val rows 0..999, same for every size; lower is better)\n")
P("| size | n train | " + " | ".join(f"L{l}" for l in layers) + " | mean | best steps |")
P("|---" * (len(layers) + 4) + "|")
for lab in LABS:
    f = out["sizes"][lab]["fit"]
    if f:
        P(f"| {lab} | {f['n_train']} | " + " | ".join(f"{f['val'][l]:.3f}" for l in layers) +
          f" | {f['val_mean']:.3f} | {','.join(str(f['step'][l]) for l in layers)} |")
    else:
        P(f"| {lab} | - | " + " | ".join("-" for _ in layers) + " | - | - |")
if ref:
    P(f"| w9 98k (ref) | 97991 | " + " | ".join(f"{ref['val'][l]:.3f}" for l in layers) + f" | {ref['val_mean']:.3f} | "
      f"{','.join(str(ref['step'][l]) for l in layers)} |")


# ---------------------------------------------------------------- benchmark + probes
def pc(x):
    return "-" if x is None else f"{100 * x:.1f}"


def bt(b):
    return "-" if b is None else f"{100 * b['d10']:+.1f} [{100 * b['lo10']:+.1f}, {100 * b['hi10']:+.1f}]"


def bt1(b):
    return "-" if b is None else f"{100 * b['d1']:+.1f} [{100 * b['lo1']:+.1f}, {100 * b['hi1']:+.1f}]"


P("\n## Dev f4 (top-10 / top-1, %), probes v1 not-next hits, v2 hits; bootstrap = size minus 'all' (top-10 points)\n")
P("| size | n train | A alone p@10 | p@1 | v1 | v2 | J++ + A p@10 | p@1 | lam | v1 | v2 | "
  "A alone vs all: top-10 | top-1 | J++ + A vs all: top-10 | top-1 |")
P("|---" * 15 + "|")


def row_line(name, n, e):
    a, j = e["alone"], e["jpp"]

    def pr(x, k):
        return "-" if x.get(k) is None else f"{x[k]}/{x[k + '_n']}"
    P(f"| {name} | {n} | {pc(a['p10'])} | {pc(a['p1'])} | {pr(a, 'v1')} | {pr(a, 'v2')} | {pc(j['p10'])} | {pc(j['p1'])} | "
      f"{j['lam'] if j.get('lam') is not None else '-'} | {pr(j, 'v1')} | {pr(j, 'v2')} | {bt(a.get('boot_vs_all'))} | "
      f"{bt1(a.get('boot_vs_all'))} | {bt(j.get('boot_vs_all'))} | {bt1(j.get('boot_vs_all'))} |")


for lab in LABS:
    e = out["sizes"][lab]
    row_line(lab, (e["fit"] or {}).get("n_train", "-"), e)
row_line("w9 98k map (existing dumps)", 97991, {k: dict(v, boot_vs_all=None) if isinstance(v, dict) and k != "fit" else v
                                                 for k, v in out["ref_98k_w9"].items()})
r = out["ref_98k_w9"]
P(f"\nlc1 'all' minus existing w9 98k dumps (dev top-10 | top-1): A alone {bt(r['alone'].get('boot_all_minus_ref'))} | "
  f"{bt1(r['alone'].get('boot_all_minus_ref'))}; J++ + A {bt(r['jpp'].get('boot_all_minus_ref'))} | "
  f"{bt1(r['jpp'].get('boot_all_minus_ref'))}")
P("\n## Dev f4 per-task top-10 (%)\n")
P("| size | row | " + " | ".join(D.TASKS) + " |"); P("|---" * (len(D.TASKS) + 2) + "|")
for lab in LABS:
    for row in ROWS:
        t = out["sizes"][lab][row].get("tasks")
        if t:
            P(f"| {lab} | {row} | " + " | ".join(f"{100 * t.get(k, 0):.0f}" for k in D.TASKS) + " |")
os.makedirs(args.out, exist_ok=True)
open(f"{args.out}/table.md", "w").write("\n".join(lines) + "\n")
json.dump(out, open(f"{args.out}/curve.json", "w"), indent=1)
print(f"\n[lc1 table] wrote {args.out}/table.md, {args.out}/curve.json")
