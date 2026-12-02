"""Run a candidate lens (normally auto/candidates/qual_dump.py) on the CPU hub, with the ctx auto/evaluate.py builds under
--lite (final norm + LM head only; scripts/perf1/lite_model.py), for display dumps when no GPU pod exists.

  env PYTHONPATH=$R/.hf27/cpuenv:$R/src:$R/.hf27/cpu_jpp_lens/src PYTHONNOUSERSITE=1 \
      QUAL_LENS=auto/candidates/alens.py ALENS_BASE=JPP0 QUAL_NAME="J++" QUAL_SETS=bench-test QUAL_ALLOW_TEST=1 \
      QUAL_OUTDIR=runs/qual/9b_test \
      /usr/bin/python3.12 scripts/viz/qual_cpu.py --lens auto/candidates/qual_dump.py --model Qwen/Qwen3.5-9B \
      --filter f4 --score-split test --score-out runs/qual/9b_test/score_<slug>.json
(scripts/viz/run_test_dumps.sh runs the six visualizer lenses.)

Differences from auto/evaluate.py (which is fixed and CUDA-only): device "cpu"; the lite model is read from
.hf27/cpu9b (scripts/viz/fetch_lite9b.py: the pinned revision's lm_head + final norm, byte-identical tensors); lens
files are labelled with that folder (it holds the model's config). The ctx (fit split, J / J++ dicts, filters, group
ids, readout layers) is built by the same code. --score-split additionally transports that split's rows through the
returned lens and scores them with the harness's own readout_rows + evaluate.pass_at_k, for comparison with the
registered auto/runs/<name>/summary.json. Nothing is fitted on that split.
"""
import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import torch

ROOT = Path("/workspace/o-lens-improvement")
ap = argparse.ArgumentParser()
ap.add_argument("--lens", required=True)
ap.add_argument("--model", default="Qwen/Qwen3.5-9B")
ap.add_argument("--filter", default="f4", choices=["f1", "f2", "f3", "f4"])
ap.add_argument("--lite-dir", default=str(ROOT / ".hf27/cpu9b"))
ap.add_argument("--score-split", default="", choices=["", "dev", "test"])
ap.add_argument("--score-out", default="")
args = ap.parse_args()

sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts" / "perf1"))
torch.set_grad_enabled(False)
torch.manual_seed(0)
dev = "cpu"
t_start = time.time()

spec = importlib.util.spec_from_file_location("eval_cfg", ROOT / "auto" / "evaluate.py")
ev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ev)  # module level only: MODELS, TASKS, pass_at_k
cfg = ev.MODELS[args.model]

import lite_model  # noqa: E402
from olens.readout import Bench, readout_rows  # noqa: E402
from workspace_lens.utils import load_lens_file  # noqa: E402

lite_model._snapshot_file = lambda _m, fn: str(Path(args.lite_dir) / fn)
model = lite_model.get_lite_model(args.lite_dir, device=dev)

bench = Bench.load(ROOT / cfg["bench"])
split = json.loads((ROOT / f"auto/split_{cfg['tag']}.json").read_text())
pos = {k: i for i, k in enumerate(zip(bench.eval_slugs, bench.item_names, strict=True))}
fit_idx = sorted(pos[tuple(k)] for k in split["fit"])
assert fit_idx == bench.index("fit"), "split file's fit items differ from the bench's fit split"


def lens_dict(path):
    L = load_lens_file(str(ROOT / path), hf_model_name=args.lite_dir)
    return {int(l): v.to(dev).float() for l, v in L.jacobians_L_dict_FN.items()}


_fs = importlib.util.spec_from_file_location("w1_filters", ROOT / "auto" / "filters.py")
_fm = importlib.util.module_from_spec(_fs); _fs.loader.exec_module(_fm); sys.modules["w1_filters"] = _fm
FL = _fm.Filters(model.tokenizer, model._lm_head.weight.shape[0], [bench])
FLT = FL.apply(args.filter)
fi = torch.as_tensor(fit_idx, dtype=torch.long)
fit = SimpleNamespace(
    resid={l: v[fi].to(dev).float() for l, v in bench.resid.items()},
    candidates=[bench.candidates[i] for i in fit_idx],
    eval_slugs=[bench.eval_slugs[i] for i in fit_idx],
    item_names=[bench.item_names[i] for i in fit_idx],
    excluded_ids=bench.excluded_ids.clone(),
    group_ids=FLT.group_ids, filter_level=args.filter,
)
ctx = SimpleNamespace(
    model=model, J=lens_dict(cfg["J"]), JPP=lens_dict(cfg["JPP"]), fit=fit,
    dict_path=lambda layer, space: str(ROOT / cfg["dicts"](layer, space)),
    wikitext=lite_model.lite_blocked("ctx.wikitext"),
    readout_layers=list(cfg["layers"]), device=dev, filters=FL,
)
lens_path = Path(args.lens).resolve()
spec = importlib.util.spec_from_file_location(f"candidate_{lens_path.stem}", lens_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
t0 = time.time()
lens = mod.build(ctx)
print(f"[qual_cpu] build {time.time() - t0:.0f}s", flush=True)

if args.score_split:
    idx = sorted(pos[tuple(k)] for k in split[args.score_split])
    assert not set(idx) & set(fit_idx)
    si = torch.as_tensor(idx, dtype=torch.long)
    rows_resid = {l: v[si].to(dev).float() for l, v in bench.resid.items()}
    rows = []
    for layer in cfg["layers"]:
        v = lens.transport(rows_resid[layer].clone(), layer, {l: x.clone() for l, x in rows_resid.items()}).detach().float()
        rows += readout_rows("cpu", layer, bench, v, model, filtered=True, items=idx, chunk_size=1, group_ids=FLT.group_ids)
    p10, per_task = ev.pass_at_k(rows, 10)
    p1, _ = ev.pass_at_k(rows, 1)
    out = dict(lens=str(lens_path), model=args.model, split=args.score_split, filter=args.filter, pass10=p10, pass1=p1,
               per_task_pass10=per_task, n_items=len(idx), lam=getattr(lens, "lam", None), device="cpu",
               ranks=[[r["eval"], r["item"], r["intermediate"], r["layer"], r["rank"]] for r in rows])
    print(f"[qual_cpu] {args.score_split} pass10 {p10:.4f} pass1 {p1:.4f} per task "
          + " ".join(f"{k} {v:.3f}" for k, v in per_task.items()), flush=True)
    if args.score_out:
        p = ROOT / args.score_out
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w") as f:
            f.write(json.dumps(out))
print(f"[qual_cpu] total {time.time() - t_start:.0f}s", flush=True)
