#!/bin/bash
# WorkspaceBench judging env on the CPU hub (wong_main). Judging only: no torch, no residuals, no GPU.
#   bash /workspace/o-lens-improvement/scripts/wsb/setup_hub.sh        # idempotent; FORCE=1 reinstalls
# Everything lives on /workspace (hub root disk is nearly full): see env.sh (WSB_HUB=1) for the layout.
#   $WSB_ENV/site       pinned base deps of the benchmark (uv.lock, no extras: openai, anthropic, numpy, pydra...)
#   hub_cache/{uv,pip,wsb_cache}; TMPDIR=/dev/shm/wsb_tmp (RAM)
# /workspace has no exec bits, no symlinks, no hard links, so no venv: `uv pip install --target` (copy mode) for
# the system /usr/bin/python3.12, which env.sh's WPY_CMD / WSBENCH_CMD run with PYTHONPATH (benchmark src read in
# place, site, scripts/wsb/hub_boot (sitecustomize: `import wsb_or_ledger`), scripts/wsb).
# Offline checks (no key, no LLM call): imports, torch absent, ledger hook installed, `wsbench check judge_dry_run`.
set -euo pipefail
export WSB_HUB=1
source /workspace/o-lens-improvement/scripts/wsb/env.sh
mkdir -p "$WSB_ENV" "$UV_CACHE_DIR" "$PIP_CACHE_DIR"
REQ=$WSB_ENV/requirements.txt
uv export --project "$WSB_SRC" --frozen --no-dev --no-emit-project --no-hashes --format requirements-txt > "$REQ"
STAMP=$WSB_ENV/site/.installed_from
if [ "${FORCE:-0}" = 1 ] || [ ! -f "$STAMP" ] || ! cmp -s "$REQ" "$STAMP"; then
  [ -d "$WSB_ENV/site" ] && [ "${FORCE:-0}" = 1 ] && rm -rf "$WSB_ENV/site"   # no reinstall over existing files
  [ -d "$WSB_ENV/site" ] && [ -f "$STAMP" ] && { echo "requirements changed: rerun with FORCE=1"; exit 3; }
  uv pip install --python "$WPY" --target "$WSB_ENV/site" --compile-bytecode --no-deps -r "$REQ" -q
  cat "$REQ" > "$STAMP"
fi
echo "env: $(du -sh "$WSB_ENV" | cut -f1) in $WSB_ENV; uv cache $(du -sh "$UV_CACHE_DIR" | cut -f1)"
env -u OPENROUTER_API_KEY WSB_OR_LEDGER=$TMPDIR/hub_check_ledger.jsonl "${WPY_CMD[@]}" - <<'EOF'
import importlib.util, sys, openai, anthropic, numpy, wsbench, wsbench.llm as llm
print("python", sys.version.split()[0], "| wsbench", wsbench.__file__, "| openai", openai.__version__,
      "| numpy", numpy.__version__)
print("torch importable:", importlib.util.find_spec("torch") is not None,
      "| transformers importable:", importlib.util.find_spec("transformers") is not None)
assert "_install" in llm._openrouter_once.__qualname__, "wsb_or_ledger hook NOT installed"
print("wsb_or_ledger hook installed:", llm._openrouter_once.__qualname__)
EOF
rm -f "$TMPDIR/hub_check_ledger.jsonl"
cd "$WSB_SRC"
env -u ANTHROPIC_API_KEY -u OPENROUTER_API_KEY "${WSBENCH_CMD[@]}" check judge_dry_run > "$TMPDIR/hub_check.log" 2>&1 \
  && echo "check judge_dry_run: ok ($(tail -1 "$TMPDIR/hub_check.log"))" \
  || { echo "check judge_dry_run FAILED: see $TMPDIR/hub_check.log"; tail -5 "$TMPDIR/hub_check.log"; exit 1; }
