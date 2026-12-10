# x1 Table 1, n = 64: one target per input (9B, held-out)

Estimator rows x target columns of the plan, one row per cell; trained maps = CE stage with constants unless the row says otherwise. Contrasts: asked minus next_end per estimator; experts minus single (next_end, asked); AJ++ experts minus A-lens; (extra) map next_end minus tuned lens; asked minus each label control.

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n64 | 4.4 / 1.3 | 6.5 / 1.2 | **5.4** / 1.3 | 1.1 / 0.2 | `x1_9b_map__next_same__n64__ce_f4_heldout` |
| map next_end (CE) n64 | 0.0 / 0.0 | 0.5 / 0.0 | **0.3** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n64__ce_f4_heldout` |
| J++ single next_end n64 | 47.7 / 22.4 | 41.9 / 19.5 | **44.9** / 21.0 | 16.8 / 5.6 | `x1_9b_jpp_single__next_end__n64_f4_heldout` |
| J++ experts next_end n64 | 59.8 / 30.1 | 51.7 / 32.0 | **55.9** / 31.0 | 23.2 / 9.8 | `x1_9b_jpp_experts__next_end__n64_f4_heldout` |
| A-lens = map asked (CE) n64 | 5.3 / 0.5 | 3.4 / 0.2 | **4.4** / 0.3 | 1.5 / 0.0 | `x1_9b_map__asked__n64__ce_f4_heldout` |
| AJ++ single asked n64 | 51.7 / 21.5 | 47.1 / 21.0 | **49.5** / 21.2 | 17.8 / 5.7 | `x1_9b_jpp_single__asked__n64_f4_heldout` |
| AJ++ experts asked n64 | 54.1 / 31.6 | 53.6 / 31.2 | **53.8** / 31.4 | 24.3 / 12.7 | `x1_9b_jpp_experts__asked__n64_f4_heldout` |
| control J++ single asked_nextword n64 | 55.0 / 33.9 | 55.0 / 30.2 | **55.0** / 32.1 | 24.7 / 10.2 | `x1_9b_jpp_single__asked_nextword__n64_f4_heldout` |
| control J++ experts asked_nextword n64 | 55.5 / 37.5 | 55.0 / 31.5 | **55.2** / 34.6 | 26.6 / 15.0 | `x1_9b_jpp_experts__asked_nextword__n64_f4_heldout` |
| control J++ single asked_reply n64 | 52.9 / 25.9 | 49.1 / 31.0 | **51.1** / 28.4 | 22.6 / 9.9 | `x1_9b_jpp_single__asked_reply__n64_f4_heldout` |
| control J++ experts asked_reply n64 | 53.7 / 33.2 | 51.8 / 31.5 | **52.7** / 32.4 | 22.7 / 11.2 | `x1_9b_jpp_experts__asked_reply__n64_f4_heldout` |
| map next_same ridge n64 | 4.1 / 1.0 | 4.5 / 1.2 | **4.3** / 1.1 | 1.0 / 0.2 | `x1_9b_map__next_same__n64__ridge_f4_heldout` |
| map next_same CE no constants n64 | 12.5 / 3.4 | 15.5 / 6.7 | **14.0** / 5.0 | 3.2 / 0.9 | `x1_9b_map__next_same__n64__ce__noconst_f4_heldout` |
| map next_end ridge n64 | 0.0 / 0.0 | 0.5 / 0.0 | **0.3** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n64__ridge_f4_heldout` |
| map next_end CE no constants n64 | 0.8 / 0.2 | 1.4 / 0.0 | **1.1** / 0.1 | 0.2 / 0.0 | `x1_9b_map__next_end__n64__ce__noconst_f4_heldout` |
| map asked ridge n64 | 1.8 / 0.0 | 1.0 / 0.0 | **1.4** / 0.0 | 0.6 / 0.0 | `x1_9b_map__asked__n64__ridge_f4_heldout` |
| map asked CE no constants n64 | 0.7 / 0.0 | 2.8 / 0.3 | **1.8** / 0.2 | 0.3 / 0.0 | `x1_9b_map__asked__n64__ce__noconst_f4_heldout` |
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
| tuned lens = map next_same (CE) n64 | not scored yet | | | | `x1_9b_map__next_same__n64__ce_f1_heldout` |
| map next_end (CE) n64 | not scored yet | | | | `x1_9b_map__next_end__n64__ce_f1_heldout` |
| J++ single next_end n64 | 44.4 / 21.3 | 41.4 / 16.3 | **43.0** / 18.8 | 15.2 / 4.7 | `x1_9b_jpp_single__next_end__n64_f1_heldout` |
| J++ experts next_end n64 | 56.6 / 29.4 | 49.8 / 31.8 | **53.3** / 30.6 | 20.9 / 9.5 | `x1_9b_jpp_experts__next_end__n64_f1_heldout` |
| A-lens = map asked (CE) n64 | not scored yet | | | | `x1_9b_map__asked__n64__ce_f1_heldout` |
| AJ++ single asked n64 | 47.8 / 21.2 | 44.6 / 21.0 | **46.2** / 21.0 | 15.4 / 5.6 | `x1_9b_jpp_single__asked__n64_f1_heldout` |
| AJ++ experts asked n64 | 52.7 / 30.2 | 48.9 / 31.0 | **50.8** / 30.6 | 23.0 / 12.2 | `x1_9b_jpp_experts__asked__n64_f1_heldout` |
| control J++ single asked_nextword n64 | 52.7 / 32.6 | 53.9 / 28.8 | **53.3** / 30.7 | 22.7 / 9.5 | `x1_9b_jpp_single__asked_nextword__n64_f1_heldout` |
| control J++ experts asked_nextword n64 | 53.4 / 37.2 | 52.9 / 29.8 | **53.1** / 33.6 | 25.2 / 14.2 | `x1_9b_jpp_experts__asked_nextword__n64_f1_heldout` |
| control J++ single asked_reply n64 | 51.1 / 23.7 | 46.1 / 30.5 | **48.7** / 27.0 | 20.7 / 9.5 | `x1_9b_jpp_single__asked_reply__n64_f1_heldout` |
| control J++ experts asked_reply n64 | 52.3 / 31.6 | 51.3 / 31.5 | **51.8** / 31.5 | 21.7 / 10.6 | `x1_9b_jpp_experts__asked_reply__n64_f1_heldout` |
| map next_same ridge n64 | not scored yet | | | | `x1_9b_map__next_same__n64__ridge_f1_heldout` |
| map next_same CE no constants n64 | not scored yet | | | | `x1_9b_map__next_same__n64__ce__noconst_f1_heldout` |
| map next_end ridge n64 | not scored yet | | | | `x1_9b_map__next_end__n64__ridge_f1_heldout` |
| map next_end CE no constants n64 | not scored yet | | | | `x1_9b_map__next_end__n64__ce__noconst_f1_heldout` |
| map asked ridge n64 | not scored yet | | | | `x1_9b_map__asked__n64__ridge_f1_heldout` |
| map asked CE no constants n64 | not scored yet | | | | `x1_9b_map__asked__n64__ce__noconst_f1_heldout` |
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
| tuned lens = map next_same (CE) n64 | 3.0 / 1.2 | 6.0 / 1.0 | **4.5** / 1.1 | 1.0 / 0.2 | `x1_9b_map__next_same__n64__ce_f4_heldout` |
| map next_end (CE) n64 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n64__ce_f4_heldout` |
| J++ single next_end n64 | 37.0 / 15.7 | 35.8 / 12.8 | **36.4** / 14.3 | 10.5 / 3.2 | `x1_9b_jpp_single__next_end__n64_f4_heldout` |
| J++ experts next_end n64 | 52.8 / 25.5 | 46.9 / 26.2 | **49.9** / 25.9 | 18.7 / 6.8 | `x1_9b_jpp_experts__next_end__n64_f4_heldout` |
| A-lens = map asked (CE) n64 | 3.6 / 0.5 | 2.3 / 0.0 | **3.0** / 0.2 | 1.1 / 0.0 | `x1_9b_map__asked__n64__ce_f4_heldout` |
| AJ++ single asked n64 | 47.8 / 21.2 | 44.6 / 21.0 | **46.2** / 21.0 | 15.4 / 5.6 | `x1_9b_jpp_single__asked__n64_f4_heldout` |
| AJ++ experts asked n64 | 52.3 / 29.7 | 48.9 / 31.0 | **50.7** / 30.3 | 22.8 / 12.1 | `x1_9b_jpp_experts__asked__n64_f4_heldout` |
| control J++ single asked_nextword n64 | 52.7 / 32.6 | 53.9 / 28.8 | **53.3** / 30.7 | 22.6 / 9.5 | `x1_9b_jpp_single__asked_nextword__n64_f4_heldout` |
| control J++ experts asked_nextword n64 | 51.6 / 37.0 | 52.6 / 29.1 | **52.0** / 33.2 | 24.9 / 14.1 | `x1_9b_jpp_experts__asked_nextword__n64_f4_heldout` |
| control J++ single asked_reply n64 | 51.1 / 23.7 | 46.1 / 30.5 | **48.7** / 27.0 | 20.7 / 9.5 | `x1_9b_jpp_single__asked_reply__n64_f4_heldout` |
| control J++ experts asked_reply n64 | 52.3 / 31.6 | 51.3 / 31.5 | **51.8** / 31.5 | 21.7 / 10.6 | `x1_9b_jpp_experts__asked_reply__n64_f4_heldout` |
| map next_same ridge n64 | 2.5 / 0.7 | 4.0 / 0.5 | **3.2** / 0.6 | 0.8 / 0.1 | `x1_9b_map__next_same__n64__ridge_f4_heldout` |
| map next_same CE no constants n64 | 11.5 / 3.1 | 13.0 / 5.5 | **12.2** / 4.2 | 2.7 / 0.7 | `x1_9b_map__next_same__n64__ce__noconst_f4_heldout` |
| map next_end ridge n64 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n64__ridge_f4_heldout` |
| map next_end CE no constants n64 | 0.8 / 0.2 | 1.4 / 0.0 | **1.1** / 0.1 | 0.2 / 0.0 | `x1_9b_map__next_end__n64__ce__noconst_f4_heldout` |
| map asked ridge n64 | 0.5 / 0.0 | 0.7 / 0.0 | **0.6** / 0.0 | 0.2 / 0.0 | `x1_9b_map__asked__n64__ridge_f4_heldout` |
| map asked CE no constants n64 | 0.7 / 0.0 | 2.8 / 0.3 | **1.8** / 0.2 | 0.3 / 0.0 | `x1_9b_map__asked__n64__ce__noconst_f4_heldout` |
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
| tuned lens = map next_same (CE) n64 | 0.6 | 0.4 | 0.4 | 0.4 | 0.4 | 0.9 | 5.0 |
| map next_end (CE) n64 | 0.0 | 0.0 | 0.0 | 0.3 | 0.0 | 0.0 | 0.0 |
| J++ single next_end n64 | 5.7 | 9.0 | 9.3 | 7.7 | 27.5 | 33.1 | 24.9 |
| J++ experts next_end n64 | 13.7 | 18.9 | 21.0 | 17.7 | 30.7 | 31.4 | 29.2 |
| A-lens = map asked (CE) n64 | 1.5 | 1.6 | 0.8 | 0.7 | 1.6 | 2.4 | 1.7 |
| AJ++ single asked n64 | 8.5 | 15.7 | 20.1 | 17.2 | 17.3 | 25.5 | 20.4 |
| AJ++ experts asked n64 | 15.2 | 16.2 | 21.2 | 19.1 | 33.4 | 37.0 | 27.9 |
| control J++ single asked_nextword n64 | 15.2 | 19.9 | 22.1 | 17.6 | 33.3 | 35.5 | 29.1 |
| control J++ experts asked_nextword n64 | 16.1 | 21.4 | 21.0 | 19.9 | 34.5 | 38.7 | 34.4 |
| control J++ single asked_reply n64 | 13.7 | 18.0 | 22.0 | 17.0 | 32.4 | 31.7 | 23.4 |
| control J++ experts asked_reply n64 | 15.9 | 19.2 | 18.9 | 15.8 | 31.2 | 33.2 | 24.6 |
| map next_same ridge n64 | 0.6 | 0.4 | 0.4 | 0.4 | 0.4 | 0.7 | 3.9 |
| map next_same CE no constants n64 | 0.8 | 2.2 | 1.3 | 2.1 | 0.8 | 4.8 | 10.6 |
| map next_end ridge n64 | 0.0 | 0.0 | 0.0 | 0.3 | 0.0 | 0.0 | 0.0 |
| map next_end CE no constants n64 | 0.0 | 0.4 | 0.2 | 0.0 | 0.3 | 0.0 | 0.3 |
| map asked ridge n64 | 0.6 | 0.7 | 0.3 | 0.7 | 0.6 | 0.6 | 0.6 |
| map asked CE no constants n64 | 0.5 | 0.7 | 0.3 | 0.1 | 0.4 | 0.2 | 0.1 |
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
| tuned lens = map next_same (CE) n64 | 0.0 | 9.3 | 14.0 | 0.0 | 3.9 |
| map next_end (CE) n64 | 0.0 | 0.0 | 0.0 | 0.0 | 1.3 |
| J++ single next_end n64 | 2.4 | 88.9 | 59.7 | 4.7 | 68.8 |
| J++ experts next_end n64 | 25.6 | 88.9 | 72.3 | 9.4 | 83.1 |
| A-lens = map asked (CE) n64 | 3.7 | 3.7 | 4.7 | 4.7 | 5.2 |
| AJ++ single asked n64 | 25.6 | 81.5 | 66.0 | 9.4 | 64.9 |
| AJ++ experts asked n64 | 19.5 | 77.8 | 66.2 | 9.4 | 96.1 |
| control J++ single asked_nextword n64 | 24.4 | 75.9 | 69.2 | 17.2 | 88.3 |
| control J++ experts asked_nextword n64 | 17.1 | 81.5 | 67.8 | 10.9 | 98.7 |
| control J++ single asked_reply n64 | 22.0 | 70.4 | 57.2 | 10.9 | 94.8 |
| control J++ experts asked_reply n64 | 14.6 | 74.1 | 65.4 | 10.9 | 98.7 |
| map next_same ridge n64 | 0.0 | 5.6 | 11.9 | 0.0 | 3.9 |
| map next_same CE no constants n64 | 0.0 | 24.1 | 29.9 | 1.6 | 14.3 |
| map next_end ridge n64 | 0.0 | 0.0 | 0.0 | 0.0 | 1.3 |
| map next_end CE no constants n64 | 0.0 | 0.0 | 1.7 | 0.0 | 3.9 |
| map asked ridge n64 | 0.0 | 0.0 | 1.3 | 3.1 | 2.6 |
| map asked CE no constants n64 | 0.0 | 0.0 | 2.3 | 0.0 | 6.5 |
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
| A-lens = map asked (CE) n64 - map next_end (CE) n64 | full top-10 | +4.1 [+2.1, +6.7] | +2.9 [+0.4, +5.6] |
| AJ++ single asked n64 - J++ single next_end n64 | full top-10 | +4.6 [-0.1, +9.2] | +5.2 [-1.9, +12.2] |
| AJ++ experts asked n64 - J++ experts next_end n64 | full top-10 | -2.1 [-6.9, +2.5] | +1.9 [-4.5, +8.6] |
| J++ experts next_end n64 - J++ single next_end n64 | full top-10 | +10.9 [+7.4, +14.7] | +9.8 [+4.0, +15.6] |
| AJ++ experts asked n64 - AJ++ single asked n64 | full top-10 | +4.3 [+0.3, +8.3] | +6.4 [+1.1, +12.1] |
| AJ++ experts asked n64 - A-lens = map asked (CE) n64 | full top-10 | +49.4 [+44.6, +53.8] | +50.2 [+44.3, +55.9] |
| map next_end (CE) n64 - tuned lens = map next_same (CE) n64 | full top-10 | -5.2 [-7.9, -3.0] | -6.0 [-10.8, -2.1] |
| AJ++ single asked n64 - control J++ single asked_nextword n64 | full top-10 | -5.5 [-9.0, -1.8] | -7.9 [-12.1, -4.0] |
| AJ++ experts asked n64 - control J++ experts asked_nextword n64 | full top-10 | -1.4 [-4.5, +1.5] | -1.4 [-4.8, +2.1] |
| AJ++ single asked n64 - control J++ single asked_reply n64 | full top-10 | -1.6 [-5.3, +2.3] | -2.0 [-7.6, +4.0] |
| AJ++ experts asked n64 - control J++ experts asked_reply n64 | full top-10 | +1.1 [-1.5, +3.7] | +1.8 [-2.4, +6.6] |
| A-lens = map asked (CE) n64 - map next_end (CE) n64 | full top-1 | +0.3 [+0.0, +1.0] | +0.2 [+0.0, +0.5] |
| AJ++ single asked n64 - J++ single next_end n64 | full top-1 | +0.2 [-3.9, +4.4] | +1.4 [-5.0, +8.1] |
| AJ++ experts asked n64 - J++ experts next_end n64 | full top-1 | +0.3 [-4.5, +5.6] | -0.8 [-8.0, +6.5] |
| J++ experts next_end n64 - J++ single next_end n64 | full top-1 | +10.0 [+5.4, +14.6] | +12.5 [+5.8, +19.3] |
| AJ++ experts asked n64 - AJ++ single asked n64 | full top-1 | +10.2 [+6.7, +13.8] | +10.2 [+4.7, +15.7] |
| AJ++ experts asked n64 - A-lens = map asked (CE) n64 | full top-1 | +31.0 [+26.9, +35.5] | +31.0 [+25.1, +37.3] |
| map next_end (CE) n64 - tuned lens = map next_same (CE) n64 | full top-1 | -1.3 [-1.9, -0.8] | -1.2 [-2.1, -0.5] |
| AJ++ single asked n64 - control J++ single asked_nextword n64 | full top-1 | -10.9 [-14.9, -7.0] | -9.2 [-14.2, -3.8] |
| AJ++ experts asked n64 - control J++ experts asked_nextword n64 | full top-1 | -3.2 [-6.8, +0.5] | -0.3 [-5.3, +5.1] |
| AJ++ single asked n64 - control J++ single asked_reply n64 | full top-1 | -7.2 [-11.0, -3.5] | -10.0 [-16.0, -3.9] |
| AJ++ experts asked n64 - control J++ experts asked_reply n64 | full top-1 | -1.0 [-5.3, +3.3] | -0.3 [-7.6, +7.0] |
| AJ++ single asked n64 - J++ single next_end n64 | bench top-10 | +3.3 [-1.3, +7.8] | +3.2 [-3.6, +10.0] |
| AJ++ experts asked n64 - J++ experts next_end n64 | bench top-10 | -2.5 [-7.7, +2.6] | -0.9 [-8.2, +6.4] |
| J++ experts next_end n64 - J++ single next_end n64 | bench top-10 | +10.3 [+6.4, +14.3] | +8.4 [+3.4, +13.0] |
| AJ++ experts asked n64 - AJ++ single asked n64 | bench top-10 | +4.6 [+0.1, +8.9] | +4.3 [-2.7, +11.1] |
| AJ++ single asked n64 - control J++ single asked_nextword n64 | bench top-10 | -7.0 [-10.4, -3.6] | -9.2 [-13.8, -5.0] |
| AJ++ experts asked n64 - control J++ experts asked_nextword n64 | bench top-10 | -2.3 [-5.9, +1.4] | -4.0 [-10.3, +2.5] |
| AJ++ single asked n64 - control J++ single asked_reply n64 | bench top-10 | -2.4 [-7.0, +2.2] | -1.4 [-7.6, +5.1] |
| AJ++ experts asked n64 - control J++ experts asked_reply n64 | bench top-10 | -0.9 [-4.5, +2.5] | -2.4 [-8.9, +4.1] |
| A-lens = map asked (CE) n64 - map next_end (CE) n64 | none top-10 | +3.0 [+1.2, +5.2] | +2.3 [+0.7, +4.5] |
| AJ++ single asked n64 - J++ single next_end n64 | none top-10 | +9.8 [+5.2, +14.2] | +8.8 [+2.2, +15.7] |
| AJ++ experts asked n64 - J++ experts next_end n64 | none top-10 | +0.7 [-4.5, +5.9] | +2.0 [-5.5, +9.3] |
| J++ experts next_end n64 - J++ single next_end n64 | none top-10 | +13.5 [+9.6, +17.3] | +11.1 [+6.1, +16.0] |
| AJ++ experts asked n64 - AJ++ single asked n64 | none top-10 | +4.4 [-0.1, +8.7] | +4.3 [-2.7, +11.1] |
| AJ++ experts asked n64 - A-lens = map asked (CE) n64 | none top-10 | +47.7 [+42.9, +52.2] | +46.6 [+40.1, +53.1] |
| map next_end (CE) n64 - tuned lens = map next_same (CE) n64 | none top-10 | -4.5 [-6.9, -2.5] | -6.0 [-10.6, -2.4] |
| AJ++ single asked n64 - control J++ single asked_nextword n64 | none top-10 | -7.0 [-10.4, -3.6] | -9.2 [-13.8, -5.0] |
| AJ++ experts asked n64 - control J++ experts asked_nextword n64 | none top-10 | -1.4 [-5.2, +2.6] | -3.6 [-10.0, +2.8] |
| AJ++ single asked n64 - control J++ single asked_reply n64 | none top-10 | -2.4 [-7.0, +2.2] | -1.4 [-7.6, +5.1] |
| AJ++ experts asked n64 - control J++ experts asked_reply n64 | none top-10 | -1.1 [-4.6, +2.3] | -2.4 [-8.9, +4.1] |

