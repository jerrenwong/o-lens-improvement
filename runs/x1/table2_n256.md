# x1 Table 2, n = 256: own-horizon targets beside asked (9B, held-out)

Own horizon: J++ next_all (input token through the continuation), trained map next_33 (averaged next-token distributions). Contrasts: asked minus own horizon per estimator; experts minus single on next_all.

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n256 | 45.7 / 19.9 | 41.3 / 18.1 | **43.6** / 19.0 | 15.1 / 4.6 | `x1_9b_jpp_single__next_all__n256_f4_heldout` |
| J++ experts next_all n256 | 62.7 / 34.8 | 57.2 / 31.8 | **60.0** / 33.3 | 26.6 / 11.6 | `x1_9b_jpp_experts__next_all__n256_f4_heldout` |
| map next_33 (CE) n256 | 1.5 / 0.0 | 0.7 / 0.0 | **1.1** / 0.0 | 0.2 / 0.0 | `x1_9b_map__next_33__n256__ce_f4_heldout` |
| AJ++ single asked n256 | 53.4 / 23.1 | 47.4 / 21.0 | **50.4** / 22.1 | 18.4 / 6.1 | `x1_9b_jpp_single__asked__n256_f4_heldout` |
| AJ++ experts asked n256 | 54.7 / 35.7 | 50.1 / 31.5 | **52.5** / 33.7 | 24.6 / 13.3 | `x1_9b_jpp_experts__asked__n256_f4_heldout` |
| A-lens = map asked (CE) n256 | 5.7 / 0.7 | 12.7 / 2.4 | **9.1** / 1.5 | 3.9 / 0.4 | `x1_9b_map__asked__n256__ce_f4_heldout` |
| J++ released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n256 | 42.4 / 18.7 | 40.1 / 15.7 | **41.3** / 17.2 | 12.7 / 4.3 | `x1_9b_jpp_single__next_all__n256_f1_heldout` |
| J++ experts next_all n256 | 61.2 / 33.8 | 56.7 / 31.8 | **59.0** / 32.8 | 24.7 / 11.3 | `x1_9b_jpp_experts__next_all__n256_f1_heldout` |
| map next_33 (CE) n256 | 1.0 / 0.0 | 0.5 / 0.0 | **0.8** / 0.0 | 0.1 / 0.0 | `x1_9b_map__next_33__n256__ce_f1_heldout` |
| AJ++ single asked n256 | 50.4 / 22.6 | 42.7 / 20.8 | **46.6** / 21.7 | 16.4 / 5.9 | `x1_9b_jpp_single__asked__n256_f1_heldout` |
| AJ++ experts asked n256 | 52.5 / 33.8 | 48.7 / 30.8 | **50.6** / 32.3 | 23.1 / 12.5 | `x1_9b_jpp_experts__asked__n256_f1_heldout` |
| A-lens = map asked (CE) n256 | 4.9 / 0.5 | 8.2 / 2.2 | **6.5** / 1.4 | 3.1 / 0.4 | `x1_9b_map__asked__n256__ce_f1_heldout` |
| J++ released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n256 | 30.6 / 14.3 | 28.8 / 11.0 | **29.7** / 12.7 | 7.7 / 2.4 | `x1_9b_jpp_single__next_all__n256_f4_heldout` |
| J++ experts next_all n256 | 59.9 / 29.6 | 53.7 / 28.2 | **56.9** / 28.9 | 23.3 / 10.0 | `x1_9b_jpp_experts__next_all__n256_f4_heldout` |
| map next_33 (CE) n256 | 1.0 / 0.0 | 0.5 / 0.0 | **0.8** / 0.0 | 0.1 / 0.0 | `x1_9b_map__next_33__n256__ce_f4_heldout` |
| AJ++ single asked n256 | 50.4 / 22.6 | 42.7 / 20.8 | **46.6** / 21.7 | 16.4 / 5.9 | `x1_9b_jpp_single__asked__n256_f4_heldout` |
| AJ++ experts asked n256 | 52.5 / 33.8 | 48.7 / 30.8 | **50.6** / 32.3 | 23.1 / 12.5 | `x1_9b_jpp_experts__asked__n256_f4_heldout` |
| A-lens = map asked (CE) n256 | 4.9 / 0.5 | 8.0 / 2.2 | **6.4** / 1.4 | 3.1 / 0.4 | `x1_9b_map__asked__n256__ce_f4_heldout` |
| J++ released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| J++ single next_all n256 | 5.8 | 5.5 | 5.3 | 7.0 | 24.9 | 30.5 | 26.9 |
| J++ experts next_all n256 | 14.4 | 19.5 | 22.6 | 23.2 | 39.2 | 40.2 | 27.4 |
| map next_33 (CE) n256 | 0.8 | 0.0 | 0.3 | 0.0 | 0.0 | 0.0 | 0.1 |
| AJ++ single asked n256 | 11.4 | 17.0 | 20.7 | 16.8 | 18.4 | 24.7 | 19.5 |
| AJ++ experts asked n256 | 17.0 | 17.3 | 18.7 | 17.2 | 32.7 | 32.0 | 37.1 |
| A-lens = map asked (CE) n256 | 2.7 | 3.9 | 2.7 | 3.7 | 4.4 | 5.8 | 4.1 |
| J++ released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| J++ single next_all n256 | 2.4 | 88.9 | 60.6 | 6.2 | 59.7 |
| J++ experts next_all n256 | 30.5 | 88.9 | 74.4 | 14.1 | 92.2 |
| map next_33 (CE) n256 | 0.0 | 0.0 | 0.4 | 0.0 | 5.2 |
| AJ++ single asked n256 | 26.8 | 81.5 | 64.1 | 10.9 | 68.8 |
| AJ++ experts asked n256 | 22.0 | 74.1 | 58.1 | 10.9 | 97.4 |
| A-lens = map asked (CE) n256 | 4.9 | 3.7 | 14.0 | 6.2 | 16.9 |
| J++ released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |

## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| AJ++ single asked n256 - J++ single next_all n256 | full top-10 | +6.9 [+2.2, +11.5] | +6.1 [-0.8, +13.1] |
| AJ++ experts asked n256 - J++ experts next_all n256 | full top-10 | -7.5 [-12.3, -3.1] | -7.1 [-13.4, -0.6] |
| A-lens = map asked (CE) n256 - map next_33 (CE) n256 | full top-10 | +8.0 [+5.4, +11.0] | +12.0 [+7.4, +17.2] |
| J++ experts next_all n256 - J++ single next_all n256 | full top-10 | +16.4 [+12.9, +20.0] | +15.9 [+11.0, +21.0] |
| AJ++ single asked n256 - J++ single next_all n256 | full top-1 | +3.1 [-1.7, +7.8] | +2.9 [-3.7, +9.7] |
| AJ++ experts asked n256 - J++ experts next_all n256 | full top-1 | +0.3 [-3.7, +4.4] | -0.3 [-6.6, +6.0] |
| A-lens = map asked (CE) n256 - map next_33 (CE) n256 | full top-1 | +1.5 [+0.4, +2.8] | +2.4 [+0.5, +4.8] |
| J++ experts next_all n256 - J++ single next_all n256 | full top-1 | +14.3 [+10.2, +18.5] | +13.7 [+8.0, +19.5] |
| AJ++ single asked n256 - J++ single next_all n256 | bench top-10 | +5.3 [+0.4, +10.1] | +2.6 [-5.0, +10.1] |
| AJ++ experts asked n256 - J++ experts next_all n256 | bench top-10 | -8.4 [-13.3, -3.8] | -8.0 [-14.6, -1.3] |
| A-lens = map asked (CE) n256 - map next_33 (CE) n256 | bench top-10 | +5.7 [+3.4, +8.1] | +7.7 [+4.2, +11.4] |
| J++ experts next_all n256 - J++ single next_all n256 | bench top-10 | +17.7 [+13.9, +21.7] | +16.6 [+11.4, +21.7] |
| AJ++ single asked n256 - J++ single next_all n256 | none top-10 | +16.9 [+12.0, +21.6] | +13.9 [+6.4, +21.4] |
| AJ++ experts asked n256 - J++ experts next_all n256 | none top-10 | -6.3 [-10.7, -1.8] | -5.0 [-10.7, +1.0] |
| A-lens = map asked (CE) n256 - map next_33 (CE) n256 | none top-10 | +5.6 [+3.3, +8.0] | +7.5 [+4.0, +11.3] |
| J++ experts next_all n256 - J++ single next_all n256 | none top-10 | +27.1 [+23.1, +31.1] | +24.8 [+18.7, +30.6] |

