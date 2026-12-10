# x1 Jacobian lenses (J++ single / J++ 8 experts) for Task 1

Files: `x1_jfit.py` (fitter + router), `x1_jpost.py` (lens files), `x1_jtime.sh` (4-example timing),
`x1_jlaunch.sh` (pod sequence), `tests_j/` (CPU tests; results in `runs/x1/j/cpu_tests.json`).

## What one sweep computes

Notation: h_l[p] = block-l output at token p; h_L = final-block output (the stock target, `relative_end_transport_layer=-1`);
S = sources = prefix tokens with index >= 3; T = target positions; backward rules = rlens (LRP surgery) unless `--lrp none`.

For each source p:  G_p = d( sum_{q in T} h_L[q] ) / d h_l[p]   (rows = target dims, a [d, d] matrix)

| layout | text | T | so G_p = |
|---|---|---|---|
| next_all | prefix + continuation, raw | every token from index 3 to the end | sum over q >= p of dh_L[q]/dh_l[p] (causality) |
| next_end | prefix, raw | last prefix token | dh_L[P-1]/dh_l[p] |
| asked | `build_question(tok, prefix, "unstated")` | last prompt token | dh_L[last]/dh_l[p], p = in-prompt passage tokens [3:] (in-context tokenisation; per example `inprompt_match` records whether in-prompt tokens [1:] equal raw prefix_ids[1:]) |
| asked_nextword / asked_reply | same, labels "nextword" / "reply" | last prompt token | as asked |

Accumulated per K=8 expert e (router on the source activation at p, per layer): R_e = sum_{p in e} G_p, c_e = #positions.

- Lens files store W as float16 (INTERFACE); sums and snapshots are fp32.
- **jpp_single**: W_l = sum_e R_e / sum_e c_e (position-weighted mean over all sources of all examples; no labels).
- **jpp_experts**: J_e = R_e / c_e (an expert with < 50 positions gets the pooled matrix), W_l = sum_e w_le J_e with w
  fitted by the stock `fit_weights` on the 75 FIT items (`fit:0`). Weights json beside the lens.
Both forms come from the same sums; the experts form adds only the weight fit (minutes).

## Normalisation vs the authors' estimator

Same as stock `ExpertJacobianTrainer`: the cotangent is 1 at every target, so each source gets the SUM (not mean) over its
later targets, and the experts/pooled matrices are means over source positions. Difference from the stock J++ fit:
the stock target set equals the source set (kept positions, skip 16, sequence 128 of WikiText); in next_all the targets
also cover the 32 continuation tokens, so every prefix source has 32+ targets and early sources weigh more (more
targets). The one-target layouts have no such weighting.

## Snapshots and resume

`<out>/snap_n{64,128,256,512,1024}` hold the stock `experts_K8_checkpoint.pt` + `info.json` (ids, per-example timing).
A block [n0, n) is `--snap snap_n<n> --minus snap_n<n0>` (draw n0/(n-n0)). Resume slots `slot0/slot1` every 16 examples
(X1_EVERY) + `resume.json`; rerunning with a larger `--n` continues from the pointer. Files are written in place
(network volume). Each K=8 checkpoint on 9B is about 3.8 GB (7 layers x 8 x 4096^2 fp32), so a run to 1,024 keeps
about 23 GB (5 snapshots + 1 slot). The pooled sum is the sum of the expert sums (no separate K=1 router).

## Memory and speed

- Prefix cache (ao1): tokens before the first source run without a graph; gc after every example (fitwrap fix).
  GPU cap X1_MEM_GB (default 70).
- Graph length per example: next_all ~ P-3+32 tokens (8 to 77), next_end ~ P-3, asked ~ P-3 plus the tail after the
  passage (~10 tokens). Backward cost ~ (d / rpp) passes over that graph.
- Expected from earlier measurements on 9B (fix with `x1_jtime.sh`): asked ~ 40-60 s (earlier 96 s on prompts with 41
  passage tokens of graph + longer passages), next_end ~ 20-30 s, next_all ~ 40-60 s per example at rpp 16-32;
  peak 40-66 GB.

## Order on a pod

```
bash scripts/x1/x1_jlaunch.sh 9b routers
bash scripts/x1/x1_jtime.sh 9b 16 32          # pick RPP
RPP=<r> bash scripts/x1/x1_jlaunch.sh 9b pilots
RPP=<r> bash scripts/x1/x1_jlaunch.sh 9b to256
RPP=<r> bash scripts/x1/x1_jlaunch.sh 9b to1024
bash scripts/x1/x1_jlaunch.sh 9b check         # reproduce runs/w3/9b/lens/unsK1_n128.pt / unsA5_n128.pt
```
(each through `fleet run <pod> <job> --cd /workspace/o-lens-improvement -- "..."`).
