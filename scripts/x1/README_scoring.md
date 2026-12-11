## LOAD-ONCE BATCH SCORER (pod; preferred for plain lens files)
`CUDA_VISIBLE_DEVICES=<gpu> PYTHONPATH=$PWD/src HF_HUB_OFFLINE=1 /root/jpp_lens/.venv/bin/python scripts/x1/x1_score_batch.py --tag <9b|2b> --prefix <yourprefix_> --lens a.pt b.pt ... [--filters f4,f1] [--const auto|on|off|both]`
Keep running and pick up new files: `--glob '<path pattern relative to the repo>' --loop` (locks auto/runs/<run>.lock; stops after 3 idle minutes-long passes). Run name = <prefix><file stem>[__noconst]_<filter>_heldout.
Verified identical (both CSVs row by row, summary numbers) to auto/evaluate.py on released J++, map__asked__nall__ce (constants on/off) and jpp_experts__next_all__n256, f4 and f1. About 35-55 s per lens-filter after a ~2 min start, vs ~4 min per run before. Plain lens files only; custom candidates use the fast path below.

## FAST PATH (RAM disk), pod only
`X1_GPU_GUARD=1 X1_GPU_ONLY=<gpu> X1_FILTERS="f4 f1" bash scripts/x1/x1_score_ram.sh <9b|2b> <lens.pt | identity | -> <your_prefix_stem>`   (other candidates: `X1_CAND=auto/candidates/<c>.py <its env>`; uses `OLENS_SKIP_BASE=0` if the candidate copies ctx.J/JPP rather than indexing them)
Direct use: `OLENS_STATIC=/dev/shm/olens/static OLENS_SKIP_BASE=1 OLENS_RUNS=/dev/shm/olens/runs /root/jpp_lens/.venv/bin/python auto/evaluate_ram.py <usual evaluate.py args>`, then copy /dev/shm/olens/runs/<name>/ to auto/runs/<name>/.
Static mirror (bench + baselines, 9B and 2B; v4 benches): /dev/shm/olens/static/ (same relative paths). Verified identical CSVs and summary.json; 9B held-out run 706 s -> 229 s.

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

## Pod queue, tables, reading dump (added 10 Dec)
- **Scoring queue (pod):** `X1_PY=/root/jpp_lens/.venv/bin/python bash scripts/x1/x1_score_all.sh`.
  - It scores every lens in `.hf27/x1/lenses/9b` that has no finished run. A lens re-written after its run is re-scored.
  - Order: jpp_* (f4 then f1); maps with targets next_end, next_same and asked at the main sizes (CE, then ridge, then no constants, all f4); f1 for those; every other map file.
  - It works in passes, sleeps 5 minutes between passes and stops after 3 idle passes.
  - GPU guard: GPU 0 only (`X1_GPU_ONLY=0`). Before each run it waits (30 s polls, up to 20 min) for >= 25 GB free.
  - `--plan` prints the queue without running anything.
- **Launch with a stale-copy check:** write `md5sum <scripts>` to a file under /workspace, then start a tmux session that runs `md5sum -c` first (see `runs/x1/evlogs/chain1.sh`).
- **Result tables:** `env -u PYTHONPATH python3 scripts/x1/x1_tables_b.py [64 128 256]` writes `runs/x1/table1_n<N>.md`, `table2_n<N>.md` and `curves.md` from whatever runs exist. Rows without a run are listed as missing.
- **Reading dump:**
  - The model's own next tokens: once on the pod, `bash scripts/x1/x1_model_next.sh` writes `runs/x1/reading/model_next_9b.json`.
  - A batch (hub CPU is fine): `python3.12 scripts/x1/x1_reading_dump.py dump <name> <lens list json> --device cpu`, with the cpuenv PYTHONPATH.
  - Output: `runs/x1/reading/<name>.json`, `<name>_blind.md`, `<name>_key.json`, `<name>_open.md`.
  - `... md <name>` rebuilds the markdown, for example after model_next changes.
- **Map wiring check:** `bash scripts/x1/x1_mapcheck.sh` on the pod.

## For other agents using these scripts (10 Dec, late)
- **Run names:** use your own prefix (t4_, t5_, x1_2b_...). x1_score.sh names runs `<stem>_<filter>_heldout` under auto/runs. Never reuse an `x1_9b_*` stem: those belong to the x1 9B queue.
- **Locks:**
  - The lock scheme exists only inside x1_score_all.py, which runs only x1_9b_* lens files. x1_score.sh itself takes no lock.
  - If you run x1_score.sh in parallel with yourself, claim each run first with `mkdir auto/runs/<run>.lock` and skip it if mkdir fails. Remove the lock when the run ends.
  - A lock older than 30 min with no summary.json may be taken over.
- **x1_score.sh options:**
  - With `X1_PY` set it runs auto/evaluate.py (pod).
  - Set `X1_GPU_GUARD=1 X1_GPU_ONLY=<gpu>` to wait for >= `X1_MIN_FREE` MiB (default 25000) on that GPU before each run.
  - `X1_FILTERS="f4"` limits the filters. `X1_FORCE=1` re-runs even if summary.json exists. `X1_CAND` picks another candidate file.
  - The 2B model: tag `2b`. On the hub CPU only 9B works (scripts/x1/x1_cpu_eval.py); use a pod for 2B.
- **Current GPU budget for x1 9B scoring (coordinator):** 2 workers on GPU 0, 1 on GPU 1, 1 on GPU 2.
- **Tables:**
  - `x1_table.py table|diff` takes `"display name=run stem"` pairs. A stem S means the runs S_f4_heldout and S_f1_heldout; rows without an f4 run are dropped.
  - Dev / test are split with auto/split_9b.json, so a 2B table needs a 2B split. x1_table.py does not handle 2B yet: SPLIT is hard-wired to split_9b.json. Copy the module rather than editing it.
  - Run x1_table.py with `env -u PYTHONPATH python3` on the hub (system pandas).
- **Pod mount:** listing auto/runs on the pod takes about 30 s (2,600 entries). Test single paths instead.
- **Stale files:** the pod can serve a stale copy of a file edited on the hub for a minute or more. Check md5sum before launching.
- **Shared modules:** do not edit x1_score.sh, x1_lens.py or x1_table.py in place. Add new files instead.
