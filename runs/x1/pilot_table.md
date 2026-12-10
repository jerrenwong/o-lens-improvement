# x1 pilot (9B, n = 64, held-out) with reference rows

Lenses: .hf27/x1/lenses/9b/jpp_{single,experts}__<target>__n64.pt via auto/candidates/x1_lens.py; runs on wong-olens8 (GPU), auto/evaluate.py. Reference rows: runs/x1/reference_rows.md. Built by x1_table.py (commands in scripts/x1/README_scoring.md).

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |
| J++ single raw96 | 48.8 / 23.8 | 44.8 / 19.9 | **46.9** / 21.9 | 16.9 / 5.8 | `x1_9b_ref_jppsingle_f4_heldout` |
| J++ experts raw96 | 62.0 / 39.9 | 55.9 / 35.9 | **59.0** / 37.9 | 27.6 / 12.0 | `x1_9b_ref_jppexperts_f4_heldout` |
| AJ++ experts A5 stored | 55.7 / 40.1 | 54.1 / 34.1 | **55.0** / 37.2 | 26.4 / 15.0 | `x1_9b_ref_ajppA5_f4_heldout` |
| AJ++ single K1 stored | 47.4 / 20.8 | 42.7 / 19.6 | **45.1** / 20.2 | 16.0 / 5.3 | `x1_9b_ref_ajppK1_f4_heldout` |
| jpp_single_next_all | 45.5 / 19.9 | 40.9 / 18.8 | **43.3** / 19.4 | 15.3 / 4.5 | `x1_9b_jpp_single__next_all__n64_f4_heldout` |
| jpp_experts_next_all | 58.4 / 29.7 | 55.7 / 32.0 | **57.1** / 30.8 | 23.4 / 10.0 | `x1_9b_jpp_experts__next_all__n64_f4_heldout` |
| jpp_single_next_end | 47.7 / 22.4 | 41.9 / 19.5 | **44.9** / 21.0 | 16.8 / 5.6 | `x1_9b_jpp_single__next_end__n64_f4_heldout` |
| jpp_experts_next_end | 59.8 / 30.1 | 51.7 / 32.0 | **55.9** / 31.0 | 23.2 / 9.8 | `x1_9b_jpp_experts__next_end__n64_f4_heldout` |
| jpp_single_asked | 51.7 / 21.5 | 47.1 / 21.0 | **49.5** / 21.2 | 17.8 / 5.7 | `x1_9b_jpp_single__asked__n64_f4_heldout` |
| jpp_experts_asked | 54.1 / 31.6 | 53.6 / 31.2 | **53.8** / 31.4 | 24.3 / 12.7 | `x1_9b_jpp_experts__asked__n64_f4_heldout` |
| jpp_single_asked_nextword | 55.0 / 33.9 | 55.0 / 30.2 | **55.0** / 32.1 | 24.7 / 10.2 | `x1_9b_jpp_single__asked_nextword__n64_f4_heldout` |
| jpp_experts_asked_nextword | 55.5 / 37.5 | 55.0 / 31.5 | **55.2** / 34.6 | 26.6 / 15.0 | `x1_9b_jpp_experts__asked_nextword__n64_f4_heldout` |
| jpp_single_asked_reply | 52.9 / 25.9 | 49.1 / 31.0 | **51.1** / 28.4 | 22.6 / 9.9 | `x1_9b_jpp_single__asked_reply__n64_f4_heldout` |
| jpp_experts_asked_reply | 53.7 / 33.2 | 51.8 / 31.5 | **52.7** / 32.4 | 22.7 / 11.2 | `x1_9b_jpp_experts__asked_reply__n64_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |
| J++ single raw96 | 43.4 / 22.6 | 43.9 / 17.0 | **43.7** / 19.8 | 14.5 / 5.4 | `x1_9b_ref_jppsingle_f1_heldout` |
| J++ experts raw96 | 57.3 / 38.3 | 52.7 / 31.9 | **55.1** / 35.2 | 24.6 / 10.9 | `x1_9b_ref_jppexperts_f1_heldout` |
| AJ++ experts A5 stored | 53.8 / 38.5 | 52.5 / 33.6 | **53.1** / 36.1 | 25.5 / 14.5 | `x1_9b_ref_ajppA5_f1_heldout` |
| AJ++ single K1 stored | 45.7 / 20.3 | 38.3 / 19.4 | **42.0** / 19.9 | 14.1 / 5.1 | `x1_9b_ref_ajppK1_f1_heldout` |
| jpp_single_next_all | 42.6 / 18.9 | 39.7 / 16.2 | **41.2** / 17.6 | 12.9 / 4.1 | `x1_9b_jpp_single__next_all__n64_f1_heldout` |
| jpp_experts_next_all | 57.2 / 29.2 | 55.7 / 30.5 | **56.5** / 29.8 | 22.2 / 9.6 | `x1_9b_jpp_experts__next_all__n64_f1_heldout` |
| jpp_single_next_end | 44.4 / 21.3 | 41.4 / 16.3 | **43.0** / 18.8 | 15.2 / 4.7 | `x1_9b_jpp_single__next_end__n64_f1_heldout` |
| jpp_experts_next_end | 56.6 / 29.4 | 49.8 / 31.8 | **53.3** / 30.6 | 20.9 / 9.5 | `x1_9b_jpp_experts__next_end__n64_f1_heldout` |
| jpp_single_asked | 47.8 / 21.2 | 44.6 / 21.0 | **46.2** / 21.0 | 15.4 / 5.6 | `x1_9b_jpp_single__asked__n64_f1_heldout` |
| jpp_experts_asked | 52.7 / 30.2 | 48.9 / 31.0 | **50.8** / 30.6 | 23.0 / 12.2 | `x1_9b_jpp_experts__asked__n64_f1_heldout` |
| jpp_single_asked_nextword | 52.7 / 32.6 | 53.9 / 28.8 | **53.3** / 30.7 | 22.7 / 9.5 | `x1_9b_jpp_single__asked_nextword__n64_f1_heldout` |
| jpp_experts_asked_nextword | 53.4 / 37.2 | 52.9 / 29.8 | **53.1** / 33.6 | 25.2 / 14.2 | `x1_9b_jpp_experts__asked_nextword__n64_f1_heldout` |
| jpp_single_asked_reply | 51.1 / 23.7 | 46.1 / 30.5 | **48.7** / 27.0 | 20.7 / 9.5 | `x1_9b_jpp_single__asked_reply__n64_f1_heldout` |
| jpp_experts_asked_reply | 52.3 / 31.6 | 51.3 / 31.5 | **51.8** / 31.5 | 21.7 / 10.6 | `x1_9b_jpp_experts__asked_reply__n64_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| J++ released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |
| J++ single raw96 | 37.8 / 18.2 | 36.4 / 12.3 | **37.2** / 15.3 | 10.9 / 3.5 | `x1_9b_ref_jppsingle_f4_heldout` |
| J++ experts raw96 | 56.0 / 32.3 | 49.1 / 27.1 | **52.6** / 29.7 | 20.6 / 7.7 | `x1_9b_ref_jppexperts_f4_heldout` |
| AJ++ experts A5 stored | 53.8 / 38.5 | 52.5 / 33.6 | **53.1** / 36.1 | 25.5 / 14.5 | `x1_9b_ref_ajppA5_f4_heldout` |
| AJ++ single K1 stored | 45.7 / 20.3 | 38.3 / 19.4 | **42.0** / 19.9 | 14.1 / 5.1 | `x1_9b_ref_ajppK1_f4_heldout` |
| jpp_single_next_all | 32.3 / 14.1 | 29.5 / 10.6 | **30.9** / 12.4 | 7.9 / 2.4 | `x1_9b_jpp_single__next_all__n64_f4_heldout` |
| jpp_experts_next_all | 56.2 / 28.0 | 55.3 / 29.1 | **55.8** / 28.5 | 20.5 / 8.7 | `x1_9b_jpp_experts__next_all__n64_f4_heldout` |
| jpp_single_next_end | 37.0 / 15.7 | 35.8 / 12.8 | **36.4** / 14.3 | 10.5 / 3.2 | `x1_9b_jpp_single__next_end__n64_f4_heldout` |
| jpp_experts_next_end | 52.8 / 25.5 | 46.9 / 26.2 | **49.9** / 25.9 | 18.7 / 6.8 | `x1_9b_jpp_experts__next_end__n64_f4_heldout` |
| jpp_single_asked | 47.8 / 21.2 | 44.6 / 21.0 | **46.2** / 21.0 | 15.4 / 5.6 | `x1_9b_jpp_single__asked__n64_f4_heldout` |
| jpp_experts_asked | 52.3 / 29.7 | 48.9 / 31.0 | **50.7** / 30.3 | 22.8 / 12.1 | `x1_9b_jpp_experts__asked__n64_f4_heldout` |
| jpp_single_asked_nextword | 52.7 / 32.6 | 53.9 / 28.8 | **53.3** / 30.7 | 22.6 / 9.5 | `x1_9b_jpp_single__asked_nextword__n64_f4_heldout` |
| jpp_experts_asked_nextword | 51.6 / 37.0 | 52.6 / 29.1 | **52.0** / 33.2 | 24.9 / 14.1 | `x1_9b_jpp_experts__asked_nextword__n64_f4_heldout` |
| jpp_single_asked_reply | 51.1 / 23.7 | 46.1 / 30.5 | **48.7** / 27.0 | 20.7 / 9.5 | `x1_9b_jpp_single__asked_reply__n64_f4_heldout` |
| jpp_experts_asked_reply | 52.3 / 31.6 | 51.3 / 31.5 | **51.8** / 31.5 | 21.7 / 10.6 | `x1_9b_jpp_experts__asked_reply__n64_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| J++ released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |
| J++ single raw96 | 7.3 | 10.4 | 8.8 | 8.7 | 24.6 | 31.3 | 27.1 |
| J++ experts raw96 | 16.4 | 22.9 | 26.3 | 21.5 | 36.7 | 38.2 | 30.9 |
| AJ++ experts A5 stored | 16.9 | 19.7 | 18.5 | 20.7 | 36.7 | 36.8 | 35.8 |
| AJ++ single K1 stored | 8.7 | 14.9 | 19.0 | 17.6 | 13.3 | 20.7 | 17.8 |
| jpp_single_next_all | 4.9 | 6.1 | 5.8 | 7.3 | 25.2 | 30.5 | 26.9 |
| jpp_experts_next_all | 14.8 | 19.4 | 22.0 | 19.5 | 33.0 | 33.5 | 21.5 |
| jpp_single_next_end | 5.7 | 9.0 | 9.3 | 7.7 | 27.5 | 33.1 | 24.9 |
| jpp_experts_next_end | 13.7 | 18.9 | 21.0 | 17.7 | 30.7 | 31.4 | 29.2 |
| jpp_single_asked | 8.5 | 15.7 | 20.1 | 17.2 | 17.3 | 25.5 | 20.4 |
| jpp_experts_asked | 15.2 | 16.2 | 21.2 | 19.1 | 33.4 | 37.0 | 27.9 |
| jpp_single_asked_nextword | 15.2 | 19.9 | 22.1 | 17.6 | 33.3 | 35.5 | 29.1 |
| jpp_experts_asked_nextword | 16.1 | 21.4 | 21.0 | 19.9 | 34.5 | 38.7 | 34.4 |
| jpp_single_asked_reply | 13.7 | 18.0 | 22.0 | 17.0 | 32.4 | 31.7 | 23.4 |
| jpp_experts_asked_reply | 15.9 | 19.2 | 18.9 | 15.8 | 31.2 | 33.2 | 24.6 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| J++ released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| J++ single raw96 | 6.1 | 88.9 | 62.0 | 4.7 | 72.7 |
| J++ experts raw96 | 30.5 | 83.3 | 72.7 | 12.5 | 96.1 |
| AJ++ experts A5 stored | 24.4 | 72.2 | 65.4 | 14.1 | 98.7 |
| AJ++ single K1 stored | 22.0 | 81.5 | 58.6 | 6.2 | 57.1 |
| jpp_single_next_all | 2.4 | 88.9 | 60.6 | 4.7 | 59.7 |
| jpp_experts_next_all | 26.8 | 85.2 | 76.0 | 7.8 | 89.6 |
| jpp_single_next_end | 2.4 | 88.9 | 59.7 | 4.7 | 68.8 |
| jpp_experts_next_end | 25.6 | 88.9 | 72.3 | 9.4 | 83.1 |
| jpp_single_asked | 25.6 | 81.5 | 66.0 | 9.4 | 64.9 |
| jpp_experts_asked | 19.5 | 77.8 | 66.2 | 9.4 | 96.1 |
| jpp_single_asked_nextword | 24.4 | 75.9 | 69.2 | 17.2 | 88.3 |
| jpp_experts_asked_nextword | 17.1 | 81.5 | 67.8 | 10.9 | 98.7 |
| jpp_single_asked_reply | 22.0 | 70.4 | 57.2 | 10.9 | 94.8 |
| jpp_experts_asked_reply | 14.6 | 74.1 | 65.4 | 10.9 | 98.7 |

## Paired differences (r2_boot scheme; test half = test items only)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| jpp_experts_asked - jpp_experts_asked_nextword | full top-10 | -1.4 [-4.5, +1.5] | -1.4 [-4.8, +2.1] |
| jpp_experts_asked - jpp_experts_asked_reply | full top-10 | +1.1 [-1.5, +3.7] | +1.8 [-2.4, +6.6] |
| jpp_single_asked - jpp_single_asked_nextword | full top-10 | -5.5 [-9.0, -1.8] | -7.9 [-12.1, -4.0] |
| jpp_single_asked - jpp_single_asked_reply | full top-10 | -1.6 [-5.3, +2.3] | -2.0 [-7.6, +4.0] |
| jpp_experts_asked - jpp_experts_next_end | full top-10 | -2.1 [-6.9, +2.5] | +1.9 [-4.5, +8.6] |
| jpp_single_asked - jpp_single_next_end | full top-10 | +4.6 [-0.1, +9.2] | +5.2 [-1.9, +12.2] |
| jpp_experts_asked - jpp_single_asked | full top-10 | +4.3 [+0.3, +8.3] | +6.4 [+1.1, +12.1] |
| jpp_experts_asked - jpp_experts_asked_nextword | full top-1 | -3.2 [-6.8, +0.5] | -0.3 [-5.3, +5.1] |
| jpp_experts_asked - jpp_experts_asked_reply | full top-1 | -1.0 [-5.3, +3.3] | -0.3 [-7.6, +7.0] |
| jpp_single_asked - jpp_single_asked_nextword | full top-1 | -10.9 [-14.9, -7.0] | -9.2 [-14.2, -3.8] |
| jpp_single_asked - jpp_single_asked_reply | full top-1 | -7.2 [-11.0, -3.5] | -10.0 [-16.0, -3.9] |
| jpp_experts_asked - jpp_experts_next_end | full top-1 | +0.3 [-4.5, +5.6] | -0.8 [-8.0, +6.5] |
| jpp_single_asked - jpp_single_next_end | full top-1 | +0.2 [-3.9, +4.4] | +1.4 [-5.0, +8.1] |
| jpp_experts_asked - jpp_single_asked | full top-1 | +10.2 [+6.7, +13.8] | +10.2 [+4.7, +15.7] |
| jpp_experts_asked - jpp_experts_asked_nextword | bench top-10 | -2.3 [-5.9, +1.4] | -4.0 [-10.3, +2.5] |
| jpp_experts_asked - jpp_experts_asked_reply | bench top-10 | -0.9 [-4.5, +2.5] | -2.4 [-8.9, +4.1] |
| jpp_single_asked - jpp_single_asked_nextword | bench top-10 | -7.0 [-10.4, -3.6] | -9.2 [-13.8, -5.0] |
| jpp_single_asked - jpp_single_asked_reply | bench top-10 | -2.4 [-7.0, +2.2] | -1.4 [-7.6, +5.1] |
| jpp_experts_asked - jpp_experts_next_end | bench top-10 | -2.5 [-7.7, +2.6] | -0.9 [-8.2, +6.4] |
| jpp_single_asked - jpp_single_next_end | bench top-10 | +3.3 [-1.3, +7.8] | +3.2 [-3.6, +10.0] |
| jpp_experts_asked - jpp_single_asked | bench top-10 | +4.6 [+0.1, +8.9] | +4.3 [-2.7, +11.1] |
| jpp_experts_asked - jpp_experts_asked_nextword | none top-10 | -1.4 [-5.2, +2.6] | -3.6 [-10.0, +2.8] |
| jpp_experts_asked - jpp_experts_asked_reply | none top-10 | -1.1 [-4.6, +2.3] | -2.4 [-8.9, +4.1] |
| jpp_single_asked - jpp_single_asked_nextword | none top-10 | -7.0 [-10.4, -3.6] | -9.2 [-13.8, -5.0] |
| jpp_single_asked - jpp_single_asked_reply | none top-10 | -2.4 [-7.0, +2.2] | -1.4 [-7.6, +5.1] |
| jpp_experts_asked - jpp_experts_next_end | none top-10 | +0.7 [-4.5, +5.9] | +2.0 [-5.5, +9.3] |
| jpp_single_asked - jpp_single_next_end | none top-10 | +9.8 [+5.2, +14.2] | +8.8 [+2.2, +15.7] |
| jpp_experts_asked - jpp_single_asked | none top-10 | +4.4 [-0.1, +8.7] | +4.3 [-2.7, +11.1] |
r2_boot check jpp_experts_asked - jpp_experts_asked_nextword full top-10: r2_boot [-1.4, -4.5, 1.5] vs x1_table [-1.4, -4.5, 1.5] -> OK
r2_boot check jpp_experts_asked - jpp_experts_asked_reply full top-10: r2_boot [1.1, -1.5, 3.7] vs x1_table [1.1, -1.5, 3.7] -> OK
r2_boot check jpp_single_asked - jpp_single_asked_nextword full top-10: r2_boot [-5.5, -9.0, -1.8] vs x1_table [-5.5, -9.0, -1.8] -> OK
r2_boot check jpp_single_asked - jpp_single_asked_reply full top-10: r2_boot [-1.6, -5.3, 2.3] vs x1_table [-1.6, -5.3, 2.3] -> OK
r2_boot check jpp_experts_asked - jpp_experts_next_end full top-10: r2_boot [-2.1, -6.9, 2.5] vs x1_table [-2.1, -6.9, 2.5] -> OK
r2_boot check jpp_single_asked - jpp_single_next_end full top-10: r2_boot [4.6, -0.1, 9.2] vs x1_table [4.6, -0.1, 9.2] -> OK
r2_boot check jpp_experts_asked - jpp_single_asked full top-10: r2_boot [4.3, 0.3, 8.3] vs x1_table [4.3, 0.3, 8.3] -> OK
r2_boot check jpp_experts_asked - jpp_experts_asked_nextword full top-1: r2_boot [-3.2, -6.8, 0.5] vs x1_table [-3.2, -6.8, 0.5] -> OK
r2_boot check jpp_experts_asked - jpp_experts_asked_reply full top-1: r2_boot [-1.0, -5.3, 3.3] vs x1_table [-1.0, -5.3, 3.3] -> OK
r2_boot check jpp_single_asked - jpp_single_asked_nextword full top-1: r2_boot [-10.9, -14.9, -7.0] vs x1_table [-10.9, -14.9, -7.0] -> OK
r2_boot check jpp_single_asked - jpp_single_asked_reply full top-1: r2_boot [-7.2, -11.0, -3.5] vs x1_table [-7.2, -11.0, -3.5] -> OK
r2_boot check jpp_experts_asked - jpp_experts_next_end full top-1: r2_boot [0.3, -4.5, 5.6] vs x1_table [0.3, -4.5, 5.6] -> OK
r2_boot check jpp_single_asked - jpp_single_next_end full top-1: r2_boot [0.2, -3.9, 4.4] vs x1_table [0.2, -3.9, 4.4] -> OK
r2_boot check jpp_experts_asked - jpp_single_asked full top-1: r2_boot [10.2, 6.7, 13.8] vs x1_table [10.2, 6.7, 13.8] -> OK
r2_boot check jpp_experts_asked - jpp_experts_asked_nextword none top-10: r2_boot [-1.4, -5.2, 2.6] vs x1_table [-1.4, -5.2, 2.6] -> OK
r2_boot check jpp_experts_asked - jpp_experts_asked_reply none top-10: r2_boot [-1.1, -4.6, 2.3] vs x1_table [-1.1, -4.6, 2.3] -> OK
r2_boot check jpp_single_asked - jpp_single_asked_nextword none top-10: r2_boot [-7.0, -10.4, -3.6] vs x1_table [-7.0, -10.4, -3.6] -> OK
r2_boot check jpp_single_asked - jpp_single_asked_reply none top-10: r2_boot [-2.4, -7.0, 2.2] vs x1_table [-2.4, -7.0, 2.2] -> OK
r2_boot check jpp_experts_asked - jpp_experts_next_end none top-10: r2_boot [0.7, -4.5, 5.9] vs x1_table [0.7, -4.5, 5.9] -> OK
r2_boot check jpp_single_asked - jpp_single_next_end none top-10: r2_boot [9.8, 5.2, 14.2] vs x1_table [9.8, 5.2, 14.2] -> OK
r2_boot check jpp_experts_asked - jpp_single_asked none top-10: r2_boot [4.4, -0.1, 8.7] vs x1_table [4.4, -0.1, 8.7] -> OK
