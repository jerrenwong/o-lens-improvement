# x1 Table 1, n = 128: one target per input (9B, held-out)

Estimator rows x target columns of the plan, one row per cell; trained maps = CE stage with constants unless the row says otherwise. Contrasts: asked minus next_end per estimator; experts minus single (next_end, asked); AJ++ experts minus A-lens; (extra) map next_end minus tuned lens; asked minus each label control.

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 8.5 / 2.1 | 9.5 / 2.1 | **9.0** / 2.1 | 1.7 / 0.3 | `x1_9b_map__next_same__n128__ce_f4_heldout` |
| map next_end (CE) n128 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n128__ce_f4_heldout` |
| J++ single next_end n128 | 46.0 / 20.6 | 41.2 / 17.8 | **43.7** / 19.2 | 16.0 / 4.8 | `x1_9b_jpp_single__next_end__n128_f4_heldout` |
| J++ experts next_end n128 | 59.1 / 32.7 | 54.7 / 30.2 | **57.0** / 31.5 | 25.0 / 10.9 | `x1_9b_jpp_experts__next_end__n128_f4_heldout` |
| A-lens = map asked (CE) n128 | 5.6 / 0.0 | 5.2 / 0.2 | **5.4** / 0.1 | 1.7 / 0.0 | `x1_9b_map__asked__n128__ce_f4_heldout` |
| AJ++ single asked n128 | 52.7 / 22.9 | 47.2 / 21.9 | **50.0** / 22.4 | 18.2 / 6.1 | `x1_9b_jpp_single__asked__n128_f4_heldout` |
| AJ++ experts asked n128 | 55.6 / 34.7 | 49.1 / 33.2 | **52.4** / 34.0 | 26.5 / 13.5 | `x1_9b_jpp_experts__asked__n128_f4_heldout` |
| control J++ single asked_nextword n128 | 55.4 / 32.8 | 56.1 / 31.6 | **55.8** / 32.2 | 24.5 / 10.3 | `x1_9b_jpp_single__asked_nextword__n128_f4_heldout` |
| control J++ experts asked_nextword n128 | 55.7 / 37.6 | 53.8 / 31.7 | **54.7** / 34.7 | 27.5 / 15.6 | `x1_9b_jpp_experts__asked_nextword__n128_f4_heldout` |
| control J++ single asked_reply n128 | 52.8 / 25.9 | 48.8 / 30.3 | **50.8** / 28.0 | 21.9 / 9.6 | `x1_9b_jpp_single__asked_reply__n128_f4_heldout` |
| control J++ experts asked_reply n128 | 50.6 / 28.7 | 48.2 / 30.9 | **49.4** / 29.7 | 23.0 / 11.5 | `x1_9b_jpp_experts__asked_reply__n128_f4_heldout` |
| map next_same ridge n128 | 8.5 / 2.1 | 9.5 / 2.1 | **9.0** / 2.1 | 1.6 / 0.3 | `x1_9b_map__next_same__n128__ridge_f4_heldout` |
| map next_same CE no constants n128 | 14.1 / 3.9 | 17.9 / 6.4 | **15.9** / 5.1 | 3.5 / 1.1 | `x1_9b_map__next_same__n128__ce__noconst_f4_heldout` |
| map next_end ridge n128 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n128__ridge_f4_heldout` |
| map next_end CE no constants n128 | 4.8 / 0.0 | 2.3 / 0.0 | **3.6** / 0.0 | 0.7 / 0.0 | `x1_9b_map__next_end__n128__ce__noconst_f4_heldout` |
| map asked ridge n128 | 3.6 / 0.0 | 5.7 / 0.2 | **4.6** / 0.1 | 1.5 / 0.0 | `x1_9b_map__asked__n128__ridge_f4_heldout` |
| map asked CE no constants n128 | 5.9 / 0.5 | 3.9 / 0.0 | **5.0** / 0.3 | 1.3 / 0.0 | `x1_9b_map__asked__n128__ce__noconst_f4_heldout` |
| logit lens | 33.4 / 9.6 | 33.6 / 10.0 | **33.5** / 9.8 | 9.2 / 1.8 | `x1_9b_ref_logit_f4_heldout` |
| J-lens (ours) | 45.6 / 20.8 | 40.8 / 21.7 | **43.3** / 21.2 | 14.3 / 4.6 | `x1_9b_ref_jlens_f4_heldout` |
| J++ released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |
| J++ single, raw text 96 | 48.8 / 23.8 | 44.8 / 19.9 | **46.9** / 21.9 | 16.9 / 5.8 | `x1_9b_ref_jppsingle_f4_heldout` |
| J++ 8 experts, raw text 96 | 62.0 / 39.9 | 55.9 / 35.9 | **59.0** / 37.9 | 27.6 / 12.0 | `x1_9b_ref_jppexperts_f4_heldout` |
| A-lens 98k (w9) | 65.2 / 39.3 | 61.7 / 38.2 | **63.5** / 38.8 | 37.6 / 14.2 | `x1_9b_ref_alens98k_f4_heldout` |
| AJ++ experts stored A5 | 55.7 / 40.1 | 54.1 / 34.1 | **55.0** / 37.2 | 26.4 / 15.0 | `x1_9b_ref_ajppA5_f4_heldout` |
| AJ++ single stored K1 | 47.4 / 20.8 | 42.7 / 19.6 | **45.1** / 20.2 | 16.0 / 5.3 | `x1_9b_ref_ajppK1_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | not scored yet | | | | `x1_9b_map__next_same__n128__ce_f1_heldout` |
| map next_end (CE) n128 | not scored yet | | | | `x1_9b_map__next_end__n128__ce_f1_heldout` |
| J++ single next_end n128 | not scored yet | | | | `x1_9b_jpp_single__next_end__n128_f1_heldout` |
| J++ experts next_end n128 | 56.9 / 32.2 | 53.2 / 28.6 | **55.1** / 30.5 | 22.6 / 10.4 | `x1_9b_jpp_experts__next_end__n128_f1_heldout` |
| A-lens = map asked (CE) n128 | not scored yet | | | | `x1_9b_map__asked__n128__ce_f1_heldout` |
| AJ++ single asked n128 | 50.0 / 22.4 | 43.2 / 21.7 | **46.6** / 22.0 | 16.6 / 6.0 | `x1_9b_jpp_single__asked__n128_f1_heldout` |
| AJ++ experts asked n128 | 53.6 / 34.6 | 48.1 / 33.0 | **50.9** / 33.8 | 24.9 / 12.7 | `x1_9b_jpp_experts__asked__n128_f1_heldout` |
| control J++ single asked_nextword n128 | not scored yet | | | | `x1_9b_jpp_single__asked_nextword__n128_f1_heldout` |
| control J++ experts asked_nextword n128 | not scored yet | | | | `x1_9b_jpp_experts__asked_nextword__n128_f1_heldout` |
| control J++ single asked_reply n128 | not scored yet | | | | `x1_9b_jpp_single__asked_reply__n128_f1_heldout` |
| control J++ experts asked_reply n128 | not scored yet | | | | `x1_9b_jpp_experts__asked_reply__n128_f1_heldout` |
| map next_same ridge n128 | not scored yet | | | | `x1_9b_map__next_same__n128__ridge_f1_heldout` |
| map next_same CE no constants n128 | not scored yet | | | | `x1_9b_map__next_same__n128__ce__noconst_f1_heldout` |
| map next_end ridge n128 | not scored yet | | | | `x1_9b_map__next_end__n128__ridge_f1_heldout` |
| map next_end CE no constants n128 | not scored yet | | | | `x1_9b_map__next_end__n128__ce__noconst_f1_heldout` |
| map asked ridge n128 | not scored yet | | | | `x1_9b_map__asked__n128__ridge_f1_heldout` |
| map asked CE no constants n128 | not scored yet | | | | `x1_9b_map__asked__n128__ce__noconst_f1_heldout` |
| logit lens | 32.0 / 9.6 | 32.9 / 7.9 | **32.4** / 8.8 | 8.8 / 1.5 | `x1_9b_ref_logit_f1_heldout` |
| J-lens (ours) | 41.5 / 20.8 | 35.5 / 20.0 | **38.6** / 20.4 | 12.0 / 4.4 | `x1_9b_ref_jlens_f1_heldout` |
| J++ released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |
| J++ single, raw text 96 | 43.4 / 22.6 | 43.9 / 17.0 | **43.7** / 19.8 | 14.5 / 5.4 | `x1_9b_ref_jppsingle_f1_heldout` |
| J++ 8 experts, raw text 96 | 57.3 / 38.3 | 52.7 / 31.9 | **55.1** / 35.2 | 24.6 / 10.9 | `x1_9b_ref_jppexperts_f1_heldout` |
| A-lens 98k (w9) | 65.2 / 38.8 | 61.5 / 36.7 | **63.4** / 37.8 | 37.1 / 14.0 | `x1_9b_ref_alens98k_f1_heldout` |
| AJ++ experts stored A5 | 53.8 / 38.5 | 52.5 / 33.6 | **53.1** / 36.1 | 25.5 / 14.5 | `x1_9b_ref_ajppA5_f1_heldout` |
| AJ++ single stored K1 | 45.7 / 20.3 | 38.3 / 19.4 | **42.0** / 19.9 | 14.1 / 5.1 | `x1_9b_ref_ajppK1_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 7.1 / 2.1 | 9.0 / 2.1 | **8.0** / 2.1 | 1.5 / 0.3 | `x1_9b_map__next_same__n128__ce_f4_heldout` |
| map next_end (CE) n128 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n128__ce_f4_heldout` |
| J++ single next_end n128 | 35.5 / 14.6 | 34.6 / 11.9 | **35.1** / 13.3 | 9.9 / 3.0 | `x1_9b_jpp_single__next_end__n128_f4_heldout` |
| J++ experts next_end n128 | 55.8 / 28.7 | 49.1 / 26.4 | **52.5** / 27.6 | 20.7 / 8.0 | `x1_9b_jpp_experts__next_end__n128_f4_heldout` |
| A-lens = map asked (CE) n128 | 4.3 / 0.0 | 3.3 / 0.0 | **3.9** / 0.0 | 1.2 / 0.0 | `x1_9b_map__asked__n128__ce_f4_heldout` |
| AJ++ single asked n128 | 50.0 / 22.4 | 43.2 / 21.7 | **46.6** / 22.0 | 16.6 / 6.0 | `x1_9b_jpp_single__asked__n128_f4_heldout` |
| AJ++ experts asked n128 | 53.6 / 34.6 | 47.9 / 32.9 | **50.8** / 33.7 | 24.8 / 12.7 | `x1_9b_jpp_experts__asked__n128_f4_heldout` |
| control J++ single asked_nextword n128 | 53.6 / 30.5 | 54.2 / 31.4 | **53.9** / 30.9 | 22.7 / 9.6 | `x1_9b_jpp_single__asked_nextword__n128_f4_heldout` |
| control J++ experts asked_nextword n128 | 53.2 / 36.3 | 52.5 / 31.1 | **52.8** / 33.8 | 25.5 / 15.0 | `x1_9b_jpp_experts__asked_nextword__n128_f4_heldout` |
| control J++ single asked_reply n128 | 52.0 / 24.4 | 45.7 / 29.8 | **48.9** / 27.0 | 20.3 / 9.2 | `x1_9b_jpp_single__asked_reply__n128_f4_heldout` |
| control J++ experts asked_reply n128 | 49.4 / 27.5 | 47.7 / 30.5 | **48.6** / 29.0 | 22.1 / 10.3 | `x1_9b_jpp_experts__asked_reply__n128_f4_heldout` |
| map next_same ridge n128 | 6.7 / 2.1 | 8.5 / 2.1 | **7.6** / 2.1 | 1.4 / 0.3 | `x1_9b_map__next_same__n128__ridge_f4_heldout` |
| map next_same CE no constants n128 | 12.7 / 3.7 | 16.2 / 6.2 | **14.4** / 4.9 | 3.0 / 1.0 | `x1_9b_map__next_same__n128__ce__noconst_f4_heldout` |
| map next_end ridge n128 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n128__ridge_f4_heldout` |
| map next_end CE no constants n128 | 4.6 / 0.0 | 1.5 / 0.0 | **3.1** / 0.0 | 0.6 / 0.0 | `x1_9b_map__next_end__n128__ce__noconst_f4_heldout` |
| map asked ridge n128 | 2.4 / 0.0 | 3.3 / 0.0 | **2.8** / 0.0 | 0.8 / 0.0 | `x1_9b_map__asked__n128__ridge_f4_heldout` |
| map asked CE no constants n128 | 5.7 / 0.5 | 3.9 / 0.0 | **4.9** / 0.3 | 1.2 / 0.0 | `x1_9b_map__asked__n128__ce__noconst_f4_heldout` |
| logit lens | 30.8 / 9.6 | 31.2 / 7.8 | **31.0** / 8.7 | 8.2 / 1.5 | `x1_9b_ref_logit_f4_heldout` |
| J-lens (ours) | 36.2 / 16.7 | 31.0 / 13.6 | **33.7** / 15.2 | 8.8 / 3.0 | `x1_9b_ref_jlens_f4_heldout` |
| J++ released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |
| J++ single, raw text 96 | 37.8 / 18.2 | 36.4 / 12.3 | **37.2** / 15.3 | 10.9 / 3.5 | `x1_9b_ref_jppsingle_f4_heldout` |
| J++ 8 experts, raw text 96 | 56.0 / 32.3 | 49.1 / 27.1 | **52.6** / 29.7 | 20.6 / 7.7 | `x1_9b_ref_jppexperts_f4_heldout` |
| A-lens 98k (w9) | 65.2 / 38.8 | 61.5 / 36.7 | **63.4** / 37.8 | 37.1 / 14.0 | `x1_9b_ref_alens98k_f4_heldout` |
| AJ++ experts stored A5 | 53.8 / 38.5 | 52.5 / 33.6 | **53.1** / 36.1 | 25.5 / 14.5 | `x1_9b_ref_ajppA5_f4_heldout` |
| AJ++ single stored K1 | 45.7 / 20.3 | 38.3 / 19.4 | **42.0** / 19.9 | 14.1 / 5.1 | `x1_9b_ref_ajppK1_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 0.6 | 0.6 | 0.6 | 0.4 | 0.4 | 0.9 | 8.4 |
| map next_end (CE) n128 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| J++ single next_end n128 | 4.9 | 6.8 | 7.5 | 7.3 | 27.8 | 32.4 | 24.9 |
| J++ experts next_end n128 | 14.9 | 20.2 | 21.5 | 19.9 | 37.9 | 37.5 | 23.1 |
| A-lens = map asked (CE) n128 | 2.5 | 1.6 | 0.9 | 0.8 | 1.6 | 2.4 | 2.4 |
| AJ++ single asked n128 | 10.3 | 17.1 | 20.9 | 16.4 | 18.0 | 25.0 | 19.7 |
| AJ++ experts asked n128 | 15.8 | 17.5 | 22.4 | 20.1 | 33.5 | 40.1 | 35.8 |
| control J++ single asked_nextword n128 | 14.3 | 19.8 | 22.2 | 18.1 | 32.9 | 34.9 | 29.5 |
| control J++ experts asked_nextword n128 | 15.2 | 20.5 | 22.5 | 22.3 | 37.0 | 38.6 | 36.2 |
| control J++ single asked_reply n128 | 12.7 | 18.6 | 21.7 | 16.5 | 32.5 | 30.6 | 21.0 |
| control J++ experts asked_reply n128 | 15.8 | 19.1 | 21.1 | 19.5 | 32.9 | 29.5 | 23.2 |
| map next_same ridge n128 | 0.6 | 0.6 | 0.4 | 0.4 | 0.4 | 0.7 | 8.4 |
| map next_same CE no constants n128 | 1.5 | 1.7 | 0.9 | 1.4 | 1.5 | 6.7 | 11.1 |
| map next_end ridge n128 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| map next_end CE no constants n128 | 0.5 | 0.3 | 0.0 | 0.1 | 0.8 | 1.8 | 1.2 |
| map asked ridge n128 | 1.5 | 2.1 | 0.7 | 0.7 | 1.7 | 1.7 | 2.4 |
| map asked CE no constants n128 | 0.6 | 0.5 | 0.1 | 0.1 | 2.5 | 3.4 | 1.8 |
| logit lens | 7.3 | 5.0 | 2.9 | 1.3 | 7.3 | 21.5 | 19.0 |
| J-lens (ours) | 2.6 | 5.0 | 7.3 | 6.6 | 20.7 | 30.6 | 27.5 |
| J++ released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |
| J++ single, raw text 96 | 7.3 | 10.4 | 8.8 | 8.7 | 24.6 | 31.3 | 27.1 |
| J++ 8 experts, raw text 96 | 16.4 | 22.9 | 26.3 | 21.5 | 36.7 | 38.2 | 30.9 |
| A-lens 98k (w9) | 19.7 | 30.6 | 29.2 | 30.1 | 50.5 | 51.8 | 51.4 |
| AJ++ experts stored A5 | 16.9 | 19.7 | 18.5 | 20.7 | 36.7 | 36.8 | 35.8 |
| AJ++ single stored K1 | 8.7 | 14.9 | 19.0 | 17.6 | 13.3 | 20.7 | 17.8 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n128 | 0.0 | 20.4 | 20.6 | 0.0 | 3.9 |
| map next_end (CE) n128 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| J++ single next_end n128 | 2.4 | 88.9 | 57.5 | 4.7 | 64.9 |
| J++ experts next_end n128 | 28.0 | 81.5 | 70.2 | 15.6 | 89.6 |
| A-lens = map asked (CE) n128 | 1.2 | 3.7 | 6.8 | 6.2 | 9.1 |
| AJ++ single asked n128 | 24.4 | 81.5 | 65.8 | 10.9 | 67.5 |
| AJ++ experts asked n128 | 18.3 | 74.1 | 62.4 | 12.5 | 94.8 |
| control J++ single asked_nextword n128 | 25.6 | 75.9 | 69.2 | 17.2 | 90.9 |
| control J++ experts asked_nextword n128 | 22.0 | 74.1 | 65.1 | 12.5 | 100.0 |
| control J++ single asked_reply n128 | 19.5 | 70.4 | 56.9 | 12.5 | 94.8 |
| control J++ experts asked_reply n128 | 20.7 | 59.3 | 62.0 | 6.2 | 98.7 |
| map next_same ridge n128 | 0.0 | 20.4 | 20.6 | 0.0 | 3.9 |
| map next_same CE no constants n128 | 0.0 | 24.1 | 34.6 | 1.6 | 19.5 |
| map next_end ridge n128 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| map next_end CE no constants n128 | 1.2 | 9.3 | 0.8 | 1.6 | 5.2 |
| map asked ridge n128 | 0.0 | 0.0 | 6.8 | 4.7 | 11.7 |
| map asked CE no constants n128 | 0.0 | 7.4 | 8.1 | 1.6 | 7.8 |
| logit lens | 1.2 | 79.6 | 39.7 | 1.6 | 45.5 |
| J-lens (ours) | 6.1 | 88.9 | 56.6 | 6.2 | 58.4 |
| J++ released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| J++ single, raw text 96 | 6.1 | 88.9 | 62.0 | 4.7 | 72.7 |
| J++ 8 experts, raw text 96 | 30.5 | 83.3 | 72.7 | 12.5 | 96.1 |
| A-lens 98k (w9) | 47.6 | 94.4 | 79.7 | 20.3 | 75.3 |
| AJ++ experts stored A5 | 24.4 | 72.2 | 65.4 | 14.1 | 98.7 |
| AJ++ single stored K1 | 22.0 | 81.5 | 58.6 | 6.2 | 57.1 |

## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| A-lens = map asked (CE) n128 - map next_end (CE) n128 | full top-10 | +5.4 [+3.2, +8.0] | +5.2 [+2.5, +8.4] |
| AJ++ single asked n128 - J++ single next_end n128 | full top-10 | +6.3 [+1.7, +11.1] | +6.1 [-0.8, +12.9] |
| AJ++ experts asked n128 - J++ experts next_end n128 | full top-10 | -4.6 [-9.2, -0.0] | -5.6 [-13.1, +1.9] |
| J++ experts next_end n128 - J++ single next_end n128 | full top-10 | +13.3 [+9.4, +17.1] | +13.5 [+7.6, +19.0] |
| AJ++ experts asked n128 - AJ++ single asked n128 | full top-10 | +2.4 [-1.4, +5.9] | +1.9 [-3.4, +7.0] |
| AJ++ experts asked n128 - A-lens = map asked (CE) n128 | full top-10 | +47.0 [+42.1, +51.6] | +43.9 [+37.2, +50.3] |
| map next_end (CE) n128 - tuned lens = map next_same (CE) n128 | full top-10 | -9.0 [-12.4, -6.1] | -9.5 [-14.6, -5.2] |
| AJ++ single asked n128 - control J++ single asked_nextword n128 | full top-10 | -5.7 [-9.4, -1.9] | -8.9 [-13.1, -4.9] |
| AJ++ experts asked n128 - control J++ experts asked_nextword n128 | full top-10 | -2.3 [-5.4, +0.9] | -4.7 [-9.2, -0.8] |
| AJ++ single asked n128 - control J++ single asked_reply n128 | full top-10 | -0.8 [-4.4, +3.0] | -1.5 [-6.9, +4.4] |
| AJ++ experts asked n128 - control J++ experts asked_reply n128 | full top-10 | +3.0 [-0.9, +7.1] | +0.9 [-4.9, +7.1] |
| A-lens = map asked (CE) n128 - map next_end (CE) n128 | full top-1 | +0.1 [+0.0, +0.3] | +0.2 [+0.0, +0.5] |
| AJ++ single asked n128 - J++ single next_end n128 | full top-1 | +3.1 [-0.8, +7.2] | +4.1 [-2.3, +10.5] |
| AJ++ experts asked n128 - J++ experts next_end n128 | full top-1 | +2.5 [-1.3, +6.5] | +3.0 [-3.3, +9.2] |
| J++ experts next_end n128 - J++ single next_end n128 | full top-1 | +12.3 [+8.6, +15.9] | +12.4 [+8.3, +16.7] |
| AJ++ experts asked n128 - AJ++ single asked n128 | full top-1 | +11.7 [+8.4, +15.0] | +11.4 [+7.7, +15.1] |
| AJ++ experts asked n128 - A-lens = map asked (CE) n128 | full top-1 | +33.9 [+29.7, +38.4] | +33.0 [+26.9, +39.4] |
| map next_end (CE) n128 - tuned lens = map next_same (CE) n128 | full top-1 | -2.1 [-2.7, -1.4] | -2.1 [-2.9, -1.2] |
| AJ++ single asked n128 - control J++ single asked_nextword n128 | full top-1 | -9.8 [-13.4, -6.2] | -9.7 [-13.5, -6.1] |
| AJ++ experts asked n128 - control J++ experts asked_nextword n128 | full top-1 | -0.7 [-4.8, +3.3] | +1.6 [-5.3, +8.2] |
| AJ++ single asked n128 - control J++ single asked_reply n128 | full top-1 | -5.7 [-9.8, -1.5] | -8.4 [-14.5, -2.4] |
| AJ++ experts asked n128 - control J++ experts asked_reply n128 | full top-1 | +4.3 [-0.1, +8.6] | +2.4 [-3.6, +8.7] |
| AJ++ experts asked n128 - J++ experts next_end n128 | bench top-10 | -4.2 [-9.3, +0.8] | -5.1 [-12.8, +2.6] |
| AJ++ experts asked n128 - AJ++ single asked n128 | bench top-10 | +4.3 [+0.2, +8.2] | +4.9 [-1.2, +11.1] |
| A-lens = map asked (CE) n128 - map next_end (CE) n128 | none top-10 | +3.9 [+2.0, +6.1] | +3.3 [+1.3, +5.9] |
| AJ++ single asked n128 - J++ single next_end n128 | none top-10 | +11.5 [+6.7, +16.4] | +8.6 [+1.0, +16.3] |
| AJ++ experts asked n128 - J++ experts next_end n128 | none top-10 | -1.7 [-6.7, +3.3] | -1.2 [-8.5, +6.3] |
| J++ experts next_end n128 - J++ single next_end n128 | none top-10 | +17.4 [+13.1, +21.8] | +14.5 [+8.7, +20.2] |
| AJ++ experts asked n128 - AJ++ single asked n128 | none top-10 | +4.2 [+0.1, +8.0] | +4.7 [-1.3, +10.9] |
| AJ++ experts asked n128 - A-lens = map asked (CE) n128 | none top-10 | +47.0 [+42.3, +51.3] | +44.6 [+38.3, +50.7] |
| map next_end (CE) n128 - tuned lens = map next_same (CE) n128 | none top-10 | -8.0 [-11.0, -5.4] | -9.0 [-13.9, -4.7] |
| AJ++ single asked n128 - control J++ single asked_nextword n128 | none top-10 | -7.3 [-11.0, -3.6] | -11.0 [-16.3, -6.4] |
| AJ++ experts asked n128 - control J++ experts asked_nextword n128 | none top-10 | -2.0 [-5.7, +1.7] | -4.5 [-9.0, -0.7] |
| AJ++ single asked n128 - control J++ single asked_reply n128 | none top-10 | -2.3 [-6.2, +1.7] | -2.5 [-7.5, +2.7] |
| AJ++ experts asked n128 - control J++ experts asked_reply n128 | none top-10 | +2.3 [-1.5, +6.1] | +0.2 [-5.6, +6.4] |

