"""Shared pieces of the lens visualizer's tab data (build_test.py, build_probes.py, build_wsb.py).

Every tab ("set") has the same shape, read by viz/index.html:
  {id, label, model, note, metric, k, layers, cats: [{key, name, desc}],
   lenses: [{slug, name, strongest, v, lo, hi, n, reg, reg_run, lam, dots}],   # Scores widget (v/lo/hi in 0..1)
   sel: [{slug, name, lens}], default_a, default_b,                             # A / B choices
   cat_scores: {sel slug: {cat: [value, n]}},                                   # Category table
   units: {id: [...], item: [...], cat: [index into cats]}, out: {sel slug: str}  # Head-to-head (all units)
   items: [...], views: {sel slug: {unit id: {bl, br, L}}}}                       # Item browser
out[slug][i] is the outcome of unit i: "1" pass/found, "0" fail/missed, "u" undecided, "-" not run, "x" not scored.
Dump tabs: unit = one (item, accepted concept) row of a qual dump; found = best rank over layers <= k (group ranks, f4).
"""
import os
import random
import sys

R = "/workspace/o-lens-improvement"
sys.path.insert(0, os.path.join(R, "scripts", "qual"))
import qualfmt  # noqa: E402


def theme_idx(top, words):
    keys = {qualfmt.normal_form(w) for w in words if w and " " not in w.strip()}
    return [i for i, t in enumerate(top) if qualfmt.normal_form(t) in keys]


def cut(idx, k):
    return [i for i in (idx or []) if i < k]


def view(it, k, theme_words=()):
    """{bl, br, L: [[top-k, r, h, hp, nh, th] per layer]} of one qual-dump row."""
    L = []
    for e in it["layers"]:
        top = e["t"][:k]
        L.append([top, e.get("r"), cut(e.get("h"), k), cut(e.get("hp"), k), cut(e.get("nh"), k), theme_idx(top, theme_words)])
    return {"bl": it.get("best_layer"), "br": it.get("best_rank"), "L": L}


def found(br, k):
    return br is not None and br <= k


def metric(rows, how):
    """rows: [(cat, item, hit 0/1)]. macro: mean over cats of mean over items of the item's hit share (= evaluate.pass_at_k);
    micro: mean over items of the item's hit share."""
    items = {}
    for c, i, h in rows:
        items.setdefault((c, i), []).append(h)
    share = {ci: sum(v) / len(v) for ci, v in items.items()}
    if how == "micro":
        return sum(share.values()) / len(share) if share else None
    per = {}
    for (c, _), s in share.items():
        per.setdefault(c, []).append(s)
    return sum(sum(v) / len(v) for v in per.values()) / len(per) if per else None


def boot(rows, how, draws=5000, seed=0):
    """Percentile 95% interval: items resampled with replacement within each category (as the registered bootstraps)."""
    items = {}
    for c, i, h in rows:
        items.setdefault(c, {}).setdefault(i, []).append(h)
    cats = {c: [sum(v) / len(v) for v in d.values()] for c, d in items.items()}
    rng = random.Random(seed)
    out = []
    for _ in range(draws):
        per = {c: [s[rng.randrange(len(s))] for _ in s] for c, s in cats.items()}
        if how == "micro":
            allv = [x for v in per.values() for x in v]
            out.append(sum(allv) / len(allv))
        else:
            out.append(sum(sum(v) / len(v) for v in per.values()) / len(per))
    out.sort()
    return out[int(0.025 * draws)], out[int(0.975 * draws) - 1]


def cat_scores(rows, how):
    """{cat: [value, n items]} (value = mean item share within the category) and 'all': [metric, n items]."""
    items = {}
    for c, i, h in rows:
        items.setdefault((c, i), []).append(h)
    per = {}
    for (c, _), v in items.items():
        per.setdefault(c, []).append(sum(v) / len(v))
    res = {c: [sum(v) / len(v), len(v)] for c, v in per.items()}
    res["all"] = [metric(rows, how), len(items)]
    return res
