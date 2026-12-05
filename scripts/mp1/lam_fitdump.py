"""lam_: per-prompt fit-split scores of J++ + A-lens (w9 map as both maps = unit(map_U(h))) for every lam of the
frozen alens GRID, same ranks path as w1_alens (group ranks under f3/f4) and fm27_lib.summarize. Writes LAM_OUT json:
{grid, slugs[p], f10[lam][p], f1[lam][p], summary[lam], chosen}. Returns the chosen-lam lens (frozen rule).
Env: ALENS_E (map path), LAM_OUT."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, "/workspace/o-lens-improvement/auto/candidates")
import alens  # noqa: E402
import w9_alens  # noqa: E402
from fm27_lib import NEG, best_of, choose, excl_mask, logits, summarize  # noqa: E402
from olens.readout import candidate_ranks, group_candidate_ranks  # noqa: E402


def build(ctx):
    E = w9_alens.load_maps_w9(os.environ["ALENS_E"], ctx.device)
    gid = getattr(ctx.fit, "group_ids", None)
    mask = excl_mask(ctx)
    out = dict(grid=alens.GRID, slugs=list(ctx.fit.eval_slugs), f10={}, f1={}, summary={}, filter=str(getattr(ctx.fit, "filter_level", "")))
    res = []
    for w in alens.GRID:
        lens = alens.A(ctx.JPP, E, E, w)
        alens.emap = w9_alens.emap_w9
        rk_f, rk_u = {}, {}
        for l in ctx.readout_layers:
            L = logits(ctx.model, lens.transport(ctx.fit.resid[l], l))
            rk_u[l] = candidate_ranks(L, ctx.fit.candidates)
            Lm = L.masked_fill(mask, NEG)
            rk_f[l] = group_candidate_ranks(Lm, ctx.fit.candidates, gid) if gid is not None else candidate_ranks(Lm, ctx.fit.candidates)
        s = summarize(ctx, rk_f, rk_u); res.append((w, s))
        bf = best_of(rk_f)
        out["f10"][str(w)] = [(sum(r <= 10 for r in d.values()) / len(d)) if d else None for d in bf]
        out["f1"][str(w)] = [(sum(r <= 1 for r in d.values()) / len(d)) if d else None for d in bf]
        out["summary"][str(w)] = dict(p10=s["p10"], p1=s["p1"])
        print(f"[lam_fitdump] lam {w} p10 {s['p10']:.4f} p1 {s['p1']:.4f}", flush=True)
    lam = choose(res); out["chosen"] = lam
    print(f"[lam_fitdump] chosen lam {lam}", flush=True)
    json.dump(out, open(os.environ["LAM_OUT"], "w"))
    return alens.A(ctx.JPP, E, E, lam)
