# t5 set A: held-out (156 dev + 153 test), full filter

- check alpha 0: `t5_9b_a1_al0_none` vs `x1_9b_ref_jpp`: 3395 of 3395 rows matched, ranks equal on 1497, max |diff| 894
- check alpha 0: `t5_9b_a2_al0_none` vs `x1_9b_ref_alens98k`: 3395 of 3395 rows matched, ranks equal on 3328, max |diff| 128

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ raw | 61.4 / 38.7 | 59.1 / 37.4 | **60.3** / 38.1 | 28.6 / 12.8 | `t5_9b_a1_al0_none_f4_heldout` |
| A-lens raw | 65.2 / 39.3 | 61.7 / 38.2 | **63.5** / 38.8 | 37.6 / 14.2 | `t5_9b_a2_al0_none_f4_heldout` |
| J++ + A (A centred) raw | 67.2 / 46.6 | 66.8 / 43.4 | **67.0** / 45.0 | 39.4 / 17.0 | `t5_9b_a3_al0_none_f4_heldout` |
| J++ a=1 none | 29.9 / 14.0 | 30.5 / 12.6 | **30.2** / 13.3 | 9.1 / 3.0 | `t5_9b_a1_al1_none_f4_heldout` |
| A-lens a=1 none | 22.9 / 7.3 | 30.9 / 8.0 | **26.8** / 7.6 | 7.3 / 1.9 | `t5_9b_a2_al1_none_f4_heldout` |
| J++ + A (A centred) a=1 none | 61.8 / 37.9 | 60.7 / 37.8 | **61.4** / 37.9 | 28.0 / 11.9 | `t5_9b_a3_al1_none_f4_heldout` |
| J++ + A (both centred) a=1 none | 35.4 / 14.0 | 36.7 / 17.2 | **36.0** / 15.6 | 11.3 / 3.6 | `t5_9b_a4_al1_none_f4_heldout` |
| J++ a=0.5 none | 52.7 / 27.6 | 49.6 / 26.5 | **51.2** / 27.1 | 19.5 / 7.9 | `t5_9b_a1_al0.5_none_f4_heldout` |
| A-lens a=0.5 none | 61.4 / 29.2 | 55.6 / 30.7 | **58.6** / 29.9 | 27.4 / 9.0 | `t5_9b_a2_al0.5_none_f4_heldout` |
| J++ + A (A centred) a=0.5 none | 65.3 / 41.8 | 64.6 / 42.8 | **65.0** / 42.4 | 34.9 / 15.3 | `t5_9b_a3_al0.5_none_f4_heldout` |
| J++ + A (both centred) a=0.5 none | 63.4 / 40.4 | 60.9 / 40.0 | **62.2** / 40.2 | 30.6 / 13.0 | `t5_9b_a4_al0.5_none_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ raw | not scored yet | | | | `t5_9b_a1_al0_none_f1_heldout` |
| A-lens raw | not scored yet | | | | `t5_9b_a2_al0_none_f1_heldout` |
| J++ + A (A centred) raw | not scored yet | | | | `t5_9b_a3_al0_none_f1_heldout` |
| J++ a=1 none | not scored yet | | | | `t5_9b_a1_al1_none_f1_heldout` |
| A-lens a=1 none | not scored yet | | | | `t5_9b_a2_al1_none_f1_heldout` |
| J++ + A (A centred) a=1 none | not scored yet | | | | `t5_9b_a3_al1_none_f1_heldout` |
| J++ + A (both centred) a=1 none | not scored yet | | | | `t5_9b_a4_al1_none_f1_heldout` |
| J++ a=0.5 none | not scored yet | | | | `t5_9b_a1_al0.5_none_f1_heldout` |
| A-lens a=0.5 none | not scored yet | | | | `t5_9b_a2_al0.5_none_f1_heldout` |
| J++ + A (A centred) a=0.5 none | not scored yet | | | | `t5_9b_a3_al0.5_none_f1_heldout` |
| J++ + A (both centred) a=0.5 none | not scored yet | | | | `t5_9b_a4_al0.5_none_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ raw | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 23.9 / 9.8 | `t5_9b_a1_al0_none_f4_heldout` |
| A-lens raw | 65.2 / 38.8 | 61.5 / 36.7 | **63.4** / 37.8 | 37.1 / 14.0 | `t5_9b_a2_al0_none_f4_heldout` |
| J++ + A (A centred) raw | 66.5 / 45.1 | 64.9 / 41.3 | **65.8** / 43.3 | 36.8 / 16.1 | `t5_9b_a3_al0_none_f4_heldout` |
| J++ a=1 none | 26.7 / 10.5 | 24.5 / 9.0 | **25.6** / 9.8 | 6.9 / 2.0 | `t5_9b_a1_al1_none_f4_heldout` |
| A-lens a=1 none | 19.5 / 7.3 | 28.3 / 7.5 | **23.8** / 7.4 | 6.7 / 1.9 | `t5_9b_a2_al1_none_f4_heldout` |
| J++ + A (A centred) a=1 none | 57.5 / 35.0 | 55.6 / 32.4 | **56.6** / 33.7 | 23.4 / 10.0 | `t5_9b_a3_al1_none_f4_heldout` |
| J++ + A (both centred) a=1 none | 31.9 / 10.6 | 30.9 / 12.4 | **31.4** / 11.5 | 9.0 / 2.6 | `t5_9b_a4_al1_none_f4_heldout` |
| J++ a=0.5 none | 44.2 / 21.9 | 43.8 / 20.4 | **44.0** / 21.2 | 15.6 / 5.5 | `t5_9b_a1_al0.5_none_f4_heldout` |
| A-lens a=0.5 none | 61.4 / 28.6 | 55.6 / 29.2 | **58.6** / 28.9 | 27.1 / 8.8 | `t5_9b_a2_al0.5_none_f4_heldout` |
| J++ + A (A centred) a=0.5 none | 64.8 / 40.6 | 63.1 / 39.7 | **64.0** / 40.2 | 32.7 / 14.1 | `t5_9b_a3_al0.5_none_f4_heldout` |
| J++ + A (both centred) a=0.5 none | 62.8 / 37.5 | 60.2 / 35.4 | **61.6** / 36.5 | 27.7 / 11.6 | `t5_9b_a4_al0.5_none_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| J++ raw | 17.0 | 22.5 | 27.7 | 21.2 | 36.8 | 41.4 | 34.0 |
| A-lens raw | 19.7 | 30.6 | 29.2 | 30.1 | 50.5 | 51.8 | 51.4 |
| J++ + A (A centred) raw | 21.0 | 32.9 | 33.7 | 32.1 | 53.3 | 53.1 | 49.5 |
| J++ a=1 none | 10.9 | 6.7 | 6.2 | 7.1 | 10.6 | 12.3 | 9.7 |
| A-lens a=1 none | 2.6 | 5.1 | 2.7 | 3.9 | 7.7 | 16.4 | 12.7 |
| J++ + A (A centred) a=1 none | 16.9 | 21.7 | 24.3 | 19.5 | 41.3 | 40.9 | 31.7 |
| J++ + A (both centred) a=1 none | 12.7 | 8.2 | 6.9 | 6.4 | 14.9 | 17.7 | 12.1 |
| J++ a=0.5 none | 16.4 | 14.3 | 13.3 | 16.2 | 27.1 | 27.3 | 21.9 |
| A-lens a=0.5 none | 12.4 | 18.4 | 16.3 | 14.7 | 42.8 | 45.4 | 41.7 |
| J++ + A (A centred) a=0.5 none | 19.0 | 26.4 | 30.4 | 25.3 | 49.6 | 50.6 | 43.0 |
| J++ + A (both centred) a=0.5 none | 19.1 | 23.6 | 24.4 | 18.7 | 46.8 | 44.6 | 36.8 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| J++ raw | 30.5 | 90.7 | 72.7 | 12.5 | 94.8 |
| A-lens raw | 47.6 | 94.4 | 79.7 | 20.3 | 75.3 |
| J++ + A (A centred) raw | 47.6 | 94.4 | 79.2 | 20.3 | 93.5 |
| J++ a=1 none | 6.1 | 53.7 | 24.9 | 1.6 | 64.9 |
| A-lens a=1 none | 25.6 | 42.6 | 29.7 | 6.2 | 29.9 |
| J++ + A (A centred) a=1 none | 37.8 | 88.9 | 69.6 | 15.6 | 94.8 |
| J++ + A (both centred) a=1 none | 17.1 | 59.3 | 28.7 | 6.2 | 68.8 |
| J++ a=0.5 none | 19.5 | 79.6 | 55.4 | 9.4 | 92.2 |
| A-lens a=0.5 none | 42.7 | 87.0 | 72.0 | 17.2 | 74.0 |
| J++ + A (A centred) a=0.5 none | 47.6 | 90.7 | 76.1 | 15.6 | 94.8 |
| J++ + A (both centred) a=0.5 none | 39.0 | 87.0 | 71.9 | 17.2 | 96.1 |
