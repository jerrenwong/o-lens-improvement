# x1 Table 2, n = 128: own-horizon targets beside asked (9B, held-out)

Own horizon: J++ next_all (input token through the continuation), trained map next_33 (averaged next-token distributions). Contrasts: asked minus own horizon per estimator; experts minus single on next_all.

Not scored yet: map next_33 (CE) n128 (`x1_9b_map__next_33__n128__ce`)

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n128 | 45.5 / 20.1 | 42.3 / 19.2 | **44.0** / 19.6 | 15.2 / 4.6 | `x1_9b_jpp_single__next_all__n128_f4_heldout` |
| J++ experts next_all n128 | 60.1 / 31.8 | 57.5 / 33.4 | **58.8** / 32.5 | 25.4 / 10.9 | `x1_9b_jpp_experts__next_all__n128_f4_heldout` |
| AJ++ single asked n128 | 52.7 / 22.9 | 47.2 / 21.9 | **50.0** / 22.4 | 18.2 / 6.1 | `x1_9b_jpp_single__asked__n128_f4_heldout` |
| AJ++ experts asked n128 | 55.6 / 34.7 | 49.1 / 33.2 | **52.4** / 34.0 | 26.5 / 13.5 | `x1_9b_jpp_experts__asked__n128_f4_heldout` |
| A-lens = map asked (CE) n128 | 5.6 / 0.0 | 5.2 / 0.2 | **5.4** / 0.1 | 1.7 / 0.0 | `x1_9b_map__asked__n128__ce_f4_heldout` |
| J++ released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n128 | not scored yet | | | | `x1_9b_jpp_single__next_all__n128_f1_heldout` |
| J++ experts next_all n128 | not scored yet | | | | `x1_9b_jpp_experts__next_all__n128_f1_heldout` |
| AJ++ single asked n128 | 50.0 / 22.4 | 43.2 / 21.7 | **46.6** / 22.0 | 16.6 / 6.0 | `x1_9b_jpp_single__asked__n128_f1_heldout` |
| AJ++ experts asked n128 | 53.6 / 34.6 | 48.1 / 33.0 | **50.9** / 33.8 | 24.9 / 12.7 | `x1_9b_jpp_experts__asked__n128_f1_heldout` |
| A-lens = map asked (CE) n128 | not scored yet | | | | `x1_9b_map__asked__n128__ce_f1_heldout` |
| J++ released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n128 | 31.3 / 14.5 | 29.3 / 11.5 | **30.3** / 13.0 | 7.8 / 2.5 | `x1_9b_jpp_single__next_all__n128_f4_heldout` |
| J++ experts next_all n128 | 53.8 / 26.3 | 53.4 / 25.6 | **53.6** / 26.0 | 21.7 / 8.4 | `x1_9b_jpp_experts__next_all__n128_f4_heldout` |
| AJ++ single asked n128 | 50.0 / 22.4 | 43.2 / 21.7 | **46.6** / 22.0 | 16.6 / 6.0 | `x1_9b_jpp_single__asked__n128_f4_heldout` |
| AJ++ experts asked n128 | 53.6 / 34.6 | 47.9 / 32.9 | **50.8** / 33.7 | 24.8 / 12.7 | `x1_9b_jpp_experts__asked__n128_f4_heldout` |
| A-lens = map asked (CE) n128 | 4.3 / 0.0 | 3.3 / 0.0 | **3.9** / 0.0 | 1.2 / 0.0 | `x1_9b_map__asked__n128__ce_f4_heldout` |
| J++ released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| J++ single next_all n128 | 5.5 | 5.4 | 5.4 | 7.0 | 25.5 | 30.9 | 26.9 |
| J++ experts next_all n128 | 15.9 | 17.6 | 22.8 | 19.3 | 38.6 | 35.0 | 28.9 |
| AJ++ single asked n128 | 10.3 | 17.1 | 20.9 | 16.4 | 18.0 | 25.0 | 19.7 |
| AJ++ experts asked n128 | 15.8 | 17.5 | 22.4 | 20.1 | 33.5 | 40.1 | 35.8 |
| A-lens = map asked (CE) n128 | 2.5 | 1.6 | 0.9 | 0.8 | 1.6 | 2.4 | 2.4 |
| J++ released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| J++ single next_all n128 | 2.4 | 88.9 | 60.0 | 6.2 | 62.3 |
| J++ experts next_all n128 | 28.0 | 92.6 | 76.1 | 7.8 | 89.6 |
| AJ++ single asked n128 | 24.4 | 81.5 | 65.8 | 10.9 | 67.5 |
| AJ++ experts asked n128 | 18.3 | 74.1 | 62.4 | 12.5 | 94.8 |
| A-lens = map asked (CE) n128 | 1.2 | 3.7 | 6.8 | 6.2 | 9.1 |
| J++ released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |

## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| AJ++ single asked n128 - J++ single next_all n128 | full top-10 | +6.0 [+1.2, +10.9] | +4.9 [-2.2, +12.0] |
| AJ++ experts asked n128 - J++ experts next_all n128 | full top-10 | -6.4 [-11.2, -1.8] | -8.4 [-15.6, -1.2] |
| J++ experts next_all n128 - J++ single next_all n128 | full top-10 | +14.9 [+11.4, +18.7] | +15.2 [+9.8, +20.9] |
| AJ++ single asked n128 - J++ single next_all n128 | full top-1 | +2.7 [-1.1, +6.6] | +2.7 [-3.2, +8.7] |
| AJ++ experts asked n128 - J++ experts next_all n128 | full top-1 | +1.5 [-2.3, +5.5] | -0.2 [-6.1, +5.6] |
| J++ experts next_all n128 - J++ single next_all n128 | full top-1 | +12.9 [+9.7, +16.2] | +14.2 [+10.2, +18.2] |
| AJ++ single asked n128 - J++ single next_all n128 | none top-10 | +16.3 [+11.5, +21.1] | +13.9 [+6.2, +21.3] |
| AJ++ experts asked n128 - J++ experts next_all n128 | none top-10 | -2.8 [-7.2, +1.4] | -5.4 [-12.0, +1.2] |
| J++ experts next_all n128 - J++ single next_all n128 | none top-10 | +23.2 [+19.0, +27.4] | +24.0 [+17.2, +30.9] |

