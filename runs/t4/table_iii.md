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
