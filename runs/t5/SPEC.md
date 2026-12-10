# Task 5: read-time centring, pre-specified analysis

Written 2026-12-10 BEFORE any scoring. Plan: `/workspace/fleet/projects/o-lens/PLAN_task5_centring.md`
(orchestrator decisions: arms 1-4 only, alpha 1 and 0.5, set B = Task 6 pairs half A, set C written by the agent and checked by the orchestrator before freezing).
Code `scripts/t5/`, candidate `auto/candidates/t5_centre.py`, data `.hf27/t5/`.

## Operation
centred(p) = unit(L(h_p)) - alpha * mean_{q in C(p)} unit(L(h_q)), unit = divide by RMS; result -> final norm + unembedding.
C(p) = EARLIER: every earlier token q of the same prompt with index 3 <= q < p. If |C(p)| < 2 the output is left raw and counted as "not centred".
alpha in {0, 0.5, 1}; alpha = 0 is the raw lens (check: ranks identical to the raw lens).

| arm | output |
|---|---|
| 1 | J++ released: unit(J++ h) centred |
| 2 | A-lens (w9 U CE 98k map `.hf27/w9/maps/E_9b_spec_lin_ce_98k.pt` in both slots): unit(unit(m h)+unit(m h)) centred |
| 3 | unit(J++ h) + [A(h) centred] (equal weight 1, fixed) |
| 4 | [unit(J++ h) centred] + [A(h) centred] |

## Controls (replace the mean vector m(p) of each centred term)
- other-prompt: m taken from the EARLIER tokens of a different prompt of the same set (fixed random derangement, seed 0, among prompts with >= 2 earlier tokens).
- dataset-mean: one vector per layer and term = mean of unit(L(h)) over every token with index >= 3 of the prefixes of pool validation ids 0..1999 (`runs/x1/pool_100k.json`); never benchmark items.
- random-direction: a fixed random unit direction per layer and term (seed 0) scaled to the norm of the true m(p).

## Sets
- A. J-lens benchmark held-out items (156 dev + 153 test, 9B), full filter (f4), top-10 and top-1 (best over layers, as Task 1) and the mean over layers, per task.
  Every arm x alpha x control; paired bootstrap against the raw lens of the same arm (`scripts/x1/x1_table.py diff`); lists of (item, concept) gained / lost at top-10 per task. Runs `t5_9b_*`.
- B. `probes/twohop_pairs_v1.json` half A only (prefix "Fact: "), positions: last token of the descriptor and last token of the prompt.
  Statistic = needed-bridge hit minus associated-bridge hit, any layer, top-1 next-token exclusion, cluster bootstrap over subjects (2,000, seed 0), exactly as `runs/t6/SPEC.md` P1 (and P2 reported). Arms 1-4, alpha 1 and 0.5, raw vs centred; controls for the arm with the largest centred gap at the descriptor only.
- C. `probes/t5_setC_v1.json` (12 transcripts, notes fixed in advance; frozen after orchestrator check). Every token, arms 1-4 raw and centred (alpha 1 and 0.5): first position where X is in the top 10 (f4 groups) at any layer, and whether that is before T; repetition = share of top-10 slots (any layer pooled: per layer, then mean) repeated from the previous position. `runs/t5/examples_C.md`: lists at T-2, T-1, T, T+1, T+2.
- D. WorkspaceBench stored 27B activations: only if stored activations and 27B maps exist and no judge/API is needed; otherwise skipped and reported.

## Expectations written in advance (plan; not pass marks)
- A: centring J++ lowers the score on tasks whose answer IS the theme (association) and helps little elsewhere.
- B: the two-hop gap widens somewhat.
- C: fewer repeated words across positions; marked content nearer token T.

## What would count against centring (stated as observations, answered point by point in results.md)
1. The wrong-prompt mean does the same as the right one.
2. On set A the items lost outnumber the items gained for every lens, and set B's gap does not widen.
3. On set C the marked content disappears along with the repeated words.

No verdict thresholds. Nothing tuned on scored items. Half B of the two-hop pairs is never loaded.

## Set C rules (added 2026-12-10 after the orchestrator's check, before any read-out of set C)
See `probes/t5_setC_v1_README.md` "Frozen": classes surprise (7) / inferable (5, with earliest clue E); c11 T = "close".
Measures per transcript x arm x (raw, centred alpha 1 and 0.5): first X position relative to T (and E); X at T; false early hits
(surprise, positions < T); early inference hits (inferable, positions in [E, T)); repetition share; background-word share. Counts per class.
