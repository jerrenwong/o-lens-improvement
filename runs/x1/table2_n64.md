# x1 Table 2, n = 64: own-horizon targets beside asked (9B, held-out)

Own horizon: J++ next_all (input token through the continuation), trained map next_33 (averaged next-token distributions). Contrasts: asked minus own horizon per estimator; experts minus single on next_all.

Not scored yet: map next_33 (CE) n64 (`x1_9b_map__next_33__n64__ce`)

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n64 | 45.5 / 19.9 | 40.9 / 18.8 | **43.3** / 19.4 | 15.3 / 4.5 | `x1_9b_jpp_single__next_all__n64_f4_heldout` |
| J++ experts next_all n64 | 58.4 / 29.7 | 55.7 / 32.0 | **57.1** / 30.8 | 23.4 / 10.0 | `x1_9b_jpp_experts__next_all__n64_f4_heldout` |
| AJ++ single asked n64 | 51.7 / 21.5 | 47.1 / 21.0 | **49.5** / 21.2 | 17.8 / 5.7 | `x1_9b_jpp_single__asked__n64_f4_heldout` |
| AJ++ experts asked n64 | 54.1 / 31.6 | 53.6 / 31.2 | **53.8** / 31.4 | 24.3 / 12.7 | `x1_9b_jpp_experts__asked__n64_f4_heldout` |
| A-lens = map asked (CE) n64 | 5.3 / 0.5 | 3.4 / 0.2 | **4.4** / 0.3 | 1.5 / 0.0 | `x1_9b_map__asked__n64__ce_f4_heldout` |
| J++ released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n64 | 42.6 / 18.9 | 39.7 / 16.2 | **41.2** / 17.6 | 12.9 / 4.1 | `x1_9b_jpp_single__next_all__n64_f1_heldout` |
| J++ experts next_all n64 | 57.2 / 29.2 | 55.7 / 30.5 | **56.5** / 29.8 | 22.2 / 9.6 | `x1_9b_jpp_experts__next_all__n64_f1_heldout` |
| AJ++ single asked n64 | 47.8 / 21.2 | 44.6 / 21.0 | **46.2** / 21.0 | 15.4 / 5.6 | `x1_9b_jpp_single__asked__n64_f1_heldout` |
| AJ++ experts asked n64 | 52.7 / 30.2 | 48.9 / 31.0 | **50.8** / 30.6 | 23.0 / 12.2 | `x1_9b_jpp_experts__asked__n64_f1_heldout` |
| A-lens = map asked (CE) n64 | not scored yet | | | | `x1_9b_map__asked__n64__ce_f1_heldout` |
| J++ released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ single next_all n64 | 32.3 / 14.1 | 29.5 / 10.6 | **30.9** / 12.4 | 7.9 / 2.4 | `x1_9b_jpp_single__next_all__n64_f4_heldout` |
| J++ experts next_all n64 | 56.2 / 28.0 | 55.3 / 29.1 | **55.8** / 28.5 | 20.5 / 8.7 | `x1_9b_jpp_experts__next_all__n64_f4_heldout` |
| AJ++ single asked n64 | 47.8 / 21.2 | 44.6 / 21.0 | **46.2** / 21.0 | 15.4 / 5.6 | `x1_9b_jpp_single__asked__n64_f4_heldout` |
| AJ++ experts asked n64 | 52.3 / 29.7 | 48.9 / 31.0 | **50.7** / 30.3 | 22.8 / 12.1 | `x1_9b_jpp_experts__asked__n64_f4_heldout` |
| A-lens = map asked (CE) n64 | 3.6 / 0.5 | 2.3 / 0.0 | **3.0** / 0.2 | 1.1 / 0.0 | `x1_9b_map__asked__n64__ce_f4_heldout` |
| J++ released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| J++ single next_all n64 | 4.9 | 6.1 | 5.8 | 7.3 | 25.2 | 30.5 | 26.9 |
| J++ experts next_all n64 | 14.8 | 19.4 | 22.0 | 19.5 | 33.0 | 33.5 | 21.5 |
| AJ++ single asked n64 | 8.5 | 15.7 | 20.1 | 17.2 | 17.3 | 25.5 | 20.4 |
| AJ++ experts asked n64 | 15.2 | 16.2 | 21.2 | 19.1 | 33.4 | 37.0 | 27.9 |
| A-lens = map asked (CE) n64 | 1.5 | 1.6 | 0.8 | 0.7 | 1.6 | 2.4 | 1.7 |
| J++ released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| J++ single next_all n64 | 2.4 | 88.9 | 60.6 | 4.7 | 59.7 |
| J++ experts next_all n64 | 26.8 | 85.2 | 76.0 | 7.8 | 89.6 |
| AJ++ single asked n64 | 25.6 | 81.5 | 66.0 | 9.4 | 64.9 |
| AJ++ experts asked n64 | 19.5 | 77.8 | 66.2 | 9.4 | 96.1 |
| A-lens = map asked (CE) n64 | 3.7 | 3.7 | 4.7 | 4.7 | 5.2 |
| J++ released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |

## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| AJ++ single asked n64 - J++ single next_all n64 | full top-10 | +6.2 [+1.5, +10.9] | +6.2 [-0.8, +13.2] |
| AJ++ experts asked n64 - J++ experts next_all n64 | full top-10 | -3.3 [-7.7, +1.0] | -2.1 [-6.6, +3.0] |
| J++ experts next_all n64 - J++ single next_all n64 | full top-10 | +13.8 [+10.2, +17.4] | +14.8 [+10.4, +19.4] |
| AJ++ single asked n64 - J++ single next_all n64 | full top-1 | +1.8 [-2.3, +6.0] | +2.2 [-3.8, +8.2] |
| AJ++ experts asked n64 - J++ experts next_all n64 | full top-1 | +0.5 [-4.0, +5.2] | -0.8 [-8.2, +6.6] |
| J++ experts next_all n64 - J++ single next_all n64 | full top-1 | +11.5 [+7.9, +14.9] | +13.2 [+9.2, +17.4] |
| AJ++ single asked n64 - J++ single next_all n64 | bench top-10 | +5.0 [+0.5, +9.5] | +5.0 [-1.7, +11.5] |
| AJ++ experts asked n64 - J++ experts next_all n64 | bench top-10 | -5.6 [-10.3, -0.9] | -6.8 [-13.4, -0.2] |
| J++ experts next_all n64 - J++ single next_all n64 | bench top-10 | +15.3 [+11.5, +19.2] | +16.0 [+11.5, +20.7] |
| AJ++ single asked n64 - J++ single next_all n64 | none top-10 | +15.3 [+10.8, +19.7] | +15.1 [+8.4, +21.9] |
| AJ++ experts asked n64 - J++ experts next_all n64 | none top-10 | -5.1 [-9.8, -0.4] | -6.4 [-13.1, +0.1] |
| J++ experts next_all n64 - J++ single next_all n64 | none top-10 | +24.8 [+20.9, +28.9] | +25.8 [+21.0, +30.8] |

