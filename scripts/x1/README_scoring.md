# x1 scoring (Task 1): gate, read-out wrapper, held-out scoring, tables

All runs use the fixed scorer `auto/evaluate.py`. On the hub CPU it is executed by `scripts/x1/x1_cpu_eval.py`
(same source, three textual substitutions: device cpu, lite model from `.hf27/cpu9b`, lens files labelled with that
folder; 9B only). On a pod set `X1_PY=/root/jpp_lens/.venv/bin/python` and the scripts call `auto/evaluate.py` itself.

| file | role |
|---|---|
| `auto/candidates/x1_lens.py` | shared wrapper: env `X1_LENS` (INTERFACE lens file or `identity`), `X1_CONST`; out = h W^T (+ b) |
| `scripts/x1/x1_convert.py` | write an existing lens as an INTERFACE file (`released JPP|J`, `matrix <file>`) |
| `scripts/x1/x1_cpu_eval.py` | auto/evaluate.py on CPU |
| `scripts/x1/x1_score.sh` | `<tag> <lens file|identity> <stem>` -> `auto/runs/<stem>_{f4,f1}_heldout` |
| `scripts/x1/x1_table.py` | `table` (dev/test/pooled, 3 filters, mean over layers, per layer, per task) and `diff` (bootstraps) |
| `scripts/x1/x1_gate.sh` | gate -> `runs/x1/gate.md` |
| `scripts/x1/x1_refrows.sh` | reference rows -> `runs/x1/reference_rows.md` |

## Commands (hub CPU)
```bash
cd /workspace/o-lens-improvement
bash scripts/x1/x1_gate.sh                                   # runs/x1/gate.md
bash scripts/x1/x1_score.sh 9b .hf27/x1/lenses/9b/<file>.pt x1_9b_<lens>_n<N>    # one lens, f4 + f1, held-out
bash scripts/x1/x1_refrows.sh                                # all reference rows + table (several hours on CPU)
python3 scripts/x1/x1_table.py table "A=x1_9b_a_n128" "B=x1_9b_b_n128" --out runs/x1/<name>.md
python3 scripts/x1/x1_table.py diff "A=x1_9b_a_n128" "B=x1_9b_b_n128" --pair "A-B" --check-r2boot --out runs/x1/<name>_diff.md
```
Other candidates through the same script: `X1_CAND=auto/candidates/<c>.py <its env> bash scripts/x1/x1_score.sh 9b - <stem>`.

## Commands (GPU pod, from the hub)
```bash
fleet run <pod> x1score --cd /workspace/o-lens-improvement -- \
  "X1_PY=/root/jpp_lens/.venv/bin/python bash scripts/x1/x1_score.sh 9b .hf27/x1/lenses/9b/<file>.pt x1_9b_<lens>_n<N>"
fleet run <pod> x1refs --cd /workspace/o-lens-improvement -- "X1_PY=/root/jpp_lens/.venv/bin/python bash scripts/x1/x1_refrows.sh"
fleet run <pod> x1gate --cd /workspace/o-lens-improvement -- "X1_PY=/root/jpp_lens/.venv/bin/python bash scripts/x1/x1_gate.sh"
```
(2B lenses need the pod: the hub only holds the 9B final norm + unembedding.)

## Notes
- Full filter = f4 filtered CSV; benchmark filter = f1 filtered CSV; no filter = the f4 run's unfiltered CSV.
- Dev / test are computed from the held-out run's per-row CSV with `auto/split_9b.json`; pooled is asserted equal to summary.json.
- `diff`: r2_boot's scheme (within-task resampling, 5,000 draws, default_rng(0)); the test-half column restricts the
  items to the test split before resampling. `--check-r2boot` asserts the pooled column equals r2_boot's output.
