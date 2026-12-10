#!/bin/bash
# x1 GATE: rerun the two registered 9B test-split f4 runs on the hub CPU (scripts/x1/x1_cpu_eval.py = auto/evaluate.py
# with device cpu) and compare top-10 / top-1 (filtered and unfiltered) with the stored summary.json; then the wrapper
# check: released J++ as an INTERFACE file through auto/candidates/x1_lens.py, readout CSVs compared with the J++ rerun.
#   bash scripts/x1/x1_gate.sh            -> runs/x1/gate.md
# Pod: same with X1_PY=/root/jpp_lens/.venv/bin/python X1_EVAL=auto/evaluate.py.
set -uo pipefail
R=/workspace/o-lens-improvement; cd $R
if [ -z "${X1_PY:-}" ]; then
  X1_PY=/usr/bin/python3.12; X1_EVAL=${X1_EVAL:-scripts/x1/x1_cpu_eval.py}
  export PYTHONPATH=$R/.hf27/cpuenv:$R/src:$R/.hf27/cpu_jpp_lens/src PYTHONNOUSERSITE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
else X1_EVAL=${X1_EVAL:-auto/evaluate.py}; export PYTHONPATH=$R/src; fi
export HF_HUB_OFFLINE=1
mkdir -p runs/x1/evlogs
ev() { local n=$1 e=$2 lens=$3; [ -f auto/runs/$n/summary.json ] && return 0
  local t0=$(date +%s)
  env $e $X1_PY $X1_EVAL --lens $lens --model Qwen/Qwen3.5-9B --split test --orchestrator --lite --filter f4 --name $n > runs/x1/evlogs/$n.log 2>&1
  echo "$n $(( $(date +%s) - t0 ))s" >> runs/x1/evlogs/gate_times.txt; }
ev x1_gate_J0_f4_test ALENS_BASE=J0 auto/candidates/w1_alens.py
ev x1_gate_JPP0_f4_test ALENS_BASE=JPP0 auto/candidates/w1_alens.py
ev x1_gate_jppplain_f4_test X1_NONE=1 auto/candidates/jpp.py   # plain h @ JPP.T (the wrapper's reference)
LF=.hf27/x1/lenses/9b/ref__released_jpp.pt
[ -f $LF ] || $X1_PY scripts/x1/x1_convert.py released JPP $LF
ev x1_gate_wrapJPP_f4_test X1_LENS=$LF auto/candidates/x1_lens.py
# diagnostic: the same lens kept in float32 (outside the INTERFACE, scratch file on /dev/shm)
L32=/dev/shm/x1_ref__released_jpp_fp32.pt
[ -f auto/runs/x1_gate_wrapJPP32_f4_test/summary.json ] || [ -f $L32 ] || $X1_PY - <<PY
import sys, torch; sys.argv = ["x"]; sys.path.insert(0, "scripts/x1"); import x1_convert as c
W, src = c.released("JPP"); torch.save({"model": "Qwen/Qwen3.5-9B", "layers": c.LAYERS, "W": {l: W[l] for l in c.LAYERS}, "b": None,
  "meta": {"estimator": "released_JPP", "note": "fp32 diagnostic copy"}}, open("$L32", "wb"))
PY
ev x1_gate_wrapJPP32_f4_test X1_LENS=$L32 auto/candidates/x1_lens.py
env -u PYTHONPATH -u PYTHONNOUSERSITE python3 - <<'PY'
import json, hashlib
from pathlib import Path
R = Path("/workspace/o-lens-improvement/auto/runs")
L = ["# x1 gate (9B, test split, full filter f4)", "",
     "Scorer: auto/evaluate.py executed by scripts/x1/x1_cpu_eval.py on the hub CPU (device cpu; nothing else changed).", "",
     "| lens | registered run | rerun | top-10 reg / rerun | top-1 reg / rerun | top-10 unf | top-1 unf | exact |", "|---|---|---|---|---|---|---|---|"]
ok_all = True
for nm, reg, new in (("J-lens", "w1_9b_J0_f4_test", "x1_gate_J0_f4_test"), ("released J++", "w1_9b_JPP0_f4_test", "x1_gate_JPP0_f4_test")):
    a, b = (json.loads((R / x / "summary.json").read_text()) for x in (reg, new))
    ok = all(a[k] == b[k] for k in ("pass10", "pass1", "pass10_unf", "pass1_unf", "per_task_pass10")) and a["n_items"] == b["n_items"]
    ok_all &= ok
    L.append(f"| {nm} | {reg} | {new} | {100*a['pass10']:.1f} / {100*b['pass10']:.1f} | {100*a['pass1']:.1f} / {100*b['pass1']:.1f} | "
             f"{100*a['pass10_unf']:.1f} / {100*b['pass10_unf']:.1f} | {100*a['pass1_unf']:.1f} / {100*b['pass1_unf']:.1f} | {'yes' if ok else 'NO'} |")
L += ["", "Exact = pass10, pass1, pass10_unf, pass1_unf and per-task pass10 equal as floats.", ""]
def rows(n, kind):  # CSV without the lens-name column (it holds the run name)
    lines = (R / n / f"readout_{kind}.csv").read_text().splitlines()
    return [",".join(c for i, c in enumerate(l.split(",")) if i != 1) for l in lines]
L += ["## Wrapper check", "", "released J++ written as an INTERFACE file (float16 on disk; scripts/x1/x1_convert.py released JPP), scored through "
      "auto/candidates/x1_lens.py, compared row by row with auto/candidates/jpp.py (plain h @ JPP.T) on CPU (all columns except `lens` = run name):", ""]
import pandas as pd
def ndiff(a, b, kind):
    x = pd.read_csv(R / a / f"readout_{kind}.csv"); y = pd.read_csv(R / b / f"readout_{kind}.csv")
    d = (x["rank"].values != y["rank"].values)
    return int(d.sum()), len(d), int(abs(x["rank"].values - y["rank"].values).max())
sha = lambda x: hashlib.sha1("\n".join(x).encode()).hexdigest()[:12]
for kind in ("filtered", "unfiltered"):
    a, b = rows("x1_gate_jppplain_f4_test", kind), rows("x1_gate_wrapJPP_f4_test", kind)
    same = a == b; ok_all &= same
    L.append(f"- readout_{kind}.csv: {len(a)-1} rows vs {len(b)-1} rows, identical: {'yes' if same else 'NO'} "
             f"(sha1 {sha(a)} / {sha(b)})")
for tag, run in (("fp16 INTERFACE file", "x1_gate_wrapJPP_f4_test"), ("fp32 copy (diagnostic)", "x1_gate_wrapJPP32_f4_test")):
    if not (R / run / "summary.json").exists(): continue
    a, b = (json.loads((R / x / "summary.json").read_text()) for x in ("x1_gate_jppplain_f4_test", run))
    for kind in ("filtered", "unfiltered"):
        n, tot, mx = ndiff("x1_gate_jppplain_f4_test", run, kind)
        L.append(f"- {tag}, readout_{kind}.csv: {n} of {tot} ranks differ (max abs diff {mx})")
    L.append(f"- {tag}: top-10 {100*b['pass10']:.2f} / top-1 {100*b['pass1']:.2f} vs jpp.py {100*a['pass10']:.2f} / {100*a['pass1']:.2f}; "
             f"summary numbers equal: {all(a[k] == b[k] for k in ('pass10','pass1','pass10_unf','pass1_unf'))}")
for kind in ("filtered", "unfiltered"):
    n, tot, mx = ndiff("x1_gate_JPP0_f4_test", "x1_gate_jppplain_f4_test", kind)
    L.append(f"- for information: w1_alens.py JPP0 (the registered J++ row) vs plain jpp.py, readout_{kind}.csv: {n} of {tot} ranks differ (max {mx}); w1_alens normalises the transported vector, which moves deep ranks through the final norm's epsilon / bf16")
    n, tot, mx = ndiff("w1_9b_JPP0_f4_test", "x1_gate_JPP0_f4_test", kind)
    L.append(f"- for information: registered GPU run vs CPU rerun, readout_{kind}.csv: {n} of {tot} ranks differ (max {mx}); summary numbers equal (table above)")
reg = {k: (R / "w1_9b_JPP0_f4_test" / f"readout_{k}.csv") for k in ("filtered", "unfiltered")}
for kind in ("filtered", "unfiltered"):
    same = rows("w1_9b_JPP0_f4_test", kind) == rows("x1_gate_JPP0_f4_test", kind)
    L.append(f"- registered GPU run vs CPU rerun, readout_{kind}.csv identical row by row: {'yes' if same else 'no'}")
t = Path("/workspace/o-lens-improvement/runs/x1/evlogs/gate_times.txt")
L += ["", "CPU wall time per run: " + ("; ".join(x for x in t.read_text().split("\n") if x) if t.exists() else "n/a"),
      "", f"**GATE {'PASSED' if ok_all else 'FAILED'}**"]
Path("/workspace/o-lens-improvement/runs/x1/gate.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
PY
