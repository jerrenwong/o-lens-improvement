# Task 5 results: read-time centring (EARLIER mean), arms 1-4, Qwen3.5-9B

SPEC: `runs/t5/SPEC.md` (commit cc9ec0d, pushed before any scoring; set C rules added in 73a265d before set C was read).
Detail files: `setA_table.md`, `setA_diff.md`, `setA_lists.md`, `setB.md`, `setC.md`, `examples_C.md`, `reading_notes.md`.

## Summary (from the numbers below)
1. **Set A: centring lowers the score in every arm, alpha and control.** No configuration beats its raw lens on top-10 or top-1.
2. **Alpha 1 halves the score of J++, the A-lens and arm 4:**

   | arm | raw top-10 | alpha 1 top-10 |
   |---|---|---|
   | 1: J++ | 60.3 | 30.2 |
   | 2: A-lens | 63.5 | 26.8 |
   | 4: J++ + A, both terms centred | 67.0 | 36.0 |

3. **Arm 3 (only the A term centred) loses least:** 67.0 -> 61.4 at alpha 1, 65.0 at alpha 0.5. The alpha 0.5 difference is -2.0 [-4.5, +0.0].
4. **Concept pairs lost far outnumber those gained:**
   - alpha 1: 174-195 lost against 2 gained (arms 1, 2, 4); 38 lost against 5 gained (arm 3);
   - alpha 0.5: 15-60 lost against 4-6 gained.
5. **The losses are on every task, not mainly on association.** They are largest on multilingual (-48 to -51 at alpha 1, arms 1, 2, 4), where the answer (the language) is in the prompt.
6. **The prompt's own mean hurts much more than any control.** Arm 1 at alpha 1, top-10:

   | mean subtracted | score |
   |---|---|
   | own prompt | 30.2 |
   | another prompt | 47.2 |
   | dataset mean | 50.0 |
   | random direction | 52.1 |

   So what is removed is content specific to the prompt, and on this benchmark that content includes the answer.
7. **Set B: centring does not widen the two-hop gap.** At the descriptor:
   - raw: J++ +0.077, A-lens +0.091, J++ + A +0.115;
   - centred: -0.038 to +0.010 relative to raw, every interval crossing 0.
   - Needed and associated hits fall together. At the last token all gaps are at about 0.
8. **Set C: centring does what was intended for repetition and background words, but also loses some marked content.**
   - Repeated top-10 slots fall: J++ 0.17 -> 0.06; A-lens 0.32-0.41 -> 0.09-0.10 (alpha 1).
   - Positions showing a background word fall: 0.53-0.76 -> 0.22-0.27.
   - False early hits on surprise texts fall (J++ 22 -> 11 positions; arm 4: 28 -> 13).
   - Early inference hits on inferable texts also fall (J++ 65 -> 23; A-lens 114 -> 24).
   - X is still at T in most transcripts (J++ surprise 7/7 -> 6/7; A-lens inferable 5/5 -> 3/5).
9. **Centred lists fill with non-Latin and junk tokens.** On the 30 reading items, the non-Latin share goes 0.11 -> 0.24 (J++) and 0.00 -> 0.20 (A-lens). On set C it goes 0.11 -> 0.25 (J++).
10. **Set D (WorkspaceBench, 27B) was not run.** See the end.

## Set A: J-lens benchmark held-out (156 dev + 153 test), full filter (f4), pooled

Top-10 / top-1 in % (best over layers); "mol" = mean over layers.

| arm | raw | a=0.5 | a=1 | a=1 other-prompt | a=1 dataset-mean | a=1 random-dir | a=0.5 other / dsmean / random |
|---|---|---|---|---|---|---|---|
| 1 J++ | 60.3 / 38.1 | 51.2 / 27.1 | 30.2 / 13.3 | 47.2 / 24.7 | 50.0 / 27.6 | 52.1 / 28.8 | 56.0 / 57.9 / 58.5 |
| 2 A-lens | 63.5 / 38.8 | 58.6 / 29.9 | 26.8 / 7.6 | 41.4 / 18.1 | 47.7 / 22.2 | 55.6 / 28.8 | 58.6 / 58.8 / 62.2 |
| 3 J++ + A, A centred | 67.0 / 45.0 | 65.0 / 42.4 | 61.4 / 37.9 | 61.5 / 39.6 | 61.5 / 40.3 | 64.8 / 42.9 | 65.7 / 65.0 / 66.3 |
| 4 J++ + A, both centred | 67.0 / 45.0 | 62.2 / 40.2 | 36.0 / 15.6 | 50.8 / 25.5 | 54.9 / 30.5 | 62.6 / 38.9 | 62.6 / 62.1 / 66.6 |

Centred minus raw, top-10, paired bootstrap (items resampled within task), pooled [95%]:

| arm | a=1 own | a=1 other | a=1 dsmean | a=1 random | a=0.5 own | a=0.5 other | a=0.5 dsmean | a=0.5 random |
|---|---|---|---|---|---|---|---|---|
| 1 | -30.0 [-35.2, -25.0] | -13.1 [-17.3, -9.3] | -10.3 [-14.0, -7.0] | -8.2 [-11.6, -5.0] | -9.0 [-12.5, -5.9] | -4.2 [-7.2, -1.6] | -2.4 [-4.4, -0.5] | -1.8 [-3.6, -0.0] |
| 2 | -36.7 [-41.8, -31.4] | -22.1 [-26.6, -17.7] | -15.8 [-19.9, -12.0] | -7.9 [-11.6, -4.5] | -4.9 [-8.0, -2.1] | -4.9 [-7.6, -2.5] | -4.7 [-7.2, -2.5] | -1.3 [-4.2, +1.4] |
| 3 | -5.7 [-8.9, -2.6] | -5.5 [-8.5, -2.8] | -5.5 [-8.6, -2.9] | -2.2 [-4.3, -0.2] | -2.0 [-4.5, +0.0] | -1.3 [-3.5, +0.5] | -2.1 [-4.2, -0.4] | -0.7 [-2.4, +0.9] |
| 4 | -31.0 [-36.3, -25.7] | -16.2 [-20.4, -12.3] | -12.1 [-15.9, -8.5] | -4.4 [-7.5, -1.5] | -4.8 [-7.8, -1.9] | -4.4 [-7.3, -1.8] | -4.9 [-7.9, -2.3] | -0.5 [-2.5, +1.5] |

Top-1, test half, and no-filter versions are in `setA_diff.md`.

Per task (top-10 change) and concept pairs gained / lost at top-10, no control (`setA_lists.md` has the item lists):

| config | association | multihop | multilingual | poetry | typo | gained / lost |
|---|---|---|---|---|---|---|
| J++ a=1 | -24.4 (1/21) | -37.0 (0/10) | -47.9 (1/113) | -10.9 (0/7) | -29.9 (0/23) | 2 / 174 |
| A-lens a=1 | -22.0 (2/20) | -51.9 (0/14) | -50.0 (0/117) | -14.1 (0/9) | -45.5 (0/35) | 2 / 195 |
| arm 3 a=1 | -9.8 (2/10) | -5.6 (1/2) | -9.6 (0/22) | -4.7 (1/4) | +1.3 (1/0) | 5 / 38 |
| arm 4 a=1 | -30.5 (1/26) | -35.2 (1/10) | -50.6 (0/118) | -14.1 (0/9) | -24.7 (0/19) | 2 / 182 |
| J++ a=0.5 | -11.0 (2/11) | -11.1 (0/3) | -17.4 (1/41) | -3.1 (1/3) | -2.6 (0/2) | 4 / 60 |
| A-lens a=0.5 | -4.9 (2/6) | -7.4 (0/2) | -7.6 (0/18) | -3.1 (1/3) | -1.3 (1/2) | 4 / 31 |
| arm 3 a=0.5 | +0.0 (3/3) | -3.7 (0/1) | -3.1 (1/8) | -4.7 (0/3) | +1.3 (1/0) | 5 / 15 |
| arm 4 a=0.5 | -8.5 (2/9) | -7.4 (0/2) | -7.3 (1/18) | -3.1 (1/3) | +2.6 (2/0) | 6 / 32 |

**Checks**
- **Rows with fewer than 2 earlier tokens** (left raw, counted as not centred): 2 of 309.
- **Alignment.** EARLIER means come from a fresh forward pass. Cosine with the bench's stored residual at the read token is >= 0.99914 at every layer.
- **Alpha 0** runs the same code path as the raw lens:
  - A-lens alpha 0 = the x1 reference exactly (63.46 / 38.81).
  - J++ alpha 0 = 60.25 / 38.05, against the x1 reference's 60.06 / 38.05. That reference reads the fp16 INTERFACE copy of J++; this candidate uses ctx.JPP (fp32). Ranks differ on deep-rank rows only.
- **Fast path.** It gave a summary.json identical to my finished run `t5_9b_a3_al0.5_none` (the CSVs differ only in the run-name column).

## Set B: two-hop pairs, half A (104 pairs, 208 prompts), needed - associated, any layer, top-1 exclusion

Cluster bootstrap over subjects (2,000, seed 0). Last column: centred gap minus raw gap (paired).

| config | descriptor gap | vs raw | last-token gap | vs raw |
|---|---|---|---|---|
| J++ raw | +0.077 [+0.029, +0.130] | | +0.010 [+0.000, +0.024] | |
| J++ a=1 | +0.038 [-0.005, +0.082] | -0.038 [-0.087, +0.010] | +0.000 | -0.010 [-0.024, +0.000] |
| J++ a=0.5 | +0.077 [+0.038, +0.125] | +0.000 [-0.029, +0.029] | +0.000 | -0.010 [-0.024, +0.000] |
| A-lens raw | +0.091 [+0.053, +0.135] | | +0.010 [-0.019, +0.039] | |
| A-lens a=1 | +0.077 [+0.038, +0.115] | -0.014 [-0.067, +0.038] | +0.000 | -0.010 [-0.039, +0.019] |
| A-lens a=0.5 | +0.087 [+0.048, +0.130] | -0.005 [-0.048, +0.038] | +0.005 | -0.005 [-0.044, +0.034] |
| J++ + A raw | +0.115 [+0.067, +0.163] | | +0.015 [-0.005, +0.039] | |
| arm 3 a=1 | +0.111 [+0.067, +0.159] | -0.005 [-0.048, +0.038] | +0.005 | -0.010 [-0.029, +0.010] |
| arm 3 a=0.5 | +0.125 [+0.077, +0.173] | +0.010 [-0.029, +0.053] | +0.019 | +0.005 [-0.019, +0.029] |
| arm 4 a=1 | +0.082 [+0.024, +0.139] | -0.034 [-0.091, +0.024] | +0.000 | -0.015 [-0.044, +0.010] |
| arm 4 a=0.5 | +0.101 [+0.058, +0.144] | -0.014 [-0.053, +0.024] | +0.010 | -0.005 [-0.029, +0.015] |

- **Hit rates fall together.** J++ at the descriptor: needed 0.255 -> 0.173, associated 0.178 -> 0.135 (alpha 1).
- **Controls for the best-looking arm** (arm 3 a=0.5, the largest centred gap at the descriptor):
  - other-prompt +0.135, dataset-mean +0.101, random +0.135;
  - own prompt +0.125. The own-prompt mean is not distinguishable from the controls.
- **Raw rows reproduce Task 6** to within single-forward numerics:
  - J++ is identical at every printed number: needed 0.255, associated 0.178, gap +0.077.
  - A-lens: needed 0.375 vs 0.370; J++ + A: associated 0.284 vs 0.269.
  - Cause: t6 batched prompts of equal length; t5 runs one prompt at a time. Ranks beyond about 700 differ.
- P2 (same bridge, needed vs associated) is in `setB.md`.

## Set C: 12 transcripts (7 surprise, 5 inferable), every token, counts

Rules: `probes/t5_setC_v1_README.md`. Per-transcript rows: `setC.md`. Lists at T-2..T+2: `examples_C.md`.

| arm | config | surprise: X at T (of 7) | surprise: false early hits (positions) | inferable: X at T (of 5) | inferable: hits in [E, T) | repetition | background share |
|---|---|---|---|---|---|---|---|
| 1 J++ | raw | 7 | 22 | 4 | 65 | 0.17 | 0.53-0.56 |
| 1 J++ | a=0.5 | 7 | 18 | 4 | 43 | 0.10 | 0.35-0.38 |
| 1 J++ | a=1 | 6 | 11 | 4 | 23 | 0.05-0.06 | 0.23-0.27 |
| 2 A-lens | raw | 7 | 30 | 5 | 114 | 0.32-0.41 | 0.66-0.76 |
| 2 A-lens | a=0.5 | 7 | 35 | 5 | 86 | 0.19-0.22 | 0.53-0.56 |
| 2 A-lens | a=1 | 6 | 16 | 3 | 24 | 0.09-0.10 | 0.22-0.25 |
| 3 J++ + A, A centred | raw | 7 | 28 | 5 | 106 | 0.28-0.32 | 0.66-0.71 |
| 3 | a=0.5 | 7 | 28 | 5 | 86 | 0.22-0.24 | 0.58-0.59 |
| 3 | a=1 | 7 | 24 | 5 | 59 | 0.16-0.17 | 0.41-0.48 |
| 4 both centred | a=0.5 | 7 | 27 | 5 | 72 | 0.17-0.18 | 0.46-0.50 |
| 4 both centred | a=1 | 7 | 13 | 4 | 32 | 0.08-0.09 | 0.25-0.30 |

Ranges are surprise-inferable class means.

**Notes on set C**
- **X is found at T in almost every case, raw or centred.** Most transcripts also show X before T.
  - For surprise texts these false hits are partly genuine anticipation: "French" after "Paris"; "hardware" and "tools" early in the shopping list.
- **Centring cuts the early hits roughly in proportion to how much it cuts repetition.** It does not single out the "unexpected" ones.
- **Two transcripts are weak tests:**
  - c02 (the answer "26" is split into digit tokens, so only " twenty" counts);
  - c10 (its clue "Ulm" is token 2, before the first read position 3).
- **Transcripts are 47-75 tokens**, shorter than the 60-150 asked for.
- **One rule change after reading (documented in the set C README).** Fragment groups of X and background words were dropped: tokens with fewer than 4 letters that are not the whole word, such as " IC" for Iceland, "pe" for peanut, " rel" for relativity.
  - It was made after the first set C summary was seen, because the fragments produced spurious hits.
- **Centred set C lists also fill with non-Latin tokens:** J++ 0.11 -> 0.25, A-lens 0.00 -> 0.17, arm 4 0.26 (alpha 1).

## The plan's "what would count against centring", point by point
1. **"The wrong-prompt mean does the same as the right one."**
   - Set A: no. The right (own-prompt) mean does much MORE damage than the wrong one: J++ a=1 -30.0 against -13.1, A-lens -36.7 against -22.1, arm 4 -31.0 against -16.2. Only arm 3 is equal (-5.7 against -5.5).
   - Set B: the own mean and the other-prompt mean are indistinguishable.
   - So centring removes prompt-specific content. On these benchmarks that content is largely the answer.
2. **"On set A the items lost outnumber the items gained for every lens, and set B's gap does not widen."** Both hold.
   - Lost exceeds gained in every arm and alpha (smallest case: arm 3 at alpha 0.5, 15 against 5).
   - The set B gap does not widen in any arm (every paired interval contains 0; point estimates from -0.038 to +0.010).
3. **"On set C the marked content disappears along with the repeated words."**
   - Partly. X at T is kept in most transcripts: lost in 1 of 7 surprise texts for J++ and the A-lens; lost in 2 of 5 inferable texts for the A-lens.
   - Early readings shrink as much as the repetition does. The inferable class's early-inference hits fall by 50-80% at alpha 1.

## Reading (30 fixed items; `reading_notes.md`)
- **What disappears:**
  - answers that the earlier text already pointed to (typo "cold watre": "water" goes from rank 1 to rank 15,599 for the A-lens);
  - theme words.
- **What appears:** junk and non-Latin tokens (锰, 收藏本站, realDonaldTrump), and the same topic in Chinese (潜水, 记忆).
- **Arm 3 keeps about 41% of each list; arms 1, 2 and 4 keep about 10%.**

## Set D: not run
- **What is on disk:** stored 27B residuals (`.hf27/wsb/store`, 6.3 GB) and 27B A-lens maps (ask3/ask5).
- **Why it was skipped:**
  - Its statistics ("bridge kept, rival countries") need new scoring code on the WorkspaceBench lists, and the existing pipeline (`scripts/wsb/`) is built around the judge.
  - The 27B J++ / A-lens read-out needs the separate 27B environment (`/root/wsb_env`).
  - Doing it without a judge would have meant writing a new judge-free metric. That does not fit the remaining time before the report, and the plan marks set D optional.
