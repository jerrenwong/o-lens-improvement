"""x1: lens files (INTERFACE.md "Lens file") from x1_jfit.py sums.

    python x1_jpost.py --model M --tag 9b --snap DIR [--minus DIR0] --form single|experts|both

  --snap DIR            a snapshot or slot dir of x1_jfit (experts_K8_checkpoint.pt + info.json)
  --minus DIR0          subtract a smaller snapshot of the SAME run: block [n0, n) = draw n0/(n-n0) at size n-n0
  single  (jpp_single)  W_l = sum_e R_e / sum_e c_e : the pooled, position-weighted Jacobian (= the stock
                        build_matched_baseline_lens / ExpertJacobians.pooled_jacobian of the same sums); no labels.
  experts (jpp_experts) stock ExpertJacobians.from_sums (min 50 positions, else the pooled Jacobian), saved and re-loaded
                        through the stock file (as merge-experts -> fit-weights do in scripts/w3/fit.sh), then the stock
                        jpp_cli.fit_weights on items fit:0 (75 labelled FIT items, benchmark filter, default
                        CondenseConfig) -> W_l = sum_e w_le J_le. Weights json written beside the lens.
Orientation: W[l] is the stock jacobians_L_dict_FN[l] ([F=target dims, N=source dims]); checked here that the stock
lens.transport(h, l) == h @ W[l].T on random h (stored in meta.orientation_maxabs).
Lens files store W as float16 (INTERFACE, 10 Dec); sums/snapshots stay fp32.
Output: .hf27/x1/lenses/<tag>/<estimator>__<target>__n<N>[_d<draw>].pt (--lens-dir to change).
--load PATH loads a different model than --model (CPU test with the tiny model; --model then only keys the
correctness CSV column and the readout cache).
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time

sys.modules["fla"] = None
import torch as t  # noqa: E402

R = "/workspace/o-lens-improvement"
JPP = "/root/jpp_lens"
LAYERS = {"Qwen/Qwen3.5-2B": [3, 6, 9, 12, 15, 18, 21], "Qwen/Qwen3.5-9B": [4, 8, 12, 16, 20, 24, 28]}
CKPT = "experts_K8_checkpoint.pt"


def sha1(ids):
    return hashlib.sha1(json.dumps(list(ids)).encode()).hexdigest()


def load_sums(snap, minus):
    from workspace_lens.config import LensConfig
    from workspace_lens.fitting.types import ExpertFitSums
    st = t.load(f"{snap}/{CKPT}", map_location="cpu", weights_only=True)
    info = json.load(open(f"{snap}/info.json"))
    sums, cfg, ids, tm = ExpertFitSums.from_state_dict(st), LensConfig.from_dict(st["config"]), info["ids"], info["timing"]
    assert st["config"]["num_prompts_trained_on"] == info["n"] == len(ids)
    draw, n = 0, info["n"]
    if minus:
        st0 = t.load(f"{minus}/{CKPT}", map_location="cpu", weights_only=True)
        info0 = json.load(open(f"{minus}/info.json"))
        n0 = info0["n"]
        assert ids[:n0] == info0["ids"] and n0 < n, "--minus must be an earlier snapshot of the same run"
        s0 = ExpertFitSums.from_state_dict(st0)
        for l, v in sums.layer_sums_L_dict.items():
            u = s0.layer_sums_L_dict[l]
            v.weighted_jacobian_row_sum_EFN -= u.weighted_jacobian_row_sum_EFN
            v.weight_sum_E -= u.weight_sum_E
            v.position_count_E -= u.position_count_E
        ids, tm, n = ids[n0:], tm[n0:], n - n0
        assert n0 % n == 0, f"block [{n0},{n0 + n}) is not a draw of size {n}"
        draw = n0 // n
        cfg.num_prompts_trained_on = n
    return sums, cfg, info, ids, tm, n, draw


def orientation(lens, W):
    """max |lens.transport(h, l) - h @ W[l].T| over random h (stock object vs INTERFACE read-out)."""
    g = t.Generator().manual_seed(0)
    worst = 0.0
    for l, w in W.items():
        h = t.randn(5, w.shape[1], generator=g)
        worst = max(worst, float((lens.transport(h, l).float() - h @ w.T).abs().max()))
    assert worst < 1e-4 * max(1.0, max(float(w.abs().max()) for w in W.values()) * 10), worst
    return worst


def commit():
    try:
        return subprocess.check_output(["git", "-C", R, "rev-parse", "HEAD"], text=True).strip()
    except Exception:
        return None


def save_lens(a, est, W, info, ids, tm, n, draw, extra):
    name = f"{est}__{info['layout']}__n{n}" + (f"_d{draw}" if draw else "")
    os.makedirs(a.lens_dir, exist_ok=True)
    path = f"{a.lens_dir}/{name}.pt"
    meta = dict(estimator=est, target=info["layout"], n=n, draw=draw, ids_sha1=sha1(ids), ids_first=ids[0],
                ids_last=ids[-1], fit_gpu_seconds=round(sum(x["sec"] for x in tm), 1), code_commit=commit(),
                lrp=info["lrp"], rpp=info["rpp"], router=info["router"], snap=a.snap, minus=a.minus,
                made=time.strftime("%F %T")) | extra
    t.save({"model": a.model, "layers": sorted(W), "W": {int(l): w.half().contiguous() for l, w in W.items()},
            "b": None, "meta": meta}, path)
    back = t.load(path, weights_only=False)  # reload check
    assert set(back["W"]) == set(W) and all(t.equal(back["W"][l], W[l].half()) for l in W)
    print(json.dumps(dict(lens=path) | {k: meta[k] for k in ("estimator", "target", "n", "draw", "orientation_maxabs")}),
          flush=True)
    return path


def single(a, sums, cfg, info, ids, tm, n, draw):
    from workspace_lens.fitting.expert_fitting import build_matched_baseline_lens
    W = {l: v.weighted_jacobian_row_sum_EFN.sum(0) / float(v.weight_sum_E.sum()) for l, v in sums.layer_sums_L_dict.items()}
    lens = build_matched_baseline_lens(sums, cfg, "x1_single")  # the stock pooled lens of the same sums
    gap = max(float((lens.jacobians_L_dict_FN[l].float() - W[l]).abs().max()) for l in W)
    assert gap == 0.0, gap
    counts = {l: int(v.position_count_E.sum()) for l, v in sums.layer_sums_L_dict.items()}
    return save_lens(a, "jpp_single", W, info, ids, tm, n, draw,
                     dict(orientation_maxabs=orientation(lens, W), positions=counts[min(counts)]))


def experts(a, sums, cfg, info, ids, tm, n, draw):
    import dataclasses
    os.chdir(JPP)  # jpp_cli reads its eval data by relative path
    sys.path.insert(0, f"{JPP}/scripts")
    import jpp_cli
    from workspace_lens.fitting.condense_experts import ExpertJacobians
    name = f"x1_{info['layout']}_n{n}_d{draw}"
    ej = ExpertJacobians.from_sums(sums, dataclasses.replace(cfg, checkpoint_name=name),
                                   min_kept_positions=jpp_cli.RECIPE_MIN_KEPT_POSITIONS)
    os.makedirs(a.scratch, exist_ok=True)
    ef = f"{a.scratch}/{name}_experts_K8.pt"
    ej.save(ef)  # stock merge-experts output format (as fit.sh: merge-experts writes it, fit-weights loads it)
    ej = ExpertJacobians.load(ef)
    os.remove(ef)
    fallback = {str(l): b.nonzero().flatten().tolist() for l, b in ej.fallback_L_dict_Bool_E.items()}
    model = load_model(a.load or a.model)
    layers = sorted(sums.layer_sums_L_dict)
    items, fit_items, excl = jpp_cli.load_items_and_exclusions(
        model, eval_data_dir=a.eval_data_dir, correctness_csv=a.correctness_csv, hf_model_name=a.model,
        layers=layers, readout_max_seq_len=jpp_cli.RECIPE_READOUT_MAX_SEQ_LEN, items_spec="fit:0",
        fit_fraction=jpp_cli.DEFAULT_FIT_FRACTION)
    weighting, lens = jpp_cli.fit_weights(
        model, ej, items, layers=layers, excluded_token_ids=excl, cache_path=a.cache_path, checkpoint_name=name,
        hf_model_name=a.model, max_seq_len=jpp_cli.RECIPE_READOUT_MAX_SEQ_LEN,
        fitting_item_names=[i.name for i in fit_items])
    W = {int(l): w.float().cpu() for l, w in lens.jacobians_L_dict_FN.items()}
    lname = f"jpp_experts__{info['layout']}__n{n}" + (f"_d{draw}" if draw else "")
    wpath = f"{a.lens_dir}/{lname}_expert_weights.json"
    os.makedirs(a.lens_dir, exist_ok=True)
    weighting.save(wpath)
    with open(f"{a.lens_dir}/{lname}_fit_items.json", "w") as f:
        json.dump(dict(items="fit:0", n_fit=len(fit_items), names=[i.name for i in fit_items],
                       excluded_token_ids=len(excl)), f)
    counts = {str(l): v.position_count_E.tolist() for l, v in sums.layer_sums_L_dict.items()}
    return save_lens(a, "jpp_experts", W, info, ids, tm, n, draw,
                     dict(orientation_maxabs=orientation(lens, W), weights_json=wpath, n_fit_items=len(fit_items),
                          fallback_experts=fallback, expert_counts=counts))


def load_model(name):
    if t.cuda.is_available():
        from workspace_lens import get_hf_model
        m = get_hf_model(name, attn_implementation="sdpa")
    else:
        import jlens
        from transformers import AutoModelForCausalLM, AutoTokenizer
        hf = AutoModelForCausalLM.from_pretrained(name, dtype=t.float32, attn_implementation="sdpa")
        m = jlens.from_hf(hf, AutoTokenizer.from_pretrained(name))
    for p in m._hf_model.parameters():
        p.requires_grad_(False)
    return m


if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.WARNING)
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--load", default=None)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--snap", required=True)
    ap.add_argument("--minus", default=None)
    ap.add_argument("--form", default="both", choices=["single", "experts", "both"])
    ap.add_argument("--lens-dir", default=None)
    ap.add_argument("--scratch", default=None, help="where the stock experts file is written and re-read (deleted)")
    ap.add_argument("--cache-path", default=None, help="stock readout residual cache (default .hf27/x1/<tag>/j/)")
    ap.add_argument("--correctness-csv", default=f"{R}/data/model_correctness.csv")
    ap.add_argument("--eval-data-dir", default="data/jlens/evaluations")
    a = ap.parse_args()
    a.snap = os.path.abspath(a.snap.rstrip("/"))
    a.minus = os.path.abspath(a.minus.rstrip("/")) if a.minus else None
    a.lens_dir = os.path.abspath(a.lens_dir or f"{R}/.hf27/x1/lenses/{a.tag}")
    a.scratch = os.path.abspath(a.scratch or f"{R}/.hf27/x1/{a.tag}/j/scratch")
    a.cache_path = os.path.abspath(a.cache_path or f"{R}/.hf27/x1/{a.tag}/j/readout_resid_cache.pt")
    args = load_sums(a.snap, a.minus)
    if a.form in ("single", "both"):
        single(a, *args)
    if a.form in ("experts", "both"):
        experts(a, *load_sums(a.snap, a.minus))
