# x1 Table 3: plateau (2B, held-out)

Trained maps at n = all (constants on and off); Jacobian lenses at n = 256 (their curves are flat from 64 to 256); reference rows. Six pre-specified contrasts: asked minus next per estimator (trained map: next_same; Jacobians: next_end), experts minus single per target, AJ++ experts minus the trained A-lens (all).

Held-out items: 109 dev + 108 test = 217 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| map next_same all (CE) | 22.3 / 4.8 | 20.2 / 5.2 | **21.2** / 5.0 | 6.9 / 1.3 | `x1_2b_map__next_same__nall__ce_f4_heldout` |
| map next_same all (CE, no const) | 40.9 / 13.0 | 21.5 / 10.4 | **31.2** / 11.7 | 11.4 / 2.9 | `x1_2b_map__next_same__nall__ce__noconst_f4_heldout` |
| map asked all (CE) | 45.7 / 21.8 | 44.9 / 16.0 | **45.3** / 18.9 | 23.4 / 8.6 | `x1_2b_map__asked__nall__ce_f4_heldout` |
| map asked all (CE, no const) | 34.2 / 19.8 | 26.1 / 12.3 | **30.2** / 16.0 | 14.3 / 5.6 | `x1_2b_map__asked__nall__ce__noconst_f4_heldout` |
| J++ single next_end n256 | 47.5 / 20.1 | 31.7 / 16.6 | **39.6** / 18.4 | 15.7 / 5.7 | `x1_2b_jpp_single__next_end__n256_f4_heldout` |
| J++ experts next_end n256 | 43.4 / 26.4 | 41.2 / 19.6 | **42.3** / 23.0 | 17.5 / 8.2 | `x1_2b_jpp_experts__next_end__n256_f4_heldout` |
| J++ single next_all n256 | 43.5 / 23.7 | 35.0 / 16.6 | **39.2** / 20.1 | 15.5 / 5.8 | `x1_2b_jpp_single__next_all__n256_f4_heldout` |
| J++ experts next_all n256 | 46.2 / 29.6 | 37.7 / 19.6 | **42.0** / 24.6 | 19.3 / 10.2 | `x1_2b_jpp_experts__next_all__n256_f4_heldout` |
| J++ single asked n256 | 27.9 / 16.2 | 24.4 / 13.1 | **26.2** / 14.7 | 13.1 / 7.0 | `x1_2b_jpp_single__asked__n256_f4_heldout` |
| J++ experts asked n256 | 32.5 / 20.6 | 42.0 / 21.8 | **37.2** / 21.2 | 17.3 / 8.7 | `x1_2b_jpp_experts__asked__n256_f4_heldout` |
| J++ single asked_nextword n256 | 35.9 / 20.1 | 32.8 / 15.8 | **34.4** / 18.0 | 15.8 / 8.1 | `x1_2b_jpp_single__asked_nextword__n256_f4_heldout` |
| J++ experts asked_nextword n256 | 41.5 / 18.6 | 44.5 / 19.1 | **43.0** / 18.9 | 17.7 / 8.9 | `x1_2b_jpp_experts__asked_nextword__n256_f4_heldout` |
| J++ single asked_reply n256 | 37.8 / 21.9 | 32.9 / 17.3 | **35.3** / 19.6 | 18.2 / 10.3 | `x1_2b_jpp_single__asked_reply__n256_f4_heldout` |
| J++ experts asked_reply n256 | 42.4 / 29.4 | 40.4 / 23.2 | **41.4** / 26.3 | 22.5 / 13.4 | `x1_2b_jpp_experts__asked_reply__n256_f4_heldout` |
| logit lens | 27.5 / 10.2 | 16.0 / 5.4 | **21.7** / 7.8 | 5.5 / 1.7 | `x1_2b_ref_logit_f4_heldout` |
| J-lens (2B baseline file) | 42.9 / 23.1 | 32.4 / 13.2 | **37.7** / 18.2 | 14.0 / 5.1 | `x1_2b_ref_jlens_f4_heldout` |
| J++ (authors' recipe, 96 prompts) | 55.5 / 31.9 | 36.2 / 18.0 | **45.8** / 25.0 | 20.1 / 9.4 | `x1_2b_ref_jpp_f4_heldout` |
| A-lens 98k (w9) | 49.5 / 25.8 | 52.7 / 18.6 | **51.1** / 22.2 | 27.0 / 10.3 | `x1_2b_ref_alens98k_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| map next_same all (CE) | 21.4 / 4.8 | 19.9 / 5.2 | **20.7** / 5.0 | 6.7 / 1.3 | `x1_2b_map__next_same__nall__ce_f1_heldout` |
| map next_same all (CE, no const) | 40.3 / 13.0 | 20.0 / 10.4 | **30.2** / 11.7 | 10.8 / 2.9 | `x1_2b_map__next_same__nall__ce__noconst_f1_heldout` |
| map asked all (CE) | 45.7 / 21.8 | 44.9 / 16.0 | **45.3** / 18.9 | 23.3 / 8.6 | `x1_2b_map__asked__nall__ce_f1_heldout` |
| map asked all (CE, no const) | 34.2 / 19.8 | 26.1 / 11.2 | **30.2** / 15.5 | 14.2 / 5.3 | `x1_2b_map__asked__nall__ce__noconst_f1_heldout` |
| J++ single next_end n256 | 39.2 / 19.6 | 31.4 / 15.7 | **35.3** / 17.7 | 14.0 / 5.3 | `x1_2b_jpp_single__next_end__n256_f1_heldout` |
| J++ experts next_end n256 | 43.4 / 25.4 | 35.4 / 16.8 | **39.4** / 21.1 | 16.5 / 7.7 | `x1_2b_jpp_experts__next_end__n256_f1_heldout` |
| J++ single next_all n256 | 39.4 / 23.2 | 34.0 / 16.3 | **36.7** / 19.7 | 14.5 / 5.5 | `x1_2b_jpp_single__next_all__n256_f1_heldout` |
| J++ experts next_all n256 | 45.9 / 28.6 | 34.1 / 19.3 | **40.0** / 24.0 | 18.7 / 9.7 | `x1_2b_jpp_experts__next_all__n256_f1_heldout` |
| J++ single asked n256 | 27.6 / 15.1 | 21.1 / 11.8 | **24.4** / 13.4 | 12.2 / 6.6 | `x1_2b_jpp_single__asked__n256_f1_heldout` |
| J++ experts asked n256 | 32.2 / 20.1 | 41.5 / 21.3 | **36.8** / 20.7 | 16.7 / 8.5 | `x1_2b_jpp_experts__asked__n256_f1_heldout` |
| J++ single asked_nextword n256 | 35.6 / 19.3 | 32.5 / 15.0 | **34.1** / 17.1 | 15.1 / 7.3 | `x1_2b_jpp_single__asked_nextword__n256_f1_heldout` |
| J++ experts asked_nextword n256 | 40.9 / 17.5 | 42.5 / 19.1 | **41.7** / 18.3 | 16.9 / 8.5 | `x1_2b_jpp_experts__asked_nextword__n256_f1_heldout` |
| J++ single asked_reply n256 | 37.5 / 21.6 | 32.0 / 16.8 | **34.7** / 19.2 | 17.5 / 9.9 | `x1_2b_jpp_single__asked_reply__n256_f1_heldout` |
| J++ experts asked_reply n256 | 41.6 / 29.4 | 40.0 / 22.9 | **40.8** / 26.1 | 21.4 / 12.5 | `x1_2b_jpp_experts__asked_reply__n256_f1_heldout` |
| logit lens | 27.5 / 10.2 | 14.5 / 5.4 | **21.0** / 7.8 | 5.3 / 1.7 | `x1_2b_ref_logit_f1_heldout` |
| J-lens (2B baseline file) | 42.4 / 20.1 | 29.6 / 11.8 | **36.0** / 16.0 | 13.2 / 4.6 | `x1_2b_ref_jlens_f1_heldout` |
| J++ (authors' recipe, 96 prompts) | 52.5 / 29.4 | 31.5 / 17.7 | **42.0** / 23.6 | 18.7 / 8.8 | `x1_2b_ref_jpp_f1_heldout` |
| A-lens 98k (w9) | 49.2 / 25.8 | 52.7 / 18.6 | **51.0** / 22.2 | 26.8 / 10.2 | `x1_2b_ref_alens98k_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| map next_same all (CE) | 21.4 / 4.8 | 19.9 / 5.2 | **20.7** / 5.0 | 6.7 / 1.3 | `x1_2b_map__next_same__nall__ce_f4_heldout` |
| map next_same all (CE, no const) | 40.3 / 13.0 | 20.0 / 10.4 | **30.2** / 11.7 | 10.8 / 2.9 | `x1_2b_map__next_same__nall__ce__noconst_f4_heldout` |
| map asked all (CE) | 45.7 / 21.8 | 44.9 / 16.0 | **45.3** / 18.9 | 23.3 / 8.6 | `x1_2b_map__asked__nall__ce_f4_heldout` |
| map asked all (CE, no const) | 34.2 / 19.8 | 26.1 / 11.2 | **30.2** / 15.5 | 14.2 / 5.3 | `x1_2b_map__asked__nall__ce__noconst_f4_heldout` |
| J++ single next_end n256 | 36.7 / 17.8 | 28.9 / 11.7 | **32.8** / 14.8 | 11.7 / 3.6 | `x1_2b_jpp_single__next_end__n256_f4_heldout` |
| J++ experts next_end n256 | 42.2 / 15.7 | 30.3 / 16.0 | **36.2** / 15.9 | 14.8 / 6.1 | `x1_2b_jpp_experts__next_end__n256_f4_heldout` |
| J++ single next_all n256 | 35.7 / 18.4 | 31.3 / 10.8 | **33.5** / 14.6 | 10.5 / 3.3 | `x1_2b_jpp_single__next_all__n256_f4_heldout` |
| J++ experts next_all n256 | 44.8 / 27.3 | 31.5 / 17.6 | **38.2** / 22.5 | 17.5 / 9.2 | `x1_2b_jpp_experts__next_all__n256_f4_heldout` |
| J++ single asked n256 | 27.6 / 15.1 | 19.9 / 11.8 | **23.8** / 13.4 | 12.2 / 6.6 | `x1_2b_jpp_single__asked__n256_f4_heldout` |
| J++ experts asked n256 | 32.2 / 20.1 | 41.5 / 21.3 | **36.8** / 20.7 | 16.7 / 8.5 | `x1_2b_jpp_experts__asked__n256_f4_heldout` |
| J++ single asked_nextword n256 | 35.6 / 19.3 | 32.5 / 15.0 | **34.1** / 17.1 | 15.1 / 7.3 | `x1_2b_jpp_single__asked_nextword__n256_f4_heldout` |
| J++ experts asked_nextword n256 | 40.9 / 17.5 | 42.5 / 19.1 | **41.7** / 18.3 | 16.9 / 8.5 | `x1_2b_jpp_experts__asked_nextword__n256_f4_heldout` |
| J++ single asked_reply n256 | 37.5 / 21.6 | 31.7 / 16.8 | **34.6** / 19.2 | 17.5 / 9.9 | `x1_2b_jpp_single__asked_reply__n256_f4_heldout` |
| J++ experts asked_reply n256 | 41.6 / 29.4 | 40.0 / 22.9 | **40.8** / 26.1 | 21.4 / 12.5 | `x1_2b_jpp_experts__asked_reply__n256_f4_heldout` |
| logit lens | 27.5 / 10.2 | 14.5 / 5.4 | **21.0** / 7.8 | 5.1 / 1.6 | `x1_2b_ref_logit_f4_heldout` |
| J-lens (2B baseline file) | 41.1 / 19.6 | 28.6 / 10.9 | **34.8** / 15.2 | 11.0 / 4.0 | `x1_2b_ref_jlens_f4_heldout` |
| J++ (authors' recipe, 96 prompts) | 39.1 / 26.5 | 24.2 / 15.9 | **31.7** / 21.2 | 16.1 / 7.9 | `x1_2b_ref_jpp_f4_heldout` |
| A-lens 98k (w9) | 49.2 / 25.8 | 52.7 / 18.6 | **51.0** / 22.2 | 26.8 / 10.2 | `x1_2b_ref_alens98k_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L3 | L6 | L9 | L12 | L15 | L18 | L21 |
|---|---|---|---|---|---|---|---|
| map next_same all (CE) | 4.8 | 4.2 | 2.6 | 3.9 | 9.8 | 13.1 | 9.8 |
| map next_same all (CE, no const) | 5.9 | 9.9 | 8.4 | 11.4 | 10.3 | 21.6 | 12.1 |
| map asked all (CE) | 13.0 | 17.7 | 15.2 | 15.5 | 29.8 | 35.1 | 37.2 |
| map asked all (CE, no const) | 6.6 | 14.9 | 9.8 | 8.7 | 16.9 | 23.3 | 20.2 |
| J++ single next_end n256 | 13.6 | 12.6 | 8.0 | 10.5 | 21.5 | 23.2 | 20.6 |
| J++ experts next_end n256 | 13.4 | 16.2 | 14.2 | 11.3 | 21.7 | 27.0 | 18.8 |
| J++ single next_all n256 | 13.9 | 12.7 | 6.0 | 13.7 | 19.7 | 22.4 | 20.4 |
| J++ experts next_all n256 | 16.1 | 18.0 | 15.3 | 15.1 | 21.8 | 28.8 | 19.9 |
| J++ single asked n256 | 14.5 | 16.4 | 14.7 | 14.6 | 13.1 | 17.3 | 1.2 |
| J++ experts asked n256 | 14.8 | 16.7 | 16.3 | 16.4 | 14.5 | 20.5 | 22.0 |
| J++ single asked_nextword n256 | 15.1 | 17.7 | 16.6 | 16.1 | 13.3 | 21.3 | 10.4 |
| J++ experts asked_nextword n256 | 15.9 | 17.0 | 14.9 | 16.1 | 22.0 | 27.2 | 10.6 |
| J++ single asked_reply n256 | 17.4 | 17.4 | 16.5 | 18.9 | 17.5 | 21.2 | 18.4 |
| J++ experts asked_reply n256 | 18.7 | 18.4 | 19.8 | 21.7 | 28.2 | 27.7 | 22.7 |
| logit lens | 6.2 | 3.4 | 1.0 | 0.5 | 2.2 | 12.0 | 13.0 |
| J-lens (2B baseline file) | 6.3 | 8.9 | 5.5 | 10.6 | 18.3 | 26.5 | 22.1 |
| J++ (authors' recipe, 96 prompts) | 15.2 | 15.8 | 15.8 | 16.3 | 24.7 | 29.0 | 23.8 |
| A-lens 98k (w9) | 15.9 | 21.3 | 19.8 | 19.3 | 35.5 | 39.0 | 37.9 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| map next_same all (CE) | 0.0 | 21.9 | 45.3 | 0.0 | 39.0 |
| map next_same all (CE, no const) | 0.0 | 46.9 | 48.2 | 0.0 | 61.0 |
| map asked all (CE) | 22.0 | 84.4 | 57.8 | 0.0 | 62.3 |
| map asked all (CE, no const) | 3.7 | 62.5 | 30.2 | 0.0 | 54.5 |
| J++ single next_end n256 | 0.0 | 59.4 | 44.3 | 10.0 | 84.4 |
| J++ experts next_end n256 | 1.2 | 71.9 | 46.4 | 0.0 | 92.2 |
| J++ single next_all n256 | 0.0 | 65.6 | 48.7 | 0.0 | 81.8 |
| J++ experts next_all n256 | 4.9 | 65.6 | 52.3 | 0.0 | 87.0 |
| J++ single asked n256 | 8.5 | 21.9 | 18.8 | 0.0 | 81.8 |
| J++ experts asked n256 | 7.3 | 43.8 | 37.8 | 0.0 | 97.4 |
| J++ single asked_nextword n256 | 7.3 | 50.0 | 28.9 | 0.0 | 85.7 |
| J++ experts asked_nextword n256 | 8.5 | 68.8 | 35.7 | 10.0 | 92.2 |
| J++ single asked_reply n256 | 1.2 | 43.8 | 34.4 | 0.0 | 97.4 |
| J++ experts asked_reply n256 | 2.4 | 56.2 | 49.7 | 0.0 | 98.7 |
| logit lens | 0.0 | 46.9 | 21.6 | 0.0 | 40.3 |
| J-lens (2B baseline file) | 2.4 | 71.9 | 42.7 | 0.0 | 71.4 |
| J++ (authors' recipe, 96 prompts) | 8.5 | 68.8 | 54.9 | 10.0 | 87.0 |
| A-lens 98k (w9) | 24.4 | 84.4 | 66.7 | 10.0 | 70.1 |

## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| map asked all (CE) - map next_same all (CE) | full top-10 | +24.1 [+17.0, +30.5] | +24.7 [+16.3, +32.3] |
| J++ single asked n256 - J++ single next_end n256 | full top-10 | -13.4 [-21.4, -5.9] | -7.3 [-16.5, +2.0] |
| J++ experts asked n256 - J++ experts next_end n256 | full top-10 | -5.1 [-11.3, +1.4] | +0.8 [-8.7, +10.2] |
| J++ experts next_end n256 - J++ single next_end n256 | full top-10 | +2.7 [-4.2, +8.9] | +9.5 [+2.6, +17.1] |
| J++ experts asked n256 - J++ single asked n256 | full top-10 | +11.1 [+5.0, +17.0] | +17.5 [+10.0, +25.3] |
| J++ experts asked n256 - map asked all (CE) | full top-10 | -8.0 [-14.1, -1.9] | -2.9 [-11.1, +4.8] |
| map asked all (CE) - map next_same all (CE) | full top-1 | +13.9 [+9.5, +19.0] | +10.8 [+5.3, +17.4] |
| J++ single asked n256 - J++ single next_end n256 | full top-1 | -3.7 [-8.6, +1.4] | -3.4 [-7.4, +0.4] |
| J++ experts asked n256 - J++ experts next_end n256 | full top-1 | -1.8 [-7.8, +4.1] | +2.2 [-3.9, +7.2] |
| J++ experts next_end n256 - J++ single next_end n256 | full top-1 | +4.7 [+0.9, +9.1] | +3.0 [-2.1, +9.2] |
| J++ experts asked n256 - J++ single asked n256 | full top-1 | +6.5 [+4.0, +9.2] | +8.7 [+5.1, +12.9] |
| J++ experts asked n256 - map asked all (CE) | full top-1 | +2.3 [-2.6, +6.4] | +5.9 [-1.2, +11.9] |
| map asked all (CE) - map next_same all (CE) | bench top-10 | +24.6 [+17.7, +31.1] | +25.0 [+16.7, +32.6] |
| J++ single asked n256 - J++ single next_end n256 | bench top-10 | -10.9 [-16.6, -5.4] | -10.3 [-17.9, -3.4] |
| J++ experts asked n256 - J++ experts next_end n256 | bench top-10 | -2.6 [-10.0, +5.2] | +6.1 [-5.9, +17.0] |
| J++ experts next_end n256 - J++ single next_end n256 | bench top-10 | +4.1 [+1.4, +7.5] | +4.0 [-0.6, +9.8] |
| J++ experts asked n256 - J++ single asked n256 | bench top-10 | +12.5 [+6.2, +18.7] | +20.4 [+12.6, +27.9] |
| J++ experts asked n256 - map asked all (CE) | bench top-10 | -8.4 [-14.5, -2.3] | -3.4 [-11.7, +4.4] |
| map asked all (CE) - map next_same all (CE) | none top-10 | +24.6 [+17.7, +31.1] | +25.0 [+16.7, +32.6] |
| J++ single asked n256 - J++ single next_end n256 | none top-10 | -9.1 [-14.7, -3.6] | -9.0 [-16.6, -2.2] |
| J++ experts asked n256 - J++ experts next_end n256 | none top-10 | +0.6 [-7.5, +8.9] | +11.2 [-1.3, +22.4] |
| J++ experts next_end n256 - J++ single next_end n256 | none top-10 | +3.4 [+1.1, +5.8] | +1.4 [-1.6, +4.4] |
| J++ experts asked n256 - J++ single asked n256 | none top-10 | +13.1 [+6.5, +19.6] | +21.6 [+13.5, +29.2] |
| J++ experts asked n256 - map asked all (CE) | none top-10 | -8.4 [-14.5, -2.3] | -3.4 [-11.7, +4.4] |


## Extra contrasts (not pre-specified)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| map asked all (CE) - J++ experts next_all n256 | full top-10 | +3.3 [-2.6, +9.4] | +7.1 [-0.5, +14.9] |
| map asked all (CE) - J++ (authors' recipe, 96 prompts) | full top-10 | -0.6 [-7.9, +6.7] | +8.7 [-0.5, +17.3] |
| map asked all (CE) - A-lens 98k (w9) | full top-10 | -5.8 [-11.7, -0.7] | -7.8 [-17.4, +0.1] |
| J++ experts next_all n256 - J++ (authors' recipe, 96 prompts) | full top-10 | -3.9 [-10.5, +2.5] | +1.5 [-7.2, +10.9] |
| map asked all (CE) - map asked_nextword all (CE) | full top-10 | +3.2 [-4.8, +10.9] | +10.2 [+0.4, +18.9] |
| map asked n16384 (CE) - map asked_nextword n16384 (CE) | full top-10 | +4.0 [-3.3, +11.2] | +8.6 [+2.6, +15.5] |
| map asked all (CE) - J++ experts next_all n256 | full top-1 | -5.7 [-11.9, +0.7] | -3.6 [-9.6, +3.5] |
| map asked all (CE) - J++ (authors' recipe, 96 prompts) | full top-1 | -6.0 [-11.7, -0.3] | -2.1 [-8.2, +5.4] |
| map asked all (CE) - A-lens 98k (w9) | full top-1 | -3.3 [-5.3, -1.4] | -2.6 [-5.6, +0.4] |
| J++ experts next_all n256 - J++ (authors' recipe, 96 prompts) | full top-1 | -0.3 [-3.8, +2.6] | +1.6 [-1.3, +4.5] |
| map asked all (CE) - map asked_nextword all (CE) | full top-1 | -1.5 [-8.4, +4.9] | +3.2 [-3.0, +10.5] |
| map asked n16384 (CE) - map asked_nextword n16384 (CE) | full top-1 | +3.6 [-1.4, +8.3] | +4.2 [+1.1, +7.4] |
| map asked all (CE) - J++ experts next_all n256 | bench top-10 | +5.3 [-1.0, +11.7] | +10.8 [+2.8, +19.0] |
| map asked all (CE) - J++ (authors' recipe, 96 prompts) | bench top-10 | +3.3 [-4.3, +10.8] | +13.4 [+5.1, +21.2] |
| map asked all (CE) - A-lens 98k (w9) | bench top-10 | -5.7 [-11.5, -0.6] | -7.8 [-17.4, +0.1] |
| J++ experts next_all n256 - J++ (authors' recipe, 96 prompts) | bench top-10 | -2.0 [-8.2, +3.7] | +2.6 [-6.1, +11.4] |
| map asked all (CE) - map asked_nextword all (CE) | bench top-10 | +4.6 [-3.9, +12.7] | +12.7 [+2.1, +22.2] |
| map asked n16384 (CE) - map asked_nextword n16384 (CE) | bench top-10 | +4.3 [-3.1, +11.4] | +8.6 [+2.6, +15.5] |
| map asked all (CE) - J++ experts next_all n256 | none top-10 | +7.1 [+0.7, +13.7] | +13.4 [+5.2, +21.7] |
| map asked all (CE) - J++ (authors' recipe, 96 prompts) | none top-10 | +13.6 [+7.6, +19.7] | +20.6 [+12.5, +28.0] |
| map asked all (CE) - A-lens 98k (w9) | none top-10 | -5.7 [-11.5, -0.6] | -7.8 [-17.4, +0.1] |
| J++ experts next_all n256 - J++ (authors' recipe, 96 prompts) | none top-10 | +6.5 [+1.9, +11.6] | +7.3 [+1.0, +14.6] |
| map asked all (CE) - map asked_nextword all (CE) | none top-10 | +4.6 [-3.9, +12.7] | +12.7 [+2.1, +22.2] |
| map asked n16384 (CE) - map asked_nextword n16384 (CE) | none top-10 | +4.3 [-3.1, +11.4] | +8.6 [+2.6, +15.5] |

(Mean over layers is not bootstrapped: r2_boot's statistic is the best-over-layers score.)

## Trained A-lens (map asked, CE) minus AJ++ experts n256, pooled full-filter top-10, by n

- map asked n64: -31.1 [-37.3, -24.2]
- map asked n128: -30.3 [-36.0, -24.6]
- map asked n256: -18.8 [-26.7, -10.3]
- map asked n512: -15.8 [-22.8, -8.7]
- map asked n1024: -7.2 [-14.8, +0.8]
- map asked n4096: -0.9 [-8.0, +5.9]
- map asked n16384: +6.6 [-1.1, +14.3]
- map asked nall: +8.0 [+1.9, +14.1]

Smallest n at which the interval includes 0 (or lies above): map asked n1024.
