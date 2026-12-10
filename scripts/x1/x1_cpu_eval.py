"""Run the FIXED scorer auto/evaluate.py on the CPU hub, unchanged except for the device.

    python scripts/x1/x1_cpu_eval.py <the usual auto/evaluate.py arguments, must include --lite>

The source of auto/evaluate.py is read and executed with exactly these textual substitutions (each must occur once):
  dev = "cuda"                         -> dev = "cpu"
  get_lite_model(args.model)           -> get_lite_model(LITE_DIR, device="cpu")   (.hf27/cpu9b: lm_head + final norm)
  hf_model_name=args.model             -> hf_model_name=LITE_DIR                    (lens files labelled with that folder)
and torch.cuda.{synchronize,memory_allocated,reset_peak_memory_stats,max_memory_allocated} become no-ops / 0.
Everything else (split, ctx, filters, readout_rows, pass_at_k, CSV and summary.json writing) is the evaluator's code.
The file auto/evaluate.py itself is not modified. 9B only (the lite folder holds the 9B config and weights).
"""
import sys
from pathlib import Path

import torch

ROOT = Path("/workspace/o-lens-improvement")
EVAL = ROOT / "auto" / "evaluate.py"
LITE_DIR = str(ROOT / ".hf27" / "cpu9b")

if "--lite" not in sys.argv:
    sys.exit("x1_cpu_eval: pass --lite (only the final norm + LM head exist on the hub)")
if "Qwen/Qwen3.5-2B" in sys.argv:
    sys.exit("x1_cpu_eval: 9B only (.hf27/cpu9b)")

src = EVAL.read_text()
SUBS = [('dev = "cuda"', 'dev = "cpu"'),
        ("get_lite_model(args.model)", 'get_lite_model(LITE_DIR, device="cpu")'),
        ("hf_model_name=args.model", "hf_model_name=LITE_DIR")]
for a, b in SUBS:
    n = src.count(a)
    if n != 1:
        sys.exit(f"x1_cpu_eval: expected exactly one {a!r} in auto/evaluate.py, found {n}")
    src = src.replace(a, b)

torch.cuda.synchronize = lambda *a, **k: None
torch.cuda.memory_allocated = lambda *a, **k: 0
torch.cuda.max_memory_allocated = lambda *a, **k: 0
torch.cuda.reset_peak_memory_stats = lambda *a, **k: None

sys.path.insert(0, str(ROOT / "scripts" / "perf1"))
import lite_model  # noqa: E402

lite_model._snapshot_file = lambda _m, fn: str(Path(LITE_DIR) / fn)
sys.argv = [str(EVAL)] + sys.argv[1:]
g = {"__name__": "__main__", "__file__": str(EVAL), "LITE_DIR": LITE_DIR}
exec(compile(src, str(EVAL), "exec"), g)
