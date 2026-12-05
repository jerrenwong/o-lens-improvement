# lam rule: fixed lam = 1 vs fit-split lam (J++ + V0), 9B and 2B

## Summary
- Models with a dev path + J++ + existing U CE map: 2 (Qwen3.5-9B, 2B). 27B: none (see task 5).
- Fit search picks lam 0.5 on both models. lam 1 minus fit lam, item-level dev hit@10: 9B +1.6 [0.0, +3.7], 2B +0.6 [-2.6, +3.8] (CI includes 0 on both).
- Item-level dev hit@1: 9B +2.0 [-0.8, +4.9]; 2B +6.4 [+3.2, +10.3] (excludes 0 on 2B only).
- Probes: lam 1 improves more than it worsens on both models: v1 9B +2/-0, 2B +17/-0; v2 9B +8/-1, 2B +27/-0.
- Fit search is unstable under prompt bootstrap: 9B picks 0.5 in 59%, 1.0 in 39%; 2B spreads over 0.3/0.5/1/2 (23/44/11/22%). Not shown: that lam 1 is best; lam 2 beats lam 1 on 9B dev p@10 and probes (task 2, descriptive).

## Verify
- 9B lam 1 dump `jpp_a_lens_mp1_v0_u98k_lam1`: 67.2 / 46.6, v1 108/121, v2 131/150 = table_9b.md.
- 9B fit-lam dump `jpp_a_lens_u_ce_98k` (w9_alens, map V0 as both maps = unit(V0 h)): 66.2 / 43.9, v1 106, v2 124 = table_9b.md.
- Fit-lam re-run here (`lam_fitdump.py`, same ranks path + `choose`): chosen 0.5 on 9B and 2B; its dev summary equals the existing fit dumps to 4 decimals (9B 0.6620/0.4394, 2B 0.5705/0.3276). So the existing 2B fit dump is lam 0.5.
- Bootstrap `stab` on all fit prompts reproduces the logged choice (0.5) on both.

## Task 1 + 4: lam 1 minus fit lam (0.5)
Weighted = evaluator summary.json (task-macro, item-weighted pass@k; the "dev p@10/p@1" of mp1_table). Item-level = bench-dev items of the qual dump, best-layer hit, unweighted item mean; paired bootstrap 2000, seed 0 (mp1_table.boot). No CI for weighted.

| model | weighted p@10 lam1 / fit / diff | weighted p@1 lam1 / fit / diff | n items | item hit@10 lam1 / fit | diff [95% CI] | item hit@1 lam1 / fit | diff [95% CI] | v1 lam1 / fit, +/- | v2 lam1 / fit, +/- |
|---|---|---|---|---|---|---|---|---|---|
| 9B | 67.2 / 66.2 / +1.0 | 46.6 / 43.9 / +2.6 | 246 | 69.5 / 67.9 | +1.6 [+0.0, +3.7] | 47.6 / 45.5 | +2.0 [-0.8, +4.9] | 108 / 106 of 121, +2 -0 | 131 / 124 of 150, +8 -1 |
| 2B | 60.8 / 57.0 / +3.8 | 36.9 / 32.8 / +4.1 | 156 | 62.2 / 61.5 | +0.6 [-2.6, +3.8] | 39.1 / 32.7 | +6.4 [+3.2, +10.3] | 96/131 / 80/132, +17 -0 | 83 / 56 of 150, +27 -0 |

- Fit dumps = existing `jpp_a_lens_u_ce_98k` (9b, 2b; w9_alens). 2B with the new mp1_alens lam 0.5 dump as fit side: same dev numbers, v1 96 vs 78/131 (+18 -0), v2 83 vs 57 (+26 -0).
- 2B old fit dump has v1 n 132 (one more item counted not-next; old dump), hence the n mismatch.

## Task 2: description over lam (J++ + V0, mp1_alens MP1_W=lam; not a selection)
| model | lam | dev p@10 | dev p@1 | v1 | v2 |
|---|---|---|---|---|---|
| 9B | 0 (J++) | 61.4 | 38.7 | 86/121 | 88/150 |
| 9B | 0.25 | 65.1 | 41.6 | 101/121 | 109/150 |
| 9B | 0.5 | 66.2 | 43.9 | 106/121 | 123/150 |
| 9B | 1 | 67.2 | 46.6 | 108/121 | 131/150 |
| 9B | 2 | 68.6 | 46.0 | 110/121 | 135/150 |
| 2B | 0 (J++, fresh) | 55.8 | 31.4 | 38/131 | 7/150 |
| 2B | 0.25 | 58.4 | 31.5 | 62/131 | 26/150 |
| 2B | 0.5 | 57.0 | 32.8 | 78/131 | 57/150 |
| 2B | 1 | 60.8 | 36.9 | 96/131 | 83/150 |
| 2B | 2 | 55.9 | 34.3 | 103/131 | 95/150 |

Dev = weighted summary. 9B lam 0.5 v2 123 here vs 124 in the w9_alens fit dump (different code path, same lens; one item flips).

## Task 3: stability of the fit-split search
Per-prompt fit scores per lam on the full GRID {0, .05, .1, .2, .3, .5, 1, 2} computed once (`runs/mp1/lam/fit_<tag>.json`), prompts resampled 500x (seed 0), frozen rule (max p1 + p10 task-macro, ties -> smaller lam).

| model | fit prompts (tasks) | full-sample pick | 0.2 | 0.3 | 0.5 | 1.0 | 2.0 | others |
|---|---|---|---|---|---|---|---|---|
| 9B | 75 (5) | 0.5 | 2 | 10 | 294 | 193 | 1 | 0 |
| 2B | 52 (5; poetry 2, multihop 3) | 0.5 | 6 | 114 | 218 | 53 | 109 | 0 |

- 9B full-sample p@10 ties at lam 0.5 and 1.0 (0.6117); 0.5 wins on p1 by 0.003 (0.3748 vs 0.3715).

## Task 4b: the odd 2B J++ dumps
- Fresh dumps (`runs/qual/2b{,_v2}/jpp_lam_fresh.json`, alens.py ALENS_BASE=JPP0): dev 55.8 / 31.4, v1 38/131, v2 7/150. Identical item hits to the old `jpp` dumps (paired diff 0, +0 -0).
- Same probe files (probes_v1 / probes_v2, same 165 ids). Old v1 n 132 vs 131: one item flagged is_next differently in the old dump; no hit changes.
- Verdict: a real number, not stale and not a different probe set. 2B J++ top-10 mostly shows literal context words (e.g. " country", " nation" for the Einstein probe).

## Task 5: other models
None without fitting: 27B has J++ (`jpp27b_released.pt`) and ridge U maps (`.hf27/ask5/E_27b_s5.pt`) but no U CE 98k map and no dev path in `auto/evaluate.py` (27B only in evaluate_v4.py, v4 prompts are off-limits). Gemma / OLMo maps have no J++.

## Files
- scripts/mp1/lam_fitdump.py, lam_jobs.sh, lam_analyze.py
- runs/mp1/lam/{fit_9b,fit_2b,stab_9b,stab_2b}.json, pair.jsonl, desc.jsonl
- dumps runs/qual/{9b,2b}{,_v2}/jpp_a_lens_mp1_v0_u98k_lam{0_25,0_5,2}.json, runs/qual/2b{,_v2}/jpp_lam_fresh.json
- GPU: lamA 2 min, lamB 30 min (1x H100).
