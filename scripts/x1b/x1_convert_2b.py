"""x1: write an existing lens as an INTERFACE lens file (scripts/x1/INTERFACE.md), for auto/candidates/x1_lens.py.

  python scripts/x1/x1_convert.py released JPP <out.pt>     # ctx.JPP exactly as auto/evaluate.py builds it
  python scripts/x1/x1_convert.py released J   <out.pt>     # ctx.J
  python scripts/x1/x1_convert.py matrix <file> <out.pt> [estimator]   # jpp_lens lens file or {"J": {...}} / {layer: M}

"released" loads with workspace_lens.utils.load_lens_file + jacobians_L_dict_FN + .float(), the evaluator's lens_dict.
2B copy (scripts/x1b): layers 3..21, released 2B files, run on the pod. No constants (b = None). W is written as float16 (INTERFACE); x1_lens.py casts to float32."""
import json
import subprocess
import sys
from pathlib import Path

import torch

ROOT = Path("/workspace/o-lens-improvement")
sys.path.insert(0, str(ROOT / "src"))
LAYERS = [3, 6, 9, 12, 15, 18, 21]
LITE_DIR = "Qwen/Qwen3.5-2B"


def released(which):
    ev = (ROOT / "auto" / "evaluate.py").read_text()
    path = {"JPP": "artifacts/baselines/jpp_prefit.pt", "J": "artifacts/baselines/jlens_prefit.pt"}[which]
    assert f'{which}="{path}"' in ev, "evaluate.py MODELS entry changed"
    from workspace_lens.utils import load_lens_file
    L = load_lens_file(str(ROOT / path), hf_model_name=LITE_DIR)
    return {int(l): v.float() for l, v in L.jacobians_L_dict_FN.items()}, path


def matrix(path):
    d = torch.load(path, map_location="cpu", weights_only=False)
    if isinstance(d, dict) and "J" in d:
        M = d["J"]
    elif isinstance(d, dict) and "parameters" in d:
        M = d["parameters"]["jacobians"]
    else:
        M = d
    return {int(k): v.float() for k, v in M.items()}


def write(W, out, estimator, source):
    W = {l: W[l].to(torch.float16).contiguous().clone() for l in LAYERS}  # INTERFACE: fp16 on disk
    try:
        commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception:
        commit = ""
    meta = dict(estimator=estimator, target="released" if "released" in estimator else "unknown", n=None, draw=None,
                ids_sha1=None, fit_gpu_seconds=None, code_commit=commit, source=source, converted_by="scripts/x1b/x1_convert_2b.py")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as f:  # in place, no temp-then-rename
        torch.save({"model": "Qwen/Qwen3.5-2B", "layers": LAYERS, "W": W, "b": None, "meta": meta}, f)
    print(f"wrote {out}: {json.dumps(meta)}")


if __name__ == "__main__":
    kind = sys.argv[1]
    if kind == "released":
        W, src = released(sys.argv[2])
        write(W, sys.argv[3], f"released_{sys.argv[2]}", src)
    elif kind == "matrix":
        write(matrix(sys.argv[2]), sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "matrix", sys.argv[2])
    else:
        sys.exit(__doc__)
