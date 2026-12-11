# x1 Table 1, n = 256: one target per input (2B, held-out)

Estimator rows x target columns of the plan, one row per cell; trained maps = CE stage with constants unless the row says otherwise. Contrasts: asked minus next_end per estimator; experts minus single (next_end, asked); AJ++ experts minus A-lens; (extra) map next_end minus tuned lens; asked minus each label control.

Not scored yet: map next_end (CE) n256 (`x1_2b_map__next_end__n256__ce`)

Held-out items: 109 dev + 108 test = 217 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n256 | 16.8 / 7.6 | 14.3 / 4.1 | **15.6** / 5.8 | 4.3 / 1.2 | `x1_2b_map__next_same__n256__ce_f4_heldout` |
| J++ single next_end n256 | 47.5 / 20.1 | 31.7 / 16.6 | **39.6** / 18.4 | 15.7 / 5.7 | `x1_2b_jpp_single__next_end__n256_f4_heldout` |
| J++ experts next_end n256 | 43.4 / 26.4 | 41.2 / 19.6 | **42.3** / 23.0 | 17.5 / 8.2 | `x1_2b_jpp_experts__next_end__n256_f4_heldout` |
| A-lens = map asked (CE) n256 | 19.5 / 11.8 | 17.4 / 3.0 | **18.5** / 7.4 | 8.8 / 2.1 | `x1_2b_map__asked__n256__ce_f4_heldout` |
| AJ++ single asked n256 | 27.9 / 16.2 | 24.4 / 13.1 | **26.2** / 14.7 | 13.1 / 7.0 | `x1_2b_jpp_single__asked__n256_f4_heldout` |
| AJ++ experts asked n256 | 32.5 / 20.6 | 42.0 / 21.8 | **37.2** / 21.2 | 17.3 / 8.7 | `x1_2b_jpp_experts__asked__n256_f4_heldout` |
| control J++ single asked_nextword n256 | 35.9 / 20.1 | 32.8 / 15.8 | **34.4** / 18.0 | 15.8 / 8.1 | `x1_2b_jpp_single__asked_nextword__n256_f4_heldout` |
| control J++ experts asked_nextword n256 | 41.5 / 18.6 | 44.5 / 19.1 | **43.0** / 18.9 | 17.7 / 8.9 | `x1_2b_jpp_experts__asked_nextword__n256_f4_heldout` |
| control J++ single asked_reply n256 | 37.8 / 21.9 | 32.9 / 17.3 | **35.3** / 19.6 | 18.2 / 10.3 | `x1_2b_jpp_single__asked_reply__n256_f4_heldout` |
| control J++ experts asked_reply n256 | 42.4 / 29.4 | 40.4 / 23.2 | **41.4** / 26.3 | 22.5 / 13.4 | `x1_2b_jpp_experts__asked_reply__n256_f4_heldout` |
| map next_same ridge n256 | 17.1 / 4.8 | 13.0 / 3.4 | **15.0** / 4.1 | 4.0 / 0.8 | `x1_2b_map__next_same__n256__ridge_f4_heldout` |
| map next_same CE no constants n256 | 24.5 / 8.5 | 17.9 / 7.6 | **21.2** / 8.1 | 6.1 / 1.8 | `x1_2b_map__next_same__n256__ce__noconst_f4_heldout` |
| map asked ridge n256 | 19.2 / 4.2 | 11.6 / 2.7 | **15.4** / 3.5 | 6.7 / 1.4 | `x1_2b_map__asked__n256__ridge_f4_heldout` |
| map asked CE no constants n256 | 8.8 / 4.6 | 5.6 / 1.6 | **7.2** / 3.1 | 3.0 / 0.8 | `x1_2b_map__asked__n256__ce__noconst_f4_heldout` |
| logit lens | 27.5 / 10.2 | 16.0 / 5.4 | **21.7** / 7.8 | 5.5 / 1.7 | `x1_2b_ref_logit_f4_heldout` |
| J-lens (2B baseline file) | 42.9 / 23.1 | 32.4 / 13.2 | **37.7** / 18.2 | 14.0 / 5.1 | `x1_2b_ref_jlens_f4_heldout` |
| J++ (authors' recipe, 96 prompts) | 55.5 / 31.9 | 36.2 / 18.0 | **45.8** / 25.0 | 20.1 / 9.4 | `x1_2b_ref_jpp_f4_heldout` |
| A-lens 98k (w9) | 49.5 / 25.8 | 52.7 / 18.6 | **51.1** / 22.2 | 27.0 / 10.3 | `x1_2b_ref_alens98k_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n256 | 16.5 / 7.6 | 14.3 / 4.1 | **15.4** / 5.8 | 4.2 / 1.2 | `x1_2b_map__next_same__n256__ce_f1_heldout` |
| J++ single next_end n256 | 39.2 / 19.6 | 31.4 / 15.7 | **35.3** / 17.7 | 14.0 / 5.3 | `x1_2b_jpp_single__next_end__n256_f1_heldout` |
| J++ experts next_end n256 | 43.4 / 25.4 | 35.4 / 16.8 | **39.4** / 21.1 | 16.5 / 7.7 | `x1_2b_jpp_experts__next_end__n256_f1_heldout` |
| A-lens = map asked (CE) n256 | 19.5 / 9.3 | 17.4 / 3.0 | **18.5** / 6.2 | 8.6 / 1.9 | `x1_2b_map__asked__n256__ce_f1_heldout` |
| AJ++ single asked n256 | 27.6 / 15.1 | 21.1 / 11.8 | **24.4** / 13.4 | 12.2 / 6.6 | `x1_2b_jpp_single__asked__n256_f1_heldout` |
| AJ++ experts asked n256 | 32.2 / 20.1 | 41.5 / 21.3 | **36.8** / 20.7 | 16.7 / 8.5 | `x1_2b_jpp_experts__asked__n256_f1_heldout` |
| control J++ single asked_nextword n256 | 35.6 / 19.3 | 32.5 / 15.0 | **34.1** / 17.1 | 15.1 / 7.3 | `x1_2b_jpp_single__asked_nextword__n256_f1_heldout` |
| control J++ experts asked_nextword n256 | 40.9 / 17.5 | 42.5 / 19.1 | **41.7** / 18.3 | 16.9 / 8.5 | `x1_2b_jpp_experts__asked_nextword__n256_f1_heldout` |
| control J++ single asked_reply n256 | 37.5 / 21.6 | 32.0 / 16.8 | **34.7** / 19.2 | 17.5 / 9.9 | `x1_2b_jpp_single__asked_reply__n256_f1_heldout` |
| control J++ experts asked_reply n256 | 41.6 / 29.4 | 40.0 / 22.9 | **40.8** / 26.1 | 21.4 / 12.5 | `x1_2b_jpp_experts__asked_reply__n256_f1_heldout` |
| map next_same ridge n256 | 16.5 / 4.8 | 13.0 / 3.4 | **14.7** / 4.1 | 3.9 / 0.8 | `x1_2b_map__next_same__n256__ridge_f1_heldout` |
| map next_same CE no constants n256 | 24.5 / 8.5 | 17.6 / 7.6 | **21.1** / 8.1 | 6.0 / 1.8 | `x1_2b_map__next_same__n256__ce__noconst_f1_heldout` |
| map asked ridge n256 | 17.7 / 1.9 | 11.3 / 0.5 | **14.5** / 1.2 | 5.4 / 0.2 | `x1_2b_map__asked__n256__ridge_f1_heldout` |
| map asked CE no constants n256 | 8.8 / 4.6 | 5.3 / 0.5 | **7.0** / 2.5 | 2.8 / 0.7 | `x1_2b_map__asked__n256__ce__noconst_f1_heldout` |
| logit lens | 27.5 / 10.2 | 14.5 / 5.4 | **21.0** / 7.8 | 5.3 / 1.7 | `x1_2b_ref_logit_f1_heldout` |
| J-lens (2B baseline file) | 42.4 / 20.1 | 29.6 / 11.8 | **36.0** / 16.0 | 13.2 / 4.6 | `x1_2b_ref_jlens_f1_heldout` |
| J++ (authors' recipe, 96 prompts) | 52.5 / 29.4 | 31.5 / 17.7 | **42.0** / 23.6 | 18.7 / 8.8 | `x1_2b_ref_jpp_f1_heldout` |
| A-lens 98k (w9) | 49.2 / 25.8 | 52.7 / 18.6 | **51.0** / 22.2 | 26.8 / 10.2 | `x1_2b_ref_alens98k_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n256 | 16.5 / 7.6 | 13.5 / 4.1 | **15.0** / 5.8 | 4.1 / 1.2 | `x1_2b_map__next_same__n256__ce_f4_heldout` |
| J++ single next_end n256 | 36.7 / 17.8 | 28.9 / 11.7 | **32.8** / 14.8 | 11.7 / 3.6 | `x1_2b_jpp_single__next_end__n256_f4_heldout` |
| J++ experts next_end n256 | 42.2 / 15.7 | 30.3 / 16.0 | **36.2** / 15.9 | 14.8 / 6.1 | `x1_2b_jpp_experts__next_end__n256_f4_heldout` |
| A-lens = map asked (CE) n256 | 19.5 / 9.3 | 17.4 / 3.0 | **18.5** / 6.2 | 8.6 / 1.9 | `x1_2b_map__asked__n256__ce_f4_heldout` |
| AJ++ single asked n256 | 27.6 / 15.1 | 19.9 / 11.8 | **23.8** / 13.4 | 12.2 / 6.6 | `x1_2b_jpp_single__asked__n256_f4_heldout` |
| AJ++ experts asked n256 | 32.2 / 20.1 | 41.5 / 21.3 | **36.8** / 20.7 | 16.7 / 8.5 | `x1_2b_jpp_experts__asked__n256_f4_heldout` |
| control J++ single asked_nextword n256 | 35.6 / 19.3 | 32.5 / 15.0 | **34.1** / 17.1 | 15.1 / 7.3 | `x1_2b_jpp_single__asked_nextword__n256_f4_heldout` |
| control J++ experts asked_nextword n256 | 40.9 / 17.5 | 42.5 / 19.1 | **41.7** / 18.3 | 16.9 / 8.5 | `x1_2b_jpp_experts__asked_nextword__n256_f4_heldout` |
| control J++ single asked_reply n256 | 37.5 / 21.6 | 31.7 / 16.8 | **34.6** / 19.2 | 17.5 / 9.9 | `x1_2b_jpp_single__asked_reply__n256_f4_heldout` |
| control J++ experts asked_reply n256 | 41.6 / 29.4 | 40.0 / 22.9 | **40.8** / 26.1 | 21.4 / 12.5 | `x1_2b_jpp_experts__asked_reply__n256_f4_heldout` |
| map next_same ridge n256 | 14.3 / 3.8 | 10.2 / 3.4 | **12.3** / 3.6 | 3.3 / 0.7 | `x1_2b_map__next_same__n256__ridge_f4_heldout` |
| map next_same CE no constants n256 | 24.5 / 8.5 | 17.6 / 7.6 | **21.1** / 8.1 | 5.8 / 1.8 | `x1_2b_map__next_same__n256__ce__noconst_f4_heldout` |
| map asked ridge n256 | 17.1 / 1.9 | 7.8 / 0.5 | **12.5** / 1.2 | 4.9 / 0.2 | `x1_2b_map__asked__n256__ridge_f4_heldout` |
| map asked CE no constants n256 | 8.8 / 4.6 | 5.3 / 0.5 | **7.0** / 2.5 | 2.8 / 0.7 | `x1_2b_map__asked__n256__ce__noconst_f4_heldout` |
| logit lens | 27.5 / 10.2 | 14.5 / 5.4 | **21.0** / 7.8 | 5.1 / 1.6 | `x1_2b_ref_logit_f4_heldout` |
| J-lens (2B baseline file) | 41.1 / 19.6 | 28.6 / 10.9 | **34.8** / 15.2 | 11.0 / 4.0 | `x1_2b_ref_jlens_f4_heldout` |
| J++ (authors' recipe, 96 prompts) | 39.1 / 26.5 | 24.2 / 15.9 | **31.7** / 21.2 | 16.1 / 7.9 | `x1_2b_ref_jpp_f4_heldout` |
| A-lens 98k (w9) | 49.2 / 25.8 | 52.7 / 18.6 | **51.0** / 22.2 | 26.8 / 10.2 | `x1_2b_ref_alens98k_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L3 | L6 | L9 | L12 | L15 | L18 | L21 |
|---|---|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n256 | 2.2 | 1.7 | 0.9 | 1.1 | 3.9 | 11.3 | 8.7 |
| J++ single next_end n256 | 13.6 | 12.6 | 8.0 | 10.5 | 21.5 | 23.2 | 20.6 |
| J++ experts next_end n256 | 13.4 | 16.2 | 14.2 | 11.3 | 21.7 | 27.0 | 18.8 |
| A-lens = map asked (CE) n256 | 4.3 | 7.4 | 7.5 | 5.2 | 12.0 | 15.2 | 10.0 |
| AJ++ single asked n256 | 14.5 | 16.4 | 14.7 | 14.6 | 13.1 | 17.3 | 1.2 |
| AJ++ experts asked n256 | 14.8 | 16.7 | 16.3 | 16.4 | 14.5 | 20.5 | 22.0 |
| control J++ single asked_nextword n256 | 15.1 | 17.7 | 16.6 | 16.1 | 13.3 | 21.3 | 10.4 |
| control J++ experts asked_nextword n256 | 15.9 | 17.0 | 14.9 | 16.1 | 22.0 | 27.2 | 10.6 |
| control J++ single asked_reply n256 | 17.4 | 17.4 | 16.5 | 18.9 | 17.5 | 21.2 | 18.4 |
| control J++ experts asked_reply n256 | 18.7 | 18.4 | 19.8 | 21.7 | 28.2 | 27.7 | 22.7 |
| map next_same ridge n256 | 1.7 | 1.7 | 0.6 | 0.9 | 3.4 | 10.4 | 9.2 |
| map next_same CE no constants n256 | 4.3 | 4.7 | 1.6 | 2.8 | 4.5 | 14.8 | 10.4 |
| map asked ridge n256 | 5.5 | 5.0 | 4.1 | 5.4 | 9.5 | 8.5 | 8.6 |
| map asked CE no constants n256 | 2.3 | 2.6 | 0.8 | 3.1 | 3.9 | 4.5 | 3.6 |
| logit lens | 6.2 | 3.4 | 1.0 | 0.5 | 2.2 | 12.0 | 13.0 |
| J-lens (2B baseline file) | 6.3 | 8.9 | 5.5 | 10.6 | 18.3 | 26.5 | 22.1 |
| J++ (authors' recipe, 96 prompts) | 15.2 | 15.8 | 15.8 | 16.3 | 24.7 | 29.0 | 23.8 |
| A-lens 98k (w9) | 15.9 | 21.3 | 19.8 | 19.3 | 35.5 | 39.0 | 37.9 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n256 | 0.0 | 15.6 | 41.4 | 0.0 | 20.8 |
| J++ single next_end n256 | 0.0 | 59.4 | 44.3 | 10.0 | 84.4 |
| J++ experts next_end n256 | 1.2 | 71.9 | 46.4 | 0.0 | 92.2 |
| A-lens = map asked (CE) n256 | 6.1 | 12.5 | 18.8 | 20.0 | 35.1 |
| AJ++ single asked n256 | 8.5 | 21.9 | 18.8 | 0.0 | 81.8 |
| AJ++ experts asked n256 | 7.3 | 43.8 | 37.8 | 0.0 | 97.4 |
| control J++ single asked_nextword n256 | 7.3 | 50.0 | 28.9 | 0.0 | 85.7 |
| control J++ experts asked_nextword n256 | 8.5 | 68.8 | 35.7 | 10.0 | 92.2 |
| control J++ single asked_reply n256 | 1.2 | 43.8 | 34.4 | 0.0 | 97.4 |
| control J++ experts asked_reply n256 | 2.4 | 56.2 | 49.7 | 0.0 | 98.7 |
| map next_same ridge n256 | 0.0 | 15.6 | 41.4 | 0.0 | 18.2 |
| map next_same CE no constants n256 | 0.0 | 21.9 | 41.4 | 0.0 | 42.9 |
| map asked ridge n256 | 4.9 | 18.8 | 19.5 | 0.0 | 33.8 |
| map asked CE no constants n256 | 2.4 | 6.2 | 7.8 | 0.0 | 19.5 |
| logit lens | 0.0 | 46.9 | 21.6 | 0.0 | 40.3 |
| J-lens (2B baseline file) | 2.4 | 71.9 | 42.7 | 0.0 | 71.4 |
| J++ (authors' recipe, 96 prompts) | 8.5 | 68.8 | 54.9 | 10.0 | 87.0 |
| A-lens 98k (w9) | 24.4 | 84.4 | 66.7 | 10.0 | 70.1 |

## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| AJ++ single asked n256 - J++ single next_end n256 | full top-10 | -13.4 [-21.4, -5.9] | -7.3 [-16.5, +2.0] |
| AJ++ experts asked n256 - J++ experts next_end n256 | full top-10 | -5.1 [-11.3, +1.4] | +0.8 [-8.7, +10.2] |
| J++ experts next_end n256 - J++ single next_end n256 | full top-10 | +2.7 [-4.2, +8.9] | +9.5 [+2.6, +17.1] |
| AJ++ experts asked n256 - AJ++ single asked n256 | full top-10 | +11.1 [+5.0, +17.0] | +17.5 [+10.0, +25.3] |
| AJ++ experts asked n256 - A-lens = map asked (CE) n256 | full top-10 | +18.8 [+10.3, +26.7] | +24.6 [+12.6, +35.7] |
| AJ++ single asked n256 - control J++ single asked_nextword n256 | full top-10 | -8.2 [-12.9, -3.8] | -8.4 [-15.0, -2.3] |
| AJ++ experts asked n256 - control J++ experts asked_nextword n256 | full top-10 | -5.8 [-13.0, +0.8] | -2.6 [-13.4, +7.1] |
| AJ++ single asked n256 - control J++ single asked_reply n256 | full top-10 | -9.2 [-14.7, -3.5] | -8.5 [-17.4, +0.5] |
| AJ++ experts asked n256 - control J++ experts asked_reply n256 | full top-10 | -4.2 [-9.5, +0.9] | +1.6 [-3.4, +7.8] |
| AJ++ single asked n256 - J++ single next_end n256 | full top-1 | -3.7 [-8.6, +1.4] | -3.4 [-7.4, +0.4] |
| AJ++ experts asked n256 - J++ experts next_end n256 | full top-1 | -1.8 [-7.8, +4.1] | +2.2 [-3.9, +7.2] |
| J++ experts next_end n256 - J++ single next_end n256 | full top-1 | +4.7 [+0.9, +9.1] | +3.0 [-2.1, +9.2] |
| AJ++ experts asked n256 - AJ++ single asked n256 | full top-1 | +6.5 [+4.0, +9.2] | +8.7 [+5.1, +12.9] |
| AJ++ experts asked n256 - A-lens = map asked (CE) n256 | full top-1 | +13.8 [+9.7, +17.5] | +18.8 [+14.8, +22.8] |
| AJ++ single asked n256 - control J++ single asked_nextword n256 | full top-1 | -3.3 [-5.2, -1.4] | -2.7 [-5.2, -0.2] |
| AJ++ experts asked n256 - control J++ experts asked_nextword n256 | full top-1 | +2.4 [-1.9, +6.7] | +2.7 [-3.2, +7.6] |
| AJ++ single asked n256 - control J++ single asked_reply n256 | full top-1 | -5.0 [-7.2, -2.8] | -4.2 [-7.0, -1.5] |
| AJ++ experts asked n256 - control J++ experts asked_reply n256 | full top-1 | -5.1 [-8.7, -2.0] | -1.4 [-4.2, +1.9] |
| AJ++ single asked n256 - J++ single next_end n256 | bench top-10 | -10.9 [-16.6, -5.4] | -10.3 [-17.9, -3.4] |
| AJ++ experts asked n256 - J++ experts next_end n256 | bench top-10 | -2.6 [-10.0, +5.2] | +6.1 [-5.9, +17.0] |
| J++ experts next_end n256 - J++ single next_end n256 | bench top-10 | +4.1 [+1.4, +7.5] | +4.0 [-0.6, +9.8] |
| AJ++ experts asked n256 - AJ++ single asked n256 | bench top-10 | +12.5 [+6.2, +18.7] | +20.4 [+12.6, +27.9] |
| AJ++ experts asked n256 - A-lens = map asked (CE) n256 | bench top-10 | +18.4 [+9.9, +26.3] | +24.1 [+12.2, +35.3] |
| AJ++ single asked n256 - control J++ single asked_nextword n256 | bench top-10 | -9.7 [-14.6, -5.0] | -11.4 [-18.1, -4.8] |
| AJ++ experts asked n256 - control J++ experts asked_nextword n256 | bench top-10 | -4.8 [-11.9, +1.7] | -1.0 [-11.7, +8.5] |
| AJ++ single asked n256 - control J++ single asked_reply n256 | bench top-10 | -10.3 [-15.3, -5.8] | -10.8 [-17.8, -4.6] |
| AJ++ experts asked n256 - control J++ experts asked_reply n256 | bench top-10 | -4.0 [-9.2, +1.2] | +1.5 [-3.3, +7.5] |
| AJ++ single asked n256 - J++ single next_end n256 | none top-10 | -9.1 [-14.7, -3.6] | -9.0 [-16.6, -2.2] |
| AJ++ experts asked n256 - J++ experts next_end n256 | none top-10 | +0.6 [-7.5, +8.9] | +11.2 [-1.3, +22.4] |
| J++ experts next_end n256 - J++ single next_end n256 | none top-10 | +3.4 [+1.1, +5.8] | +1.4 [-1.6, +4.4] |
| AJ++ experts asked n256 - AJ++ single asked n256 | none top-10 | +13.1 [+6.5, +19.6] | +21.6 [+13.5, +29.2] |
| AJ++ experts asked n256 - A-lens = map asked (CE) n256 | none top-10 | +18.4 [+9.9, +26.3] | +24.1 [+12.2, +35.3] |
| AJ++ single asked n256 - control J++ single asked_nextword n256 | none top-10 | -10.3 [-15.4, -5.4] | -12.6 [-19.8, -5.2] |
| AJ++ experts asked n256 - control J++ experts asked_nextword n256 | none top-10 | -4.8 [-11.9, +1.7] | -1.0 [-11.7, +8.5] |
| AJ++ single asked n256 - control J++ single asked_reply n256 | none top-10 | -10.8 [-16.0, -5.9] | -11.8 [-19.3, -4.8] |
| AJ++ experts asked n256 - control J++ experts asked_reply n256 | none top-10 | -4.0 [-9.2, +1.2] | +1.5 [-3.3, +7.5] |

