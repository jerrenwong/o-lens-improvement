# x1 reference rows (Qwen3.5-9B, held-out split: dev + test, never fit)

Scorer: auto/evaluate.py (--split heldout --orchestrator --lite), runs auto/runs/<stem>_{f4,f1}_heldout. Built by scripts/x1/x1_refrows.sh.

| row | file loaded | how it was fitted (from its stamp / info file) | candidate |
|---|---|---|---|
| logit lens | none (identity) | not fitted | x1_lens.py, X1_LENS=identity |
| J-lens (ours) | runs/v6_9b/jlens9b.pt (= ctx.J) -> .hf27/x1/lenses/9b/ref__released_jlens.pt | the scorer's J-lens (no stamp read here) | x1_lens.py |
| J++ released | artifacts/baselines/jpp9b_prefit.pt (= ctx.JPP) -> ref__released_jpp.pt | released by the authors | x1_lens.py |
| J++ single, raw text | runs/r2_9b/A/A_full/pooled_A_full.pt -> ref__jpp_single_raw96.pt | pooled Jacobian, raw WikiText, 96 prompts (pooled_A_full_stamp.json) | x1_lens.py |
| J++ 8 experts, raw text | runs/r2_9b/A/A_full/jpp_A_full.pt -> ref__jpp_experts_raw96.pt | 8 experts from the same 96 prompts, expert weights fitted on the 75 FIT items (jpp_A_full_stamp.json) | x1_lens.py |
| A-lens 98k alone | .hf27/w9/maps/E_9b_spec_lin_ce_98k.pt (both ALENS_E and ALENS_E2) | linear CE map, 98k passage set (runs/w9/data_card.md) | w9_alens.py, ALENS_BASE=none |
| AJ++ 8 experts alone (stored A5) | runs/w3/9b/lens/unsA5_n128.pt (W3_JU only) | 128 unstated-word prompts, 8 experts, weights fitted on the 75 FIT items (unsA5_n128_jpp_stamp.json) | w3_f.py, W3_MODE=alone |
| AJ++ single alone (stored K1) | runs/w3/9b/lens/unsK1_n128.pt (W3_JU only) | 128 prompts, 3,714 positions, single matrix (unsK1_n128.json) | w3_f.py, W3_MODE=alone |
| AJ++ 8 experts / single, x1 re-fit | .hf27/x1/9b/j/check/lenses/jpp_{experts,single}__asked__n128.pt | the new x1 code on the same 128 passages | x1_lens.py |

The w3 / w9 candidates unit-normalise their output (rank-neutral up to the final norm's epsilon); x1_lens.py does not.

Held-out items: 156 dev + 153 test = 309 pooled. Pooled numbers equal each run's summary.json (checked). Cells: top-10 / top-1, in %.

### Full filter (f4)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| logit lens | 33.4 / 9.6 | 33.6 / 10.0 | **33.5** / 9.8 | 9.2 / 1.8 | `x1_9b_ref_logit_f4_heldout` |
| J-lens (ours) | 45.6 / 20.8 | 40.8 / 21.7 | **43.3** / 21.2 | 14.3 / 4.6 | `x1_9b_ref_jlens_f4_heldout` |
| J++ released | 61.0 / 38.7 | 59.1 / 37.4 | **60.1** / 38.1 | 28.7 / 12.8 | `x1_9b_ref_jpp_f4_heldout` |
| J++ single matrix, raw text | 48.8 / 23.8 | 44.8 / 19.9 | **46.9** / 21.9 | 16.9 / 5.8 | `x1_9b_ref_jppsingle_f4_heldout` |
| J++ 8 experts, raw text | 62.0 / 39.9 | 55.9 / 35.9 | **59.0** / 37.9 | 27.6 / 12.0 | `x1_9b_ref_jppexperts_f4_heldout` |
| A-lens 98k alone | 65.2 / 39.3 | 61.7 / 38.2 | **63.5** / 38.8 | 37.6 / 14.2 | `x1_9b_ref_alens98k_f4_heldout` |
| AJ++ 8 experts alone (stored A5) | 55.7 / 40.1 | 54.1 / 34.1 | **55.0** / 37.2 | 26.4 / 15.0 | `x1_9b_ref_ajppA5_f4_heldout` |
| AJ++ single alone (stored K1) | 47.4 / 20.8 | 42.7 / 19.6 | **45.1** / 20.2 | 16.0 / 5.3 | `x1_9b_ref_ajppK1_f4_heldout` |
| AJ++ 8 experts, x1 re-fit | 56.0 / 40.1 | 54.3 / 33.7 | **55.2** / 36.9 | 26.9 / 14.8 | `x1_9b_check_jpp_experts__asked__n128_f4_heldout` |
| AJ++ single, x1 re-fit | 47.4 / 20.8 | 42.7 / 19.6 | **45.1** / 20.2 | 15.8 / 5.3 | `x1_9b_check_jpp_single__asked__n128_f4_heldout` |

### Benchmark filter (f1)

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| logit lens | 32.0 / 9.6 | 32.9 / 7.9 | **32.4** / 8.8 | 8.8 / 1.5 | `x1_9b_ref_logit_f1_heldout` |
| J-lens (ours) | 41.5 / 20.8 | 35.5 / 20.0 | **38.6** / 20.4 | 12.0 / 4.4 | `x1_9b_ref_jlens_f1_heldout` |
| J++ released | 59.5 / 38.5 | 58.1 / 35.4 | **58.8** / 36.9 | 26.9 / 12.2 | `x1_9b_ref_jpp_f1_heldout` |
| J++ single matrix, raw text | 43.4 / 22.6 | 43.9 / 17.0 | **43.7** / 19.8 | 14.5 / 5.4 | `x1_9b_ref_jppsingle_f1_heldout` |
| J++ 8 experts, raw text | 57.3 / 38.3 | 52.7 / 31.9 | **55.1** / 35.2 | 24.6 / 10.9 | `x1_9b_ref_jppexperts_f1_heldout` |
| A-lens 98k alone | 65.2 / 38.8 | 61.5 / 36.7 | **63.4** / 37.8 | 37.1 / 14.0 | `x1_9b_ref_alens98k_f1_heldout` |
| AJ++ 8 experts alone (stored A5) | 53.8 / 38.5 | 52.5 / 33.6 | **53.1** / 36.1 | 25.5 / 14.5 | `x1_9b_ref_ajppA5_f1_heldout` |
| AJ++ single alone (stored K1) | 45.7 / 20.3 | 38.3 / 19.4 | **42.0** / 19.9 | 14.1 / 5.1 | `x1_9b_ref_ajppK1_f1_heldout` |
| AJ++ 8 experts, x1 re-fit | 53.4 / 37.7 | 52.2 / 33.0 | **52.8** / 35.4 | 25.2 / 14.3 | `x1_9b_check_jpp_experts__asked__n128_f1_heldout` |
| AJ++ single, x1 re-fit | 45.7 / 20.3 | 38.3 / 19.4 | **42.0** / 19.9 | 14.2 / 5.1 | `x1_9b_check_jpp_single__asked__n128_f1_heldout` |

### No filter

| lens | dev | test | pooled | mean over layers (pooled) | run |
|---|---|---|---|---|---|
| logit lens | 30.8 / 9.6 | 31.2 / 7.8 | **31.0** / 8.7 | 8.2 / 1.5 | `x1_9b_ref_logit_f4_heldout` |
| J-lens (ours) | 36.2 / 16.7 | 31.0 / 13.6 | **33.7** / 15.2 | 8.8 / 3.0 | `x1_9b_ref_jlens_f4_heldout` |
| J++ released | 57.2 / 33.3 | 54.5 / 32.2 | **55.9** / 32.8 | 24.0 / 9.8 | `x1_9b_ref_jpp_f4_heldout` |
| J++ single matrix, raw text | 37.8 / 18.2 | 36.4 / 12.3 | **37.2** / 15.3 | 10.9 / 3.5 | `x1_9b_ref_jppsingle_f4_heldout` |
| J++ 8 experts, raw text | 56.0 / 32.3 | 49.1 / 27.1 | **52.6** / 29.7 | 20.6 / 7.7 | `x1_9b_ref_jppexperts_f4_heldout` |
| A-lens 98k alone | 65.2 / 38.8 | 61.5 / 36.7 | **63.4** / 37.8 | 37.1 / 14.0 | `x1_9b_ref_alens98k_f4_heldout` |
| AJ++ 8 experts alone (stored A5) | 53.8 / 38.5 | 52.5 / 33.6 | **53.1** / 36.1 | 25.5 / 14.5 | `x1_9b_ref_ajppA5_f4_heldout` |
| AJ++ single alone (stored K1) | 45.7 / 20.3 | 38.3 / 19.4 | **42.0** / 19.9 | 14.1 / 5.1 | `x1_9b_ref_ajppK1_f4_heldout` |
| AJ++ 8 experts, x1 re-fit | 53.4 / 37.7 | 52.2 / 33.0 | **52.8** / 35.4 | 25.2 / 14.3 | `x1_9b_check_jpp_experts__asked__n128_f4_heldout` |
| AJ++ single, x1 re-fit | 45.7 / 20.3 | 38.3 / 19.4 | **42.0** / 19.9 | 14.2 / 5.1 | `x1_9b_check_jpp_single__asked__n128_f4_heldout` |

### Per layer (full filter, pooled, top-10; single layer, no best-over-layers)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| logit lens | 7.3 | 5.0 | 2.9 | 1.3 | 7.3 | 21.5 | 19.0 |
| J-lens (ours) | 2.6 | 5.0 | 7.3 | 6.6 | 20.7 | 30.6 | 27.5 |
| J++ released | 17.0 | 22.4 | 27.5 | 22.0 | 36.7 | 41.4 | 34.0 |
| J++ single matrix, raw text | 7.3 | 10.4 | 8.8 | 8.7 | 24.6 | 31.3 | 27.1 |
| J++ 8 experts, raw text | 16.4 | 22.9 | 26.3 | 21.5 | 36.7 | 38.2 | 30.9 |
| A-lens 98k alone | 19.7 | 30.6 | 29.2 | 30.1 | 50.5 | 51.8 | 51.4 |
| AJ++ 8 experts alone (stored A5) | 16.9 | 19.7 | 18.5 | 20.7 | 36.7 | 36.8 | 35.8 |
| AJ++ single alone (stored K1) | 8.7 | 14.9 | 19.0 | 17.6 | 13.3 | 20.7 | 17.8 |
| AJ++ 8 experts, x1 re-fit | 17.8 | 19.8 | 19.5 | 21.3 | 37.9 | 36.6 | 35.7 |
| AJ++ single, x1 re-fit | 8.7 | 14.1 | 19.0 | 17.3 | 13.2 | 20.7 | 17.7 |

### Per task (full filter, pooled, top-10)

| lens | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|
| logit lens | 1.2 | 79.6 | 39.7 | 1.6 | 45.5 |
| J-lens (ours) | 6.1 | 88.9 | 56.6 | 6.2 | 58.4 |
| J++ released | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| J++ single matrix, raw text | 6.1 | 88.9 | 62.0 | 4.7 | 72.7 |
| J++ 8 experts, raw text | 30.5 | 83.3 | 72.7 | 12.5 | 96.1 |
| A-lens 98k alone | 47.6 | 94.4 | 79.7 | 20.3 | 75.3 |
| AJ++ 8 experts alone (stored A5) | 24.4 | 72.2 | 65.4 | 14.1 | 98.7 |
| AJ++ single alone (stored K1) | 22.0 | 81.5 | 58.6 | 6.2 | 57.1 |
| AJ++ 8 experts, x1 re-fit | 24.4 | 72.2 | 63.6 | 15.6 | 100.0 |
| AJ++ single, x1 re-fit | 22.0 | 81.5 | 58.6 | 6.2 | 57.1 |
