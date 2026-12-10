# x1 Table 2, n = 256: own-horizon targets beside asked (9B, held-out)

Own horizon: J++ next_all (input token through the continuation), trained map next_33 (averaged next-token distributions). Contrasts: asked minus own horizon per estimator; experts minus single on next_all.

Not scored yet: J++ single next_all n256 (`x1_9b_jpp_single__next_all__n256`); J++ experts next_all n256 (`x1_9b_jpp_experts__next_all__n256`); map next_33 (CE) n256 (`x1_9b_map__next_33__n256__ce`); AJ++ single asked n256 (`x1_9b_jpp_single__asked__n256`); AJ++ experts asked n256 (`x1_9b_jpp_experts__asked__n256`); A-lens = map asked (CE) n256 (`x1_9b_map__asked__n256__ce`)

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| J++ released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| J++ released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |

