# x1 Table 1, n = 128: one target per input (2B, held-out)

Estimator rows x target columns of the plan, one row per cell; trained maps = CE stage with constants unless the row says otherwise. Contrasts: asked minus next_end per estimator; experts minus single (next_end, asked); AJ++ experts minus A-lens; (extra) map next_end minus tuned lens; asked minus each label control.

Not scored yet: map next_end (CE) n128 (`x1_2b_map__next_end__n128__ce`)

Held-out items: 109 dev + 108 test = 217 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 13.3 / 7.1 | 10.4 / 5.6 | **11.9** / 6.4 | 3.1 / 1.2 | `x1_2b_map__next_same__n128__ce_f4_heldout` |
| J++ single next_end n128 | 47.0 / 20.7 | 32.8 / 17.6 | **39.9** / 19.1 | 15.9 / 6.0 | `x1_2b_jpp_single__next_end__n128_f4_heldout` |
| J++ experts next_end n128 | 54.3 / 25.4 | 30.1 / 19.8 | **42.2** / 22.6 | 17.6 / 8.8 | `x1_2b_jpp_experts__next_end__n128_f4_heldout` |
| A-lens = map asked (CE) n128 | 8.1 / 1.9 | 5.8 / 2.1 | **7.0** / 2.0 | 3.2 / 0.7 | `x1_2b_map__asked__n128__ce_f4_heldout` |
| AJ++ single asked n128 | 27.6 / 15.4 | 22.2 / 12.6 | **24.9** / 14.0 | 12.6 / 6.8 | `x1_2b_jpp_single__asked__n128_f4_heldout` |
| AJ++ experts asked n128 | 37.4 / 23.0 | 39.2 / 20.8 | **38.3** / 21.9 | 18.0 / 8.6 | `x1_2b_jpp_experts__asked__n128_f4_heldout` |
| control J++ single asked_nextword n128 | 36.6 / 19.6 | 35.3 / 15.8 | **36.0** / 17.7 | 15.7 / 7.9 | `x1_2b_jpp_single__asked_nextword__n128_f4_heldout` |
| control J++ experts asked_nextword n128 | 41.6 / 20.6 | 41.3 / 21.0 | **41.5** / 20.8 | 18.0 / 9.1 | `x1_2b_jpp_experts__asked_nextword__n128_f4_heldout` |
| control J++ single asked_reply n128 | 37.8 / 21.9 | 32.6 / 16.3 | **35.2** / 19.1 | 17.8 / 10.1 | `x1_2b_jpp_single__asked_reply__n128_f4_heldout` |
| control J++ experts asked_reply n128 | 42.6 / 32.7 | 40.6 / 24.8 | **41.6** / 28.8 | 22.4 / 13.7 | `x1_2b_jpp_experts__asked_reply__n128_f4_heldout` |
| map next_same ridge n128 | 12.8 / 6.6 | 10.3 / 4.4 | **11.6** / 5.5 | 3.0 / 1.0 | `x1_2b_map__next_same__n128__ridge_f4_heldout` |
| map next_same CE no constants n128 | 22.8 / 8.4 | 16.5 / 6.8 | **19.7** / 7.6 | 5.5 / 1.6 | `x1_2b_map__next_same__n128__ce__noconst_f4_heldout` |
| map asked ridge n128 | 7.3 / 1.0 | 7.4 / 2.1 | **7.4** / 1.6 | 3.5 / 0.6 | `x1_2b_map__asked__n128__ridge_f4_heldout` |
| map asked CE no constants n128 | 6.7 / 1.0 | 4.5 / 1.6 | **5.6** / 1.3 | 1.7 / 0.3 | `x1_2b_map__asked__n128__ce__noconst_f4_heldout` |
| logit lens | 27.5 / 10.2 | 16.0 / 5.4 | **21.7** / 7.8 | 5.5 / 1.7 | `x1_2b_ref_logit_f4_heldout` |
| J-lens (2B baseline file) | 42.9 / 23.1 | 32.4 / 13.2 | **37.7** / 18.2 | 14.0 / 5.1 | `x1_2b_ref_jlens_f4_heldout` |
| J++ (authors' recipe, 96 prompts) | 55.5 / 31.9 | 36.2 / 18.0 | **45.8** / 25.0 | 20.1 / 9.4 | `x1_2b_ref_jpp_f4_heldout` |
| A-lens 98k (w9) | 49.5 / 25.8 | 52.7 / 18.6 | **51.1** / 22.2 | 27.0 / 10.3 | `x1_2b_ref_alens98k_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 13.3 / 7.1 | 9.6 / 5.6 | **11.4** / 6.4 | 3.0 / 1.2 | `x1_2b_map__next_same__n128__ce_f1_heldout` |
| J++ single next_end n128 | 38.7 / 20.1 | 31.9 / 16.8 | **35.3** / 18.5 | 14.8 / 5.7 | `x1_2b_jpp_single__next_end__n128_f1_heldout` |
| J++ experts next_end n128 | 53.4 / 24.6 | 29.7 / 19.5 | **41.6** / 22.0 | 16.5 / 8.5 | `x1_2b_jpp_experts__next_end__n128_f1_heldout` |
| A-lens = map asked (CE) n128 | 7.8 / 1.9 | 5.2 / 1.6 | **6.5** / 1.7 | 3.1 / 0.6 | `x1_2b_map__asked__n128__ce_f1_heldout` |
| AJ++ single asked n128 | 25.1 / 14.9 | 19.4 / 11.3 | **22.3** / 13.1 | 11.7 / 6.5 | `x1_2b_jpp_single__asked__n128_f1_heldout` |
| AJ++ experts asked n128 | 36.6 / 23.0 | 38.9 / 20.8 | **37.8** / 21.9 | 17.4 / 8.2 | `x1_2b_jpp_experts__asked__n128_f1_heldout` |
| control J++ single asked_nextword n128 | 35.9 / 18.8 | 32.5 / 15.0 | **34.2** / 16.9 | 15.1 / 7.2 | `x1_2b_jpp_single__asked_nextword__n128_f1_heldout` |
| control J++ experts asked_nextword n128 | 40.3 / 18.1 | 41.0 / 21.0 | **40.7** / 19.6 | 17.3 / 8.5 | `x1_2b_jpp_experts__asked_nextword__n128_f1_heldout` |
| control J++ single asked_reply n128 | 37.8 / 21.6 | 32.0 / 16.0 | **34.9** / 18.8 | 17.0 / 9.8 | `x1_2b_jpp_single__asked_reply__n128_f1_heldout` |
| control J++ experts asked_reply n128 | 41.9 / 29.9 | 39.6 / 24.8 | **40.8** / 27.3 | 21.7 / 12.7 | `x1_2b_jpp_experts__asked_reply__n128_f1_heldout` |
| map next_same ridge n128 | 12.8 / 6.6 | 9.2 / 4.4 | **11.0** / 5.5 | 2.9 / 1.0 | `x1_2b_map__next_same__n128__ridge_f1_heldout` |
| map next_same CE no constants n128 | 22.3 / 8.4 | 15.9 / 6.8 | **19.1** / 7.6 | 5.3 / 1.6 | `x1_2b_map__next_same__n128__ce__noconst_f1_heldout` |
| map asked ridge n128 | 6.5 / 0.5 | 6.3 / 0.0 | **6.4** / 0.3 | 2.8 / 0.0 | `x1_2b_map__asked__n128__ridge_f1_heldout` |
| map asked CE no constants n128 | 3.7 / 1.0 | 4.5 / 1.6 | **4.1** / 1.3 | 1.4 / 0.3 | `x1_2b_map__asked__n128__ce__noconst_f1_heldout` |
| logit lens | 27.5 / 10.2 | 14.5 / 5.4 | **21.0** / 7.8 | 5.3 / 1.7 | `x1_2b_ref_logit_f1_heldout` |
| J-lens (2B baseline file) | 42.4 / 20.1 | 29.6 / 11.8 | **36.0** / 16.0 | 13.2 / 4.6 | `x1_2b_ref_jlens_f1_heldout` |
| J++ (authors' recipe, 96 prompts) | 52.5 / 29.4 | 31.5 / 17.7 | **42.0** / 23.6 | 18.7 / 8.8 | `x1_2b_ref_jpp_f1_heldout` |
| A-lens 98k (w9) | 49.2 / 25.8 | 52.7 / 18.6 | **51.0** / 22.2 | 26.8 / 10.2 | `x1_2b_ref_alens98k_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 12.4 / 7.1 | 8.8 / 5.6 | **10.6** / 6.4 | 2.9 / 1.2 | `x1_2b_map__next_same__n128__ce_f4_heldout` |
| J++ single next_end n128 | 36.2 / 17.8 | 28.9 / 12.3 | **32.6** / 15.0 | 12.1 / 3.7 | `x1_2b_jpp_single__next_end__n128_f4_heldout` |
| J++ experts next_end n128 | 49.1 / 22.7 | 28.3 / 18.7 | **38.7** / 20.7 | 15.5 / 7.6 | `x1_2b_jpp_experts__next_end__n128_f4_heldout` |
| A-lens = map asked (CE) n128 | 7.8 / 1.9 | 4.7 / 1.6 | **6.3** / 1.7 | 3.0 / 0.6 | `x1_2b_map__asked__n128__ce_f4_heldout` |
| AJ++ single asked n128 | 24.8 / 14.9 | 19.4 / 11.3 | **22.1** / 13.1 | 11.7 / 6.5 | `x1_2b_jpp_single__asked__n128_f4_heldout` |
| AJ++ experts asked n128 | 36.6 / 23.0 | 38.6 / 20.8 | **37.6** / 21.9 | 17.4 / 8.2 | `x1_2b_jpp_experts__asked__n128_f4_heldout` |
| control J++ single asked_nextword n128 | 35.9 / 18.8 | 32.5 / 15.0 | **34.2** / 16.9 | 15.1 / 7.2 | `x1_2b_jpp_single__asked_nextword__n128_f4_heldout` |
| control J++ experts asked_nextword n128 | 40.0 / 18.1 | 41.0 / 21.0 | **40.5** / 19.6 | 17.3 / 8.5 | `x1_2b_jpp_experts__asked_nextword__n128_f4_heldout` |
| control J++ single asked_reply n128 | 37.8 / 21.6 | 31.7 / 16.0 | **34.7** / 18.8 | 17.0 / 9.8 | `x1_2b_jpp_single__asked_reply__n128_f4_heldout` |
| control J++ experts asked_reply n128 | 41.9 / 29.9 | 39.6 / 22.3 | **40.8** / 26.1 | 21.5 / 12.6 | `x1_2b_jpp_experts__asked_reply__n128_f4_heldout` |
| map next_same ridge n128 | 10.4 / 6.0 | 8.1 / 3.9 | **9.3** / 4.9 | 2.6 / 0.9 | `x1_2b_map__next_same__n128__ridge_f4_heldout` |
| map next_same CE no constants n128 | 21.8 / 7.9 | 14.5 / 6.8 | **18.2** / 7.3 | 5.2 / 1.5 | `x1_2b_map__next_same__n128__ce__noconst_f4_heldout` |
| map asked ridge n128 | 6.0 / 0.5 | 2.9 / 0.0 | **4.5** / 0.3 | 2.3 / 0.0 | `x1_2b_map__asked__n128__ridge_f4_heldout` |
| map asked CE no constants n128 | 3.7 / 1.0 | 4.5 / 1.6 | **4.1** / 1.3 | 1.4 / 0.3 | `x1_2b_map__asked__n128__ce__noconst_f4_heldout` |
| logit lens | 27.5 / 10.2 | 14.5 / 5.4 | **21.0** / 7.8 | 5.1 / 1.6 | `x1_2b_ref_logit_f4_heldout` |
| J-lens (2B baseline file) | 41.1 / 19.6 | 28.6 / 10.9 | **34.8** / 15.2 | 11.0 / 4.0 | `x1_2b_ref_jlens_f4_heldout` |
| J++ (authors' recipe, 96 prompts) | 39.1 / 26.5 | 24.2 / 15.9 | **31.7** / 21.2 | 16.1 / 7.9 | `x1_2b_ref_jpp_f4_heldout` |
| A-lens 98k (w9) | 49.2 / 25.8 | 52.7 / 18.6 | **51.0** / 22.2 | 26.8 / 10.2 | `x1_2b_ref_alens98k_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L3 | L6 | L9 | L12 | L15 | L18 | L21 |
|---|---|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 1.4 | 0.9 | 0.6 | 0.9 | 2.5 | 7.6 | 7.9 |
| J++ single next_end n128 | 13.4 | 13.0 | 8.0 | 10.7 | 22.2 | 23.2 | 20.6 |
| J++ experts next_end n128 | 12.6 | 16.0 | 12.4 | 13.7 | 18.2 | 29.4 | 20.9 |
| A-lens = map asked (CE) n128 | 2.9 | 3.2 | 3.2 | 2.8 | 3.1 | 3.9 | 3.7 |
| AJ++ single asked n128 | 14.5 | 16.3 | 14.1 | 14.6 | 11.2 | 17.2 | 0.5 |
| AJ++ experts asked n128 | 14.0 | 16.4 | 18.7 | 16.0 | 15.3 | 26.9 | 18.5 |
| control J++ single asked_nextword n128 | 15.1 | 17.3 | 16.4 | 15.5 | 13.5 | 20.3 | 11.6 |
| control J++ experts asked_nextword n128 | 18.3 | 17.1 | 16.5 | 16.0 | 21.8 | 22.7 | 13.5 |
| control J++ single asked_reply n128 | 17.1 | 17.7 | 16.3 | 18.9 | 17.3 | 20.4 | 17.0 |
| control J++ experts asked_reply n128 | 19.5 | 17.8 | 19.5 | 20.5 | 27.8 | 28.9 | 23.0 |
| map next_same ridge n128 | 0.9 | 0.9 | 0.9 | 0.9 | 2.3 | 7.5 | 7.6 |
| map next_same CE no constants n128 | 2.9 | 4.4 | 1.9 | 3.3 | 4.2 | 12.0 | 10.0 |
| map asked ridge n128 | 3.1 | 3.2 | 3.3 | 2.8 | 3.1 | 4.1 | 4.7 |
| map asked CE no constants n128 | 1.6 | 1.6 | 1.0 | 1.8 | 3.3 | 1.0 | 1.2 |
| logit lens | 6.2 | 3.4 | 1.0 | 0.5 | 2.2 | 12.0 | 13.0 |
| J-lens (2B baseline file) | 6.3 | 8.9 | 5.5 | 10.6 | 18.3 | 26.5 | 22.1 |
| J++ (authors' recipe, 96 prompts) | 15.2 | 15.8 | 15.8 | 16.3 | 24.7 | 29.0 | 23.8 |
| A-lens 98k (w9) | 15.9 | 21.3 | 19.8 | 19.3 | 35.5 | 39.0 | 37.9 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 0.0 | 9.4 | 31.8 | 0.0 | 18.2 |
| J++ single next_end n128 | 0.0 | 59.4 | 44.3 | 10.0 | 85.7 |
| J++ experts next_end n128 | 6.1 | 59.4 | 48.7 | 10.0 | 87.0 |
| A-lens = map asked (CE) n128 | 1.2 | 0.0 | 10.2 | 0.0 | 23.4 |
| AJ++ single asked n128 | 7.3 | 18.8 | 18.0 | 0.0 | 80.5 |
| AJ++ experts asked n128 | 3.7 | 56.2 | 37.0 | 0.0 | 94.8 |
| control J++ single asked_nextword n128 | 7.3 | 56.2 | 30.5 | 0.0 | 85.7 |
| control J++ experts asked_nextword n128 | 9.8 | 62.5 | 40.4 | 0.0 | 94.8 |
| control J++ single asked_reply n128 | 1.2 | 43.8 | 33.6 | 0.0 | 97.4 |
| control J++ experts asked_reply n128 | 1.2 | 56.2 | 50.5 | 0.0 | 100.0 |
| map next_same ridge n128 | 0.0 | 9.4 | 32.8 | 0.0 | 15.6 |
| map next_same CE no constants n128 | 0.0 | 21.9 | 41.4 | 0.0 | 35.1 |
| map asked ridge n128 | 1.2 | 6.2 | 8.6 | 0.0 | 20.8 |
| map asked CE no constants n128 | 1.2 | 6.2 | 2.3 | 0.0 | 18.2 |
| logit lens | 0.0 | 46.9 | 21.6 | 0.0 | 40.3 |
| J-lens (2B baseline file) | 2.4 | 71.9 | 42.7 | 0.0 | 71.4 |
| J++ (authors' recipe, 96 prompts) | 8.5 | 68.8 | 54.9 | 10.0 | 87.0 |
| A-lens 98k (w9) | 24.4 | 84.4 | 66.7 | 10.0 | 70.1 |

## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| AJ++ single asked n128 - J++ single next_end n128 | full top-10 | -15.0 [-22.8, -7.4] | -10.6 [-19.9, -0.9] |
| AJ++ experts asked n128 - J++ experts next_end n128 | full top-10 | -3.9 [-12.7, +4.8] | +9.1 [-1.8, +18.5] |
| J++ experts next_end n128 - J++ single next_end n128 | full top-10 | +2.4 [-1.8, +6.4] | -2.6 [-8.6, +2.2] |
| AJ++ experts asked n128 - AJ++ single asked n128 | full top-10 | +13.4 [+7.1, +19.6] | +17.0 [+6.2, +26.6] |
| AJ++ experts asked n128 - A-lens = map asked (CE) n128 | full top-10 | +31.4 [+25.6, +37.1] | +33.4 [+25.7, +41.1] |
| AJ++ single asked n128 - control J++ single asked_nextword n128 | full top-10 | -11.0 [-16.3, -6.0] | -13.1 [-20.2, -5.8] |
| AJ++ experts asked n128 - control J++ experts asked_nextword n128 | full top-10 | -3.1 [-7.0, +0.1] | -2.1 [-6.2, +1.7] |
| AJ++ single asked n128 - control J++ single asked_reply n128 | full top-10 | -10.3 [-16.1, -4.5] | -10.4 [-19.6, -0.9] |
| AJ++ experts asked n128 - control J++ experts asked_reply n128 | full top-10 | -3.3 [-7.4, +0.9] | -1.4 [-6.8, +4.9] |
| AJ++ single asked n128 - J++ single next_end n128 | full top-1 | -5.1 [-10.0, -0.0] | -5.0 [-9.0, -1.4] |
| AJ++ experts asked n128 - J++ experts next_end n128 | full top-1 | -0.7 [-6.2, +4.8] | +1.0 [-1.9, +4.0] |
| J++ experts next_end n128 - J++ single next_end n128 | full top-1 | +3.5 [+1.2, +5.7] | +2.2 [-1.2, +5.7] |
| AJ++ experts asked n128 - AJ++ single asked n128 | full top-1 | +7.9 [+4.7, +11.5] | +8.2 [+4.6, +12.2] |
| AJ++ experts asked n128 - A-lens = map asked (CE) n128 | full top-1 | +19.9 [+16.0, +24.2] | +18.7 [+14.9, +22.7] |
| AJ++ single asked n128 - control J++ single asked_nextword n128 | full top-1 | -3.7 [-5.6, -1.9] | -3.2 [-5.6, -1.0] |
| AJ++ experts asked n128 - control J++ experts asked_nextword n128 | full top-1 | +1.1 [-3.6, +5.6] | -0.2 [-7.2, +5.8] |
| AJ++ single asked n128 - control J++ single asked_reply n128 | full top-1 | -5.1 [-7.3, -2.9] | -3.7 [-6.4, -1.1] |
| AJ++ experts asked n128 - control J++ experts asked_reply n128 | full top-1 | -6.9 [-11.2, -3.0] | -4.0 [-10.4, +1.2] |
| AJ++ single asked n128 - J++ single next_end n128 | bench top-10 | -13.1 [-18.5, -7.3] | -12.5 [-19.8, -5.6] |
| AJ++ experts asked n128 - J++ experts next_end n128 | bench top-10 | -3.8 [-12.6, +5.0] | +9.2 [-1.9, +18.8] |
| J++ experts next_end n128 - J++ single next_end n128 | bench top-10 | +6.2 [+0.6, +12.5] | -2.2 [-8.0, +2.3] |
| AJ++ experts asked n128 - AJ++ single asked n128 | bench top-10 | +15.5 [+10.1, +20.9] | +19.5 [+12.2, +26.7] |
| AJ++ experts asked n128 - A-lens = map asked (CE) n128 | bench top-10 | +31.2 [+25.5, +37.0] | +33.7 [+25.8, +41.4] |
| AJ++ single asked n128 - control J++ single asked_nextword n128 | bench top-10 | -12.0 [-17.2, -6.9] | -13.1 [-20.3, -5.6] |
| AJ++ experts asked n128 - control J++ experts asked_nextword n128 | bench top-10 | -2.9 [-6.5, +0.3] | -2.1 [-6.1, +1.8] |
| AJ++ single asked n128 - control J++ single asked_reply n128 | bench top-10 | -12.6 [-17.9, -7.5] | -12.6 [-20.0, -5.7] |
| AJ++ experts asked n128 - control J++ experts asked_reply n128 | bench top-10 | -3.0 [-7.1, +1.2] | -0.7 [-6.1, +5.6] |
| AJ++ single asked n128 - J++ single next_end n128 | none top-10 | -10.5 [-16.0, -4.9] | -9.5 [-16.9, -2.7] |
| AJ++ experts asked n128 - J++ experts next_end n128 | none top-10 | -1.1 [-9.4, +7.2] | +10.3 [-0.6, +19.8] |
| J++ experts next_end n128 - J++ single next_end n128 | none top-10 | +6.1 [+0.9, +12.0] | -0.6 [-6.3, +3.6] |
| AJ++ experts asked n128 - AJ++ single asked n128 | none top-10 | +15.5 [+10.2, +20.9] | +19.2 [+12.1, +26.3] |
| AJ++ experts asked n128 - A-lens = map asked (CE) n128 | none top-10 | +31.4 [+25.6, +37.0] | +33.9 [+26.2, +41.5] |
| AJ++ single asked n128 - control J++ single asked_nextword n128 | none top-10 | -12.1 [-17.4, -7.0] | -13.1 [-20.3, -5.6] |
| AJ++ experts asked n128 - control J++ experts asked_nextword n128 | none top-10 | -2.9 [-6.5, +0.2] | -2.4 [-6.3, +1.2] |
| AJ++ single asked n128 - control J++ single asked_reply n128 | none top-10 | -12.6 [-17.9, -7.5] | -12.3 [-19.7, -5.4] |
| AJ++ experts asked n128 - control J++ experts asked_reply n128 | none top-10 | -3.1 [-7.2, +1.0] | -1.0 [-6.2, +5.2] |

