cd /workspace/o-lens-improvement
export X1_PY=/root/jpp_lens/.venv/bin/python X1_FILTERS=f1 X1_FORCE=1 CUDA_VISIBLE_DEVICES=0
L=.hf27/x1/lenses/9b
bash scripts/x1/x1_score_ram.sh 9b $L/ref__released_jpp.pt x1v_new_jpp
X1_CONST=1 bash scripts/x1/x1_score_ram.sh 9b $L/map__asked__nall__ce.pt x1v_new_mapasked
/root/jpp_lens/.venv/bin/python - <<'PY'
R = "/workspace/o-lens-improvement/auto/runs/"
def rows(n, k): return [",".join(c for i, c in enumerate(l.split(",")) if i != 1) for l in open(f"{R}{n}/readout_{k}.csv").read().splitlines()]
for a, b in [("x1b_ref__released_jpp_f1_heldout", "x1v_new_jpp_f1_heldout"), ("x1b_map__asked__nall__ce_f1_heldout", "x1v_new_mapasked_f1_heldout")]:
    print(a, [k + (" identical" if rows(a, k) == rows(b, k) else " DIFFER") for k in ("filtered", "unfiltered")])
PY
echo batchcheck2 done
