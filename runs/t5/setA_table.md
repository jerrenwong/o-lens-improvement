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
| J++ a=1 other | 48.3 / 24.0 | 46.0 / 25.5 | **47.2** / 24.7 | 18.4 / 6.2 | `t5_9b_a1_al1_other_f4_heldout` |
| A-lens a=1 other | 39.9 / 17.4 | 42.9 / 18.9 | **41.4** / 18.1 | 19.3 / 5.7 | `t5_9b_a2_al1_other_f4_heldout` |
| J++ + A (A centred) a=1 other | 62.6 / 39.9 | 60.4 / 39.4 | **61.5** / 39.6 | 32.8 / 14.3 | `t5_9b_a3_al1_other_f4_heldout` |
| J++ + A (both centred) a=1 other | 52.5 / 26.3 | 49.0 / 24.7 | **50.8** / 25.5 | 22.9 / 8.4 | `t5_9b_a4_al1_other_f4_heldout` |
| J++ a=0.5 other | 59.5 / 34.5 | 52.4 / 31.5 | **56.0** / 33.0 | 25.1 / 10.3 | `t5_9b_a1_al0.5_other_f4_heldout` |
| A-lens a=0.5 other | 61.8 / 33.6 | 55.3 / 35.1 | **58.6** / 34.3 | 33.1 / 12.1 | `t5_9b_a2_al0.5_other_f4_heldout` |
| J++ + A (A centred) a=0.5 other | 65.2 / 44.9 | 66.1 / 42.5 | **65.7** / 43.7 | 37.2 / 16.6 | `t5_9b_a3_al0.5_other_f4_heldout` |
| J++ + A (both centred) a=0.5 other | 64.3 / 41.4 | 60.9 / 39.5 | **62.6** / 40.4 | 34.7 / 15.3 | `t5_9b_a4_al0.5_other_f4_heldout` |
| J++ a=1 dsmean | 51.4 / 27.5 | 48.4 / 27.7 | **50.0** / 27.6 | 21.6 / 7.7 | `t5_9b_a1_al1_dsmean_f4_heldout` |
| A-lens a=1 dsmean | 51.7 / 21.8 | 43.4 / 22.6 | **47.7** / 22.2 | 22.5 / 7.9 | `t5_9b_a2_al1_dsmean_f4_heldout` |
| J++ + A (A centred) a=1 dsmean | 63.5 / 40.1 | 59.3 / 40.4 | **61.5** / 40.3 | 33.7 / 14.7 | `t5_9b_a3_al1_dsmean_f4_heldout` |
| J++ + A (both centred) a=1 dsmean | 57.3 / 30.3 | 52.4 / 30.7 | **54.9** / 30.5 | 25.9 / 10.4 | `t5_9b_a4_al1_dsmean_f4_heldout` |
| J++ a=0.5 dsmean | 58.3 / 33.7 | 57.3 / 31.4 | **57.9** / 32.5 | 26.2 / 10.7 | `t5_9b_a1_al0.5_dsmean_f4_heldout` |
| A-lens a=0.5 dsmean | 62.6 / 35.2 | 54.9 / 35.9 | **58.8** / 35.6 | 34.0 / 12.7 | `t5_9b_a2_al0.5_dsmean_f4_heldout` |
| J++ + A (A centred) a=0.5 dsmean | 65.2 / 44.2 | 64.6 / 42.8 | **65.0** / 43.5 | 37.3 / 16.5 | `t5_9b_a3_al0.5_dsmean_f4_heldout` |
| J++ + A (both centred) a=0.5 dsmean | 64.8 / 43.1 | 59.3 / 41.4 | **62.1** / 42.3 | 35.4 / 15.4 | `t5_9b_a4_al0.5_dsmean_f4_heldout` |
| J++ a=1 random | 53.5 / 28.9 | 50.4 / 28.7 | **52.1** / 28.8 | 19.1 / 7.5 | `t5_9b_a1_al1_random_f4_heldout` |
| A-lens a=1 random | 56.1 / 28.4 | 54.9 / 29.3 | **55.6** / 28.8 | 23.1 / 6.8 | `t5_9b_a2_al1_random_f4_heldout` |
| J++ + A (A centred) a=1 random | 66.5 / 44.8 | 63.1 / 40.8 | **64.8** / 42.9 | 35.0 / 13.8 | `t5_9b_a3_al1_random_f4_heldout` |
| J++ + A (both centred) a=1 random | 65.2 / 38.4 | 59.9 / 39.5 | **62.6** / 38.9 | 31.4 / 12.1 | `t5_9b_a4_al1_random_f4_heldout` |
| J++ a=0.5 random | 61.0 / 35.7 | 55.9 / 36.5 | **58.5** / 36.1 | 25.3 / 11.2 | `t5_9b_a1_al0.5_random_f4_heldout` |
| A-lens a=0.5 random | 64.1 / 34.8 | 60.1 / 34.8 | **62.2** / 34.8 | 32.9 / 11.3 | `t5_9b_a2_al0.5_random_f4_heldout` |
| J++ + A (A centred) a=0.5 random | 66.8 / 45.4 | 65.8 / 44.7 | **66.3** / 45.1 | 38.7 / 16.6 | `t5_9b_a3_al0.5_random_f4_heldout` |
| J++ + A (both centred) a=0.5 random | 67.9 / 46.2 | 65.1 / 43.0 | **66.6** / 44.6 | 37.5 / 15.7 | `t5_9b_a4_al0.5_random_f4_heldout` |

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
| J++ a=1 other | not scored yet | | | | `t5_9b_a1_al1_other_f1_heldout` |
| A-lens a=1 other | not scored yet | | | | `t5_9b_a2_al1_other_f1_heldout` |
| J++ + A (A centred) a=1 other | not scored yet | | | | `t5_9b_a3_al1_other_f1_heldout` |
| J++ + A (both centred) a=1 other | not scored yet | | | | `t5_9b_a4_al1_other_f1_heldout` |
| J++ a=0.5 other | not scored yet | | | | `t5_9b_a1_al0.5_other_f1_heldout` |
| A-lens a=0.5 other | not scored yet | | | | `t5_9b_a2_al0.5_other_f1_heldout` |
| J++ + A (A centred) a=0.5 other | not scored yet | | | | `t5_9b_a3_al0.5_other_f1_heldout` |
| J++ + A (both centred) a=0.5 other | not scored yet | | | | `t5_9b_a4_al0.5_other_f1_heldout` |
| J++ a=1 dsmean | not scored yet | | | | `t5_9b_a1_al1_dsmean_f1_heldout` |
| A-lens a=1 dsmean | not scored yet | | | | `t5_9b_a2_al1_dsmean_f1_heldout` |
| J++ + A (A centred) a=1 dsmean | not scored yet | | | | `t5_9b_a3_al1_dsmean_f1_heldout` |
| J++ + A (both centred) a=1 dsmean | not scored yet | | | | `t5_9b_a4_al1_dsmean_f1_heldout` |
| J++ a=0.5 dsmean | not scored yet | | | | `t5_9b_a1_al0.5_dsmean_f1_heldout` |
| A-lens a=0.5 dsmean | not scored yet | | | | `t5_9b_a2_al0.5_dsmean_f1_heldout` |
| J++ + A (A centred) a=0.5 dsmean | not scored yet | | | | `t5_9b_a3_al0.5_dsmean_f1_heldout` |
| J++ + A (both centred) a=0.5 dsmean | not scored yet | | | | `t5_9b_a4_al0.5_dsmean_f1_heldout` |
| J++ a=1 random | not scored yet | | | | `t5_9b_a1_al1_random_f1_heldout` |
| A-lens a=1 random | not scored yet | | | | `t5_9b_a2_al1_random_f1_heldout` |
| J++ + A (A centred) a=1 random | not scored yet | | | | `t5_9b_a3_al1_random_f1_heldout` |
| J++ + A (both centred) a=1 random | not scored yet | | | | `t5_9b_a4_al1_random_f1_heldout` |
| J++ a=0.5 random | not scored yet | | | | `t5_9b_a1_al0.5_random_f1_heldout` |
| A-lens a=0.5 random | not scored yet | | | | `t5_9b_a2_al0.5_random_f1_heldout` |
| J++ + A (A centred) a=0.5 random | not scored yet | | | | `t5_9b_a3_al0.5_random_f1_heldout` |
| J++ + A (both centred) a=0.5 random | not scored yet | | | | `t5_9b_a4_al0.5_random_f1_heldout` |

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
| J++ a=1 other | 43.5 / 20.9 | 41.8 / 18.5 | **42.7** / 19.7 | 15.5 / 4.5 | `t5_9b_a1_al1_other_f4_heldout` |
| A-lens a=1 other | 37.0 / 15.0 | 42.4 / 18.0 | **39.7** / 16.4 | 18.1 / 5.2 | `t5_9b_a2_al1_other_f4_heldout` |
| J++ + A (A centred) a=1 other | 60.6 / 37.7 | 58.0 / 35.7 | **59.3** / 36.7 | 29.0 / 12.7 | `t5_9b_a3_al1_other_f4_heldout` |
| J++ + A (both centred) a=1 other | 43.9 / 24.4 | 46.1 / 19.6 | **45.0** / 22.0 | 19.2 / 6.4 | `t5_9b_a4_al1_other_f4_heldout` |
| J++ a=0.5 other | 50.4 / 30.2 | 46.8 / 26.8 | **48.7** / 28.6 | 20.7 / 7.9 | `t5_9b_a1_al0.5_other_f4_heldout` |
| A-lens a=0.5 other | 61.1 / 32.0 | 55.2 / 32.8 | **58.2** / 32.5 | 32.2 / 11.5 | `t5_9b_a2_al0.5_other_f4_heldout` |
| J++ + A (A centred) a=0.5 other | 64.6 / 43.4 | 64.6 / 39.4 | **64.7** / 41.4 | 34.8 / 15.5 | `t5_9b_a3_al0.5_other_f4_heldout` |
| J++ + A (both centred) a=0.5 other | 61.6 / 40.0 | 59.6 / 37.3 | **60.7** / 38.7 | 32.1 / 14.1 | `t5_9b_a4_al0.5_other_f4_heldout` |
| J++ a=1 dsmean | 46.5 / 22.6 | 43.6 / 21.5 | **45.1** / 22.0 | 17.1 / 5.7 | `t5_9b_a1_al1_dsmean_f4_heldout` |
| A-lens a=1 dsmean | 46.9 / 21.8 | 43.3 / 21.9 | **45.1** / 21.9 | 21.2 / 7.6 | `t5_9b_a2_al1_dsmean_f4_heldout` |
| J++ + A (A centred) a=1 dsmean | 62.5 / 38.6 | 57.6 / 35.9 | **60.1** / 37.3 | 30.4 / 13.1 | `t5_9b_a3_al1_dsmean_f4_heldout` |
| J++ + A (both centred) a=1 dsmean | 54.4 / 26.0 | 48.1 / 27.7 | **51.3** / 26.9 | 22.8 / 8.7 | `t5_9b_a4_al1_dsmean_f4_heldout` |
| J++ a=0.5 dsmean | 52.4 / 28.1 | 51.5 / 27.0 | **52.0** / 27.6 | 21.7 / 8.0 | `t5_9b_a1_al0.5_dsmean_f4_heldout` |
| A-lens a=0.5 dsmean | 62.6 / 33.3 | 54.9 / 34.4 | **58.8** / 33.8 | 33.5 / 12.0 | `t5_9b_a2_al0.5_dsmean_f4_heldout` |
| J++ + A (A centred) a=0.5 dsmean | 65.2 / 42.6 | 63.9 / 39.7 | **64.6** / 41.2 | 34.7 / 15.4 | `t5_9b_a3_al0.5_dsmean_f4_heldout` |
| J++ + A (both centred) a=0.5 dsmean | 62.6 / 41.4 | 59.0 / 38.9 | **60.8** / 40.2 | 32.7 / 14.4 | `t5_9b_a4_al0.5_dsmean_f4_heldout` |
| J++ a=1 random | 50.1 / 25.0 | 48.1 / 23.6 | **49.2** / 24.3 | 16.7 / 5.8 | `t5_9b_a1_al1_random_f4_heldout` |
| A-lens a=1 random | 55.5 / 28.4 | 54.2 / 29.3 | **54.9** / 28.8 | 22.2 / 6.7 | `t5_9b_a2_al1_random_f4_heldout` |
| J++ + A (A centred) a=1 random | 65.8 / 43.7 | 63.1 / 38.3 | **64.5** / 41.1 | 33.0 / 13.0 | `t5_9b_a3_al1_random_f4_heldout` |
| J++ + A (both centred) a=1 random | 64.0 / 37.2 | 59.1 / 37.9 | **61.6** / 37.6 | 29.9 / 11.5 | `t5_9b_a4_al1_random_f4_heldout` |
| J++ a=0.5 random | 56.9 / 32.5 | 52.0 / 32.5 | **54.5** / 32.5 | 21.7 / 8.6 | `t5_9b_a1_al0.5_random_f4_heldout` |
| A-lens a=0.5 random | 64.1 / 34.3 | 60.1 / 33.3 | **62.2** / 33.8 | 32.7 / 11.1 | `t5_9b_a2_al0.5_random_f4_heldout` |
| J++ + A (A centred) a=0.5 random | 66.8 / 44.4 | 65.6 / 42.1 | **66.2** / 43.3 | 36.8 / 15.7 | `t5_9b_a3_al0.5_random_f4_heldout` |
| J++ + A (both centred) a=0.5 random | 66.4 / 45.1 | 63.4 / 40.9 | **65.0** / 43.1 | 35.6 / 14.9 | `t5_9b_a4_al0.5_random_f4_heldout` |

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
| J++ a=1 other | 14.0 | 11.5 | 13.6 | 11.5 | 22.8 | 30.4 | 25.1 |
| A-lens a=1 other | 9.8 | 14.3 | 11.6 | 12.1 | 24.6 | 32.1 | 30.4 |
| J++ + A (A centred) a=1 other | 20.1 | 25.5 | 30.0 | 24.2 | 44.6 | 45.9 | 39.4 |
| J++ + A (both centred) a=1 other | 16.8 | 17.2 | 16.7 | 13.8 | 29.9 | 35.0 | 30.6 |
| J++ a=0.5 other | 16.9 | 16.8 | 21.8 | 20.2 | 33.7 | 36.2 | 29.8 |
| A-lens a=0.5 other | 18.3 | 27.9 | 24.0 | 26.3 | 42.2 | 47.8 | 45.6 |
| J++ + A (A centred) a=0.5 other | 21.5 | 30.3 | 34.6 | 28.4 | 49.7 | 50.8 | 45.2 |
| J++ + A (both centred) a=0.5 other | 21.9 | 27.7 | 29.6 | 26.7 | 46.5 | 48.1 | 42.2 |
| J++ a=1 dsmean | 14.8 | 15.2 | 16.1 | 16.2 | 28.1 | 34.1 | 26.6 |
| A-lens a=1 dsmean | 9.8 | 18.9 | 14.1 | 14.7 | 29.5 | 36.4 | 34.3 |
| J++ + A (A centred) a=1 dsmean | 20.5 | 27.4 | 31.3 | 27.1 | 44.2 | 45.3 | 40.0 |
| J++ + A (both centred) a=1 dsmean | 18.7 | 20.3 | 18.3 | 17.2 | 33.5 | 40.0 | 33.3 |
| J++ a=0.5 dsmean | 17.4 | 18.7 | 21.3 | 20.9 | 34.3 | 39.0 | 32.1 |
| A-lens a=0.5 dsmean | 20.5 | 28.0 | 25.7 | 25.9 | 43.6 | 48.8 | 45.7 |
| J++ + A (A centred) a=0.5 dsmean | 21.2 | 30.1 | 34.4 | 30.8 | 50.2 | 50.3 | 44.3 |
| J++ + A (both centred) a=0.5 dsmean | 21.1 | 30.6 | 31.6 | 26.8 | 47.7 | 48.3 | 41.7 |
| J++ a=1 random | 12.6 | 17.4 | 19.0 | 13.0 | 12.2 | 32.0 | 27.5 |
| A-lens a=1 random | 10.1 | 18.9 | 12.1 | 16.4 | 26.8 | 36.4 | 41.1 |
| J++ + A (A centred) a=1 random | 20.2 | 30.6 | 26.4 | 26.0 | 45.8 | 48.3 | 47.7 |
| J++ + A (both centred) a=1 random | 18.6 | 27.3 | 25.7 | 21.6 | 36.6 | 46.9 | 43.1 |
| J++ a=0.5 random | 15.2 | 19.2 | 25.0 | 19.4 | 26.8 | 39.5 | 32.2 |
| A-lens a=0.5 random | 15.7 | 28.8 | 19.7 | 24.2 | 46.1 | 47.3 | 48.5 |
| J++ + A (A centred) a=0.5 random | 21.1 | 34.0 | 33.9 | 30.7 | 50.8 | 51.5 | 49.3 |
| J++ + A (both centred) a=0.5 random | 19.8 | 32.9 | 33.1 | 29.5 | 48.2 | 51.9 | 47.1 |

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
| J++ a=1 other | 17.1 | 75.9 | 52.0 | 7.8 | 83.1 |
| A-lens a=1 other | 23.2 | 74.1 | 44.8 | 7.8 | 57.1 |
| J++ + A (A centred) a=1 other | 37.8 | 85.2 | 74.3 | 15.6 | 94.8 |
| J++ + A (both centred) a=1 other | 22.0 | 81.5 | 55.8 | 7.8 | 87.0 |
| J++ a=0.5 other | 28.0 | 83.3 | 64.4 | 10.9 | 93.5 |
| A-lens a=0.5 other | 35.4 | 90.7 | 75.7 | 17.2 | 74.0 |
| J++ + A (A centred) a=0.5 other | 46.3 | 90.7 | 78.0 | 18.8 | 94.8 |
| J++ + A (both centred) a=0.5 other | 39.0 | 87.0 | 75.1 | 17.2 | 94.8 |
| J++ a=1 dsmean | 15.9 | 79.6 | 55.8 | 7.8 | 90.9 |
| A-lens a=1 dsmean | 28.0 | 83.3 | 51.3 | 9.4 | 66.2 |
| J++ + A (A centred) a=1 dsmean | 35.4 | 85.2 | 74.9 | 17.2 | 94.8 |
| J++ + A (both centred) a=1 dsmean | 24.4 | 85.2 | 62.1 | 9.4 | 93.5 |
| J++ a=0.5 dsmean | 26.8 | 90.7 | 67.4 | 10.9 | 93.5 |
| A-lens a=0.5 dsmean | 35.4 | 90.7 | 74.0 | 17.2 | 76.6 |
| J++ + A (A centred) a=0.5 dsmean | 43.9 | 90.7 | 76.6 | 18.8 | 94.8 |
| J++ + A (both centred) a=0.5 dsmean | 37.8 | 87.0 | 75.3 | 15.6 | 94.8 |
| J++ a=1 random | 19.5 | 87.0 | 58.9 | 7.8 | 87.0 |
| A-lens a=1 random | 35.4 | 87.0 | 68.1 | 17.2 | 70.1 |
| J++ + A (A centred) a=1 random | 43.9 | 94.4 | 73.2 | 20.3 | 92.2 |
| J++ + A (both centred) a=1 random | 39.0 | 90.7 | 72.3 | 18.8 | 92.2 |
| J++ a=0.5 random | 30.5 | 90.7 | 66.7 | 10.9 | 93.5 |
| A-lens a=0.5 random | 46.3 | 90.7 | 72.5 | 23.4 | 77.9 |
| J++ + A (A centred) a=0.5 random | 46.3 | 94.4 | 76.7 | 21.9 | 92.2 |
| J++ + A (both centred) a=0.5 random | 45.1 | 94.4 | 76.3 | 23.4 | 93.5 |
