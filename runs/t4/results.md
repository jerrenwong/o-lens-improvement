# Task 4 results: probability targets (d x d map, loss on the final token distribution)

## Summary (held-out pooled, top-10, full filter f4 unless said)
1. **A-lens side, simple version (full answer distribution, T = 1):**
   - 59.2 vs 61.2 for Task 1's top-10 recipe (-2.0 [-3.4, -0.7]); +5.9 over its ridge start.
   - At n = 1,024 it overfits: 25.6 vs 32.5.
2. **The simple A-lens loses its unfiltered top-1:**
   - 3.3% with no read-time filter and under f1, vs 33.8% under f4.
   - Its first unfiltered guess is "**" on 27 of 30 reading items.
   - Top-10 holds (58.2 unfiltered).
3. **Any fit-time token filter fixes this.**
   - The forms tokens / words / top10 score the same under none / f1 / f4: 60.6 / 60.6 / 60.8 top-10, about 33-34 top-1.
   - Junk in the unfiltered top 10 falls from 14% to 0%.
   - These forms equal the Task 1 recipe, which already reads 60.8 with no filter. Merging word forms adds nothing.
4. **J-lens side, next_same from J++:** every fit falls far below J++ (60.1).
   - free 33.0
   - prox λ = 100: 39.3
   - prox λ = 1: 33.2
   - ridge start: 25.0 (still +4.8 over the tuned lens's 20.2)
5. **next_33 (n = 16,384):**
   - J++ free 33.0, J++ prox 32.8 (prox barely ties the map at this n), ridge start 14.5.
   - Task 1's top-10 next_33 recipe: 12.1.
6. **On the pool's validation rows the J-side fits do their own job well:** the target's top-1 word is in the top 10 for 0.73-0.89 of rows vs 0.14 for J++.
   - The reading dump shows they become next-token predictors: "The, She, It, But..." on association items.
7. **Fit-time filtering on the J-side:**
   - Under f4 it changes little: prox next_same 39.3 / 39.0 / 39.1 / 38.0; next_33 32.8 / 33.8 / 33.8 / 28.7.
   - It closes the no-filter gap: next_same prox none 33.8 -> tokens 38.4 unfiltered; next_33 24.8 -> 32.1.
8. **Temperature, A-lens side:** flat from T = 0.25 to 2. T = 4 hurts (-4.4 none, -3.7 tokens); top-1 targets -1.4 to -2.3.
9. **Temperature, J-lens side:** flatter targets help.
   - next_same prox T = 4: 46.9 (none), 50.4 (tokens); +7.6 / +11.3 over T = 1.
   - next_33 T = 4: 46.3 / 48.2; +13.5 / +14.4. Sharp or one-hot targets hurt next_33 by about 9-11.
   - Even the best J-side fit (50.4) stays about 10 below J++.
10. **Expectations from the plan:**
    - (i) hurts the J-lens side even when held near J++: as expected, and the penalty only softens it.
    - (ii) fit-time filtering closes the no-filter gap on the A-lens side completely: as expected.
    - (iii) small on the A-lens side, but **not** small on the J-lens side: flatter targets recover 8-15 points there.


SPEC: runs/t4/SPEC.md (commit 3e6c87f, amendment for next_33 n = 16,384). Prox sweep: runs/t4/prox_sweep.md. Reading: runs/t4/reading_notes.md.

Row codes: A_ = A-lens side (target asked, ridge start, n = all unless named); S_ = J-lens side, target next_same, n = all; T33_ = J-lens side, target next_33, n = 16,384;
jppfree / jppprox = J++ start free / with prox lambda = 100; ridge = Task 1 ridge start; _T1ridge / _T1recipe = Task 1's ridge map / top-10 CE recipe; Jpp_released = start map of the J++ rows.
Form suffix (exp ii): none / tokens / words / top10. Temperature suffix (exp iii): T0p25 .. T4, Ttop1.

## Experiment (i): simple version (form none, T = 1)

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none_all | 59.4 / 33.4 | 59.0 / 34.1 | **59.2** / 33.8 | 35.6 / 11.8 | `t4_9b_t4__asked__nall__ridge__none__T1_f4_heldout` |
| A_none_n1024 | 24.8 / 3.9 | 26.2 / 3.6 | **25.6** / 3.7 | 7.6 / 1.1 | `t4_9b_t4__asked__n1024__ridge__none__T1_f4_heldout` |
| A_T1ridge_n1024 | 24.8 / 3.9 | 25.3 / 3.6 | **25.2** / 3.7 | 7.3 / 1.0 | `x1_9b_map__asked__n1024__ridge_f4_heldout` |
| A_T1recipe_n1024 | 31.4 / 7.0 | 33.6 / 6.6 | **32.5** / 6.9 | 9.9 / 1.7 | `x1_9b_map__asked__n1024__ce_f4_heldout` |
| S_jppfree | 33.4 / 8.3 | 32.5 / 7.5 | **33.0** / 7.9 | 9.5 / 1.8 | `t4_9b_t4__next_same__nall__jppfree__none__T1_f4_heldout` |
| S_jppprox | 39.0 / 19.1 | 39.8 / 14.1 | **39.3** / 16.6 | 13.2 / 4.2 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f4_heldout` |
| S_ridge | 27.3 / 6.8 | 22.7 / 6.9 | **25.0** / 6.8 | 6.6 / 1.4 | `t4_9b_t4__next_same__nall__ridge__none__T1_f4_heldout` |
| S_jppprox1 | 33.4 / 8.1 | 33.1 / 8.0 | **33.2** / 8.1 | 9.7 / 1.8 | `t4_9b_t4__next_same__nall__jppprox1__none__T1_f4_heldout` |
| T33_jppfree | 33.8 / 12.8 | 32.3 / 13.2 | **33.0** / 13.0 | 10.0 / 2.5 | `t4_9b_t4__next_33__n16384__jppfree__none__T1_f4_heldout` |
| T33_jppprox | 31.0 / 16.0 | 34.7 / 9.0 | **32.8** / 12.6 | 9.1 / 2.8 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f4_heldout` |
| T33_ridge | 13.0 / 2.3 | 16.0 / 3.2 | **14.5** / 2.8 | 3.6 / 0.4 | `t4_9b_t4__next_33__n16384__ridge__none__T1_f4_heldout` |
| A_T1ridge_all | 53.7 / 18.4 | 52.9 / 18.2 | **53.3** / 18.3 | 25.3 / 5.5 | `x1_9b_map__asked__nall__ridge_f4_heldout` |
| A_T1recipe_all | 62.1 / 33.3 | 60.1 / 32.6 | **61.2** / 33.0 | 35.7 / 11.2 | `x1_9b_map__asked__nall__ce_f4_heldout` |
| S_T1ridge | 14.5 / 4.4 | 14.9 / 7.2 | **14.6** / 5.8 | 3.5 / 1.0 | `x1_9b_map__next_same__nall__ridge_f4_heldout` |
| S_T1recipe_tuned | 22.1 / 4.7 | 18.3 / 6.9 | **20.2** / 5.8 | 5.7 / 1.3 | `x1_9b_map__next_same__nall__ce_f4_heldout` |
| T33_T1ridge_n16k | 1.2 / 0.0 | 2.4 / 0.2 | **1.8** / 0.1 | 0.3 / 0.0 | `x1_9b_map__next_33__n16384__ridge_f4_heldout` |
| T33_T1recipe_n16k | 12.7 / 0.0 | 11.4 / 1.7 | **12.1** / 0.8 | 2.3 / 0.1 | `x1_9b_map__next_33__n16384__ce_f4_heldout` |
| Jpp_released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |
| logit | 33.4 / 9.6 | 33.6 / 10.0 | **33.5** / 9.8 | 9.2 / 1.8 | `x1_9b_ref_logit_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none_all | 57.8 / 2.6 | 58.8 / 4.0 | **58.3** / 3.3 | 33.7 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__T1_f1_heldout` |
| A_none_n1024 | 19.4 / 0.5 | 18.7 / 0.0 | **19.1** / 0.3 | 5.9 / 0.0 | `t4_9b_t4__asked__n1024__ridge__none__T1_f1_heldout` |
| A_T1ridge_n1024 | 19.4 / 0.0 | 18.0 / 0.0 | **18.8** / 0.0 | 5.7 / 0.0 | `x1_9b_map__asked__n1024__ridge_f1_heldout` |
| A_T1recipe_n1024 | 29.2 / 4.3 | 28.6 / 5.1 | **29.0** / 4.7 | 8.7 / 1.1 | `x1_9b_map__asked__n1024__ce_f1_heldout` |
| S_jppfree | 32.8 / 8.3 | 30.5 / 7.5 | **31.6** / 7.9 | 9.0 / 1.8 | `t4_9b_t4__next_same__nall__jppfree__none__T1_f1_heldout` |
| S_jppprox | 38.0 / 18.6 | 39.6 / 13.5 | **38.8** / 16.1 | 12.6 / 4.1 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f1_heldout` |
| S_ridge | 26.4 / 6.8 | 20.1 / 6.9 | **23.3** / 6.8 | 6.3 / 1.4 | `t4_9b_t4__next_same__nall__ridge__none__T1_f1_heldout` |
| S_jppprox1 | 32.8 / 8.1 | 31.5 / 7.5 | **32.1** / 7.8 | 9.3 / 1.8 | `t4_9b_t4__next_same__nall__jppprox1__none__T1_f1_heldout` |
| T33_jppfree | 32.0 / 12.7 | 31.7 / 11.7 | **31.9** / 12.2 | 9.5 / 2.1 | `t4_9b_t4__next_33__n16384__jppfree__none__T1_f1_heldout` |
| T33_jppprox | 29.9 / 16.0 | 33.5 / 9.0 | **31.6** / 12.6 | 8.7 / 2.8 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f1_heldout` |
| T33_ridge | 13.0 / 2.3 | 15.9 / 3.2 | **14.4** / 2.8 | 3.5 / 0.4 | `t4_9b_t4__next_33__n16384__ridge__none__T1_f1_heldout` |
| A_T1ridge_all | 48.9 / 0.0 | 46.3 / 0.3 | **47.7** / 0.2 | 20.6 / 0.0 | `x1_9b_map__asked__nall__ridge_f1_heldout` |
| A_T1recipe_all | 62.0 / 33.3 | 59.6 / 32.6 | **60.8** / 33.0 | 35.3 / 11.0 | `x1_9b_map__asked__nall__ce_f1_heldout` |
| S_T1ridge | 13.9 / 4.4 | 14.7 / 7.2 | **14.3** / 5.8 | 3.2 / 1.0 | `x1_9b_map__next_same__nall__ridge_f1_heldout` |
| S_T1recipe_tuned | 21.9 / 4.7 | 18.2 / 6.9 | **20.1** / 5.8 | 5.6 / 1.3 | `x1_9b_map__next_same__nall__ce_f1_heldout` |
| T33_T1ridge_n16k | 1.2 / 0.0 | 2.2 / 0.0 | **1.7** / 0.0 | 0.3 / 0.0 | `x1_9b_map__next_33__n16384__ridge_f1_heldout` |
| T33_T1recipe_n16k | 12.7 / 0.0 | 11.4 / 1.7 | **12.1** / 0.8 | 2.3 / 0.1 | `x1_9b_map__next_33__n16384__ce_f1_heldout` |
| Jpp_released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |
| logit | 32.0 / 9.6 | 32.9 / 7.9 | **32.4** / 8.8 | 8.8 / 1.5 | `x1_9b_ref_logit_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none_all | 57.5 / 2.6 | 58.8 / 4.0 | **58.2** / 3.3 | 33.2 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__T1_f4_heldout` |
| A_none_n1024 | 17.9 / 0.5 | 17.2 / 0.0 | **17.7** / 0.3 | 4.9 / 0.0 | `t4_9b_t4__asked__n1024__ridge__none__T1_f4_heldout` |
| A_T1ridge_n1024 | 17.6 / 0.0 | 15.8 / 0.0 | **16.8** / 0.0 | 4.6 / 0.0 | `x1_9b_map__asked__n1024__ridge_f4_heldout` |
| A_T1recipe_n1024 | 28.5 / 4.3 | 28.6 / 5.1 | **28.6** / 4.7 | 8.5 / 1.1 | `x1_9b_map__asked__n1024__ce_f4_heldout` |
| S_jppfree | 27.1 / 5.1 | 25.4 / 5.9 | **26.3** / 5.5 | 7.0 / 1.2 | `t4_9b_t4__next_same__nall__jppfree__none__T1_f4_heldout` |
| S_jppprox | 34.3 / 14.5 | 33.3 / 9.0 | **33.8** / 11.8 | 9.8 / 2.3 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f4_heldout` |
| S_ridge | 21.9 / 5.1 | 18.3 / 6.9 | **20.2** / 5.9 | 5.4 / 1.3 | `t4_9b_t4__next_same__nall__ridge__none__T1_f4_heldout` |
| S_jppprox1 | 28.1 / 4.9 | 25.6 / 5.9 | **26.9** / 5.4 | 7.1 / 1.3 | `t4_9b_t4__next_same__nall__jppprox1__none__T1_f4_heldout` |
| T33_jppfree | 25.3 / 9.0 | 23.4 / 9.2 | **24.4** / 9.1 | 6.9 / 1.5 | `t4_9b_t4__next_33__n16384__jppfree__none__T1_f4_heldout` |
| T33_jppprox | 24.1 / 8.8 | 25.7 / 5.7 | **24.8** / 7.3 | 6.3 / 1.2 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f4_heldout` |
| T33_ridge | 11.7 / 0.7 | 11.2 / 1.5 | **11.5** / 1.1 | 2.4 / 0.2 | `t4_9b_t4__next_33__n16384__ridge__none__T1_f4_heldout` |
| A_T1ridge_all | 47.1 / 0.0 | 43.9 / 0.3 | **45.5** / 0.2 | 18.8 / 0.0 | `x1_9b_map__asked__nall__ridge_f4_heldout` |
| A_T1recipe_all | 62.0 / 33.3 | 59.6 / 32.6 | **60.8** / 33.0 | 35.3 / 11.0 | `x1_9b_map__asked__nall__ce_f4_heldout` |
| S_T1ridge | 11.9 / 3.4 | 13.0 / 6.0 | **12.4** / 4.6 | 2.7 / 0.7 | `x1_9b_map__next_same__nall__ridge_f4_heldout` |
| S_T1recipe_tuned | 21.9 / 4.7 | 18.0 / 6.9 | **20.0** / 5.8 | 5.6 / 1.3 | `x1_9b_map__next_same__nall__ce_f4_heldout` |
| T33_T1ridge_n16k | 0.0 / 0.0 | 1.5 / 0.0 | **0.7** / 0.0 | 0.1 / 0.0 | `x1_9b_map__next_33__n16384__ridge_f4_heldout` |
| T33_T1recipe_n16k | 12.7 / 0.0 | 11.4 / 1.7 | **12.1** / 0.8 | 2.3 / 0.1 | `x1_9b_map__next_33__n16384__ce_f4_heldout` |
| Jpp_released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |
| logit | 30.8 / 9.6 | 31.2 / 7.8 | **31.0** / 8.7 | 8.2 / 1.5 | `x1_9b_ref_logit_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| A_none_all | 19.6 | 27.9 | 26.5 | 28.2 | 45.8 | 50.3 | 51.0 |
| A_none_n1024 | 6.1 | 4.6 | 2.2 | 3.2 | 11.4 | 14.0 | 11.7 |
| A_T1ridge_n1024 | 4.4 | 4.6 | 2.2 | 3.2 | 11.4 | 14.0 | 11.7 |
| A_T1recipe_n1024 | 6.5 | 7.4 | 3.5 | 4.3 | 13.2 | 16.6 | 17.7 |
| S_jppfree | 7.1 | 8.2 | 5.7 | 3.5 | 10.3 | 16.4 | 15.1 |
| S_jppprox | 10.0 | 12.9 | 11.8 | 8.0 | 13.2 | 20.5 | 16.3 |
| S_ridge | 2.7 | 3.7 | 4.6 | 2.7 | 7.2 | 14.0 | 11.4 |
| S_jppprox1 | 7.4 | 8.8 | 6.0 | 3.5 | 10.7 | 16.5 | 15.0 |
| T33_jppfree | 4.7 | 7.4 | 4.1 | 3.2 | 12.6 | 18.4 | 19.5 |
| T33_jppprox | 4.7 | 9.3 | 6.4 | 4.4 | 10.0 | 13.3 | 15.4 |
| T33_ridge | 3.6 | 2.7 | 2.1 | 1.5 | 2.1 | 5.5 | 7.4 |
| A_T1ridge_all | 11.9 | 15.2 | 13.5 | 13.7 | 34.2 | 46.2 | 42.2 |
| A_T1recipe_all | 20.9 | 27.0 | 26.1 | 27.9 | 45.7 | 50.7 | 51.6 |
| S_T1ridge | 1.4 | 1.9 | 1.1 | 0.6 | 1.1 | 7.6 | 10.8 |
| S_T1recipe_tuned | 3.0 | 3.1 | 3.7 | 2.1 | 5.5 | 12.6 | 9.7 |
| T33_T1ridge_n16k | 0.0 | 0.5 | 0.0 | 0.0 | 0.2 | 1.0 | 0.4 |
| T33_T1recipe_n16k | 2.6 | 1.3 | 0.8 | 0.0 | 1.4 | 3.6 | 6.7 |
| Jpp_released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |
| logit | 7.3 | 5.0 | 2.9 | 1.3 | 7.3 | 21.5 | 19.0 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| A_none_all | 32.9 | 94.4 | 75.0 | 23.4 | 70.1 |
| A_none_n1024 | 6.1 | 51.9 | 26.8 | 9.4 | 33.8 |
| A_T1ridge_n1024 | 6.1 | 51.9 | 26.0 | 9.4 | 32.5 |
| A_T1recipe_n1024 | 9.8 | 63.0 | 38.7 | 10.9 | 40.3 |
| S_jppfree | 0.0 | 53.7 | 47.5 | 0.0 | 63.6 |
| S_jppprox | 1.2 | 64.8 | 45.8 | 3.1 | 81.8 |
| S_ridge | 0.0 | 42.6 | 48.7 | 0.0 | 33.8 |
| S_jppprox1 | 0.0 | 53.7 | 47.5 | 0.0 | 64.9 |
| T33_jppfree | 2.4 | 77.8 | 29.7 | 4.7 | 50.6 |
| T33_jppprox | 2.4 | 64.8 | 32.1 | 6.2 | 58.4 |
| T33_ridge | 2.4 | 35.2 | 4.4 | 3.1 | 27.3 |
| A_T1ridge_all | 22.0 | 87.0 | 69.9 | 18.8 | 68.8 |
| A_T1recipe_all | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| S_T1ridge | 0.0 | 24.1 | 33.5 | 0.0 | 15.6 |
| S_T1recipe_tuned | 0.0 | 31.5 | 42.4 | 0.0 | 27.3 |
| T33_T1ridge_n16k | 1.2 | 3.7 | 1.4 | 0.0 | 2.6 |
| T33_T1recipe_n16k | 1.2 | 35.2 | 2.5 | 3.1 | 18.2 |
| Jpp_released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| logit | 1.2 | 79.6 | 39.7 | 1.6 | 45.5 |

### Paired bootstraps (i)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| A_none_all - A_T1ridge_all | full top-10 | +5.9 [+3.1, +9.0] | +6.1 [+2.0, +10.8] |
| A_none_all - A_T1recipe_all | full top-10 | -2.0 [-3.4, -0.7] | -1.2 [-2.9, +0.0] |
| A_none_n1024 - A_T1recipe_n1024 | full top-10 | -6.9 [-10.5, -3.5] | -7.4 [-13.9, -1.1] |
| A_none_n1024 - A_T1ridge_n1024 | full top-10 | +0.4 [+0.0, +1.1] | +0.9 [+0.0, +2.3] |
| S_jppfree - Jpp_released | full top-10 | -27.1 [-32.2, -22.0] | -26.5 [-33.6, -19.6] |
| S_jppprox1 - Jpp_released | full top-10 | -26.8 [-32.0, -21.8] | -26.0 [-33.1, -19.1] |
| S_jppprox - Jpp_released | full top-10 | -20.7 [-25.5, -16.2] | -19.3 [-25.6, -13.4] |
| S_ridge - S_T1ridge | full top-10 | +10.4 [+6.9, +14.2] | +7.8 [+4.0, +12.4] |
| S_ridge - S_T1recipe_tuned | full top-10 | +4.8 [+2.2, +7.9] | +4.3 [+1.0, +8.6] |
| S_jppprox - S_T1recipe_tuned | full top-10 | +19.1 [+14.7, +23.6] | +21.4 [+15.3, +28.0] |
| T33_jppfree - Jpp_released | full top-10 | -27.0 [-32.0, -22.4] | -26.8 [-33.1, -20.5] |
| T33_jppprox - Jpp_released | full top-10 | -27.3 [-32.8, -21.8] | -24.3 [-32.1, -17.0] |
| T33_ridge - T33_T1recipe_n16k | full top-10 | +2.4 [-0.2, +5.1] | +4.6 [+1.4, +8.9] |
| A_none_all - A_T1ridge_all | full top-1 | +15.4 [+10.9, +20.3] | +15.9 [+9.8, +22.4] |
| A_none_all - A_T1recipe_all | full top-1 | +0.8 [-0.9, +2.9] | +1.5 [-1.0, +5.1] |
| A_none_n1024 - A_T1recipe_n1024 | full top-1 | -3.2 [-5.7, -1.1] | -3.1 [-5.4, -1.2] |
| A_none_n1024 - A_T1ridge_n1024 | full top-1 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| S_jppfree - Jpp_released | full top-1 | -30.2 [-35.0, -25.5] | -30.0 [-36.7, -23.2] |
| S_jppprox1 - Jpp_released | full top-1 | -30.0 [-34.7, -25.4] | -29.4 [-36.3, -22.7] |
| S_jppprox - Jpp_released | full top-1 | -21.4 [-26.0, -16.7] | -23.4 [-30.2, -16.8] |
| S_ridge - S_T1ridge | full top-1 | +1.0 [-0.1, +2.3] | -0.4 [-1.8, +0.9] |
| S_ridge - S_T1recipe_tuned | full top-1 | +1.0 [+0.3, +2.1] | +0.0 [-0.5, +0.5] |
| S_jppprox - S_T1recipe_tuned | full top-1 | +10.9 [+7.7, +14.5] | +7.2 [+4.0, +10.5] |
| T33_jppfree - Jpp_released | full top-1 | -25.0 [-28.6, -21.6] | -24.2 [-29.2, -19.6] |
| T33_jppprox - Jpp_released | full top-1 | -25.5 [-30.1, -20.9] | -28.4 [-35.3, -21.7] |
| T33_ridge - T33_T1recipe_n16k | full top-1 | +1.9 [+0.2, +4.2] | +1.5 [+0.0, +4.6] |
| A_none_all - A_T1ridge_all | bench top-10 | +10.7 [+7.1, +14.4] | +12.5 [+7.0, +18.7] |
| A_none_all - A_T1recipe_all | bench top-10 | -2.5 [-4.0, -1.1] | -0.8 [-2.1, +0.0] |
| A_none_n1024 - A_T1recipe_n1024 | bench top-10 | -9.9 [-13.8, -6.2] | -9.8 [-15.4, -4.9] |
| A_none_n1024 - A_T1ridge_n1024 | bench top-10 | +0.3 [+0.0, +0.9] | +0.7 [+0.0, +1.9] |
| S_jppfree - Jpp_released | bench top-10 | -27.2 [-32.3, -22.4] | -27.6 [-34.8, -20.5] |
| S_jppprox1 - Jpp_released | bench top-10 | -26.7 [-31.8, -21.8] | -26.6 [-33.8, -19.5] |
| S_jppprox - Jpp_released | bench top-10 | -20.1 [-24.8, -15.7] | -18.5 [-24.6, -12.7] |
| S_ridge - S_T1ridge | bench top-10 | +9.1 [+5.8, +12.5] | +5.4 [+2.6, +8.4] |
| S_ridge - S_T1recipe_tuned | bench top-10 | +3.3 [+1.1, +5.9] | +1.9 [-0.2, +4.2] |
| S_jppprox - S_T1recipe_tuned | bench top-10 | +18.7 [+14.4, +23.2] | +21.4 [+15.3, +28.1] |
| T33_jppfree - Jpp_released | bench top-10 | -27.0 [-32.1, -22.3] | -26.4 [-32.6, -20.3] |
| T33_jppprox - Jpp_released | bench top-10 | -27.2 [-32.6, -21.8] | -24.6 [-32.1, -17.6] |
| T33_ridge - T33_T1recipe_n16k | bench top-10 | +2.3 [-0.3, +5.0] | +4.4 [+1.2, +8.6] |
| A_none_all - A_T1ridge_all | none top-10 | +12.6 [+9.0, +16.3] | +15.0 [+9.5, +21.2] |
| A_none_all - A_T1recipe_all | none top-10 | -2.6 [-4.2, -1.2] | -0.8 [-2.1, +0.0] |
| A_none_n1024 - A_T1recipe_n1024 | none top-10 | -11.0 [-15.1, -7.1] | -11.4 [-17.4, -5.8] |
| A_none_n1024 - A_T1ridge_n1024 | none top-10 | +0.9 [+0.2, +1.7] | +1.4 [+0.2, +3.1] |
| S_jppfree - Jpp_released | none top-10 | -29.6 [-34.8, -24.7] | -29.1 [-36.2, -22.2] |
| S_jppprox1 - Jpp_released | none top-10 | -29.0 [-34.2, -24.0] | -28.9 [-35.9, -22.0] |
| S_jppprox - Jpp_released | none top-10 | -22.1 [-27.0, -17.5] | -21.1 [-27.6, -15.1] |
| S_ridge - S_T1ridge | none top-10 | +7.8 [+4.9, +11.0] | +5.4 [+2.6, +8.4] |
| S_ridge - S_T1recipe_tuned | none top-10 | +0.2 [-2.6, +3.0] | +0.3 [-1.2, +1.9] |
| S_jppprox - S_T1recipe_tuned | none top-10 | +13.8 [+9.5, +18.2] | +15.3 [+9.0, +22.0] |
| T33_jppfree - Jpp_released | none top-10 | -31.5 [-36.7, -26.5] | -31.1 [-38.3, -24.4] |
| T33_jppprox - Jpp_released | none top-10 | -31.0 [-36.2, -26.0] | -28.7 [-35.8, -22.2] |
| T33_ridge - T33_T1recipe_n16k | none top-10 | -0.6 [-3.3, +1.8] | -0.2 [-4.2, +2.8] |

## Experiment (ii): fit-time form x read-time filter

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none | 59.4 / 33.4 | 59.0 / 34.1 | **59.2** / 33.8 | 35.6 / 11.8 | `t4_9b_t4__asked__nall__ridge__none__T1_f4_heldout` |
| A_tokens | 61.6 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 36.1 / 12.0 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f4_heldout` |
| A_words | 61.5 / 34.5 | 59.6 / 33.9 | **60.6** / 34.3 | 35.9 / 12.1 | `t4_9b_t4__asked__nall__ridge__words__T1_f4_heldout` |
| A_top10 | 62.1 / 33.8 | 60.1 / 32.6 | **61.2** / 33.2 | 35.7 / 11.2 | `t4_9b_t4__asked__nall__ridge__top10__T1_f4_heldout` |
| S_jppprox_none | 39.0 / 19.1 | 39.8 / 14.1 | **39.3** / 16.6 | 13.2 / 4.2 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f4_heldout` |
| S_jppprox_tokens | 38.4 / 19.6 | 39.8 / 12.5 | **39.0** / 16.1 | 13.3 / 3.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f4_heldout` |
| S_jppprox_words | 38.4 / 18.9 | 39.9 / 13.0 | **39.1** / 16.0 | 13.2 / 3.9 | `t4_9b_t4__next_same__nall__jppprox100__words__T1_f4_heldout` |
| S_jppprox_top10 | 36.4 / 20.4 | 39.6 / 12.5 | **38.0** / 16.5 | 12.2 / 3.9 | `t4_9b_t4__next_same__nall__jppprox100__top10__T1_f4_heldout` |
| S_jppfree_none | 33.4 / 8.3 | 32.5 / 7.5 | **33.0** / 7.9 | 9.5 / 1.8 | `t4_9b_t4__next_same__nall__jppfree__none__T1_f4_heldout` |
| S_jppfree_tokens | 31.9 / 7.5 | 29.4 / 5.5 | **30.7** / 6.5 | 8.7 / 1.7 | `t4_9b_t4__next_same__nall__jppfree__tokens__T1_f4_heldout` |
| S_jppfree_words | 31.7 / 7.5 | 30.0 / 6.4 | **30.8** / 6.9 | 8.7 / 1.7 | `t4_9b_t4__next_same__nall__jppfree__words__T1_f4_heldout` |
| S_jppfree_top10 | 28.1 / 6.6 | 28.0 / 4.9 | **28.0** / 5.8 | 7.6 / 1.4 | `t4_9b_t4__next_same__nall__jppfree__top10__T1_f4_heldout` |
| T33_jppprox_none | 31.0 / 16.0 | 34.7 / 9.0 | **32.8** / 12.6 | 9.1 / 2.8 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f4_heldout` |
| T33_jppprox_tokens | 32.3 / 16.3 | 35.4 / 9.0 | **33.8** / 12.8 | 9.6 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T1_f4_heldout` |
| T33_jppprox_words | 32.3 / 16.1 | 35.4 / 9.0 | **33.8** / 12.7 | 9.5 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__words__T1_f4_heldout` |
| T33_jppprox_top10 | 28.2 / 10.1 | 29.3 / 8.0 | **28.7** / 9.1 | 7.2 / 1.8 | `t4_9b_t4__next_33__n16384__jppprox100__top10__T1_f4_heldout` |
| A_T1ridge_all | 53.7 / 18.4 | 52.9 / 18.2 | **53.3** / 18.3 | 25.3 / 5.5 | `x1_9b_map__asked__nall__ridge_f4_heldout` |
| A_T1recipe_all | 62.1 / 33.3 | 60.1 / 32.6 | **61.2** / 33.0 | 35.7 / 11.2 | `x1_9b_map__asked__nall__ce_f4_heldout` |
| S_T1ridge | 14.5 / 4.4 | 14.9 / 7.2 | **14.6** / 5.8 | 3.5 / 1.0 | `x1_9b_map__next_same__nall__ridge_f4_heldout` |
| S_T1recipe_tuned | 22.1 / 4.7 | 18.3 / 6.9 | **20.2** / 5.8 | 5.7 / 1.3 | `x1_9b_map__next_same__nall__ce_f4_heldout` |
| T33_T1ridge_n16k | 1.2 / 0.0 | 2.4 / 0.2 | **1.8** / 0.1 | 0.3 / 0.0 | `x1_9b_map__next_33__n16384__ridge_f4_heldout` |
| T33_T1recipe_n16k | 12.7 / 0.0 | 11.4 / 1.7 | **12.1** / 0.8 | 2.3 / 0.1 | `x1_9b_map__next_33__n16384__ce_f4_heldout` |
| Jpp_released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |
| logit | 33.4 / 9.6 | 33.6 / 10.0 | **33.5** / 9.8 | 9.2 / 1.8 | `x1_9b_ref_logit_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none | 57.8 / 2.6 | 58.8 / 4.0 | **58.3** / 3.3 | 33.7 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__T1_f1_heldout` |
| A_tokens | 61.5 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 35.4 / 11.9 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f1_heldout` |
| A_words | 61.5 / 34.5 | 59.6 / 33.9 | **60.6** / 34.3 | 35.5 / 12.0 | `t4_9b_t4__asked__nall__ridge__words__T1_f1_heldout` |
| A_top10 | 62.0 / 33.8 | 59.6 / 32.6 | **60.8** / 33.2 | 35.3 / 11.1 | `t4_9b_t4__asked__nall__ridge__top10__T1_f1_heldout` |
| S_jppprox_none | 38.0 / 18.6 | 39.6 / 13.5 | **38.8** / 16.1 | 12.6 / 4.1 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f1_heldout` |
| S_jppprox_tokens | 37.6 / 19.6 | 39.8 / 12.0 | **38.6** / 15.9 | 12.7 / 3.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f1_heldout` |
| S_jppprox_words | 37.6 / 18.9 | 39.8 / 12.5 | **38.6** / 15.8 | 12.7 / 3.8 | `t4_9b_t4__next_same__nall__jppprox100__words__T1_f1_heldout` |
| S_jppprox_top10 | 35.4 / 20.4 | 38.8 / 12.0 | **37.0** / 16.3 | 11.9 / 3.8 | `t4_9b_t4__next_same__nall__jppprox100__top10__T1_f1_heldout` |
| S_jppfree_none | 32.8 / 8.3 | 30.5 / 7.5 | **31.6** / 7.9 | 9.0 / 1.8 | `t4_9b_t4__next_same__nall__jppfree__none__T1_f1_heldout` |
| S_jppfree_tokens | 31.7 / 7.0 | 29.3 / 5.5 | **30.5** / 6.3 | 8.6 / 1.6 | `t4_9b_t4__next_same__nall__jppfree__tokens__T1_f1_heldout` |
| S_jppfree_words | 31.7 / 7.0 | 29.3 / 5.9 | **30.5** / 6.4 | 8.6 / 1.7 | `t4_9b_t4__next_same__nall__jppfree__words__T1_f1_heldout` |
| S_jppfree_top10 | 28.1 / 6.1 | 27.9 / 4.9 | **28.0** / 5.5 | 7.5 / 1.4 | `t4_9b_t4__next_same__nall__jppfree__top10__T1_f1_heldout` |
| T33_jppprox_none | 29.9 / 16.0 | 33.5 / 9.0 | **31.6** / 12.6 | 8.7 / 2.8 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f1_heldout` |
| T33_jppprox_tokens | 31.0 / 16.3 | 33.9 / 9.0 | **32.4** / 12.8 | 9.3 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T1_f1_heldout` |
| T33_jppprox_words | 32.3 / 16.1 | 35.2 / 9.0 | **33.7** / 12.7 | 9.5 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__words__T1_f1_heldout` |
| T33_jppprox_top10 | 28.2 / 10.1 | 29.3 / 8.0 | **28.7** / 9.1 | 7.2 / 1.8 | `t4_9b_t4__next_33__n16384__jppprox100__top10__T1_f1_heldout` |
| A_T1ridge_all | 48.9 / 0.0 | 46.3 / 0.3 | **47.7** / 0.2 | 20.6 / 0.0 | `x1_9b_map__asked__nall__ridge_f1_heldout` |
| A_T1recipe_all | 62.0 / 33.3 | 59.6 / 32.6 | **60.8** / 33.0 | 35.3 / 11.0 | `x1_9b_map__asked__nall__ce_f1_heldout` |
| S_T1ridge | 13.9 / 4.4 | 14.7 / 7.2 | **14.3** / 5.8 | 3.2 / 1.0 | `x1_9b_map__next_same__nall__ridge_f1_heldout` |
| S_T1recipe_tuned | 21.9 / 4.7 | 18.2 / 6.9 | **20.1** / 5.8 | 5.6 / 1.3 | `x1_9b_map__next_same__nall__ce_f1_heldout` |
| T33_T1ridge_n16k | 1.2 / 0.0 | 2.2 / 0.0 | **1.7** / 0.0 | 0.3 / 0.0 | `x1_9b_map__next_33__n16384__ridge_f1_heldout` |
| T33_T1recipe_n16k | 12.7 / 0.0 | 11.4 / 1.7 | **12.1** / 0.8 | 2.3 / 0.1 | `x1_9b_map__next_33__n16384__ce_f1_heldout` |
| Jpp_released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |
| logit | 32.0 / 9.6 | 32.9 / 7.9 | **32.4** / 8.8 | 8.8 / 1.5 | `x1_9b_ref_logit_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none | 57.5 / 2.6 | 58.8 / 4.0 | **58.2** / 3.3 | 33.2 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__T1_f4_heldout` |
| A_tokens | 61.5 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 35.4 / 11.9 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f4_heldout` |
| A_words | 61.5 / 34.5 | 59.6 / 33.9 | **60.6** / 34.3 | 35.5 / 12.0 | `t4_9b_t4__asked__nall__ridge__words__T1_f4_heldout` |
| A_top10 | 62.0 / 33.8 | 59.6 / 32.6 | **60.8** / 33.2 | 35.3 / 11.1 | `t4_9b_t4__asked__nall__ridge__top10__T1_f4_heldout` |
| S_jppprox_none | 34.3 / 14.5 | 33.3 / 9.0 | **33.8** / 11.8 | 9.8 / 2.3 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f4_heldout` |
| S_jppprox_tokens | 37.1 / 18.6 | 39.8 / 10.9 | **38.4** / 14.8 | 12.3 / 3.6 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f4_heldout` |
| S_jppprox_words | 37.1 / 17.9 | 39.8 / 11.4 | **38.4** / 14.7 | 12.2 / 3.6 | `t4_9b_t4__next_same__nall__jppprox100__words__T1_f4_heldout` |
| S_jppprox_top10 | 35.4 / 19.4 | 38.8 / 10.7 | **37.0** / 15.1 | 11.5 / 3.6 | `t4_9b_t4__next_same__nall__jppprox100__top10__T1_f4_heldout` |
| S_jppfree_none | 27.1 / 5.1 | 25.4 / 5.9 | **26.3** / 5.5 | 7.0 / 1.2 | `t4_9b_t4__next_same__nall__jppfree__none__T1_f4_heldout` |
| S_jppfree_tokens | 31.7 / 7.0 | 29.3 / 5.5 | **30.5** / 6.3 | 8.5 / 1.6 | `t4_9b_t4__next_same__nall__jppfree__tokens__T1_f4_heldout` |
| S_jppfree_words | 31.7 / 6.4 | 29.3 / 5.9 | **30.5** / 6.2 | 8.5 / 1.6 | `t4_9b_t4__next_same__nall__jppfree__words__T1_f4_heldout` |
| S_jppfree_top10 | 28.1 / 6.1 | 27.9 / 4.9 | **28.0** / 5.5 | 7.5 / 1.4 | `t4_9b_t4__next_same__nall__jppfree__top10__T1_f4_heldout` |
| T33_jppprox_none | 24.1 / 8.8 | 25.7 / 5.7 | **24.8** / 7.3 | 6.3 / 1.2 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f4_heldout` |
| T33_jppprox_tokens | 30.5 / 16.3 | 33.9 / 9.0 | **32.1** / 12.8 | 9.2 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T1_f4_heldout` |
| T33_jppprox_words | 31.8 / 16.1 | 35.2 / 9.0 | **33.4** / 12.7 | 9.4 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__words__T1_f4_heldout` |
| T33_jppprox_top10 | 27.2 / 10.1 | 28.2 / 8.0 | **27.7** / 9.1 | 7.0 / 1.8 | `t4_9b_t4__next_33__n16384__jppprox100__top10__T1_f4_heldout` |
| A_T1ridge_all | 47.1 / 0.0 | 43.9 / 0.3 | **45.5** / 0.2 | 18.8 / 0.0 | `x1_9b_map__asked__nall__ridge_f4_heldout` |
| A_T1recipe_all | 62.0 / 33.3 | 59.6 / 32.6 | **60.8** / 33.0 | 35.3 / 11.0 | `x1_9b_map__asked__nall__ce_f4_heldout` |
| S_T1ridge | 11.9 / 3.4 | 13.0 / 6.0 | **12.4** / 4.6 | 2.7 / 0.7 | `x1_9b_map__next_same__nall__ridge_f4_heldout` |
| S_T1recipe_tuned | 21.9 / 4.7 | 18.0 / 6.9 | **20.0** / 5.8 | 5.6 / 1.3 | `x1_9b_map__next_same__nall__ce_f4_heldout` |
| T33_T1ridge_n16k | 0.0 / 0.0 | 1.5 / 0.0 | **0.7** / 0.0 | 0.1 / 0.0 | `x1_9b_map__next_33__n16384__ridge_f4_heldout` |
| T33_T1recipe_n16k | 12.7 / 0.0 | 11.4 / 1.7 | **12.1** / 0.8 | 2.3 / 0.1 | `x1_9b_map__next_33__n16384__ce_f4_heldout` |
| Jpp_released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |
| logit | 30.8 / 9.6 | 31.2 / 7.8 | **31.0** / 8.7 | 8.2 / 1.5 | `x1_9b_ref_logit_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| A_none | 19.6 | 27.9 | 26.5 | 28.2 | 45.8 | 50.3 | 51.0 |
| A_tokens | 21.5 | 28.3 | 26.6 | 28.4 | 46.1 | 49.6 | 51.8 |
| A_words | 20.9 | 28.0 | 26.9 | 28.3 | 46.3 | 49.6 | 51.6 |
| A_top10 | 20.9 | 27.0 | 26.1 | 27.9 | 45.7 | 50.7 | 51.7 |
| S_jppprox_none | 10.0 | 12.9 | 11.8 | 8.0 | 13.2 | 20.5 | 16.3 |
| S_jppprox_tokens | 10.5 | 12.8 | 11.3 | 8.2 | 13.0 | 20.2 | 17.0 |
| S_jppprox_words | 10.5 | 12.8 | 11.1 | 8.2 | 12.9 | 20.2 | 17.0 |
| S_jppprox_top10 | 10.2 | 12.4 | 10.1 | 7.0 | 10.7 | 19.2 | 15.6 |
| S_jppfree_none | 7.1 | 8.2 | 5.7 | 3.5 | 10.3 | 16.4 | 15.1 |
| S_jppfree_tokens | 6.6 | 6.9 | 4.8 | 3.9 | 8.8 | 16.3 | 13.9 |
| S_jppfree_words | 6.6 | 6.9 | 4.8 | 3.9 | 8.8 | 15.9 | 14.1 |
| S_jppfree_top10 | 5.8 | 6.8 | 3.8 | 2.4 | 6.0 | 16.0 | 12.4 |
| T33_jppprox_none | 4.7 | 9.3 | 6.4 | 4.4 | 10.0 | 13.3 | 15.4 |
| T33_jppprox_tokens | 5.5 | 9.8 | 6.8 | 4.5 | 10.5 | 14.1 | 15.9 |
| T33_jppprox_words | 5.5 | 9.8 | 7.4 | 4.5 | 10.1 | 13.6 | 15.7 |
| T33_jppprox_top10 | 4.2 | 8.1 | 4.8 | 3.8 | 5.4 | 11.5 | 12.7 |
| A_T1ridge_all | 11.9 | 15.2 | 13.5 | 13.7 | 34.2 | 46.2 | 42.2 |
| A_T1recipe_all | 20.9 | 27.0 | 26.1 | 27.9 | 45.7 | 50.7 | 51.6 |
| S_T1ridge | 1.4 | 1.9 | 1.1 | 0.6 | 1.1 | 7.6 | 10.8 |
| S_T1recipe_tuned | 3.0 | 3.1 | 3.7 | 2.1 | 5.5 | 12.6 | 9.7 |
| T33_T1ridge_n16k | 0.0 | 0.5 | 0.0 | 0.0 | 0.2 | 1.0 | 0.4 |
| T33_T1recipe_n16k | 2.6 | 1.3 | 0.8 | 0.0 | 1.4 | 3.6 | 6.7 |
| Jpp_released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |
| logit | 7.3 | 5.0 | 2.9 | 1.3 | 7.3 | 21.5 | 19.0 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| A_none | 32.9 | 94.4 | 75.0 | 23.4 | 70.1 |
| A_tokens | 35.4 | 94.4 | 76.7 | 26.6 | 70.1 |
| A_words | 35.4 | 94.4 | 76.3 | 26.6 | 70.1 |
| A_top10 | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| S_jppprox_none | 1.2 | 64.8 | 45.8 | 3.1 | 81.8 |
| S_jppprox_tokens | 1.2 | 61.1 | 47.9 | 3.1 | 81.8 |
| S_jppprox_words | 1.2 | 61.1 | 48.3 | 3.1 | 81.8 |
| S_jppprox_top10 | 0.0 | 61.1 | 45.3 | 1.6 | 81.8 |
| S_jppfree_none | 0.0 | 53.7 | 47.5 | 0.0 | 63.6 |
| S_jppfree_tokens | 0.0 | 50.0 | 46.2 | 0.0 | 57.1 |
| S_jppfree_words | 0.0 | 50.0 | 47.0 | 0.0 | 57.1 |
| S_jppfree_top10 | 0.0 | 46.3 | 41.9 | 0.0 | 51.9 |
| T33_jppprox_none | 2.4 | 64.8 | 32.1 | 6.2 | 58.4 |
| T33_jppprox_tokens | 2.4 | 64.8 | 34.3 | 6.2 | 61.0 |
| T33_jppprox_words | 2.4 | 64.8 | 34.3 | 6.2 | 61.0 |
| T33_jppprox_top10 | 2.4 | 57.4 | 27.4 | 3.1 | 53.2 |
| A_T1ridge_all | 22.0 | 87.0 | 69.9 | 18.8 | 68.8 |
| A_T1recipe_all | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| S_T1ridge | 0.0 | 24.1 | 33.5 | 0.0 | 15.6 |
| S_T1recipe_tuned | 0.0 | 31.5 | 42.4 | 0.0 | 27.3 |
| T33_T1ridge_n16k | 1.2 | 3.7 | 1.4 | 0.0 | 2.6 |
| T33_T1recipe_n16k | 1.2 | 35.2 | 2.5 | 3.1 | 18.2 |
| Jpp_released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| logit | 1.2 | 79.6 | 39.7 | 1.6 | 45.5 |

### Paired bootstraps (ii)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| A_none - A_T1recipe_all | full top-10 | -2.0 [-3.4, -0.7] | -1.2 [-2.9, +0.0] |
| A_tokens - A_T1recipe_all | full top-10 | -0.5 [-1.3, +0.0] | -0.5 [-1.6, +0.0] |
| A_words - A_T1recipe_all | full top-10 | -0.6 [-1.5, +0.0] | -0.5 [-1.6, +0.0] |
| A_none - A_T1ridge_all | full top-10 | +5.9 [+3.1, +9.0] | +6.1 [+2.0, +10.8] |
| A_tokens - A_T1ridge_all | full top-10 | +7.3 [+4.2, +10.5] | +6.7 [+2.5, +11.4] |
| A_words - A_T1ridge_all | full top-10 | +7.3 [+4.2, +10.5] | +6.7 [+2.5, +11.4] |
| A_top10 - A_T1ridge_all | full top-10 | +7.9 [+4.9, +11.0] | +7.2 [+3.1, +12.0] |
| S_jppprox_none - Jpp_released | full top-10 | -20.7 [-25.5, -16.2] | -19.3 [-25.6, -13.4] |
| S_jppprox_tokens - Jpp_released | full top-10 | -21.0 [-25.9, -16.6] | -19.3 [-25.7, -13.4] |
| S_jppprox_words - Jpp_released | full top-10 | -20.9 [-25.8, -16.5] | -19.1 [-25.5, -13.2] |
| S_jppprox_top10 - Jpp_released | full top-10 | -22.1 [-27.0, -17.6] | -19.4 [-25.8, -13.6] |
| T33_jppprox_none - Jpp_released | full top-10 | -27.3 [-32.8, -21.8] | -24.3 [-32.1, -17.0] |
| T33_jppprox_tokens - Jpp_released | full top-10 | -26.3 [-31.8, -20.9] | -23.6 [-31.3, -16.3] |
| T33_jppprox_words - Jpp_released | full top-10 | -26.3 [-31.9, -20.9] | -23.6 [-31.3, -16.3] |
| T33_jppprox_top10 - Jpp_released | full top-10 | -31.3 [-36.7, -26.2] | -29.8 [-37.3, -22.9] |
| A_tokens - A_none | full top-10 | +1.5 [+0.2, +2.8] | +0.6 [+0.0, +1.9] |
| A_words - A_tokens | full top-10 | -0.1 [-0.3, +0.0] | +0.0 [+0.0, +0.0] |
| S_jppprox_tokens - S_jppprox_none | full top-10 | -0.3 [-2.2, +1.0] | -0.0 [-1.2, +1.0] |
| T33_jppprox_tokens - T33_jppprox_none | full top-10 | +1.0 [+0.3, +1.9] | +0.7 [+0.0, +1.9] |
| A_none - A_T1recipe_all | full top-1 | +0.8 [-0.9, +2.9] | +1.5 [-1.0, +5.1] |
| A_tokens - A_T1recipe_all | full top-1 | +0.9 [-1.5, +3.4] | +0.7 [-3.9, +5.3] |
| A_words - A_T1recipe_all | full top-1 | +1.3 [-1.2, +3.8] | +1.4 [-3.3, +6.0] |
| A_none - A_T1ridge_all | full top-1 | +15.4 [+10.9, +20.3] | +15.9 [+9.8, +22.4] |
| A_tokens - A_T1ridge_all | full top-1 | +15.6 [+10.6, +20.8] | +15.1 [+7.5, +22.4] |
| A_words - A_T1ridge_all | full top-1 | +15.9 [+10.9, +21.2] | +15.7 [+8.1, +23.2] |
| A_top10 - A_T1ridge_all | full top-1 | +14.9 [+10.0, +20.0] | +14.4 [+7.2, +21.8] |
| S_jppprox_none - Jpp_released | full top-1 | -21.4 [-26.0, -16.7] | -23.4 [-30.2, -16.8] |
| S_jppprox_tokens - Jpp_released | full top-1 | -21.9 [-26.6, -17.1] | -25.0 [-31.7, -18.4] |
| S_jppprox_words - Jpp_released | full top-1 | -22.0 [-26.6, -17.4] | -24.4 [-31.1, -17.9] |
| S_jppprox_top10 - Jpp_released | full top-1 | -21.5 [-26.1, -16.9] | -25.0 [-31.7, -18.4] |
| T33_jppprox_none - Jpp_released | full top-1 | -25.5 [-30.1, -20.9] | -28.4 [-35.3, -21.7] |
| T33_jppprox_tokens - Jpp_released | full top-1 | -25.3 [-30.0, -20.7] | -28.4 [-35.3, -21.7] |
| T33_jppprox_words - Jpp_released | full top-1 | -25.4 [-30.1, -20.8] | -28.4 [-35.3, -21.7] |
| T33_jppprox_top10 - Jpp_released | full top-1 | -29.0 [-33.7, -24.4] | -29.5 [-36.3, -22.8] |
| A_tokens - A_none | full top-1 | +0.2 [-1.7, +1.7] | -0.8 [-4.4, +1.6] |
| A_words - A_tokens | full top-1 | +0.3 [-0.6, +1.2] | +0.7 [+0.0, +1.8] |
| S_jppprox_tokens - S_jppprox_none | full top-1 | -0.5 [-2.1, +0.9] | -1.6 [-4.0, +0.5] |
| T33_jppprox_tokens - T33_jppprox_none | full top-1 | +0.2 [+0.0, +0.4] | +0.0 [+0.0, +0.0] |
| A_none - A_T1recipe_all | bench top-10 | -2.5 [-4.0, -1.1] | -0.8 [-2.1, +0.0] |
| A_tokens - A_T1recipe_all | bench top-10 | -0.3 [-0.8, +0.0] | +0.0 [+0.0, +0.0] |
| A_words - A_T1recipe_all | bench top-10 | -0.3 [-0.8, +0.0] | +0.0 [+0.0, +0.0] |
| A_none - A_T1ridge_all | bench top-10 | +10.7 [+7.1, +14.4] | +12.5 [+7.0, +18.7] |
| A_tokens - A_T1ridge_all | bench top-10 | +12.9 [+9.0, +16.8] | +13.3 [+7.7, +19.6] |
| A_words - A_T1ridge_all | bench top-10 | +12.9 [+9.0, +16.8] | +13.3 [+7.7, +19.6] |
| A_top10 - A_T1ridge_all | bench top-10 | +13.1 [+9.3, +17.1] | +13.3 [+7.7, +19.6] |
| S_jppprox_none - Jpp_released | bench top-10 | -20.1 [-24.8, -15.7] | -18.5 [-24.6, -12.7] |
| S_jppprox_tokens - Jpp_released | bench top-10 | -20.2 [-25.0, -15.8] | -18.3 [-24.7, -12.5] |
| S_jppprox_words - Jpp_released | bench top-10 | -20.2 [-25.0, -15.8] | -18.3 [-24.7, -12.5] |
| S_jppprox_top10 - Jpp_released | bench top-10 | -21.8 [-26.7, -17.3] | -19.3 [-25.6, -13.6] |
| T33_jppprox_none - Jpp_released | bench top-10 | -27.2 [-32.6, -21.8] | -24.6 [-32.1, -17.6] |
| T33_jppprox_tokens - Jpp_released | bench top-10 | -26.5 [-31.7, -21.5] | -24.2 [-31.2, -17.7] |
| T33_jppprox_words - Jpp_released | bench top-10 | -25.2 [-30.7, -19.8] | -22.9 [-30.4, -15.6] |
| T33_jppprox_top10 - Jpp_released | bench top-10 | -30.1 [-35.4, -25.0] | -28.8 [-36.2, -22.0] |
| A_tokens - A_none | bench top-10 | +2.2 [+0.7, +3.8] | +0.8 [+0.0, +2.1] |
| A_words - A_tokens | bench top-10 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| S_jppprox_tokens - S_jppprox_none | bench top-10 | -0.1 [-2.1, +1.3] | +0.2 [-1.2, +1.2] |
| T33_jppprox_tokens - T33_jppprox_none | bench top-10 | +0.8 [-1.3, +2.5] | +0.4 [-3.3, +3.6] |
| A_none - A_T1recipe_all | none top-10 | -2.6 [-4.2, -1.2] | -0.8 [-2.1, +0.0] |
| A_tokens - A_T1recipe_all | none top-10 | -0.3 [-0.8, +0.0] | +0.0 [+0.0, +0.0] |
| A_words - A_T1recipe_all | none top-10 | -0.3 [-0.8, +0.0] | +0.0 [+0.0, +0.0] |
| A_none - A_T1ridge_all | none top-10 | +12.6 [+9.0, +16.3] | +15.0 [+9.5, +21.2] |
| A_tokens - A_T1ridge_all | none top-10 | +15.0 [+11.2, +18.9] | +15.8 [+10.2, +22.0] |
| A_words - A_T1ridge_all | none top-10 | +15.0 [+11.2, +18.9] | +15.8 [+10.2, +22.0] |
| A_top10 - A_T1ridge_all | none top-10 | +15.3 [+11.5, +19.2] | +15.8 [+10.2, +22.0] |
| S_jppprox_none - Jpp_released | none top-10 | -22.1 [-27.0, -17.5] | -21.1 [-27.6, -15.1] |
| S_jppprox_tokens - Jpp_released | none top-10 | -17.5 [-22.2, -13.1] | -14.7 [-20.6, -9.3] |
| S_jppprox_words - Jpp_released | none top-10 | -17.5 [-22.2, -13.1] | -14.7 [-20.6, -9.3] |
| S_jppprox_top10 - Jpp_released | none top-10 | -18.8 [-23.6, -14.4] | -15.7 [-21.6, -10.3] |
| T33_jppprox_none - Jpp_released | none top-10 | -31.0 [-36.2, -26.0] | -28.7 [-35.8, -22.2] |
| T33_jppprox_tokens - Jpp_released | none top-10 | -23.8 [-28.9, -18.9] | -20.6 [-27.5, -14.3] |
| T33_jppprox_words - Jpp_released | none top-10 | -22.4 [-27.9, -17.0] | -19.2 [-26.6, -12.2] |
| T33_jppprox_top10 - Jpp_released | none top-10 | -28.2 [-33.3, -23.1] | -26.2 [-33.4, -19.6] |
| A_tokens - A_none | none top-10 | +2.4 [+0.8, +4.0] | +0.8 [+0.0, +2.1] |
| A_words - A_tokens | none top-10 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| S_jppprox_tokens - S_jppprox_none | none top-10 | +4.6 [+2.2, +6.9] | +6.5 [+3.8, +9.4] |
| T33_jppprox_tokens - T33_jppprox_none | none top-10 | +7.3 [+4.7, +10.3] | +8.2 [+4.3, +12.9] |

### Unfiltered top-1 and junk share per form, best layer and L24 (benchmark unfiltered read-out; junk / repeat share on pool validation rows)

| lens | best layer (unf. top-10) | unf. top-1 / top-10 at best | junk / repeat share of unf. top 10 at best (val rows) | unf. top-1 / top-10 at L24 | junk / repeat at L24 |
|---|---|---|---|---|---|
| none | L24 | 0.6 / 49.0 | 14% / 4% | 0.6 / 49.0 | 14% / 4% |
| tokens | L28 | 18.2 / 51.3 | 0% / 5% | 17.9 / 49.6 | 0% / 5% |
| words | L28 | 18.8 / 51.3 | 0% / 5% | 17.7 / 49.6 | 0% / 4% |
| top10 | L28 | 17.3 / 50.9 | 0% / 5% | 16.4 / 50.7 | 0% / 5% |
| Task 1 recipe (top-10 CE) | L28 | 17.3 / 50.8 | n/a | 16.4 / 50.7 | n/a |
| Task 1 ridge | L24 | 0.0 / 35.4 | n/a | 0.0 / 35.4 | n/a |
| J-side next_same J++ prox none | L24 | 5.8 / 17.6 | 15% / 7% | 5.8 / 17.6 | 15% / 7% |
| J-side next_same J++ prox tokens | L24 | 7.3 / 19.6 | 1% / 8% | 7.3 / 19.6 | 1% / 8% |
| J-side next_same J++ prox words | L24 | 6.9 / 19.6 | 1% / 7% | 6.9 / 19.6 | 1% / 7% |
| J-side next_same J++ prox top10 | L24 | 7.4 / 19.0 | 1% / 8% | 7.4 / 19.0 | 1% / 8% |
| released J++ | L24 | 17.4 / 35.3 | n/a | 17.4 / 35.3 | n/a |

## Experiment (iii): target temperature (forms none and tokens)

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none_T0p25 | 56.0 / 30.0 | 58.7 / 28.2 | **57.4** / 29.2 | 33.1 / 11.4 | `t4_9b_t4__asked__nall__ridge__none__T0.25_f4_heldout` |
| A_none_T0p5 | 57.9 / 31.7 | 59.5 / 28.5 | **58.7** / 30.2 | 34.8 / 11.1 | `t4_9b_t4__asked__nall__ridge__none__T0.5_f4_heldout` |
| A_none_T1 | 59.4 / 33.4 | 59.0 / 34.1 | **59.2** / 33.8 | 35.6 / 11.8 | `t4_9b_t4__asked__nall__ridge__none__T1_f4_heldout` |
| A_none_T2 | 59.7 / 31.1 | 57.7 / 31.7 | **58.7** / 31.4 | 34.7 / 11.8 | `t4_9b_t4__asked__nall__ridge__none__T2_f4_heldout` |
| A_none_T4 | 55.5 / 22.4 | 54.1 / 25.9 | **54.8** / 24.1 | 27.4 / 7.6 | `t4_9b_t4__asked__nall__ridge__none__T4_f4_heldout` |
| A_none_Ttop1 | 56.4 / 29.5 | 57.3 / 27.8 | **56.9** / 28.8 | 32.5 / 11.4 | `t4_9b_t4__asked__nall__ridge__none__Ttop1_f4_heldout` |
| A_tokens_T0p25 | 60.8 / 31.5 | 60.0 / 31.6 | **60.4** / 31.6 | 35.5 / 10.9 | `t4_9b_t4__asked__nall__ridge__tokens__T0.25_f4_heldout` |
| A_tokens_T0p5 | 60.3 / 32.6 | 59.5 / 31.3 | **59.9** / 32.0 | 35.8 / 11.2 | `t4_9b_t4__asked__nall__ridge__tokens__T0.5_f4_heldout` |
| A_tokens_T1 | 61.6 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 36.1 / 12.0 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f4_heldout` |
| A_tokens_T2 | 59.7 / 31.1 | 58.2 / 33.6 | **59.0** / 32.3 | 34.7 / 11.9 | `t4_9b_t4__asked__nall__ridge__tokens__T2_f4_heldout` |
| A_tokens_T4 | 57.3 / 27.8 | 56.6 / 27.3 | **56.9** / 27.6 | 30.0 / 9.3 | `t4_9b_t4__asked__nall__ridge__tokens__T4_f4_heldout` |
| A_tokens_Ttop1 | 59.5 / 30.2 | 58.9 / 31.9 | **59.2** / 31.1 | 34.8 / 10.5 | `t4_9b_t4__asked__nall__ridge__tokens__Ttop1_f4_heldout` |
| S_none_T0p25 | 38.7 / 15.6 | 40.0 / 14.4 | **39.3** / 15.0 | 13.1 / 3.5 | `t4_9b_t4__next_same__nall__jppprox100__none__T0.25_f4_heldout` |
| S_none_T0p5 | 37.2 / 17.2 | 40.5 / 14.8 | **38.8** / 16.0 | 13.0 / 3.7 | `t4_9b_t4__next_same__nall__jppprox100__none__T0.5_f4_heldout` |
| S_none_T1 | 39.0 / 19.1 | 39.8 / 14.1 | **39.3** / 16.6 | 13.2 / 4.2 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f4_heldout` |
| S_none_T2 | 44.2 / 21.6 | 43.6 / 17.0 | **43.9** / 19.3 | 14.9 / 5.0 | `t4_9b_t4__next_same__nall__jppprox100__none__T2_f4_heldout` |
| S_none_T4 | 48.3 / 26.1 | 45.3 / 20.1 | **46.9** / 23.2 | 17.1 / 5.9 | `t4_9b_t4__next_same__nall__jppprox100__none__T4_f4_heldout` |
| S_none_Ttop1 | 35.6 / 16.8 | 39.4 / 14.6 | **37.5** / 15.7 | 12.8 / 3.5 | `t4_9b_t4__next_same__nall__jppprox100__none__Ttop1_f4_heldout` |
| S_tokens_T0p25 | 37.8 / 17.5 | 40.0 / 11.8 | **38.9** / 14.7 | 12.7 / 3.2 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T0.25_f4_heldout` |
| S_tokens_T0p5 | 36.4 / 16.1 | 39.8 / 11.6 | **38.0** / 13.9 | 12.5 / 3.2 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T0.5_f4_heldout` |
| S_tokens_T1 | 38.4 / 19.6 | 39.8 / 12.5 | **39.0** / 16.1 | 13.3 / 3.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f4_heldout` |
| S_tokens_T2 | 43.3 / 22.4 | 43.3 / 19.4 | **43.3** / 21.0 | 15.6 / 5.5 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T2_f4_heldout` |
| S_tokens_T4 | 51.2 / 28.3 | 49.4 / 23.0 | **50.4** / 25.7 | 20.1 / 7.2 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T4_f4_heldout` |
| S_tokens_Ttop1 | 36.8 / 17.5 | 39.6 / 11.9 | **38.2** / 14.8 | 12.6 / 3.2 | `t4_9b_t4__next_same__nall__jppprox100__tokens__Ttop1_f4_heldout` |
| T33_none_T0p25 | 22.9 / 4.7 | 21.5 / 2.5 | **22.2** / 3.6 | 5.4 / 0.7 | `t4_9b_t4__next_33__n16384__jppprox100__none__T0.25_f4_heldout` |
| T33_none_T0p5 | 26.0 / 7.8 | 22.2 / 6.4 | **24.2** / 7.1 | 6.2 / 1.3 | `t4_9b_t4__next_33__n16384__jppprox100__none__T0.5_f4_heldout` |
| T33_none_T1 | 31.0 / 16.0 | 34.7 / 9.0 | **32.8** / 12.6 | 9.1 / 2.8 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f4_heldout` |
| T33_none_T2 | 41.8 / 20.0 | 42.4 / 16.7 | **42.1** / 18.4 | 14.4 / 4.7 | `t4_9b_t4__next_33__n16384__jppprox100__none__T2_f4_heldout` |
| T33_none_T4 | 46.2 / 26.4 | 46.4 / 21.9 | **46.3** / 24.2 | 17.8 / 6.4 | `t4_9b_t4__next_33__n16384__jppprox100__none__T4_f4_heldout` |
| T33_none_Ttop1 | 21.9 / 6.3 | 21.1 / 1.7 | **21.5** / 4.1 | 5.3 / 0.7 | `t4_9b_t4__next_33__n16384__jppprox100__none__Ttop1_f4_heldout` |
| T33_tokens_T0p25 | 26.0 / 6.8 | 23.5 / 4.5 | **24.8** / 5.7 | 6.3 / 1.0 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T0.25_f4_heldout` |
| T33_tokens_T0p5 | 28.4 / 10.1 | 26.3 / 8.0 | **27.4** / 9.1 | 7.1 / 1.7 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T0.5_f4_heldout` |
| T33_tokens_T1 | 32.3 / 16.3 | 35.4 / 9.0 | **33.8** / 12.8 | 9.6 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T1_f4_heldout` |
| T33_tokens_T2 | 43.8 / 21.5 | 43.4 / 17.2 | **43.6** / 19.4 | 15.3 / 4.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T2_f4_heldout` |
| T33_tokens_T4 | 49.0 / 29.0 | 47.2 / 24.8 | **48.2** / 26.9 | 19.0 / 7.2 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T4_f4_heldout` |
| T33_tokens_Ttop1 | 25.0 / 6.4 | 25.4 / 4.5 | **25.2** / 5.5 | 6.2 / 0.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__Ttop1_f4_heldout` |
| A_T1ridge_all | 53.7 / 18.4 | 52.9 / 18.2 | **53.3** / 18.3 | 25.3 / 5.5 | `x1_9b_map__asked__nall__ridge_f4_heldout` |
| A_T1recipe_all | 62.1 / 33.3 | 60.1 / 32.6 | **61.2** / 33.0 | 35.7 / 11.2 | `x1_9b_map__asked__nall__ce_f4_heldout` |
| Jpp_released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |
| logit | 33.4 / 9.6 | 33.6 / 10.0 | **33.5** / 9.8 | 9.2 / 1.8 | `x1_9b_ref_logit_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none_T0p25 | 54.1 / 2.8 | 57.4 / 4.1 | **55.8** / 3.4 | 31.4 / 0.5 | `t4_9b_t4__asked__nall__ridge__none__T0.25_f1_heldout` |
| A_none_T0p5 | 56.7 / 3.0 | 59.5 / 4.6 | **58.1** / 3.8 | 33.2 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__T0.5_f1_heldout` |
| A_none_T1 | 57.8 / 2.6 | 58.8 / 4.0 | **58.3** / 3.3 | 33.7 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__T1_f1_heldout` |
| A_none_T2 | 58.2 / 1.7 | 56.6 / 2.1 | **57.4** / 1.9 | 32.5 / 0.4 | `t4_9b_t4__asked__nall__ridge__none__T2_f1_heldout` |
| A_none_T4 | 53.0 / 0.0 | 51.3 / 0.3 | **52.2** / 0.2 | 24.2 / 0.0 | `t4_9b_t4__asked__nall__ridge__none__T4_f1_heldout` |
| A_none_Ttop1 | 55.8 / 4.1 | 56.7 / 2.4 | **56.3** / 3.3 | 31.2 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__Ttop1_f1_heldout` |
| A_tokens_T0p25 | 60.8 / 31.5 | 60.0 / 31.6 | **60.4** / 31.6 | 35.3 / 10.8 | `t4_9b_t4__asked__nall__ridge__tokens__T0.25_f1_heldout` |
| A_tokens_T0p5 | 60.3 / 32.6 | 59.5 / 31.3 | **59.9** / 32.0 | 35.6 / 11.1 | `t4_9b_t4__asked__nall__ridge__tokens__T0.5_f1_heldout` |
| A_tokens_T1 | 61.5 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 35.4 / 11.9 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f1_heldout` |
| A_tokens_T2 | 59.7 / 31.1 | 57.1 / 33.0 | **58.4** / 32.1 | 34.1 / 11.8 | `t4_9b_t4__asked__nall__ridge__tokens__T2_f1_heldout` |
| A_tokens_T4 | 56.8 / 27.8 | 55.1 / 27.3 | **55.9** / 27.6 | 29.4 / 9.3 | `t4_9b_t4__asked__nall__ridge__tokens__T4_f1_heldout` |
| A_tokens_Ttop1 | 59.5 / 30.2 | 58.9 / 31.9 | **59.2** / 31.1 | 34.4 / 10.4 | `t4_9b_t4__asked__nall__ridge__tokens__Ttop1_f1_heldout` |
| S_none_T0p25 | 37.4 / 15.6 | 39.4 / 13.2 | **38.4** / 14.4 | 12.2 / 3.4 | `t4_9b_t4__next_same__nall__jppprox100__none__T0.25_f1_heldout` |
| S_none_T0p5 | 36.5 / 17.2 | 39.8 / 13.7 | **38.1** / 15.5 | 12.3 / 3.6 | `t4_9b_t4__next_same__nall__jppprox100__none__T0.5_f1_heldout` |
| S_none_T1 | 38.0 / 18.6 | 39.6 / 13.5 | **38.8** / 16.1 | 12.6 / 4.1 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f1_heldout` |
| S_none_T2 | 41.0 / 20.5 | 43.2 / 15.9 | **42.0** / 18.3 | 14.1 / 4.8 | `t4_9b_t4__next_same__nall__jppprox100__none__T2_f1_heldout` |
| S_none_T4 | 47.2 / 24.8 | 42.6 / 18.3 | **45.0** / 21.6 | 16.1 / 5.4 | `t4_9b_t4__next_same__nall__jppprox100__none__T4_f1_heldout` |
| S_none_Ttop1 | 34.6 / 16.3 | 39.3 / 14.1 | **36.9** / 15.2 | 12.1 / 3.5 | `t4_9b_t4__next_same__nall__jppprox100__none__Ttop1_f1_heldout` |
| S_tokens_T0p25 | 36.7 / 17.5 | 40.0 / 11.2 | **38.3** / 14.5 | 12.1 / 3.2 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T0.25_f1_heldout` |
| S_tokens_T0p5 | 35.9 / 16.1 | 39.8 / 11.1 | **37.8** / 13.6 | 12.0 / 3.1 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T0.5_f1_heldout` |
| S_tokens_T1 | 37.6 / 19.6 | 39.8 / 12.0 | **38.6** / 15.9 | 12.7 / 3.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f1_heldout` |
| S_tokens_T2 | 42.0 / 22.4 | 43.3 / 19.4 | **42.6** / 21.0 | 15.0 / 5.5 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T2_f1_heldout` |
| S_tokens_T4 | 51.0 / 27.8 | 46.9 / 23.0 | **49.1** / 25.5 | 19.3 / 7.1 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T4_f1_heldout` |
| S_tokens_Ttop1 | 35.8 / 17.5 | 39.4 / 11.4 | **37.6** / 14.5 | 12.1 / 3.2 | `t4_9b_t4__next_same__nall__jppprox100__tokens__Ttop1_f1_heldout` |
| T33_none_T0p25 | 21.9 / 4.5 | 21.3 / 2.5 | **21.6** / 3.5 | 5.2 / 0.7 | `t4_9b_t4__next_33__n16384__jppprox100__none__T0.25_f1_heldout` |
| T33_none_T0p5 | 25.5 / 7.8 | 21.1 / 6.4 | **23.4** / 7.1 | 6.0 / 1.3 | `t4_9b_t4__next_33__n16384__jppprox100__none__T0.5_f1_heldout` |
| T33_none_T1 | 29.9 / 16.0 | 33.5 / 9.0 | **31.6** / 12.6 | 8.7 / 2.8 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f1_heldout` |
| T33_none_T2 | 41.6 / 19.0 | 41.7 / 16.2 | **41.6** / 17.6 | 13.6 / 4.5 | `t4_9b_t4__next_33__n16384__jppprox100__none__T2_f1_heldout` |
| T33_none_T4 | 46.1 / 25.4 | 45.8 / 21.3 | **46.0** / 23.4 | 17.4 / 6.1 | `t4_9b_t4__next_33__n16384__jppprox100__none__T4_f1_heldout` |
| T33_none_Ttop1 | 21.4 / 6.1 | 21.1 / 1.7 | **21.3** / 4.0 | 5.2 / 0.7 | `t4_9b_t4__next_33__n16384__jppprox100__none__Ttop1_f1_heldout` |
| T33_tokens_T0p25 | 25.3 / 6.8 | 23.3 / 4.5 | **24.4** / 5.7 | 6.2 / 1.0 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T0.25_f1_heldout` |
| T33_tokens_T0p5 | 28.4 / 10.1 | 25.7 / 8.0 | **27.1** / 9.1 | 7.0 / 1.7 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T0.5_f1_heldout` |
| T33_tokens_T1 | 31.0 / 16.3 | 33.9 / 9.0 | **32.4** / 12.8 | 9.3 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T1_f1_heldout` |
| T33_tokens_T2 | 43.3 / 20.5 | 43.3 / 17.2 | **43.3** / 18.9 | 14.9 / 4.8 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T2_f1_heldout` |
| T33_tokens_T4 | 48.2 / 28.5 | 46.7 / 24.8 | **47.5** / 26.7 | 18.4 / 7.1 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T4_f1_heldout` |
| T33_tokens_Ttop1 | 25.0 / 6.3 | 25.3 / 4.5 | **25.1** / 5.4 | 6.2 / 0.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__Ttop1_f1_heldout` |
| A_T1ridge_all | 48.9 / 0.0 | 46.3 / 0.3 | **47.7** / 0.2 | 20.6 / 0.0 | `x1_9b_map__asked__nall__ridge_f1_heldout` |
| A_T1recipe_all | 62.0 / 33.3 | 59.6 / 32.6 | **60.8** / 33.0 | 35.3 / 11.0 | `x1_9b_map__asked__nall__ce_f1_heldout` |
| Jpp_released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |
| logit | 32.0 / 9.6 | 32.9 / 7.9 | **32.4** / 8.8 | 8.8 / 1.5 | `x1_9b_ref_logit_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| A_none_T0p25 | 54.0 / 2.8 | 57.4 / 4.1 | **55.7** / 3.4 | 30.9 / 0.5 | `t4_9b_t4__asked__nall__ridge__none__T0.25_f4_heldout` |
| A_none_T0p5 | 56.6 / 3.0 | 59.5 / 4.6 | **58.0** / 3.8 | 32.6 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__T0.5_f4_heldout` |
| A_none_T1 | 57.5 / 2.6 | 58.8 / 4.0 | **58.2** / 3.3 | 33.2 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__T1_f4_heldout` |
| A_none_T2 | 57.9 / 1.7 | 56.2 / 2.1 | **57.1** / 1.9 | 31.4 / 0.4 | `t4_9b_t4__asked__nall__ridge__none__T2_f4_heldout` |
| A_none_T4 | 50.8 / 0.0 | 47.4 / 0.3 | **49.2** / 0.2 | 22.5 / 0.0 | `t4_9b_t4__asked__nall__ridge__none__T4_f4_heldout` |
| A_none_Ttop1 | 55.8 / 4.1 | 56.7 / 2.4 | **56.3** / 3.3 | 31.1 / 0.6 | `t4_9b_t4__asked__nall__ridge__none__Ttop1_f4_heldout` |
| A_tokens_T0p25 | 60.8 / 31.5 | 60.0 / 31.6 | **60.4** / 31.6 | 35.3 / 10.8 | `t4_9b_t4__asked__nall__ridge__tokens__T0.25_f4_heldout` |
| A_tokens_T0p5 | 60.3 / 32.6 | 59.5 / 31.3 | **59.9** / 32.0 | 35.6 / 11.1 | `t4_9b_t4__asked__nall__ridge__tokens__T0.5_f4_heldout` |
| A_tokens_T1 | 61.5 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 35.4 / 11.9 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f4_heldout` |
| A_tokens_T2 | 59.7 / 31.1 | 57.1 / 33.0 | **58.4** / 32.1 | 34.1 / 11.8 | `t4_9b_t4__asked__nall__ridge__tokens__T2_f4_heldout` |
| A_tokens_T4 | 56.8 / 27.8 | 54.9 / 27.3 | **55.9** / 27.6 | 29.1 / 9.3 | `t4_9b_t4__asked__nall__ridge__tokens__T4_f4_heldout` |
| A_tokens_Ttop1 | 59.5 / 30.2 | 58.9 / 31.9 | **59.2** / 31.1 | 34.4 / 10.4 | `t4_9b_t4__asked__nall__ridge__tokens__Ttop1_f4_heldout` |
| S_none_T0p25 | 36.0 / 10.3 | 35.4 / 7.1 | **35.7** / 8.7 | 9.9 / 1.8 | `t4_9b_t4__next_same__nall__jppprox100__none__T0.25_f4_heldout` |
| S_none_T0p5 | 33.5 / 11.3 | 35.6 / 7.2 | **34.5** / 9.3 | 10.0 / 1.8 | `t4_9b_t4__next_same__nall__jppprox100__none__T0.5_f4_heldout` |
| S_none_T1 | 34.3 / 14.5 | 33.3 / 9.0 | **33.8** / 11.8 | 9.8 / 2.3 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f4_heldout` |
| S_none_T2 | 34.7 / 15.4 | 35.9 / 10.5 | **35.3** / 13.0 | 10.2 / 2.7 | `t4_9b_t4__next_same__nall__jppprox100__none__T2_f4_heldout` |
| S_none_T4 | 41.9 / 19.1 | 37.2 / 14.1 | **39.7** / 16.7 | 12.0 / 3.5 | `t4_9b_t4__next_same__nall__jppprox100__none__T4_f4_heldout` |
| S_none_Ttop1 | 33.4 / 10.0 | 34.0 / 7.6 | **33.7** / 8.8 | 10.1 / 1.8 | `t4_9b_t4__next_same__nall__jppprox100__none__Ttop1_f4_heldout` |
| S_tokens_T0p25 | 36.7 / 16.5 | 40.0 / 10.5 | **38.3** / 13.6 | 11.8 / 2.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T0.25_f4_heldout` |
| S_tokens_T0p5 | 35.4 / 15.1 | 39.8 / 10.4 | **37.5** / 12.8 | 11.6 / 2.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T0.5_f4_heldout` |
| S_tokens_T1 | 37.1 / 18.6 | 39.8 / 10.9 | **38.4** / 14.8 | 12.3 / 3.6 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f4_heldout` |
| S_tokens_T2 | 41.5 / 20.4 | 42.2 / 16.3 | **41.8** / 18.4 | 14.7 / 4.7 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T2_f4_heldout` |
| S_tokens_T4 | 48.5 / 23.2 | 45.1 / 15.9 | **46.9** / 19.6 | 17.3 / 5.0 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T4_f4_heldout` |
| S_tokens_Ttop1 | 35.8 / 16.5 | 39.4 / 10.7 | **37.6** / 13.7 | 11.8 / 2.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__Ttop1_f4_heldout` |
| T33_none_T0p25 | 17.4 / 2.1 | 15.2 / 1.4 | **16.3** / 1.8 | 3.4 / 0.3 | `t4_9b_t4__next_33__n16384__jppprox100__none__T0.25_f4_heldout` |
| T33_none_T0p5 | 21.0 / 2.6 | 19.2 / 1.8 | **20.1** / 2.2 | 4.6 / 0.3 | `t4_9b_t4__next_33__n16384__jppprox100__none__T0.5_f4_heldout` |
| T33_none_T1 | 24.1 / 8.8 | 25.7 / 5.7 | **24.8** / 7.3 | 6.3 / 1.2 | `t4_9b_t4__next_33__n16384__jppprox100__none__T1_f4_heldout` |
| T33_none_T2 | 35.6 / 13.9 | 37.7 / 8.9 | **36.6** / 11.4 | 10.6 / 2.4 | `t4_9b_t4__next_33__n16384__jppprox100__none__T2_f4_heldout` |
| T33_none_T4 | 41.8 / 19.1 | 41.9 / 13.2 | **41.8** / 16.2 | 13.8 / 3.7 | `t4_9b_t4__next_33__n16384__jppprox100__none__T4_f4_heldout` |
| T33_none_Ttop1 | 16.2 / 2.2 | 16.9 / 1.2 | **16.6** / 1.7 | 3.5 / 0.2 | `t4_9b_t4__next_33__n16384__jppprox100__none__Ttop1_f4_heldout` |
| T33_tokens_T0p25 | 24.8 / 6.8 | 22.3 / 4.5 | **23.6** / 5.7 | 6.1 / 1.0 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T0.25_f4_heldout` |
| T33_tokens_T0p5 | 27.4 / 10.1 | 25.7 / 8.0 | **26.5** / 9.1 | 6.9 / 1.7 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T0.5_f4_heldout` |
| T33_tokens_T1 | 30.5 / 16.3 | 33.9 / 9.0 | **32.1** / 12.8 | 9.2 / 2.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T1_f4_heldout` |
| T33_tokens_T2 | 43.3 / 20.0 | 42.7 / 16.2 | **43.0** / 18.1 | 14.8 / 4.6 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T2_f4_heldout` |
| T33_tokens_T4 | 48.0 / 28.0 | 46.7 / 24.3 | **47.4** / 26.2 | 18.4 / 7.0 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__T4_f4_heldout` |
| T33_tokens_Ttop1 | 24.5 / 6.3 | 24.7 / 4.5 | **24.6** / 5.4 | 6.1 / 0.9 | `t4_9b_t4__next_33__n16384__jppprox100__tokens__Ttop1_f4_heldout` |
| A_T1ridge_all | 47.1 / 0.0 | 43.9 / 0.3 | **45.5** / 0.2 | 18.8 / 0.0 | `x1_9b_map__asked__nall__ridge_f4_heldout` |
| A_T1recipe_all | 62.0 / 33.3 | 59.6 / 32.6 | **60.8** / 33.0 | 35.3 / 11.0 | `x1_9b_map__asked__nall__ce_f4_heldout` |
| Jpp_released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |
| logit | 30.8 / 9.6 | 31.2 / 7.8 | **31.0** / 8.7 | 8.2 / 1.5 | `x1_9b_ref_logit_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| A_none_T0p25 | 17.3 | 26.9 | 25.4 | 24.8 | 42.1 | 48.4 | 46.5 |
| A_none_T0p5 | 19.2 | 26.3 | 26.4 | 29.3 | 43.3 | 49.3 | 49.8 |
| A_none_T1 | 19.6 | 27.9 | 26.5 | 28.2 | 45.8 | 50.3 | 51.0 |
| A_none_T2 | 18.3 | 27.5 | 26.6 | 24.5 | 44.1 | 51.4 | 50.5 |
| A_none_T4 | 12.2 | 18.7 | 16.1 | 15.8 | 35.7 | 49.0 | 44.3 |
| A_none_Ttop1 | 18.0 | 27.1 | 22.0 | 24.5 | 40.4 | 48.7 | 47.0 |
| A_tokens_T0p25 | 20.0 | 26.8 | 27.1 | 28.3 | 45.2 | 50.6 | 50.7 |
| A_tokens_T0p5 | 22.0 | 26.5 | 26.4 | 28.5 | 46.6 | 50.3 | 50.2 |
| A_tokens_T1 | 21.5 | 28.3 | 26.6 | 28.4 | 46.1 | 49.6 | 51.8 |
| A_tokens_T2 | 18.1 | 26.8 | 26.5 | 24.6 | 44.6 | 51.3 | 50.8 |
| A_tokens_T4 | 13.4 | 21.2 | 20.4 | 16.7 | 39.3 | 50.7 | 48.3 |
| A_tokens_Ttop1 | 17.7 | 26.2 | 26.4 | 27.7 | 44.5 | 50.1 | 50.7 |
| S_none_T0p25 | 9.5 | 13.7 | 11.0 | 7.8 | 16.3 | 19.4 | 14.4 |
| S_none_T0p5 | 9.5 | 13.2 | 11.4 | 7.7 | 13.8 | 19.9 | 15.3 |
| S_none_T1 | 10.0 | 12.9 | 11.8 | 8.0 | 13.2 | 20.5 | 16.3 |
| S_none_T2 | 10.0 | 16.1 | 12.8 | 10.1 | 14.0 | 21.5 | 19.8 |
| S_none_T4 | 7.5 | 13.1 | 10.3 | 6.6 | 22.1 | 31.4 | 28.6 |
| S_none_Ttop1 | 9.5 | 13.4 | 10.0 | 7.6 | 14.7 | 19.6 | 15.0 |
| S_tokens_T0p25 | 10.2 | 11.8 | 10.6 | 7.0 | 13.4 | 20.4 | 15.4 |
| S_tokens_T0p5 | 10.2 | 12.3 | 10.5 | 7.0 | 12.1 | 20.3 | 14.8 |
| S_tokens_T1 | 10.5 | 12.8 | 11.3 | 8.2 | 13.0 | 20.2 | 17.0 |
| S_tokens_T2 | 11.3 | 16.5 | 14.0 | 10.9 | 16.4 | 19.4 | 20.5 |
| S_tokens_T4 | 10.9 | 15.0 | 13.9 | 9.8 | 26.7 | 34.5 | 29.9 |
| S_tokens_Ttop1 | 10.2 | 11.6 | 10.2 | 6.8 | 13.7 | 20.1 | 15.2 |
| T33_none_T0p25 | 3.4 | 6.3 | 3.6 | 2.5 | 4.6 | 9.1 | 8.0 |
| T33_none_T0p5 | 3.1 | 7.2 | 4.8 | 3.1 | 5.7 | 9.9 | 9.5 |
| T33_none_T1 | 4.7 | 9.3 | 6.4 | 4.4 | 10.0 | 13.3 | 15.4 |
| T33_none_T2 | 8.6 | 14.1 | 10.8 | 7.1 | 17.1 | 22.5 | 20.4 |
| T33_none_T4 | 11.9 | 15.9 | 13.9 | 10.3 | 20.3 | 27.5 | 24.9 |
| T33_none_Ttop1 | 3.9 | 6.7 | 4.1 | 2.5 | 4.6 | 8.1 | 7.4 |
| T33_tokens_T0p25 | 4.2 | 6.6 | 4.0 | 2.9 | 4.9 | 9.3 | 12.2 |
| T33_tokens_T0p5 | 4.4 | 7.3 | 5.3 | 3.6 | 5.4 | 10.9 | 12.8 |
| T33_tokens_T1 | 5.5 | 9.8 | 6.8 | 4.5 | 10.5 | 14.1 | 15.9 |
| T33_tokens_T2 | 10.4 | 13.8 | 12.3 | 8.3 | 18.1 | 23.7 | 20.4 |
| T33_tokens_T4 | 13.0 | 16.2 | 15.5 | 11.6 | 23.8 | 28.0 | 24.9 |
| T33_tokens_Ttop1 | 4.4 | 6.0 | 4.2 | 2.5 | 5.4 | 8.7 | 12.2 |
| A_T1ridge_all | 11.9 | 15.2 | 13.5 | 13.7 | 34.2 | 46.2 | 42.2 |
| A_T1recipe_all | 20.9 | 27.0 | 26.1 | 27.9 | 45.7 | 50.7 | 51.6 |
| Jpp_released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |
| logit | 7.3 | 5.0 | 2.9 | 1.3 | 7.3 | 21.5 | 19.0 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| A_none_T0p25 | 28.0 | 94.4 | 75.4 | 18.8 | 70.1 |
| A_none_T0p5 | 32.9 | 94.4 | 74.6 | 20.3 | 71.4 |
| A_none_T1 | 32.9 | 94.4 | 75.0 | 23.4 | 70.1 |
| A_none_T2 | 31.7 | 94.4 | 75.4 | 21.9 | 70.1 |
| A_none_T4 | 25.6 | 87.0 | 72.5 | 18.8 | 70.1 |
| A_none_Ttop1 | 26.8 | 94.4 | 74.2 | 18.8 | 70.1 |
| A_tokens_T0p25 | 35.4 | 94.4 | 75.8 | 25.0 | 71.4 |
| A_tokens_T0p5 | 31.7 | 94.4 | 75.8 | 25.0 | 72.7 |
| A_tokens_T1 | 35.4 | 94.4 | 76.7 | 26.6 | 70.1 |
| A_tokens_T2 | 32.9 | 94.4 | 75.4 | 21.9 | 70.1 |
| A_tokens_T4 | 30.5 | 90.7 | 72.0 | 18.8 | 72.7 |
| A_tokens_Ttop1 | 31.7 | 94.4 | 76.3 | 23.4 | 70.1 |
| S_none_T0p25 | 1.2 | 68.5 | 44.9 | 1.6 | 80.5 |
| S_none_T0p5 | 1.2 | 64.8 | 44.5 | 1.6 | 81.8 |
| S_none_T1 | 1.2 | 64.8 | 45.8 | 3.1 | 81.8 |
| S_none_T2 | 2.4 | 72.2 | 61.2 | 3.1 | 80.5 |
| S_none_T4 | 3.7 | 92.6 | 57.2 | 3.1 | 77.9 |
| S_none_Ttop1 | 1.2 | 64.8 | 41.9 | 1.6 | 77.9 |
| S_tokens_T0p25 | 1.2 | 64.8 | 44.9 | 1.6 | 81.8 |
| S_tokens_T0p5 | 1.2 | 61.1 | 44.5 | 1.6 | 81.8 |
| S_tokens_T1 | 1.2 | 61.1 | 47.9 | 3.1 | 81.8 |
| S_tokens_T2 | 2.4 | 64.8 | 61.6 | 3.1 | 84.4 |
| S_tokens_T4 | 7.3 | 92.6 | 63.1 | 3.1 | 85.7 |
| S_tokens_Ttop1 | 1.2 | 64.8 | 45.3 | 1.6 | 77.9 |
| T33_none_T0p25 | 0.0 | 46.3 | 23.2 | 0.0 | 41.6 |
| T33_none_T0p5 | 1.2 | 46.3 | 24.9 | 3.1 | 45.5 |
| T33_none_T1 | 2.4 | 64.8 | 32.1 | 6.2 | 58.4 |
| T33_none_T2 | 3.7 | 79.6 | 44.5 | 4.7 | 77.9 |
| T33_none_T4 | 4.9 | 81.5 | 50.8 | 4.7 | 89.6 |
| T33_none_Ttop1 | 0.0 | 46.3 | 21.0 | 0.0 | 40.3 |
| T33_tokens_T0p25 | 1.2 | 50.0 | 24.4 | 1.6 | 46.8 |
| T33_tokens_T0p5 | 2.4 | 53.7 | 28.2 | 3.1 | 49.4 |
| T33_tokens_T1 | 2.4 | 64.8 | 34.3 | 6.2 | 61.0 |
| T33_tokens_T2 | 3.7 | 79.6 | 47.0 | 4.7 | 83.1 |
| T33_tokens_T4 | 4.9 | 85.2 | 53.8 | 4.7 | 92.2 |
| T33_tokens_Ttop1 | 1.2 | 57.4 | 24.4 | 0.0 | 42.9 |
| A_T1ridge_all | 22.0 | 87.0 | 69.9 | 18.8 | 68.8 |
| A_T1recipe_all | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| Jpp_released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| logit | 1.2 | 79.6 | 39.7 | 1.6 | 45.5 |

### Paired bootstraps (iii), against T = 1 of the same form

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| A_none_T0p25 - A_none_T1 | full top-10 | -1.8 [-3.8, +0.2] | -0.3 [-2.4, +1.9] |
| A_none_T0p5 - A_none_T1 | full top-10 | -0.5 [-2.2, +1.3] | +0.5 [-1.5, +2.7] |
| A_none_T2 - A_none_T1 | full top-10 | -0.5 [-1.8, +0.8] | -1.2 [-3.4, +0.7] |
| A_none_T4 - A_none_T1 | full top-10 | -4.4 [-7.4, -1.6] | -4.9 [-9.7, -0.9] |
| A_none_Ttop1 - A_none_T1 | full top-10 | -2.3 [-4.4, -0.3] | -1.7 [-4.7, +1.2] |
| A_tokens_T0p25 - A_tokens_T1 | full top-10 | -0.2 [-1.9, +1.4] | +0.4 [-1.9, +2.6] |
| A_tokens_T0p5 - A_tokens_T1 | full top-10 | -0.7 [-2.2, +0.7] | -0.1 [-1.9, +1.6] |
| A_tokens_T2 - A_tokens_T1 | full top-10 | -1.7 [-3.6, +0.2] | -1.4 [-4.0, +1.1] |
| A_tokens_T4 - A_tokens_T1 | full top-10 | -3.7 [-6.2, -1.3] | -3.0 [-6.1, -0.1] |
| A_tokens_Ttop1 - A_tokens_T1 | full top-10 | -1.4 [-3.2, +0.3] | -0.8 [-3.1, +1.5] |
| S_none_T0p25 - S_none_T1 | full top-10 | -0.0 [-1.7, +2.0] | +0.2 [-1.6, +1.8] |
| S_none_T0p5 - S_none_T1 | full top-10 | -0.6 [-1.7, +0.5] | +0.7 [-0.5, +2.3] |
| S_none_T2 - S_none_T1 | full top-10 | +4.5 [+1.2, +8.2] | +3.8 [-0.0, +8.2] |
| S_none_T4 - S_none_T1 | full top-10 | +7.6 [+3.6, +11.7] | +5.5 [+0.8, +10.9] |
| S_none_Ttop1 - S_none_T1 | full top-10 | -1.9 [-3.3, -0.6] | -0.3 [-1.9, +1.2] |
| S_tokens_T0p25 - S_tokens_T1 | full top-10 | -0.2 [-1.8, +1.8] | +0.2 [-1.0, +1.6] |
| S_tokens_T0p5 - S_tokens_T1 | full top-10 | -1.0 [-2.1, +0.0] | +0.0 [-1.0, +1.4] |
| S_tokens_T2 - S_tokens_T1 | full top-10 | +4.2 [+1.3, +7.4] | +3.5 [-1.5, +8.5] |
| S_tokens_T4 - S_tokens_T1 | full top-10 | +11.3 [+7.2, +15.7] | +9.7 [+4.4, +15.4] |
| S_tokens_Ttop1 - S_tokens_T1 | full top-10 | -0.9 [-2.7, +1.2] | -0.2 [-1.9, +1.4] |
| T33_none_T0p25 - T33_none_T1 | full top-10 | -10.6 [-15.0, -6.4] | -13.2 [-20.6, -5.9] |
| T33_none_T0p5 - T33_none_T1 | full top-10 | -8.6 [-12.2, -5.3] | -12.5 [-18.6, -6.6] |
| T33_none_T2 - T33_none_T1 | full top-10 | +9.3 [+5.9, +12.8] | +7.7 [+3.6, +12.4] |
| T33_none_T4 - T33_none_T1 | full top-10 | +13.5 [+10.0, +17.4] | +11.7 [+7.1, +16.7] |
| T33_none_Ttop1 - T33_none_T1 | full top-10 | -11.3 [-15.6, -7.1] | -13.6 [-20.9, -6.2] |
| T33_tokens_T0p25 - T33_tokens_T1 | full top-10 | -9.0 [-13.0, -4.9] | -11.9 [-19.2, -4.3] |
| T33_tokens_T0p5 - T33_tokens_T1 | full top-10 | -6.4 [-9.6, -3.5] | -9.1 [-14.7, -4.2] |
| T33_tokens_T2 - T33_tokens_T1 | full top-10 | +9.9 [+6.5, +13.6] | +8.0 [+4.0, +12.7] |
| T33_tokens_T4 - T33_tokens_T1 | full top-10 | +14.4 [+10.7, +18.6] | +11.8 [+7.3, +16.8] |
| T33_tokens_Ttop1 - T33_tokens_T1 | full top-10 | -8.6 [-12.3, -5.0] | -10.0 [-16.9, -3.4] |
| A_none_T0p25 - A_none_T1 | full top-1 | -4.6 [-8.3, -0.9] | -5.9 [-11.1, -1.3] |
| A_none_T0p5 - A_none_T1 | full top-1 | -3.6 [-7.0, -0.3] | -5.6 [-10.4, -1.5] |
| A_none_T2 - A_none_T1 | full top-1 | -2.3 [-6.1, +1.5] | -2.4 [-6.8, +1.4] |
| A_none_T4 - A_none_T1 | full top-1 | -9.6 [-13.6, -5.8] | -8.2 [-13.3, -4.1] |
| A_none_Ttop1 - A_none_T1 | full top-1 | -5.0 [-8.6, -1.5] | -6.3 [-11.7, -1.4] |
| A_tokens_T0p25 - A_tokens_T1 | full top-1 | -2.4 [-5.4, +0.6] | -1.7 [-6.5, +3.1] |
| A_tokens_T0p5 - A_tokens_T1 | full top-1 | -1.9 [-4.5, +0.6] | -2.0 [-6.6, +2.7] |
| A_tokens_T2 - A_tokens_T1 | full top-1 | -1.6 [-5.3, +2.3] | +0.3 [-3.6, +4.7] |
| A_tokens_T4 - A_tokens_T1 | full top-1 | -6.3 [-10.4, -2.2] | -5.9 [-10.9, -1.7] |
| A_tokens_Ttop1 - A_tokens_T1 | full top-1 | -2.9 [-5.9, +0.1] | -1.3 [-6.0, +3.5] |
| S_none_T0p25 - S_none_T1 | full top-1 | -1.6 [-3.9, +0.4] | +0.4 [-1.6, +2.5] |
| S_none_T0p5 - S_none_T1 | full top-1 | -0.6 [-2.3, +0.9] | +0.7 [-1.2, +2.8] |
| S_none_T2 - S_none_T1 | full top-1 | +2.7 [-0.1, +5.7] | +2.9 [-0.9, +7.5] |
| S_none_T4 - S_none_T1 | full top-1 | +6.5 [+2.2, +10.7] | +6.0 [+0.4, +12.0] |
| S_none_Ttop1 - S_none_T1 | full top-1 | -0.9 [-3.3, +1.1] | +0.5 [-1.4, +2.6] |
| S_tokens_T0p25 - S_tokens_T1 | full top-1 | -1.4 [-3.1, +0.1] | -0.7 [-2.5, +0.7] |
| S_tokens_T0p5 - S_tokens_T1 | full top-1 | -2.2 [-4.6, -0.3] | -0.9 [-2.6, +0.5] |
| S_tokens_T2 - S_tokens_T1 | full top-1 | +4.8 [+2.1, +8.0] | +6.9 [+2.8, +11.6] |
| S_tokens_T4 - S_tokens_T1 | full top-1 | +9.6 [+5.3, +13.8] | +10.5 [+5.2, +16.5] |
| S_tokens_Ttop1 - S_tokens_T1 | full top-1 | -1.3 [-3.0, +0.2] | -0.5 [-2.3, +0.9] |
| T33_none_T0p25 - T33_none_T1 | full top-1 | -9.0 [-12.6, -5.7] | -6.6 [-11.4, -2.6] |
| T33_none_T0p5 - T33_none_T1 | full top-1 | -5.5 [-8.2, -3.1] | -2.6 [-4.7, -1.0] |
| T33_none_T2 - T33_none_T1 | full top-1 | +5.8 [+3.4, +8.4] | +7.7 [+3.8, +12.1] |
| T33_none_T4 - T33_none_T1 | full top-1 | +11.6 [+8.4, +15.1] | +12.8 [+8.1, +18.4] |
| T33_none_Ttop1 - T33_none_T1 | full top-1 | -8.5 [-11.9, -5.4] | -7.3 [-12.3, -3.2] |
| T33_tokens_T0p25 - T33_tokens_T1 | full top-1 | -7.1 [-10.3, -4.3] | -4.5 [-8.3, -1.6] |
| T33_tokens_T0p5 - T33_tokens_T1 | full top-1 | -3.7 [-5.9, -1.9] | -1.0 [-1.7, -0.3] |
| T33_tokens_T2 - T33_tokens_T1 | full top-1 | +6.7 [+4.2, +9.4] | +8.2 [+4.4, +12.7] |
| T33_tokens_T4 - T33_tokens_T1 | full top-1 | +14.2 [+10.4, +18.1] | +15.8 [+10.3, +21.9] |
| T33_tokens_Ttop1 - T33_tokens_T1 | full top-1 | -7.2 [-10.5, -4.4] | -4.5 [-8.3, -1.6] |
| A_none_T0p25 - A_none_T1 | bench top-10 | -2.6 [-4.4, -0.8] | -1.4 [-4.0, +1.0] |
| A_none_T0p5 - A_none_T1 | bench top-10 | -0.2 [-1.8, +1.3] | +0.7 [-1.3, +2.9] |
| A_none_T2 - A_none_T1 | bench top-10 | -0.9 [-2.5, +0.5] | -2.2 [-4.6, -0.5] |
| A_none_T4 - A_none_T1 | bench top-10 | -6.2 [-9.0, -3.6] | -7.5 [-12.2, -3.7] |
| A_none_Ttop1 - A_none_T1 | bench top-10 | -2.1 [-4.1, -0.2] | -2.1 [-5.0, +0.9] |
| A_tokens_T0p25 - A_tokens_T1 | bench top-10 | -0.1 [-1.8, +1.5] | +0.4 [-1.9, +2.6] |
| A_tokens_T0p5 - A_tokens_T1 | bench top-10 | -0.6 [-2.1, +0.8] | -0.1 [-1.9, +1.6] |
| A_tokens_T2 - A_tokens_T1 | bench top-10 | -2.2 [-4.1, -0.3] | -2.5 [-5.2, -0.1] |
| A_tokens_T4 - A_tokens_T1 | bench top-10 | -4.6 [-7.6, -1.8] | -4.5 [-9.0, -0.5] |
| A_tokens_Ttop1 - A_tokens_T1 | bench top-10 | -1.4 [-3.1, +0.3] | -0.8 [-3.1, +1.5] |
| S_none_T0p25 - S_none_T1 | bench top-10 | -0.4 [-2.0, +1.5] | -0.2 [-1.6, +1.0] |
| S_none_T0p5 - S_none_T1 | bench top-10 | -0.7 [-1.6, +0.1] | +0.2 [-0.5, +0.9] |
| S_none_T2 - S_none_T1 | bench top-10 | +3.3 [+0.3, +6.5] | +3.6 [-0.2, +7.9] |
| S_none_T4 - S_none_T1 | bench top-10 | +6.2 [+2.5, +10.1] | +3.0 [-1.2, +7.6] |
| S_none_Ttop1 - S_none_T1 | bench top-10 | -1.9 [-3.3, -0.6] | -0.3 [-2.1, +1.4] |
| S_tokens_T0p25 - S_tokens_T1 | bench top-10 | -0.4 [-2.0, +1.6] | +0.2 [-1.0, +1.6] |
| S_tokens_T0p5 - S_tokens_T1 | bench top-10 | -0.8 [-1.8, +0.1] | +0.0 [-1.0, +1.4] |
| S_tokens_T2 - S_tokens_T1 | bench top-10 | +4.0 [+0.9, +7.1] | +3.5 [-1.5, +8.5] |
| S_tokens_T4 - S_tokens_T1 | bench top-10 | +10.4 [+6.5, +14.6] | +7.1 [+2.6, +12.1] |
| S_tokens_Ttop1 - S_tokens_T1 | bench top-10 | -1.1 [-2.8, +1.0] | -0.3 [-2.1, +1.2] |
| T33_none_T0p25 - T33_none_T1 | bench top-10 | -10.0 [-14.2, -5.9] | -12.1 [-19.4, -4.9] |
| T33_none_T0p5 - T33_none_T1 | bench top-10 | -8.2 [-11.7, -5.0] | -12.4 [-18.4, -6.7] |
| T33_none_T2 - T33_none_T1 | bench top-10 | +10.0 [+6.7, +13.6] | +8.2 [+4.3, +12.9] |
| T33_none_T4 - T33_none_T1 | bench top-10 | +14.4 [+10.7, +18.3] | +12.4 [+8.0, +17.4] |
| T33_none_Ttop1 - T33_none_T1 | bench top-10 | -10.3 [-14.5, -6.3] | -12.3 [-19.7, -5.1] |
| T33_tokens_T0p25 - T33_tokens_T1 | bench top-10 | -8.0 [-11.9, -4.2] | -10.5 [-17.8, -3.2] |
| T33_tokens_T0p5 - T33_tokens_T1 | bench top-10 | -5.3 [-8.1, -2.8] | -8.2 [-13.3, -3.8] |
| T33_tokens_T2 - T33_tokens_T1 | bench top-10 | +10.9 [+7.4, +14.8] | +9.4 [+4.6, +14.7] |
| T33_tokens_T4 - T33_tokens_T1 | bench top-10 | +15.1 [+11.2, +19.3] | +12.8 [+7.6, +18.5] |
| T33_tokens_Ttop1 - T33_tokens_T1 | bench top-10 | -7.3 [-10.5, -3.9] | -8.6 [-14.9, -2.6] |
| A_none_T0p25 - A_none_T1 | none top-10 | -2.5 [-4.4, -0.7] | -1.4 [-4.0, +1.0] |
| A_none_T0p5 - A_none_T1 | none top-10 | -0.1 [-1.7, +1.3] | +0.7 [-1.3, +2.9] |
| A_none_T2 - A_none_T1 | none top-10 | -1.1 [-2.7, +0.4] | -2.6 [-4.9, -0.7] |
| A_none_T4 - A_none_T1 | none top-10 | -9.0 [-12.5, -5.8] | -11.4 [-17.3, -6.3] |
| A_none_Ttop1 - A_none_T1 | none top-10 | -1.9 [-3.9, +0.0] | -2.1 [-5.0, +0.9] |
| A_tokens_T0p25 - A_tokens_T1 | none top-10 | -0.1 [-1.8, +1.5] | +0.4 [-1.9, +2.6] |
| A_tokens_T0p5 - A_tokens_T1 | none top-10 | -0.6 [-2.1, +0.8] | -0.1 [-1.9, +1.6] |
| A_tokens_T2 - A_tokens_T1 | none top-10 | -2.2 [-4.1, -0.3] | -2.5 [-5.2, -0.1] |
| A_tokens_T4 - A_tokens_T1 | none top-10 | -4.7 [-7.7, -1.9] | -4.7 [-9.2, -0.7] |
| A_tokens_Ttop1 - A_tokens_T1 | none top-10 | -1.4 [-3.1, +0.3] | -0.8 [-3.1, +1.5] |
| S_none_T0p25 - S_none_T1 | none top-10 | +2.0 [+0.2, +4.0] | +2.1 [+0.0, +4.5] |
| S_none_T0p5 - S_none_T1 | none top-10 | +0.7 [-1.3, +2.4] | +2.3 [+0.5, +4.6] |
| S_none_T2 - S_none_T1 | none top-10 | +1.6 [-1.6, +4.6] | +2.6 [-1.7, +6.3] |
| S_none_T4 - S_none_T1 | none top-10 | +5.9 [+2.0, +10.0] | +3.9 [-0.6, +9.1] |
| S_none_Ttop1 - S_none_T1 | none top-10 | -0.1 [-0.9, +1.0] | +0.7 [-0.7, +2.5] |
| S_tokens_T0p25 - S_tokens_T1 | none top-10 | -0.1 [-1.5, +1.8] | +0.2 [-1.0, +1.6] |
| S_tokens_T0p5 - S_tokens_T1 | none top-10 | -0.8 [-1.8, +0.1] | +0.0 [-1.0, +1.4] |
| S_tokens_T2 - S_tokens_T1 | none top-10 | +3.5 [+0.3, +6.8] | +2.5 [-2.8, +7.7] |
| S_tokens_T4 - S_tokens_T1 | none top-10 | +8.5 [+4.6, +12.7] | +5.4 [+0.8, +10.5] |
| S_tokens_Ttop1 - S_tokens_T1 | none top-10 | -0.8 [-2.5, +1.2] | -0.3 [-2.1, +1.2] |
| T33_none_T0p25 - T33_none_T1 | none top-10 | -8.5 [-12.0, -5.4] | -10.5 [-16.1, -5.4] |
| T33_none_T0p5 - T33_none_T1 | none top-10 | -4.7 [-7.6, -2.2] | -6.5 [-11.5, -2.2] |
| T33_none_T2 - T33_none_T1 | none top-10 | +11.8 [+8.1, +15.9] | +12.0 [+6.7, +17.7] |
| T33_none_T4 - T33_none_T1 | none top-10 | +17.0 [+12.9, +21.3] | +16.2 [+10.4, +22.3] |
| T33_none_Ttop1 - T33_none_T1 | none top-10 | -8.3 [-12.5, -4.2] | -8.8 [-15.3, -2.4] |
| T33_tokens_T0p25 - T33_tokens_T1 | none top-10 | -8.5 [-12.4, -4.8] | -11.6 [-18.7, -4.4] |
| T33_tokens_T0p5 - T33_tokens_T1 | none top-10 | -5.6 [-8.4, -3.0] | -8.2 [-13.3, -3.8] |
| T33_tokens_T2 - T33_tokens_T1 | none top-10 | +10.9 [+7.4, +14.9] | +8.9 [+4.2, +14.1] |
| T33_tokens_T4 - T33_tokens_T1 | none top-10 | +15.3 [+11.4, +19.6] | +12.8 [+7.6, +18.5] |
| T33_tokens_Ttop1 - T33_tokens_T1 | none top-10 | -7.5 [-10.8, -4.1] | -9.1 [-15.5, -3.1] |

## Off-benchmark: pool validation rows (fit logs; means over layers)

Validation KL to the fit's own target (start -> fit); drift ||W-W0||/||W0||; agreement = target's top-1 word in the lens's top 10 word tokens; junk / repeat = share of the UNFILTERED top-10 slots.

| fit | val KL | drift | agreement | junk share | repeat share |
|---|---|---|---|---|---|
| asked__n1024__ridge__none__T1 | 3.132 -> 3.078 | 0.004 | 0.118 -> 0.120 | 0.33 -> 0.31 | 0.05 -> 0.05 |
| asked__nall__ridge__none__T0.25 | 1.504 -> 1.239 | 0.126 | 0.220 -> 0.290 | 0.38 -> 0.13 | 0.05 -> 0.03 |
| asked__nall__ridge__none__T0.5 | 1.784 -> 1.468 | 0.131 | 0.220 -> 0.307 | 0.38 -> 0.14 | 0.05 -> 0.03 |
| asked__nall__ridge__none__T1 | 2.647 -> 2.033 | 0.150 | 0.220 -> 0.322 | 0.38 -> 0.14 | 0.05 -> 0.03 |
| asked__nall__ridge__none__T2 | 0.689 -> 0.613 | 0.143 | 0.220 -> 0.300 | 0.38 -> 0.19 | 0.05 -> 0.05 |
| asked__nall__ridge__none__T4 | 0.081 -> 0.077 | 0.054 | 0.220 -> 0.243 | 0.38 -> 0.33 | 0.05 -> 0.04 |
| asked__nall__ridge__none__Ttop1 | 1.478 -> 1.233 | 0.105 | 0.220 -> 0.279 | 0.38 -> 0.10 | 0.05 -> 0.03 |
| asked__nall__ridge__tokens__T0.25 | 8.206 -> 5.760 | 0.167 | 0.220 -> 0.324 | 0.38 -> 0.00 | 0.05 -> 0.04 |
| asked__nall__ridge__tokens__T0.5 | 7.692 -> 5.289 | 0.169 | 0.220 -> 0.326 | 0.38 -> 0.00 | 0.05 -> 0.04 |
| asked__nall__ridge__tokens__T1 | 5.886 -> 3.893 | 0.168 | 0.220 -> 0.326 | 0.38 -> 0.00 | 0.05 -> 0.05 |
| asked__nall__ridge__tokens__T2 | 0.784 -> 0.649 | 0.148 | 0.220 -> 0.301 | 0.38 -> 0.00 | 0.05 -> 0.06 |
| asked__nall__ridge__tokens__T4 | 0.107 -> 0.088 | 0.072 | 0.220 -> 0.253 | 0.38 -> 0.00 | 0.05 -> 0.06 |
| asked__nall__ridge__tokens__Ttop1 | 8.599 -> 6.147 | 0.166 | 0.220 -> 0.322 | 0.38 -> 0.00 | 0.05 -> 0.04 |
| asked__nall__ridge__top10__T1 | 7.161 -> 4.850 | 0.171 | 0.220 -> 0.326 | 0.38 -> 0.00 | 0.05 -> 0.04 |
| asked__nall__ridge__words__T1 | 5.991 -> 3.967 | 0.168 | 0.220 -> 0.326 | 0.38 -> 0.00 | 0.05 -> 0.04 |
| next_33__n16384__jppfree__none__T1 | 6.750 -> 2.341 | 0.433 | 0.058 -> 0.683 | 0.18 -> 0.28 | 0.16 -> 0.02 |
| next_33__n16384__jppprox100__none__T0.25 | 9.567 -> 2.653 | 0.047 | 0.058 -> 0.680 | 0.18 -> 0.29 | 0.16 -> 0.01 |
| next_33__n16384__jppprox100__none__T0.5 | 8.359 -> 2.867 | 0.045 | 0.058 -> 0.670 | 0.18 -> 0.29 | 0.16 -> 0.01 |
| next_33__n16384__jppprox100__none__T1 | 6.750 -> 2.838 | 0.043 | 0.058 -> 0.638 | 0.18 -> 0.30 | 0.16 -> 0.02 |
| next_33__n16384__jppprox100__none__T2 | 5.490 -> 2.673 | 0.041 | 0.058 -> 0.565 | 0.18 -> 0.31 | 0.16 -> 0.03 |
| next_33__n16384__jppprox100__none__T4 | 5.166 -> 2.718 | 0.040 | 0.058 -> 0.441 | 0.18 -> 0.29 | 0.16 -> 0.05 |
| next_33__n16384__jppprox100__none__Ttop1 | 11.158 -> 3.261 | 0.053 | 0.058 -> 0.676 | 0.18 -> 0.29 | 0.16 -> 0.01 |
| next_33__n16384__jppprox100__tokens__T0.25 | 9.148 -> 3.507 | 0.052 | 0.058 -> 0.688 | 0.18 -> 0.00 | 0.16 -> 0.01 |
| next_33__n16384__jppprox100__tokens__T0.5 | 8.124 -> 3.501 | 0.049 | 0.058 -> 0.676 | 0.18 -> 0.00 | 0.16 -> 0.02 |
| next_33__n16384__jppprox100__tokens__T1 | 6.637 -> 3.156 | 0.045 | 0.058 -> 0.641 | 0.18 -> 0.00 | 0.16 -> 0.03 |
| next_33__n16384__jppprox100__tokens__T2 | 5.480 -> 2.808 | 0.043 | 0.058 -> 0.566 | 0.18 -> 0.00 | 0.16 -> 0.06 |
| next_33__n16384__jppprox100__tokens__T4 | 5.189 -> 2.802 | 0.042 | 0.058 -> 0.433 | 0.18 -> 0.01 | 0.16 -> 0.07 |
| next_33__n16384__jppprox100__tokens__Ttop1 | 10.610 -> 4.188 | 0.061 | 0.058 -> 0.692 | 0.18 -> 0.00 | 0.16 -> 0.01 |
| next_33__n16384__jppprox100__top10__T1 | 8.680 -> 4.088 | 0.050 | 0.058 -> 0.673 | 0.18 -> 0.00 | 0.16 -> 0.02 |
| next_33__n16384__jppprox100__words__T1 | 6.737 -> 3.219 | 0.045 | 0.058 -> 0.645 | 0.18 -> 0.00 | 0.16 -> 0.02 |
| next_33__n16384__ridge__none__T1 | 3.548 -> 2.224 | 0.187 | 0.587 -> 0.675 | 0.58 -> 0.28 | 0.00 -> 0.01 |
| next_same__nall__jppfree__none__T1 | 7.035 -> 1.445 | 0.321 | 0.212 -> 0.805 | 0.19 -> 0.13 | 0.16 -> 0.02 |
| next_same__nall__jppfree__tokens__T1 | 6.776 -> 1.507 | 0.322 | 0.212 -> 0.811 | 0.19 -> 0.00 | 0.16 -> 0.02 |
| next_same__nall__jppfree__top10__T1 | 7.691 -> 1.832 | 0.313 | 0.212 -> 0.815 | 0.19 -> 0.00 | 0.16 -> 0.02 |
| next_same__nall__jppfree__words__T1 | 6.818 -> 1.531 | 0.323 | 0.212 -> 0.810 | 0.19 -> 0.00 | 0.16 -> 0.02 |
| next_same__nall__jppprox100__none__T0.25 | 8.686 -> 2.901 | 0.074 | 0.212 -> 0.704 | 0.19 -> 0.14 | 0.16 -> 0.05 |
| next_same__nall__jppprox100__none__T0.5 | 8.260 -> 2.706 | 0.072 | 0.212 -> 0.704 | 0.19 -> 0.14 | 0.16 -> 0.05 |
| next_same__nall__jppprox100__none__T1 | 7.035 -> 2.378 | 0.066 | 0.212 -> 0.694 | 0.19 -> 0.15 | 0.16 -> 0.04 |
| next_same__nall__jppprox100__none__T2 | 2.051 -> 0.949 | 0.034 | 0.212 -> 0.584 | 0.19 -> 0.23 | 0.16 -> 0.04 |
| next_same__nall__jppprox100__none__T4 | 0.190 -> 0.128 | 0.009 | 0.212 -> 0.413 | 0.19 -> 0.47 | 0.16 -> 0.05 |
| next_same__nall__jppprox100__none__Ttop1 | 9.045 -> 3.175 | 0.075 | 0.212 -> 0.702 | 0.19 -> 0.15 | 0.16 -> 0.06 |
| next_same__nall__jppprox100__tokens__T0.25 | 8.459 -> 3.059 | 0.075 | 0.212 -> 0.718 | 0.19 -> 0.00 | 0.16 -> 0.06 |
| next_same__nall__jppprox100__tokens__T0.5 | 8.023 -> 2.845 | 0.073 | 0.212 -> 0.717 | 0.19 -> 0.00 | 0.16 -> 0.06 |
| next_same__nall__jppprox100__tokens__T1 | 6.776 -> 2.467 | 0.067 | 0.212 -> 0.704 | 0.19 -> 0.00 | 0.16 -> 0.05 |
| next_same__nall__jppprox100__tokens__T2 | 1.966 -> 0.956 | 0.034 | 0.212 -> 0.586 | 0.19 -> 0.01 | 0.16 -> 0.05 |
| next_same__nall__jppprox100__tokens__T4 | 0.212 -> 0.147 | 0.010 | 0.212 -> 0.419 | 0.19 -> 0.17 | 0.16 -> 0.08 |
| next_same__nall__jppprox100__tokens__Ttop1 | 8.826 -> 3.342 | 0.077 | 0.212 -> 0.717 | 0.19 -> 0.01 | 0.16 -> 0.06 |
| next_same__nall__jppprox100__top10__T1 | 7.691 -> 2.820 | 0.071 | 0.212 -> 0.714 | 0.19 -> 0.00 | 0.16 -> 0.05 |
| next_same__nall__jppprox100__words__T1 | 6.818 -> 2.496 | 0.067 | 0.212 -> 0.705 | 0.19 -> 0.00 | 0.16 -> 0.05 |
| next_same__nall__jppprox1__none__T1 | 7.035 -> 1.470 | 0.295 | 0.212 -> 0.802 | 0.19 -> 0.13 | 0.16 -> 0.02 |
| next_same__nall__ridge__none__T1 | 2.047 -> 1.131 | 0.195 | 0.741 -> 0.837 | 0.28 -> 0.13 | 0.01 -> 0.01 |
