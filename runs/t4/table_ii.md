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
