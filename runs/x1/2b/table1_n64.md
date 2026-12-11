# x1 Table 1, n = 64: one target per input (2B, held-out)

Estimator rows x target columns of the plan, one row per cell; trained maps = CE stage with constants unless the row says otherwise. Contrasts: asked minus next_end per estimator; experts minus single (next_end, asked); AJ++ experts minus A-lens; (extra) map next_end minus tuned lens; asked minus each label control.

Not scored yet: map next_end (CE) n64 (`x1_2b_map__next_end__n64__ce`)

Held-out items: 109 dev + 108 test = 217 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n64 | 9.7 / 2.8 | 6.5 / 2.3 | **8.1** / 2.6 | 2.3 / 0.5 | `x1_2b_map__next_same__n64__ce_f4_heldout` |
| J++ single next_end n64 | 46.7 / 19.3 | 31.7 / 15.2 | **39.2** / 17.3 | 15.3 / 5.6 | `x1_2b_jpp_single__next_end__n64_f4_heldout` |
| J++ experts next_end n64 | 52.0 / 26.9 | 36.0 / 19.2 | **44.0** / 23.0 | 18.5 / 9.0 | `x1_2b_jpp_experts__next_end__n64_f4_heldout` |
| A-lens = map asked (CE) n64 | 4.8 / 0.5 | 7.5 / 1.6 | **6.2** / 1.0 | 2.7 / 0.4 | `x1_2b_map__asked__n64__ce_f4_heldout` |
| AJ++ single asked n64 | 28.8 / 17.7 | 25.5 / 14.1 | **27.2** / 15.9 | 13.3 / 7.2 | `x1_2b_jpp_single__asked__n64_f4_heldout` |
| AJ++ experts asked n64 | 38.3 / 21.2 | 33.8 / 17.4 | **36.0** / 19.3 | 15.5 / 8.6 | `x1_2b_jpp_experts__asked__n64_f4_heldout` |
| control J++ single asked_nextword n64 | 38.8 / 19.6 | 33.4 / 18.3 | **36.1** / 18.9 | 16.0 / 8.0 | `x1_2b_jpp_single__asked_nextword__n64_f4_heldout` |
| control J++ experts asked_nextword n64 | 40.2 / 22.7 | 43.5 / 24.1 | **41.9** / 23.4 | 18.5 / 10.4 | `x1_2b_jpp_experts__asked_nextword__n64_f4_heldout` |
| control J++ single asked_reply n64 | 37.8 / 23.1 | 33.2 / 17.3 | **35.5** / 20.2 | 18.1 / 10.4 | `x1_2b_jpp_single__asked_reply__n64_f4_heldout` |
| control J++ experts asked_reply n64 | 40.6 / 28.7 | 34.5 / 26.4 | **37.5** / 27.6 | 20.1 / 13.1 | `x1_2b_jpp_experts__asked_reply__n64_f4_heldout` |
| map next_same ridge n64 | 10.0 / 2.8 | 7.1 / 2.6 | **8.5** / 2.7 | 2.3 / 0.5 | `x1_2b_map__next_same__n64__ridge_f4_heldout` |
| map next_same CE no constants n64 | 15.2 / 4.0 | 13.1 / 5.4 | **14.2** / 4.7 | 3.7 / 1.0 | `x1_2b_map__next_same__n64__ce__noconst_f4_heldout` |
| map asked ridge n64 | 4.8 / 0.5 | 7.5 / 1.6 | **6.2** / 1.0 | 2.7 / 0.4 | `x1_2b_map__asked__n64__ridge_f4_heldout` |
| map asked CE no constants n64 | 2.6 / 0.0 | 0.5 / 0.5 | **1.6** / 0.3 | 0.6 / 0.0 | `x1_2b_map__asked__n64__ce__noconst_f4_heldout` |
| logit lens | 27.5 / 10.2 | 16.0 / 5.4 | **21.7** / 7.8 | 5.5 / 1.7 | `x1_2b_ref_logit_f4_heldout` |
| J-lens (2B baseline file) | 42.9 / 23.1 | 32.4 / 13.2 | **37.7** / 18.2 | 14.0 / 5.1 | `x1_2b_ref_jlens_f4_heldout` |
| J++ (authors' recipe, 96 prompts) | 55.5 / 31.9 | 36.2 / 18.0 | **45.8** / 25.0 | 20.1 / 9.4 | `x1_2b_ref_jpp_f4_heldout` |
| A-lens 98k (w9) | 49.5 / 25.8 | 52.7 / 18.6 | **51.1** / 22.2 | 27.0 / 10.3 | `x1_2b_ref_alens98k_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n64 | 9.3 / 2.8 | 6.5 / 2.3 | **7.9** / 2.6 | 2.2 / 0.5 | `x1_2b_map__next_same__n64__ce_f1_heldout` |
| J++ single next_end n64 | 38.7 / 18.8 | 31.4 / 14.9 | **35.1** / 16.8 | 13.9 / 5.3 | `x1_2b_jpp_single__next_end__n64_f1_heldout` |
| J++ experts next_end n64 | 45.2 / 26.4 | 35.7 / 19.2 | **40.5** / 22.8 | 17.5 / 8.7 | `x1_2b_jpp_experts__next_end__n64_f1_heldout` |
| A-lens = map asked (CE) n64 | 3.4 / 0.0 | 5.2 / 0.0 | **4.3** / 0.0 | 1.9 / 0.0 | `x1_2b_map__asked__n64__ce_f1_heldout` |
| AJ++ single asked n64 | 28.0 / 15.7 | 24.7 / 13.2 | **26.4** / 14.5 | 12.5 / 6.7 | `x1_2b_jpp_single__asked__n64_f1_heldout` |
| AJ++ experts asked n64 | 37.5 / 21.2 | 30.4 / 17.4 | **34.0** / 19.3 | 14.7 / 8.4 | `x1_2b_jpp_experts__asked__n64_f1_heldout` |
| control J++ single asked_nextword n64 | 35.9 / 18.8 | 32.8 / 16.9 | **34.4** / 17.9 | 15.2 / 7.3 | `x1_2b_jpp_single__asked_nextword__n64_f1_heldout` |
| control J++ experts asked_nextword n64 | 39.4 / 22.7 | 38.7 / 24.1 | **39.0** / 23.4 | 17.6 / 10.2 | `x1_2b_jpp_experts__asked_nextword__n64_f1_heldout` |
| control J++ single asked_reply n64 | 37.5 / 22.8 | 32.3 / 17.3 | **34.9** / 20.1 | 17.5 / 10.0 | `x1_2b_jpp_single__asked_reply__n64_f1_heldout` |
| control J++ experts asked_reply n64 | 40.2 / 28.3 | 33.7 / 26.4 | **37.0** / 27.4 | 19.1 / 12.7 | `x1_2b_jpp_experts__asked_reply__n64_f1_heldout` |
| map next_same ridge n64 | 9.7 / 2.8 | 6.8 / 2.6 | **8.2** / 2.7 | 2.3 / 0.5 | `x1_2b_map__next_same__n64__ridge_f1_heldout` |
| map next_same CE no constants n64 | 14.4 / 4.0 | 13.1 / 5.4 | **13.7** / 4.7 | 3.6 / 1.0 | `x1_2b_map__next_same__n64__ce__noconst_f1_heldout` |
| map asked ridge n64 | 3.4 / 0.0 | 5.2 / 0.0 | **4.3** / 0.0 | 1.9 / 0.0 | `x1_2b_map__asked__n64__ridge_f1_heldout` |
| map asked CE no constants n64 | 2.6 / 0.0 | 0.5 / 0.5 | **1.6** / 0.3 | 0.6 / 0.0 | `x1_2b_map__asked__n64__ce__noconst_f1_heldout` |
| logit lens | 27.5 / 10.2 | 14.5 / 5.4 | **21.0** / 7.8 | 5.3 / 1.7 | `x1_2b_ref_logit_f1_heldout` |
| J-lens (2B baseline file) | 42.4 / 20.1 | 29.6 / 11.8 | **36.0** / 16.0 | 13.2 / 4.6 | `x1_2b_ref_jlens_f1_heldout` |
| J++ (authors' recipe, 96 prompts) | 52.5 / 29.4 | 31.5 / 17.7 | **42.0** / 23.6 | 18.7 / 8.8 | `x1_2b_ref_jpp_f1_heldout` |
| A-lens 98k (w9) | 49.2 / 25.8 | 52.7 / 18.6 | **51.0** / 22.2 | 26.8 / 10.2 | `x1_2b_ref_alens98k_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n64 | 8.8 / 2.8 | 5.9 / 2.3 | **7.4** / 2.6 | 2.2 / 0.5 | `x1_2b_map__next_same__n64__ce_f4_heldout` |
| J++ single next_end n64 | 36.2 / 16.2 | 28.4 / 12.5 | **32.3** / 14.4 | 11.7 / 3.4 | `x1_2b_jpp_single__next_end__n64_f4_heldout` |
| J++ experts next_end n64 | 44.4 / 25.6 | 32.3 / 18.4 | **38.4** / 22.0 | 16.5 / 7.9 | `x1_2b_jpp_experts__next_end__n64_f4_heldout` |
| A-lens = map asked (CE) n64 | 3.4 / 0.0 | 2.7 / 0.0 | **3.1** / 0.0 | 1.5 / 0.0 | `x1_2b_map__asked__n64__ce_f4_heldout` |
| AJ++ single asked n64 | 27.7 / 15.7 | 24.7 / 13.2 | **26.2** / 14.5 | 12.5 / 6.7 | `x1_2b_jpp_single__asked__n64_f4_heldout` |
| AJ++ experts asked n64 | 37.5 / 21.2 | 30.4 / 17.4 | **34.0** / 19.3 | 14.7 / 8.4 | `x1_2b_jpp_experts__asked__n64_f4_heldout` |
| control J++ single asked_nextword n64 | 35.9 / 18.8 | 32.8 / 16.9 | **34.4** / 17.9 | 15.2 / 7.3 | `x1_2b_jpp_single__asked_nextword__n64_f4_heldout` |
| control J++ experts asked_nextword n64 | 39.4 / 22.7 | 38.7 / 24.1 | **39.0** / 23.4 | 17.6 / 10.2 | `x1_2b_jpp_experts__asked_nextword__n64_f4_heldout` |
| control J++ single asked_reply n64 | 37.5 / 22.8 | 32.3 / 17.3 | **34.9** / 20.1 | 17.5 / 10.0 | `x1_2b_jpp_single__asked_reply__n64_f4_heldout` |
| control J++ experts asked_reply n64 | 40.2 / 28.3 | 33.7 / 23.9 | **37.0** / 26.1 | 19.1 / 12.5 | `x1_2b_jpp_experts__asked_reply__n64_f4_heldout` |
| map next_same ridge n64 | 8.8 / 2.8 | 5.9 / 2.6 | **7.4** / 2.7 | 2.1 / 0.4 | `x1_2b_map__next_same__n64__ridge_f4_heldout` |
| map next_same CE no constants n64 | 13.4 / 4.0 | 13.1 / 5.4 | **13.2** / 4.7 | 3.4 / 1.0 | `x1_2b_map__next_same__n64__ce__noconst_f4_heldout` |
| map asked ridge n64 | 3.4 / 0.0 | 2.7 / 0.0 | **3.1** / 0.0 | 1.5 / 0.0 | `x1_2b_map__asked__n64__ridge_f4_heldout` |
| map asked CE no constants n64 | 2.6 / 0.0 | 0.5 / 0.5 | **1.6** / 0.3 | 0.6 / 0.0 | `x1_2b_map__asked__n64__ce__noconst_f4_heldout` |
| logit lens | 27.5 / 10.2 | 14.5 / 5.4 | **21.0** / 7.8 | 5.1 / 1.6 | `x1_2b_ref_logit_f4_heldout` |
| J-lens (2B baseline file) | 41.1 / 19.6 | 28.6 / 10.9 | **34.8** / 15.2 | 11.0 / 4.0 | `x1_2b_ref_jlens_f4_heldout` |
| J++ (authors' recipe, 96 prompts) | 39.1 / 26.5 | 24.2 / 15.9 | **31.7** / 21.2 | 16.1 / 7.9 | `x1_2b_ref_jpp_f4_heldout` |
| A-lens 98k (w9) | 49.2 / 25.8 | 52.7 / 18.6 | **51.0** / 22.2 | 26.8 / 10.2 | `x1_2b_ref_alens98k_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L3 | L6 | L9 | L12 | L15 | L18 | L21 |
|---|---|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n64 | 0.9 | 0.9 | 0.6 | 0.6 | 1.4 | 5.2 | 6.2 |
| J++ single next_end n64 | 13.1 | 12.6 | 7.0 | 10.9 | 20.0 | 23.3 | 20.2 |
| J++ experts next_end n64 | 13.0 | 16.1 | 13.2 | 13.7 | 22.7 | 28.7 | 22.4 |
| A-lens = map asked (CE) n64 | 2.4 | 2.2 | 2.0 | 2.7 | 2.6 | 3.8 | 3.2 |
| AJ++ single asked n64 | 14.5 | 16.2 | 14.9 | 14.9 | 12.8 | 18.0 | 1.9 |
| AJ++ experts asked n64 | 15.3 | 16.2 | 16.8 | 16.1 | 14.7 | 20.5 | 8.8 |
| control J++ single asked_nextword n64 | 14.8 | 17.3 | 16.4 | 16.2 | 13.4 | 21.9 | 11.8 |
| control J++ experts asked_nextword n64 | 17.2 | 17.3 | 16.3 | 17.4 | 21.4 | 25.9 | 14.3 |
| control J++ single asked_reply n64 | 17.4 | 17.4 | 16.0 | 18.9 | 17.5 | 20.5 | 18.7 |
| control J++ experts asked_reply n64 | 18.4 | 17.6 | 18.7 | 17.9 | 20.8 | 23.3 | 23.9 |
| map next_same ridge n64 | 0.9 | 0.9 | 0.6 | 0.6 | 1.4 | 5.2 | 6.7 |
| map next_same CE no constants n64 | 1.1 | 3.2 | 1.4 | 1.9 | 2.1 | 7.7 | 8.6 |
| map asked ridge n64 | 2.4 | 2.2 | 2.0 | 2.7 | 2.6 | 3.8 | 3.2 |
| map asked CE no constants n64 | 0.5 | 0.8 | 1.0 | 0.8 | 0.5 | 0.5 | 0.0 |
| logit lens | 6.2 | 3.4 | 1.0 | 0.5 | 2.2 | 12.0 | 13.0 |
| J-lens (2B baseline file) | 6.3 | 8.9 | 5.5 | 10.6 | 18.3 | 26.5 | 22.1 |
| J++ (authors' recipe, 96 prompts) | 15.2 | 15.8 | 15.8 | 16.3 | 24.7 | 29.0 | 23.8 |
| A-lens 98k (w9) | 15.9 | 21.3 | 19.8 | 19.3 | 35.5 | 39.0 | 37.9 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n64 | 0.0 | 9.4 | 23.2 | 0.0 | 7.8 |
| J++ single next_end n64 | 0.0 | 59.4 | 43.5 | 10.0 | 83.1 |
| J++ experts next_end n64 | 4.9 | 71.9 | 46.4 | 10.0 | 87.0 |
| A-lens = map asked (CE) n64 | 4.9 | 6.2 | 5.5 | 0.0 | 14.3 |
| AJ++ single asked n64 | 11.0 | 21.9 | 22.7 | 0.0 | 80.5 |
| AJ++ experts asked n64 | 3.7 | 50.0 | 30.5 | 0.0 | 96.1 |
| control J++ single asked_nextword n64 | 7.3 | 56.2 | 31.2 | 0.0 | 85.7 |
| control J++ experts asked_nextword n64 | 7.3 | 62.5 | 33.3 | 10.0 | 96.1 |
| control J++ single asked_reply n64 | 1.2 | 43.8 | 35.2 | 0.0 | 97.4 |
| control J++ experts asked_reply n64 | 1.2 | 50.0 | 39.1 | 0.0 | 97.4 |
| map next_same ridge n64 | 0.0 | 9.4 | 25.5 | 0.0 | 7.8 |
| map next_same CE no constants n64 | 0.0 | 9.4 | 36.7 | 0.0 | 24.7 |
| map asked ridge n64 | 4.9 | 6.2 | 5.5 | 0.0 | 14.3 |
| map asked CE no constants n64 | 0.0 | 0.0 | 0.0 | 0.0 | 7.8 |
| logit lens | 0.0 | 46.9 | 21.6 | 0.0 | 40.3 |
| J-lens (2B baseline file) | 2.4 | 71.9 | 42.7 | 0.0 | 71.4 |
| J++ (authors' recipe, 96 prompts) | 8.5 | 68.8 | 54.9 | 10.0 | 87.0 |
| A-lens 98k (w9) | 24.4 | 84.4 | 66.7 | 10.0 | 70.1 |

## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| AJ++ single asked n64 - J++ single next_end n64 | full top-10 | -12.0 [-20.0, -4.3] | -6.2 [-15.6, +3.2] |
| AJ++ experts asked n64 - J++ experts next_end n64 | full top-10 | -8.0 [-14.9, -2.0] | -2.2 [-10.3, +5.2] |
| J++ experts next_end n64 - J++ single next_end n64 | full top-10 | +4.8 [+1.4, +8.9] | +4.3 [-1.7, +11.5] |
| AJ++ experts asked n64 - AJ++ single asked n64 | full top-10 | +8.8 [+3.0, +14.5] | +8.2 [-1.0, +16.9] |
| AJ++ experts asked n64 - A-lens = map asked (CE) n64 | full top-10 | +29.9 [+23.0, +36.2] | +26.3 [+16.4, +35.8] |
| AJ++ single asked n64 - control J++ single asked_nextword n64 | full top-10 | -8.9 [-13.7, -4.1] | -7.9 [-14.5, -1.8] |
| AJ++ experts asked n64 - control J++ experts asked_nextword n64 | full top-10 | -5.8 [-11.7, -1.0] | -9.7 [-20.2, -1.0] |
| AJ++ single asked n64 - control J++ single asked_reply n64 | full top-10 | -8.3 [-13.9, -2.6] | -7.7 [-16.6, +1.5] |
| AJ++ experts asked n64 - control J++ experts asked_reply n64 | full top-10 | -1.5 [-5.7, +2.6] | -0.7 [-8.3, +7.4] |
| AJ++ single asked n64 - J++ single next_end n64 | full top-1 | -1.4 [-6.4, +3.8] | -1.1 [-5.1, +2.5] |
| AJ++ experts asked n64 - J++ experts next_end n64 | full top-1 | -3.7 [-10.1, +2.6] | -1.8 [-7.6, +5.0] |
| J++ experts next_end n64 - J++ single next_end n64 | full top-1 | +5.8 [+2.8, +9.4] | +4.0 [+1.3, +6.8] |
| AJ++ experts asked n64 - AJ++ single asked n64 | full top-1 | +3.4 [+0.6, +6.8] | +3.3 [-1.3, +9.4] |
| AJ++ experts asked n64 - A-lens = map asked (CE) n64 | full top-1 | +18.3 [+14.6, +22.7] | +15.9 [+10.8, +22.0] |
| AJ++ single asked n64 - control J++ single asked_nextword n64 | full top-1 | -3.1 [-6.4, -0.5] | -4.2 [-10.0, +0.1] |
| AJ++ experts asked n64 - control J++ experts asked_nextword n64 | full top-1 | -4.1 [-8.8, +0.7] | -6.7 [-12.5, -2.0] |
| AJ++ single asked n64 - control J++ single asked_reply n64 | full top-1 | -4.3 [-6.6, -2.1] | -3.3 [-6.1, -0.5] |
| AJ++ experts asked n64 - control J++ experts asked_reply n64 | full top-1 | -8.2 [-12.6, -4.5] | -9.0 [-15.4, -4.0] |
| AJ++ single asked n64 - J++ single next_end n64 | bench top-10 | -8.7 [-15.0, -2.0] | -6.7 [-16.0, +2.6] |
| AJ++ experts asked n64 - J++ experts next_end n64 | bench top-10 | -6.5 [-11.9, -1.6] | -5.2 [-13.9, +2.9] |
| J++ experts next_end n64 - J++ single next_end n64 | bench top-10 | +5.4 [+0.3, +10.7] | +4.3 [-1.7, +11.5] |
| AJ++ experts asked n64 - AJ++ single asked n64 | bench top-10 | +7.6 [+2.2, +13.0] | +5.7 [-2.3, +13.4] |
| AJ++ experts asked n64 - A-lens = map asked (CE) n64 | bench top-10 | +29.7 [+23.1, +35.7] | +25.2 [+16.3, +33.8] |
| AJ++ single asked n64 - control J++ single asked_nextword n64 | bench top-10 | -8.0 [-12.6, -3.6] | -8.1 [-14.6, -2.1] |
| AJ++ experts asked n64 - control J++ experts asked_nextword n64 | bench top-10 | -5.1 [-9.7, -1.1] | -8.2 [-15.9, -1.1] |
| AJ++ single asked n64 - control J++ single asked_reply n64 | bench top-10 | -8.5 [-14.0, -2.9] | -7.5 [-16.4, +1.5] |
| AJ++ experts asked n64 - control J++ experts asked_reply n64 | bench top-10 | -3.0 [-6.7, +0.3] | -3.3 [-9.5, +1.9] |
| AJ++ single asked n64 - J++ single next_end n64 | none top-10 | -6.1 [-12.4, +0.4] | -3.6 [-12.9, +5.6] |
| AJ++ experts asked n64 - J++ experts next_end n64 | none top-10 | -4.4 [-9.5, +0.1] | -1.9 [-10.3, +5.6] |
| J++ experts next_end n64 - J++ single next_end n64 | none top-10 | +6.1 [+0.4, +12.0] | +4.0 [-4.8, +12.5] |
| AJ++ experts asked n64 - AJ++ single asked n64 | none top-10 | +7.7 [+2.3, +13.1] | +5.7 [-2.3, +13.4] |
| AJ++ experts asked n64 - A-lens = map asked (CE) n64 | none top-10 | +30.9 [+25.6, +36.2] | +27.7 [+21.6, +34.7] |
| AJ++ single asked n64 - control J++ single asked_nextword n64 | none top-10 | -8.2 [-12.7, -3.7] | -8.1 [-14.6, -2.1] |
| AJ++ experts asked n64 - control J++ experts asked_nextword n64 | none top-10 | -5.1 [-9.7, -1.1] | -8.2 [-15.9, -1.1] |
| AJ++ single asked n64 - control J++ single asked_reply n64 | none top-10 | -8.6 [-14.1, -3.0] | -7.5 [-16.4, +1.5] |
| AJ++ experts asked n64 - control J++ experts asked_reply n64 | none top-10 | -3.0 [-6.7, +0.3] | -3.3 [-9.5, +1.9] |

