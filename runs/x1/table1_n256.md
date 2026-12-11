# x1 Table 1, n = 256: one target per input (9B, held-out)

Estimator rows x target columns of the plan, one row per cell; trained maps = CE stage with constants unless the row says otherwise. Contrasts: asked minus next_end per estimator; experts minus single (next_end, asked); AJ++ experts minus A-lens; (extra) map next_end minus tuned lens; asked minus each label control.

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| tuned lens = map next_same (CE) n256 | 11.3 / 3.1 | 13.8 / 2.1 | **12.5** / 2.6 | 3.0 / 0.4 | `x1_9b_map__next_same__n256__ce_f4_heldout` |
| map next_end (CE) n256 | 0.0 / 0.0 | 0.2 / 0.0 | **0.1** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n256__ce_f4_heldout` |
| J++ single next_end n256 | 47.0 / 20.6 | 41.4 / 17.8 | **44.3** / 19.2 | 16.0 / 4.9 | `x1_9b_jpp_single__next_end__n256_f4_heldout` |
| J++ experts next_end n256 | 60.4 / 34.5 | 52.1 / 31.0 | **56.4** / 32.8 | 23.7 / 10.7 | `x1_9b_jpp_experts__next_end__n256_f4_heldout` |
| A-lens = map asked (CE) n256 | 5.7 / 0.7 | 12.7 / 2.4 | **9.1** / 1.5 | 3.9 / 0.4 | `x1_9b_map__asked__n256__ce_f4_heldout` |
| AJ++ single asked n256 | 53.4 / 23.1 | 47.4 / 21.0 | **50.4** / 22.1 | 18.4 / 6.1 | `x1_9b_jpp_single__asked__n256_f4_heldout` |
| AJ++ experts asked n256 | 54.7 / 35.7 | 50.1 / 31.5 | **52.5** / 33.7 | 24.6 / 13.3 | `x1_9b_jpp_experts__asked__n256_f4_heldout` |
| control J++ single asked_nextword n256 | 55.8 / 30.9 | 54.9 / 30.8 | **55.3** / 30.9 | 24.1 / 9.8 | `x1_9b_jpp_single__asked_nextword__n256_f4_heldout` |
| control J++ experts asked_nextword n256 | 58.5 / 38.4 | 53.5 / 34.0 | **56.1** / 36.2 | 27.7 / 16.2 | `x1_9b_jpp_experts__asked_nextword__n256_f4_heldout` |
| control J++ single asked_reply n256 | 53.6 / 24.7 | 49.8 / 30.8 | **51.7** / 27.7 | 22.0 / 9.3 | `x1_9b_jpp_single__asked_reply__n256_f4_heldout` |
| control J++ experts asked_reply n256 | 55.5 / 31.0 | 51.6 / 34.1 | **53.6** / 32.5 | 23.6 / 12.4 | `x1_9b_jpp_experts__asked_reply__n256_f4_heldout` |
| map next_same ridge n256 | 9.9 / 3.1 | 13.5 / 2.1 | **11.6** / 2.6 | 2.6 / 0.4 | `x1_9b_map__next_same__n256__ridge_f4_heldout` |
| map next_same CE no constants n256 | 23.0 / 5.1 | 20.9 / 9.1 | **22.0** / 7.0 | 5.2 / 1.5 | `x1_9b_map__next_same__n256__ce__noconst_f4_heldout` |
| map next_end ridge n256 | 0.0 / 0.0 | 0.2 / 0.0 | **0.1** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n256__ridge_f4_heldout` |
| map next_end CE no constants n256 | 4.1 / 0.0 | 5.0 / 0.0 | **4.5** / 0.0 | 0.6 / 0.0 | `x1_9b_map__next_end__n256__ce__noconst_f4_heldout` |
| map asked ridge n256 | 4.9 / 0.5 | 7.4 / 0.5 | **6.1** / 0.5 | 2.3 / 0.1 | `x1_9b_map__asked__n256__ridge_f4_heldout` |
| map asked CE no constants n256 | 4.1 / 1.2 | 6.5 / 1.6 | **5.3** / 1.4 | 1.6 / 0.4 | `x1_9b_map__asked__n256__ce__noconst_f4_heldout` |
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
| tuned lens = map next_same (CE) n256 | 11.1 / 3.1 | 13.8 / 2.1 | **12.4** / 2.6 | 2.9 / 0.4 | `x1_9b_map__next_same__n256__ce_f1_heldout` |
| map next_end (CE) n256 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n256__ce_f1_heldout` |
| J++ single next_end n256 | 42.5 / 20.4 | 40.3 / 15.9 | **41.4** / 18.2 | 14.4 / 4.2 | `x1_9b_jpp_single__next_end__n256_f1_heldout` |
| J++ experts next_end n256 | 55.7 / 33.4 | 51.5 / 31.0 | **53.7** / 32.3 | 21.6 / 10.2 | `x1_9b_jpp_experts__next_end__n256_f1_heldout` |
| A-lens = map asked (CE) n256 | 4.9 / 0.5 | 8.2 / 2.2 | **6.5** / 1.4 | 3.1 / 0.4 | `x1_9b_map__asked__n256__ce_f1_heldout` |
| AJ++ single asked n256 | 50.4 / 22.6 | 42.7 / 20.8 | **46.6** / 21.7 | 16.4 / 5.9 | `x1_9b_jpp_single__asked__n256_f1_heldout` |
| AJ++ experts asked n256 | 52.5 / 33.8 | 48.7 / 30.8 | **50.6** / 32.3 | 23.1 / 12.5 | `x1_9b_jpp_experts__asked__n256_f1_heldout` |
| control J++ single asked_nextword n256 | 54.6 / 29.4 | 53.7 / 30.0 | **54.1** / 29.7 | 22.4 / 9.1 | `x1_9b_jpp_single__asked_nextword__n256_f1_heldout` |
| control J++ experts asked_nextword n256 | 56.3 / 37.7 | 51.3 / 33.4 | **53.8** / 35.6 | 26.4 / 15.4 | `x1_9b_jpp_experts__asked_nextword__n256_f1_heldout` |
| control J++ single asked_reply n256 | 51.1 / 22.5 | 47.8 / 30.3 | **49.5** / 26.3 | 20.3 / 9.0 | `x1_9b_jpp_single__asked_reply__n256_f1_heldout` |
| control J++ experts asked_reply n256 | 54.1 / 30.0 | 50.7 / 33.9 | **52.4** / 31.9 | 22.4 / 11.3 | `x1_9b_jpp_experts__asked_reply__n256_f1_heldout` |
| map next_same ridge n256 | 8.9 / 3.1 | 13.5 / 2.1 | **11.1** / 2.6 | 2.5 / 0.4 | `x1_9b_map__next_same__n256__ridge_f1_heldout` |
| map next_same CE no constants n256 | 22.8 / 5.1 | 20.1 / 9.1 | **21.5** / 7.0 | 5.1 / 1.5 | `x1_9b_map__next_same__n256__ce__noconst_f1_heldout` |
| map next_end ridge n256 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n256__ridge_f1_heldout` |
| map next_end CE no constants n256 | 4.1 / 0.0 | 4.0 / 0.0 | **4.0** / 0.0 | 0.6 / 0.0 | `x1_9b_map__next_end__n256__ce__noconst_f1_heldout` |
| map asked ridge n256 | 2.7 / 0.0 | 5.6 / 0.0 | **4.1** / 0.0 | 1.6 / 0.0 | `x1_9b_map__asked__n256__ridge_f1_heldout` |
| map asked CE no constants n256 | 4.1 / 1.2 | 6.5 / 1.6 | **5.3** / 1.4 | 1.5 / 0.4 | `x1_9b_map__asked__n256__ce__noconst_f1_heldout` |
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
| tuned lens = map next_same (CE) n256 | 10.6 / 3.1 | 13.8 / 2.1 | **12.1** / 2.6 | 2.7 / 0.4 | `x1_9b_map__next_same__n256__ce_f4_heldout` |
| map next_end (CE) n256 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n256__ce_f4_heldout` |
| J++ single next_end n256 | 35.2 / 15.0 | 33.9 / 11.7 | **34.6** / 13.4 | 9.7 / 3.0 | `x1_9b_jpp_single__next_end__n256_f4_heldout` |
| J++ experts next_end n256 | 54.6 / 31.4 | 49.2 / 27.3 | **52.0** / 29.4 | 19.8 / 8.3 | `x1_9b_jpp_experts__next_end__n256_f4_heldout` |
| A-lens = map asked (CE) n256 | 4.9 / 0.5 | 8.0 / 2.2 | **6.4** / 1.4 | 3.1 / 0.4 | `x1_9b_map__asked__n256__ce_f4_heldout` |
| AJ++ single asked n256 | 50.4 / 22.6 | 42.7 / 20.8 | **46.6** / 21.7 | 16.4 / 5.9 | `x1_9b_jpp_single__asked__n256_f4_heldout` |
| AJ++ experts asked n256 | 52.5 / 33.8 | 48.7 / 30.8 | **50.6** / 32.3 | 23.1 / 12.5 | `x1_9b_jpp_experts__asked__n256_f4_heldout` |
| control J++ single asked_nextword n256 | 54.6 / 29.4 | 53.7 / 30.0 | **54.1** / 29.7 | 22.4 / 9.1 | `x1_9b_jpp_single__asked_nextword__n256_f4_heldout` |
| control J++ experts asked_nextword n256 | 54.7 / 37.4 | 50.8 / 33.1 | **52.8** / 35.3 | 26.0 / 15.3 | `x1_9b_jpp_experts__asked_nextword__n256_f4_heldout` |
| control J++ single asked_reply n256 | 51.1 / 22.5 | 47.8 / 30.3 | **49.5** / 26.3 | 20.3 / 9.0 | `x1_9b_jpp_single__asked_reply__n256_f4_heldout` |
| control J++ experts asked_reply n256 | 54.1 / 30.0 | 50.2 / 33.9 | **52.2** / 31.9 | 22.3 / 11.3 | `x1_9b_jpp_experts__asked_reply__n256_f4_heldout` |
| map next_same ridge n256 | 7.7 / 3.1 | 11.9 / 2.1 | **9.7** / 2.6 | 2.1 / 0.4 | `x1_9b_map__next_same__n256__ridge_f4_heldout` |
| map next_same CE no constants n256 | 20.7 / 4.9 | 18.8 / 8.9 | **19.8** / 6.8 | 4.5 / 1.5 | `x1_9b_map__next_same__n256__ce__noconst_f4_heldout` |
| map next_end ridge n256 | 0.0 / 0.0 | 0.0 / 0.0 | **0.0** / 0.0 | 0.0 / 0.0 | `x1_9b_map__next_end__n256__ridge_f4_heldout` |
| map next_end CE no constants n256 | 4.1 / 0.0 | 2.4 / 0.0 | **3.3** / 0.0 | 0.5 / 0.0 | `x1_9b_map__next_end__n256__ce__noconst_f4_heldout` |
| map asked ridge n256 | 1.7 / 0.0 | 4.7 / 0.0 | **3.2** / 0.0 | 1.4 / 0.0 | `x1_9b_map__asked__n256__ridge_f4_heldout` |
| map asked CE no constants n256 | 4.1 / 1.2 | 6.5 / 1.6 | **5.3** / 1.4 | 1.5 / 0.4 | `x1_9b_map__asked__n256__ce__noconst_f4_heldout` |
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
| tuned lens = map next_same (CE) n256 | 1.4 | 0.9 | 0.9 | 0.6 | 0.7 | 7.0 | 9.6 |
| map next_end (CE) n256 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.1 | 0.0 |
| J++ single next_end n256 | 5.2 | 7.8 | 7.4 | 7.4 | 27.1 | 32.0 | 24.9 |
| J++ experts next_end n256 | 15.4 | 20.6 | 21.6 | 18.0 | 32.9 | 34.0 | 23.0 |
| A-lens = map asked (CE) n256 | 2.7 | 3.9 | 2.7 | 3.7 | 4.4 | 5.8 | 4.1 |
| AJ++ single asked n256 | 11.4 | 17.0 | 20.7 | 16.8 | 18.4 | 24.7 | 19.5 |
| AJ++ experts asked n256 | 17.0 | 17.3 | 18.7 | 17.2 | 32.7 | 32.0 | 37.1 |
| control J++ single asked_nextword n256 | 14.1 | 20.0 | 21.7 | 17.3 | 32.4 | 33.8 | 29.3 |
| control J++ experts asked_nextword n256 | 17.1 | 19.9 | 22.8 | 21.6 | 35.7 | 40.0 | 36.4 |
| control J++ single asked_reply n256 | 13.2 | 18.5 | 20.9 | 16.7 | 32.7 | 31.4 | 20.4 |
| control J++ experts asked_reply n256 | 16.8 | 18.7 | 21.6 | 16.5 | 32.5 | 31.1 | 28.3 |
| map next_same ridge n256 | 1.1 | 0.4 | 0.6 | 0.6 | 0.7 | 5.5 | 9.6 |
| map next_same CE no constants n256 | 1.1 | 2.7 | 2.7 | 1.2 | 2.2 | 14.5 | 11.7 |
| map next_end ridge n256 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.1 | 0.0 |
| map next_end CE no constants n256 | 1.8 | 0.0 | 0.0 | 0.3 | 0.2 | 1.7 | 0.6 |
| map asked ridge n256 | 2.2 | 1.9 | 1.3 | 1.3 | 2.4 | 2.6 | 4.2 |
| map asked CE no constants n256 | 0.5 | 1.0 | 0.5 | 0.8 | 1.4 | 3.3 | 3.5 |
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
| tuned lens = map next_same (CE) n256 | 0.0 | 20.4 | 31.6 | 0.0 | 10.4 |
| map next_end (CE) n256 | 0.0 | 0.0 | 0.4 | 0.0 | 0.0 |
| J++ single next_end n256 | 2.4 | 88.9 | 58.1 | 4.7 | 67.5 |
| J++ experts next_end n256 | 26.8 | 85.2 | 67.2 | 7.8 | 94.8 |
| A-lens = map asked (CE) n256 | 4.9 | 3.7 | 14.0 | 6.2 | 16.9 |
| AJ++ single asked n256 | 26.8 | 81.5 | 64.1 | 10.9 | 68.8 |
| AJ++ experts asked n256 | 22.0 | 74.1 | 58.1 | 10.9 | 97.4 |
| control J++ single asked_nextword n256 | 25.6 | 75.9 | 68.4 | 17.2 | 89.6 |
| control J++ experts asked_nextword n256 | 23.2 | 77.8 | 69.5 | 12.5 | 97.4 |
| control J++ single asked_reply n256 | 23.2 | 70.4 | 57.8 | 12.5 | 94.8 |
| control J++ experts asked_reply n256 | 20.7 | 70.4 | 65.8 | 12.5 | 98.7 |
| map next_same ridge n256 | 0.0 | 20.4 | 28.7 | 0.0 | 9.1 |
| map next_same CE no constants n256 | 1.2 | 42.6 | 39.4 | 4.7 | 22.1 |
| map next_end ridge n256 | 0.0 | 0.0 | 0.4 | 0.0 | 0.0 |
| map next_end CE no constants n256 | 2.4 | 7.4 | 0.4 | 4.7 | 7.8 |
| map asked ridge n256 | 2.4 | 0.0 | 10.6 | 4.7 | 13.0 |
| map asked CE no constants n256 | 1.2 | 3.7 | 10.9 | 1.6 | 9.1 |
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
| A-lens = map asked (CE) n256 - map next_end (CE) n256 | full top-10 | +9.1 [+6.4, +12.0] | +12.5 [+8.0, +17.4] |
| AJ++ single asked n256 - J++ single next_end n256 | full top-10 | +6.1 [+1.5, +10.7] | +6.0 [-0.7, +12.9] |
| AJ++ experts asked n256 - J++ experts next_end n256 | full top-10 | -3.9 [-8.5, +0.6] | -1.9 [-8.7, +5.0] |
| J++ experts next_end n256 - J++ single next_end n256 | full top-10 | +12.1 [+8.7, +15.4] | +10.6 [+5.3, +15.6] |
| AJ++ experts asked n256 - AJ++ single asked n256 | full top-10 | +2.0 [-1.8, +5.7] | +2.8 [-2.5, +8.0] |
| AJ++ experts asked n256 - A-lens = map asked (CE) n256 | full top-10 | +43.3 [+37.8, +48.5] | +37.5 [+28.9, +45.8] |
| map next_end (CE) n256 - tuned lens = map next_same (CE) n256 | full top-10 | -12.4 [-15.8, -9.2] | -13.7 [-19.5, -8.6] |
| AJ++ single asked n256 - control J++ single asked_nextword n256 | full top-10 | -4.9 [-8.3, -1.2] | -7.5 [-11.5, -3.7] |
| AJ++ experts asked n256 - control J++ experts asked_nextword n256 | full top-10 | -3.6 [-6.4, -0.9] | -3.4 [-7.7, +0.3] |
| AJ++ single asked n256 - control J++ single asked_reply n256 | full top-10 | -1.3 [-4.9, +2.4] | -2.4 [-7.5, +3.2] |
| AJ++ experts asked n256 - control J++ experts asked_reply n256 | full top-10 | -1.1 [-4.6, +2.3] | -1.5 [-6.4, +3.4] |
| A-lens = map asked (CE) n256 - map next_end (CE) n256 | full top-1 | +1.5 [+0.4, +2.8] | +2.4 [+0.5, +4.8] |
| AJ++ single asked n256 - J++ single next_end n256 | full top-1 | +2.8 [-2.0, +7.6] | +3.2 [-4.1, +10.7] |
| AJ++ experts asked n256 - J++ experts next_end n256 | full top-1 | +0.9 [-3.5, +5.4] | +0.5 [-6.2, +7.6] |
| J++ experts next_end n256 - J++ single next_end n256 | full top-1 | +13.6 [+9.1, +18.0] | +13.2 [+7.2, +19.2] |
| AJ++ experts asked n256 - AJ++ single asked n256 | full top-1 | +11.6 [+7.3, +16.0] | +10.5 [+5.1, +16.2] |
| AJ++ experts asked n256 - A-lens = map asked (CE) n256 | full top-1 | +32.2 [+27.7, +36.7] | +29.1 [+23.4, +35.6] |
| map next_end (CE) n256 - tuned lens = map next_same (CE) n256 | full top-1 | -2.6 [-3.2, -1.9] | -2.1 [-2.9, -1.2] |
| AJ++ single asked n256 - control J++ single asked_nextword n256 | full top-1 | -8.8 [-13.6, -4.0] | -9.8 [-16.1, -3.8] |
| AJ++ experts asked n256 - control J++ experts asked_nextword n256 | full top-1 | -2.5 [-5.3, +0.3] | -2.4 [-5.4, +0.5] |
| AJ++ single asked n256 - control J++ single asked_reply n256 | full top-1 | -5.6 [-9.4, -1.9] | -9.8 [-15.1, -4.9] |
| AJ++ experts asked n256 - control J++ experts asked_reply n256 | full top-1 | +1.2 [-3.2, +5.4] | -2.6 [-8.5, +3.4] |
| A-lens = map asked (CE) n256 - map next_end (CE) n256 | bench top-10 | +6.5 [+4.5, +8.7] | +8.2 [+5.0, +11.7] |
| AJ++ single asked n256 - J++ single next_end n256 | bench top-10 | +5.2 [+0.4, +9.9] | +2.4 [-5.0, +9.6] |
| AJ++ experts asked n256 - J++ experts next_end n256 | bench top-10 | -3.1 [-8.2, +2.1] | -2.9 [-9.8, +4.2] |
| J++ experts next_end n256 - J++ single next_end n256 | bench top-10 | +12.2 [+8.5, +15.8] | +11.2 [+5.8, +16.2] |
| AJ++ experts asked n256 - AJ++ single asked n256 | bench top-10 | +4.0 [-0.6, +8.4] | +6.0 [-0.1, +12.3] |
| AJ++ experts asked n256 - A-lens = map asked (CE) n256 | bench top-10 | +44.1 [+39.3, +48.9] | +40.5 [+33.7, +47.2] |
| map next_end (CE) n256 - tuned lens = map next_same (CE) n256 | bench top-10 | -12.4 [-15.8, -9.2] | -13.8 [-19.7, -8.8] |
| AJ++ single asked n256 - control J++ single asked_nextword n256 | bench top-10 | -7.5 [-11.2, -3.9] | -11.0 [-16.2, -6.5] |
| AJ++ experts asked n256 - control J++ experts asked_nextword n256 | bench top-10 | -3.2 [-6.5, +0.0] | -2.7 [-5.5, -0.0] |
| AJ++ single asked n256 - control J++ single asked_reply n256 | bench top-10 | -2.9 [-6.9, +1.1] | -5.1 [-10.0, +0.1] |
| AJ++ experts asked n256 - control J++ experts asked_reply n256 | bench top-10 | -1.8 [-5.6, +2.0] | -2.0 [-7.0, +3.1] |
| A-lens = map asked (CE) n256 - map next_end (CE) n256 | none top-10 | +6.4 [+4.4, +8.6] | +8.0 [+4.9, +11.5] |
| AJ++ single asked n256 - J++ single next_end n256 | none top-10 | +12.0 [+7.3, +16.8] | +8.8 [+1.4, +16.0] |
| AJ++ experts asked n256 - J++ experts next_end n256 | none top-10 | -1.4 [-6.5, +3.9] | -0.5 [-7.5, +6.4] |
| J++ experts next_end n256 - J++ single next_end n256 | none top-10 | +17.4 [+13.5, +21.0] | +15.3 [+10.0, +20.3] |
| AJ++ experts asked n256 - AJ++ single asked n256 | none top-10 | +4.0 [-0.6, +8.4] | +6.0 [-0.1, +12.3] |
| AJ++ experts asked n256 - A-lens = map asked (CE) n256 | none top-10 | +44.2 [+39.3, +49.0] | +40.7 [+33.9, +47.4] |
| map next_end (CE) n256 - tuned lens = map next_same (CE) n256 | none top-10 | -12.1 [-15.5, -9.0] | -13.8 [-19.7, -8.8] |
| AJ++ single asked n256 - control J++ single asked_nextword n256 | none top-10 | -7.5 [-11.2, -3.9] | -11.0 [-16.2, -6.5] |
| AJ++ experts asked n256 - control J++ experts asked_nextword n256 | none top-10 | -2.2 [-4.9, +0.8] | -2.1 [-5.1, +0.7] |
| AJ++ single asked n256 - control J++ single asked_reply n256 | none top-10 | -2.9 [-6.9, +1.1] | -5.1 [-10.0, +0.1] |
| AJ++ experts asked n256 - control J++ experts asked_reply n256 | none top-10 | -1.6 [-5.3, +2.2] | -1.5 [-6.4, +3.4] |

