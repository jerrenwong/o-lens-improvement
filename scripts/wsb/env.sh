# Shared paths for the WorkspaceBench (wsb) pipeline. `source` it; it sets variables only (WSB_HUB=1: also mkdir of its tmp/cache dirs).
R=/workspace/o-lens-improvement
WSB=$R/scripts/wsb                                  # these scripts
WSB_TAR_SRC=$R/.hf27/wsb/src/workspace-bench-main   # benchmark source, extracted from the GitHub tarball (2026-11-27)
# Hub override (WSB_HUB=1, CPU hub wong_main, judging only; setup_hub.sh builds it). Nothing on hub local disk:
# /workspace has no exec bits and no symlinks, so there is no venv: the system python3.12 runs with the pinned,
# torch-free packages of the benchmark (uv.lock, no extras) on PYTHONPATH, the benchmark source read in place
# from $WSB_TAR_SRC, and hub_boot/sitecustomize.py doing the pod .pth's `import wsb_or_ledger`. Unset: pod path.
WSB_HUB=${WSB_HUB:-0}
if [ "$WSB_HUB" = 1 ]; then
  WSB_HUB_DIR=${WSB_HUB_DIR:-$R/.hf27/wsb}
  WSB_SRC=${WSB_SRC:-$WSB_TAR_SRC}
  WSB_ENV=${WSB_ENV:-$WSB_HUB_DIR/hub_env}          # $WSB_ENV/site: `uv pip install --target` of the base deps
  export UV_CACHE_DIR=${UV_CACHE_DIR:-$WSB_HUB_DIR/hub_cache/uv}
  export PIP_CACHE_DIR=${PIP_CACHE_DIR:-$WSB_HUB_DIR/hub_cache/pip}
  export WSB_CACHE=${WSB_CACHE:-$WSB_HUB_DIR/hub_cache/wsb_cache}   # nyt_connections' pinned answers file
  export HF_HOME=${HF_HOME:-$WSB_HUB_DIR/hub_cache/hf}
  # TMPDIR in RAM (tmpfs, not the hub disk; holds only the run's slot/pacer lock files and bash heredocs).
  # Not /workspace: geesefs breaks unlink-while-open (bash heredocs "Stale file handle", tempfile.TemporaryFile
  # ENOENT; checked 2026-12-02), though flock works there.
  export TMPDIR=${WSB_HUB_TMP:-/dev/shm/wsb_tmp}
  export UV_LINK_MODE=copy
  mkdir -p "$TMPDIR" "$WSB_CACHE"
fi
WSB_SRC=${WSB_SRC:-/root/wsb_src}                   # pod-local copy of the benchmark (banks in evals/ beside src/)
WSB_ENV=${WSB_ENV:-/root/wsb_env}                   # pod-local uv env of the benchmark (+ .pth bridge to /root/jpp_lens)
WPY=$WSB_ENV/bin/python
WSBENCH=$WSB_ENV/bin/wsbench
WPY_CMD=("$WPY"); WSBENCH_CMD=("$WSBENCH")          # how to run them (arrays: the hub needs a prefix)
if [ "$WSB_HUB" = 1 ]; then
  WPY=${WSB_HUB_PY:-/usr/bin/python3.12}
  WSBENCH=""
  WPY_CMD=(env "PYTHONPATH=$WSB_SRC/src:$WSB_ENV/site:$WSB/hub_boot:$WSB" PYTHONNOUSERSITE=1 "$WPY")
  WSBENCH_CMD=("${WPY_CMD[@]}" -m wsbench)          # = the console script; children re-run sys.executable -m wsbench
fi
JPY=/root/jpp_lens/.venv/bin/python                 # our project env (torch, transformers, workspace_lens)
STORE=${STORE:-$R/.hf27/wsb/store}                  # residual store (wsbench.produce.store layout), persistent
RO_ROOT=${RO_ROOT:-$R/.hf27/wsb/readouts}           # readouts/<lens>/<family>.jsonl (+ .meta.json)
JUDGED_ROOT=${JUDGED_ROOT:-$R/runs/wsb}             # judged/<judge tag>/<lens>/<family>/{results.json,cells.jsonl}
# HF cache must be pod-local: /workspace keeps no symlinks and the hub cache is built from them.
export HF_HOME=${HF_HOME:-/root/hf_wsb}
export UV_CACHE_DIR=${UV_CACHE_DIR:-/root/.cache/uv}
export TMPDIR=${TMPDIR:-/tmp}                        # `wsbench run` needs flock in $TMPDIR: keep it local
export PYTHONDONTWRITEBYTECODE=1
GRID="20,24,28,32,36,40,44,48,52,56,60"            # the benchmark's 11-layer read grid (docs/producing_readouts.md)
ALENS_LAYERS="24,32,40,48,56"                       # grid layers where the A-lens maps exist (8..56 step 8)
FAST_FAMILIES="arithmetic_intermediates,association_hard,buggy_code,chain_intermediates,conjunctive_association,hinted_cutoff,introspection,knowledge_cutoff,model_multihop,model_specific_directed_modulation,moral_rationale,multi_concept_directed_modulation,nyt_connections,poetry,relational_multihop,role_bound_association,user_modeling_hard,wrong_intermediate"
