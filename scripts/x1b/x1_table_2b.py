"""x1: tables and paired differences from held-out runs of auto/evaluate.py (scripts/x1/x1_score.sh).

A "run stem" S means the two runs auto/runs/S_f4_heldout and auto/runs/S_f1_heldout.
  full filter      = readout_filtered.csv   of S_f4_heldout
  benchmark filter = readout_filtered.csv   of S_f1_heldout
  no filter        = readout_unfiltered.csv of S_f4_heldout

  python scripts/x1/x1_table.py table "J-lens=x1_9b_ref_jlens" "J++=x1_9b_ref_jpp" ... [--out runs/x1/foo.md]
  python scripts/x1/x1_table.py diff "J++=x1_9b_ref_jpp" "J-lens=x1_9b_ref_jlens" --pair "J++-J-lens" ... [--check-r2boot]

Score (auto/evaluate.py pass_at_k): per (item, concept) best rank over the 7 layers; item = share of concepts with
rank <= k; mean within task; unweighted mean over the five tasks. Dev / test = the same rule on the rows of the
held-out run whose (task, item) is in auto/split_9b.json dev / test. Pooled is checked against summary.json.
Mean over layers: the item score computed at each layer alone (no best-over-layers), then the macro score per
layer, averaged over the 7 layers.
diff: paired bootstrap exactly as scripts/r2_boot.py (items resampled within task, 5,000 draws, rng
default_rng(0), one fresh rng per metric), on the pooled items and on the test items alone.
--check-r2boot runs scripts/r2_boot.py on the same pooled runs and asserts the printed intervals agree."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

R = Path("/workspace/o-lens-improvement")
SPLIT = json.loads((R / "auto/split_2b.json").read_text())  # x1b copy: 2B split (only change)
SETS = {s: {tuple(x) for x in SPLIT[s]} for s in ("dev", "test", "fit")}
TASKS = ("association", "multihop", "multilingual", "poetry", "typo")
FILTERS = (("full", "f4", "filtered"), ("bench", "f1", "filtered"), ("none", "f4", "unfiltered"))
NB = 5000


def run_dir(stem, flt):
    return R / "auto/runs" / f"{stem}_{flt}_heldout"


_CSV = {}


def rows(stem, flt, kind):
    key = (stem, flt, kind)
    if key not in _CSV:
        df = pd.read_csv(run_dir(stem, flt) / f"readout_{kind}.csv")
        keys = set(zip(df["eval"], df["item"]))
        assert not keys & SETS["fit"], f"{stem}: fit items present"
        df["split"] = ["dev" if k in SETS["dev"] else "test" if k in SETS["test"] else "?" for k in zip(df["eval"], df["item"])]
        assert (df["split"] != "?").all(), f"{stem}: items outside dev/test"
        _CSV[key] = df
    return _CSV[key]


def item_scores(df, k, by_layer=False):
    g = ["eval", "item", "intermediate"] + (["layer"] if by_layer else [])
    best = df.groupby(g + ["split"])["rank"].min().reset_index()
    best["hit"] = (best["rank"] <= k).astype(float)
    return best.groupby(["eval", "item", "split"] + (["layer"] if by_layer else []))["hit"].mean().reset_index()


def macro(it, split=None):
    if split:
        it = it[it["split"] == split]
    per = it.groupby("eval")["hit"].mean()
    return float(per.mean()), per.to_dict()


def scores(stem, flt, kind, k):
    df = rows(stem, flt, kind)
    it = item_scores(df, k)
    out = {s: macro(it, s)[0] for s in ("dev", "test")}
    out["pooled"], out["per_task"] = macro(it)
    il = item_scores(df, k, by_layer=True)
    out["per_layer"] = {int(l): macro(il[il["layer"] == l])[0] for l in sorted(il["layer"].unique())}
    out["mol"] = float(np.mean(list(out["per_layer"].values())))
    out["n"] = {s: int((it["split"] == s).sum()) for s in ("dev", "test")}
    return out


def have(stem, flt):
    return (run_dir(stem, flt) / "summary.json").exists()


def check_summary(stem):
    for flt in ("f4", "f1"):
        if not have(stem, flt):
            continue
        sm = json.loads((run_dir(stem, flt) / "summary.json").read_text())
        assert sm["split"] == "heldout" and sm["filter"] == flt, (stem, flt)
        for key, kind, k in (("pass10", "filtered", 10), ("pass1", "filtered", 1),
                             ("pass10_unf", "unfiltered", 10), ("pass1_unf", "unfiltered", 1)):
            mine = scores(stem, flt, kind, k)["pooled"]
            assert abs(mine - sm[key]) < 1e-12, f"{stem} {flt} {key}: table {mine} vs summary.json {sm[key]}"


def p(x):
    return f"{100 * x:.1f}"


def table(named, out):
    L = []
    for _, stem in named:
        check_summary(stem)
    S = {(nm, f, k): (scores(stem, FILTERS_D[f][0], FILTERS_D[f][1], k) if have(stem, FILTERS_D[f][0]) else None)
         for nm, stem in named for f in FILTERS_D for k in (10, 1)}
    named = [x for x in named if S[(x[0], "full", 10)] is not None]  # rows need at least the f4 run
    n = S[(named[0][0], "full", 10)]["n"]
    L.append(f"Held-out items: {n['dev']} dev + {n['test']} test = {n['dev'] + n['test']} pooled. "
             "Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.\n")
    for f, title in (("full", "Full filter (f4)"), ("bench", "Benchmark filter (f1)"), ("none", "No filter")):
        L.append(f"### {title}\n")
        L.append("| lens | dev | test | pooled | mean over layers (pooled) | run |")
        L.append("|---|---|---|---|---|---|")
        for nm, stem in named:
            a, b = S[(nm, f, 10)], S[(nm, f, 1)]
            if a is None:
                L.append(f"| {nm} | not scored yet | | | | `{stem}_{FILTERS_D[f][0]}_heldout` |")
                continue
            L.append(f"| {nm} | {p(a['dev'])} / {p(b['dev'])} | {p(a['test'])} / {p(b['test'])} | "
                     f"**{p(a['pooled'])}** / {p(b['pooled'])} | {p(a['mol'])} / {p(b['mol'])} | "
                     f"`{stem}_{FILTERS_D[f][0]}_heldout` |")
        L.append("")
    lay = sorted(S[(named[0][0], "full", 10)]["per_layer"])
    L.append("### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)\n")
    L.append("| lens | " + " | ".join(f"L{l}" for l in lay) + " |")
    L.append("|---|" + "---|" * len(lay))
    for nm, _ in named:
        L.append(f"| {nm} | " + " | ".join(p(S[(nm, 'full', 10)]["per_layer"][l]) for l in lay) + " |")
    L.append("\n### Per task (full filter, pooled, top-10)\n")
    L.append("| lens | " + " | ".join(TASKS) + " |")
    L.append("|---|" + "---|" * len(TASKS))
    for nm, _ in named:
        L.append(f"| {nm} | " + " | ".join(p(S[(nm, 'full', 10)]["per_task"][t]) for t in TASKS) + " |")
    txt = "\n".join(L) + "\n"
    if out:
        with open(out, "w") as fh:
            fh.write(txt)
    print(txt)
    return txt


FILTERS_D = {f: (flt, kind) for f, flt, kind in FILTERS}


def boot(runs, kind, k, split=None):
    """r2_boot.py's computation on the given run folders, optionally restricted to one split's items."""
    df = pd.concat([pd.read_csv(R / "auto/runs" / n / f"readout_{kind}.csv").assign(lens=n) for n in runs])
    if split:
        keep = SETS[split]
        df = df[[x in keep for x in zip(df["eval"], df["item"])]]
    best = df.groupby(["eval", "lens", "item", "intermediate"])["rank"].min().reset_index()
    best["hit"] = (best["rank"] <= k).astype(float)
    item = best.groupby(["eval", "lens", "item"])["hit"].mean().unstack("lens")
    assert not item[runs].isna().any().any(), "lenses scored on different items"
    evals = sorted(item.index.get_level_values(0).unique())
    per = {e: item.loc[e][runs].to_numpy() for e in evals}
    point = np.mean([per[e].mean(0) for e in evals], 0)
    rng = np.random.default_rng(0)
    boots = np.empty((NB, len(runs)))
    for b in range(NB):
        boots[b] = np.mean([per[e][rng.integers(0, len(per[e]), len(per[e]))].mean(0) for e in evals], 0)
    return point, boots


def diff(named, pairs, check, out):
    stems = dict(named)
    L = ["| contrast | metric | pooled diff [95%] | test half diff [95%] |", "|---|---|---|---|"]
    res = {}
    for metric, flt, kind, k in (("full top-10", "f4", "filtered", 10), ("full top-1", "f4", "filtered", 1),
                                 ("bench top-10", "f1", "filtered", 10), ("none top-10", "f4", "unfiltered", 10)):
        ok_pairs = [pr for pr in pairs if all(have(stems[x], flt) for x in pr)]
        if not ok_pairs:
            continue
        runs = list(dict.fromkeys(f"{stems[x]}_{flt}_heldout" for pr in ok_pairs for x in pr))
        for split in (None, "test"):
            point, boots = boot(runs, kind, k, split)
            for a, c in ok_pairs:
                i, j = runs.index(f"{stems[a]}_{flt}_heldout"), runs.index(f"{stems[c]}_{flt}_heldout")
                d = boots[:, i] - boots[:, j]
                res[(a, c, metric, split)] = (100 * (point[i] - point[j]), 100 * np.percentile(d, 2.5), 100 * np.percentile(d, 97.5))
        for a, c in pairs:
            if (a, c, metric, None) not in res:
                continue
            f = lambda s: "{:+.1f} [{:+.1f}, {:+.1f}]".format(*res[(a, c, metric, s)])
            L.append(f"| {a} - {c} | {metric} | {f(None)} | {f('test')} |")
    txt = "\n".join(L) + "\n"
    print(txt)
    if check:  # r2_boot on the pooled runs: its three metrics must equal ours to its printed precision
        for metric, flt, kind, tag in (("full top-10", "f4", "filtered", "filtered pass@10"),
                                       ("full top-1", "f4", "filtered", "filtered pass@1"),
                                       ("none top-10", "f4", "unfiltered", "unfiltered pass@10")):
            args = [f"{stems[a]}_{flt}_heldout-{stems[c]}_{flt}_heldout" for a, c in pairs]
            o = subprocess.run([sys.executable, str(R / "scripts/r2_boot.py")] + args, capture_output=True, text=True, check=True).stdout
            block = o.split(f"\n{tag}\n")[1].split("\n\n")[0]
            for (a, c), line in zip(pairs, [l for l in block.splitlines() if l.strip()]):
                nums = [float(x) for x in re.findall(r"[+-]\d+\.\d", line)]
                mine = [round(x, 1) for x in res[(a, c, metric, None)]]
                ok = all(abs(x - y) < 0.051 for x, y in zip(nums, mine))
                msg = f"r2_boot check {a} - {c} {metric}: r2_boot {nums} vs x1_table {mine} -> {'OK' if ok else 'MISMATCH'}"
                print(msg)
                txt += msg + "\n"
                assert ok, msg
    if out:
        with open(out, "w") as fh:
            fh.write(txt)
    return txt


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["table", "diff"])
    ap.add_argument("rows", nargs="+", help='"display name=run stem"')
    ap.add_argument("--pair", action="append", default=[], help='"nameA-nameB" (diff mode)')
    ap.add_argument("--check-r2boot", action="store_true")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    named = [tuple(x.split("=", 1)) for x in a.rows]
    if a.mode == "table":
        table(named, a.out)
    else:
        names = [n for n, _ in named]
        pairs = []
        for pr in a.pair:
            hit = [(x, pr[len(x) + 1:]) for x in names if pr.startswith(x + "-") and pr[len(x) + 1:] in names]
            assert len(hit) == 1, f"cannot split pair {pr!r} into two row names"
            pairs.append(hit[0])
        diff(named, pairs, a.check_r2boot, a.out)
