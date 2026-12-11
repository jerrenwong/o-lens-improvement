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
| A_tokens_T1 | 61.6 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 36.1 / 12.0 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f4_heldout` |
| S_none_T1 | 39.0 / 19.1 | 39.8 / 14.1 | **39.3** / 16.6 | 13.2 / 4.2 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f4_heldout` |
| S_tokens_T1 | 38.4 / 19.6 | 39.8 / 12.5 | **39.0** / 16.1 | 13.3 / 3.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f4_heldout` |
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
| A_tokens_T1 | 61.5 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 35.4 / 11.9 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f1_heldout` |
| S_none_T1 | 38.0 / 18.6 | 39.6 / 13.5 | **38.8** / 16.1 | 12.6 / 4.1 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f1_heldout` |
| S_tokens_T1 | 37.6 / 19.6 | 39.8 / 12.0 | **38.6** / 15.9 | 12.7 / 3.9 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f1_heldout` |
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
| A_tokens_T1 | 61.5 / 34.5 | 59.6 / 33.3 | **60.6** / 33.9 | 35.4 / 11.9 | `t4_9b_t4__asked__nall__ridge__tokens__T1_f4_heldout` |
| S_none_T1 | 34.3 / 14.5 | 33.3 / 9.0 | **33.8** / 11.8 | 9.8 / 2.3 | `t4_9b_t4__next_same__nall__jppprox100__none__T1_f4_heldout` |
| S_tokens_T1 | 37.1 / 18.6 | 39.8 / 10.9 | **38.4** / 14.8 | 12.3 / 3.6 | `t4_9b_t4__next_same__nall__jppprox100__tokens__T1_f4_heldout` |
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
| A_tokens_T1 | 21.5 | 28.3 | 26.6 | 28.4 | 46.1 | 49.6 | 51.8 |
| S_none_T1 | 10.0 | 12.9 | 11.8 | 8.0 | 13.2 | 20.5 | 16.3 |
| S_tokens_T1 | 10.5 | 12.8 | 11.3 | 8.2 | 13.0 | 20.2 | 17.0 |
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
| A_tokens_T1 | 35.4 | 94.4 | 76.7 | 26.6 | 70.1 |
| S_none_T1 | 1.2 | 64.8 | 45.8 | 3.1 | 81.8 |
| S_tokens_T1 | 1.2 | 61.1 | 47.9 | 3.1 | 81.8 |
| A_T1ridge_all | 22.0 | 87.0 | 69.9 | 18.8 | 68.8 |
| A_T1recipe_all | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| Jpp_released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| logit | 1.2 | 79.6 | 39.7 | 1.6 | 45.5 |
