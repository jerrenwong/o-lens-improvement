# ug1: use gate on J++ (Task 2)

Spec: `runs/ug1/SPEC.md` (committed before any data). Pod wong-olens8, GPU 2.

| file | role |
|---|---|
| ug1_data.py | half-A primary TwoHopFact items (md5 half filter first), entity sets (27 mentioned, 27 needed from SPEC) |
| ug1_gate.py | `--pilot` (20 S1 items -> runs/ug1/pilot_units.jsonl) / `--full` (all S1 + ctl_a + entity set -> .hf27/ug1/full_units.jsonl, resumable) |
| ug1_analyze.py | `--pilot` -> runs/ug1/pilot.md; `--full` -> runs/ug1/results.md, results.json, examples.md |
| launch.sh | `fleet run wong-olens8 ug1full --cd /workspace/o-lens-improvement/scripts/ug1 -- "bash /workspace/o-lens-improvement/scripts/ug1/launch.sh --full"` |
| commit.sh | commit with a private index on /dev/shm |

Cached: `.hf27/ug1/means.pt` (layer means), `.hf27/ug1/gen_A.json` (S1 generation checks, half A only).
Note: `fleet run --cd /workspace/o-lens-improvement` can time out in its freshness check (other agents' edits); use `--cd .../scripts/ug1`.
