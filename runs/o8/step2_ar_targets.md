# o8 step 2: what the AR is paired with (27B, held-out benchmark)

SPEC: runs/o8/SPEC3.md (commit dd53847, before any fine-tuned AR was scored). Code: scripts/o8c/. Data, adapters, scores: .hf27/o8c/.

## Summary
1. Fine-tuning the released AR for 760 steps (batch 128, lr 1e-4) raises its fit to whatever it is trained on. Own validation cosine: CONTROL .685→.749, READPOS .678→.800, ASKED .618→.752, WORDS .627→.772 (E5).
2. Every fine-tuned AR is a WORSE selector than the released AR on M1 (all items): CONTROL -3.5 [-5.5, -1.7], READPOS -2.9, ASKED -3.2 [-5.3, -1.1], WORDS -2.3. Even CONTROL (released-type pairs) loses, so the fine-tune itself costs about 3 points.
3. ASKED vs CONTROL on M1: +0.4 [-1.1, +1.8] on all items; +3.1 [-0.7, +7.2] not guessable; +1.5 [-0.3, +3.4] on not-guessable association + multilingual. None excludes 0.
4. ASKED vs WORDS (text-only control): -0.8 [-2.6, +0.9] on all items, +1.4 [-0.6, +3.4] on the primary subset. Asking the model adds nothing measurable at the AR.
5. E2, which orders spans by the prompt-only guesser's guesses, scores 46.2 on M1, beating every AR by 9-12 points on all items. That gain comes only from guessable items. On the primary subset E2 scores 12.3 vs ASKED 14.3 (+2.0 [-0.4, +4.6]).
6. On M2 k=4 every arm is within about 2 points of the released AR. ASKED is +2.1 [-0.3, +4.6] on the primary subset and +2.9 [+0.2, +5.6] over WORDS there; this is the only interval excluding 0 in ASKED's favour.
7. E3 word lens (top-10, best of 40/48/56): released 24.6, ASKED 22.2/24.2, WORDS 20.8/21.7, READPOS 16.5/16.8, CONTROL 12.2/14.1. On the primary subset ASKED's word lens scores 7.7/7.6 vs released 3.3, still tiny. The kinds of words also differ: ASKED's top words are abstract nouns (diving, exhaustion, drowning…), while the released AR's are names and CONTROL's are discourse adverbs.
8. E4 two-hop (half A): P1 is unchanged at the descriptor (.55-.56 for all). At the last token every arm is slightly above the released AR (released +.383, READPOS +.439, WORDS +.434, ASKED +.413), with overlapping intervals.
9. Reading (30 items x 2 layers, seed 0): the fine-tuned ARs often pick the same span as each other (ASKED = CONTROL 21/60). They rarely pick the released AR's top span (6-15/60). The chosen spans are similar continuations, and I saw no systematic shift toward spans that name the concept.
10. Against the idea: points 1, 3 and 4 of SPEC3 hold on M1 (ASKED is no better than CONTROL, E2 on all items, or WORDS). Point 4 is mixed: a small, uncertain gain on the primary subset.

Deviations: READPOS and WORDS have about 96.6k training pairs (empty texts dropped), so their last ~650 pairs come from a second shuffled pass (o8c_train4.py), keeping 760 steps for every arm. The collection script was revised during the run for speed only (v5→v7: timers, a /root copy, partial batches padded with copies); outputs are unchanged in format. Pool prefixes contain some mojibake (pool data as is).

Gate: released AR re-scored on the pod vs step 0 stored span scores, max |diff| = 0.0.

Arm rows without a seed = item scores averaged over 2 AR seeds x 3 pool seeds; seed rows over 3 pool seeds. Released AR = step 1's S1.
S0 random (step 1): M1 pooled 36.8, not guessable 28.7, ng assoc+multiling 14.0; M2 k=4 pooled 67.2.


## E1/E2 M1, best of 40/48/56

| row | pooled | dev | test | guessable | not guessable | not guessable, assoc+multiling | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| released | 37.9 | 42.3 | 33.3 | 42.5 | 30.8 | 15.2 | 17.1 | 62.8 | 22.7 | 14.4 | 72.7 |
| CONTROL_s0 | 34.4 | 39.7 | 28.8 | 38.6 | 24.1 | 12.7 | 12.2 | 59.8 | 22.0 | 13.8 | 64.1 |
| CONTROL_s1 | 34.4 | 39.8 | 28.7 | 38.0 | 27.1 | 12.7 | 11.4 | 59.8 | 22.2 | 11.8 | 66.7 |
| READPOS_s0 | 35.2 | 40.5 | 29.8 | 39.4 | 28.3 | 13.2 | 12.6 | 59.0 | 22.4 | 13.3 | 68.8 |
| READPOS_s1 | 34.8 | 39.5 | 29.9 | 38.2 | 27.0 | 13.3 | 11.8 | 57.3 | 22.2 | 14.9 | 68.0 |
| ASKED_s0 | 35.3 | 38.8 | 31.6 | 38.6 | 29.2 | 15.6 | 14.6 | 59.4 | 24.1 | 9.2 | 69.3 |
| ASKED_s1 | 34.2 | 38.6 | 29.5 | 37.8 | 28.2 | 12.9 | 11.4 | 60.3 | 22.9 | 6.7 | 69.7 |
| WORDS_s0 | 35.4 | 40.3 | 30.3 | 39.6 | 27.8 | 12.0 | 14.2 | 59.8 | 19.1 | 14.9 | 68.8 |
| WORDS_s1 | 35.8 | 41.9 | 29.4 | 39.3 | 28.5 | 13.7 | 14.6 | 61.5 | 20.4 | 12.3 | 70.1 |
| CONTROL | 34.4 | 39.7 | 28.8 | 38.3 | 25.6 | 12.7 | 11.8 | 59.8 | 22.1 | 12.8 | 65.4 |
| READPOS | 35.0 | 40.0 | 29.8 | 38.8 | 27.6 | 13.3 | 12.2 | 58.1 | 22.3 | 14.1 | 68.4 |
| ASKED | 34.8 | 38.7 | 30.6 | 38.2 | 28.7 | 14.3 | 13.0 | 59.8 | 23.5 | 7.9 | 69.5 |
| WORDS | 35.6 | 41.1 | 29.8 | 39.4 | 28.1 | 12.9 | 14.4 | 60.7 | 19.8 | 13.6 | 69.5 |
| E2 text-only (guesses) | 46.2 | 49.9 | 42.4 | 54.4 | 29.2 | 12.3 | 17.9 | 70.9 | 22.8 | 39.0 | 80.5 |
| S4 support jpp+A | 46.6 | 51.7 | 41.3 | 52.4 | 36.3 | 25.9 | 23.2 | 67.9 | 41.7 | 21.0 | 79.2 |
| S6 oracle | 55.8 | 59.8 | 51.6 | 62.0 | 45.7 | 32.6 | 33.3 | 73.9 | 46.2 | 43.6 | 81.8 |

## E1/E2 M2 k=1, best of 40/48/56

| row | pooled | dev | test | guessable | not guessable | not guessable, assoc+multiling | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| released | 49.5 | 52.9 | 45.9 | 53.2 | 47.9 | 26.5 | 34.6 | 73.5 | 28.3 | 24.6 | 86.6 |
| CONTROL_s0 | 46.8 | 51.0 | 42.4 | 50.8 | 40.9 | 24.8 | 31.7 | 71.8 | 27.6 | 24.6 | 78.4 |
| CONTROL_s1 | 48.0 | 52.1 | 43.7 | 53.0 | 42.6 | 24.8 | 33.3 | 68.8 | 27.6 | 27.7 | 82.7 |
| READPOS_s0 | 47.5 | 51.4 | 43.4 | 51.7 | 45.1 | 25.4 | 33.3 | 68.4 | 27.4 | 26.7 | 81.8 |
| READPOS_s1 | 48.1 | 51.4 | 44.6 | 52.0 | 42.9 | 27.3 | 35.4 | 67.5 | 27.9 | 28.2 | 81.4 |
| ASKED_s0 | 46.6 | 49.1 | 44.0 | 51.0 | 40.5 | 25.4 | 33.3 | 67.9 | 27.4 | 20.5 | 84.0 |
| ASKED_s1 | 45.3 | 48.9 | 41.4 | 49.7 | 39.7 | 23.4 | 30.9 | 65.4 | 26.6 | 19.0 | 84.4 |
| WORDS_s0 | 48.3 | 53.7 | 42.7 | 52.5 | 43.0 | 22.6 | 30.9 | 67.9 | 25.5 | 32.3 | 84.8 |
| WORDS_s1 | 46.6 | 52.3 | 40.7 | 50.5 | 40.3 | 24.0 | 30.9 | 65.4 | 27.0 | 27.7 | 82.3 |
| CONTROL | 47.4 | 51.6 | 43.1 | 51.9 | 41.8 | 24.8 | 32.5 | 70.3 | 27.6 | 26.2 | 80.5 |
| READPOS | 47.8 | 51.4 | 44.0 | 51.8 | 44.0 | 26.3 | 34.3 | 67.9 | 27.6 | 27.4 | 81.6 |
| ASKED | 45.9 | 49.0 | 42.7 | 50.4 | 40.1 | 24.4 | 32.1 | 66.7 | 27.0 | 19.7 | 84.2 |
| WORDS | 47.5 | 53.0 | 41.7 | 51.5 | 41.7 | 23.3 | 30.9 | 66.7 | 26.2 | 30.0 | 83.5 |
| E2 text-only (guesses) | 64.8 | 66.5 | 62.9 | 75.0 | 44.2 | 26.3 | 43.9 | 84.6 | 29.9 | 66.2 | 99.1 |
| S4 support jpp+A | 56.4 | 60.2 | 52.4 | 61.3 | 51.3 | 36.5 | 37.4 | 73.9 | 48.2 | 27.7 | 94.8 |
| S6 oracle | 78.9 | 80.2 | 77.5 | 84.9 | 72.6 | 56.4 | 66.3 | 91.0 | 61.4 | 76.4 | 99.6 |

## E1/E2 M2 k=4, best of 40/48/56

| row | pooled | dev | test | guessable | not guessable | not guessable, assoc+multiling | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| released | 67.0 | 70.0 | 63.7 | 74.2 | 59.6 | 40.7 | 49.6 | 83.8 | 49.3 | 53.8 | 98.3 |
| CONTROL_s0 | 66.0 | 68.3 | 63.5 | 73.6 | 57.9 | 40.6 | 50.8 | 83.8 | 47.8 | 50.3 | 97.4 |
| CONTROL_s1 | 65.3 | 68.6 | 61.8 | 72.3 | 56.1 | 40.3 | 49.6 | 83.3 | 48.0 | 47.7 | 97.8 |
| READPOS_s0 | 66.2 | 67.9 | 64.4 | 72.6 | 61.5 | 41.3 | 49.2 | 85.0 | 48.7 | 51.8 | 96.5 |
| READPOS_s1 | 65.7 | 68.3 | 62.9 | 72.4 | 58.4 | 41.7 | 51.2 | 82.1 | 47.9 | 50.3 | 97.0 |
| ASKED_s0 | 64.4 | 66.6 | 62.0 | 70.8 | 53.7 | 42.7 | 50.8 | 79.1 | 49.4 | 44.1 | 98.7 |
| ASKED_s1 | 66.3 | 68.0 | 64.4 | 72.7 | 55.5 | 42.9 | 51.6 | 84.6 | 48.7 | 47.7 | 98.7 |
| WORDS_s0 | 65.6 | 68.5 | 62.5 | 72.5 | 55.6 | 39.1 | 49.2 | 82.1 | 45.9 | 53.3 | 97.4 |
| WORDS_s1 | 66.2 | 69.1 | 63.1 | 72.5 | 58.0 | 40.8 | 50.8 | 81.2 | 46.7 | 54.4 | 97.8 |
| CONTROL | 65.6 | 68.5 | 62.7 | 72.9 | 57.0 | 40.5 | 50.2 | 83.5 | 47.9 | 49.0 | 97.6 |
| READPOS | 66.0 | 68.1 | 63.7 | 72.5 | 59.9 | 41.5 | 50.2 | 83.5 | 48.3 | 51.0 | 96.8 |
| ASKED | 65.3 | 67.3 | 63.2 | 71.8 | 54.6 | 42.8 | 51.2 | 81.8 | 49.1 | 45.9 | 98.7 |
| WORDS | 65.9 | 68.8 | 62.8 | 72.5 | 56.8 | 39.9 | 50.0 | 81.6 | 46.3 | 53.8 | 97.6 |
| E2 text-only (guesses) | 73.1 | 73.9 | 72.3 | 82.6 | 59.4 | 40.1 | 52.4 | 90.2 | 49.7 | 73.8 | 99.6 |
| S4 support jpp+A | 71.2 | 73.3 | 68.9 | 78.2 | 56.5 | 49.5 | 54.5 | 85.9 | 60.9 | 55.9 | 98.7 |
| S6 oracle | 80.0 | 81.4 | 78.4 | 86.3 | 73.4 | 58.4 | 66.3 | 91.0 | 66.5 | 76.4 | 99.6 |

## Differences, M1 (paired bootstrap within task, 5,000 draws)

| a - b | all pooled | all test | not guess. | ng assoc+multiling | guessable |
|---|---|---|---|---|---|
| CONTROL - released | -3.5 [-5.5, -1.7] | -4.6 [-7.0, -2.3] | -5.2 [-9.3, -1.4] | -2.5 [-5.3, +0.1] | -4.2 [-6.7, -1.8] |
| READPOS - released | -2.9 [-4.9, -1.0] | -3.5 [-6.2, -1.1] | -3.1 [-6.5, -0.4] | -2.0 [-4.7, +0.7] | -3.7 [-6.2, -1.3] |
| ASKED - released | -3.2 [-5.3, -1.1] | -2.8 [-5.7, +0.1] | -2.1 [-5.3, +0.4] | -1.0 [-3.8, +1.8] | -4.2 [-7.1, -1.6] |
| WORDS - released | -2.3 [-4.4, -0.3] | -3.5 [-6.0, -1.2] | -2.6 [-4.5, -0.7] | -2.4 [-5.0, +0.2] | -3.0 [-6.4, +0.2] |
| ASKED - CONTROL | +0.4 [-1.1, +1.8] | +1.8 [-0.3, +3.9] | +3.1 [-0.7, +7.2] | +1.5 [-0.3, +3.4] | -0.0 [-2.1, +1.9] |
| ASKED - WORDS | -0.8 [-2.6, +0.9] | +0.7 [-1.7, +3.2] | +0.6 [-1.8, +3.0] | +1.4 [-0.6, +3.4] | -1.2 [-4.3, +1.7] |
| ASKED - E2 text-only (guesses) | -11.5 [-14.3, -8.8] | -11.8 [-16.5, -7.6] | -0.5 [-3.3, +1.5] | +2.0 [-0.4, +4.6] | -16.2 [-20.1, -12.5] |
| READPOS - CONTROL | +0.6 [-0.7, +2.0] | +1.1 [-0.9, +2.9] | +2.0 [-1.1, +5.3] | +0.5 [-1.1, +2.2] | +0.5 [-1.2, +2.2] |
| WORDS - CONTROL | +1.2 [-0.4, +2.9] | +1.1 [-0.9, +3.0] | +2.5 [-1.2, +6.7] | +0.1 [-2.0, +2.4] | +1.1 [-1.7, +4.2] |
| E2 text-only (guesses) - released | +8.3 [+5.9, +10.8] | +9.0 [+5.4, +13.1] | -1.5 [-5.1, +2.0] | -2.9 [-5.1, -0.9] | +11.9 [+8.6, +15.5] |

## Differences, M2 k=4 (paired bootstrap within task, 5,000 draws)

| a - b | all pooled | all test | not guess. | ng assoc+multiling | guessable |
|---|---|---|---|---|---|
| CONTROL - released | -1.3 [-3.1, +0.4] | -1.1 [-3.8, +1.7] | -2.6 [-5.5, +0.2] | -0.2 [-3.4, +2.8] | -1.3 [-3.3, +0.6] |
| READPOS - released | -1.0 [-3.0, +1.0] | -0.0 [-3.2, +3.2] | +0.3 [-10.0, +10.6] | +0.8 [-2.4, +3.8] | -1.8 [-4.0, +0.6] |
| ASKED - released | -1.6 [-3.6, +0.3] | -0.5 [-3.7, +2.7] | -5.0 [-11.1, +1.1] | +2.1 [-0.3, +4.6] | -2.5 [-4.8, -0.1] |
| WORDS - released | -1.1 [-3.4, +1.3] | -0.9 [-4.8, +3.1] | -2.8 [-12.4, +6.6] | -0.8 [-3.7, +2.3] | -1.7 [-4.5, +1.1] |
| ASKED - CONTROL | -0.3 [-1.9, +1.2] | +0.5 [-2.0, +3.0] | -2.4 [-6.2, +1.2] | +2.3 [-0.2, +5.2] | -1.2 [-3.2, +0.9] |
| ASKED - WORDS | -0.5 [-2.3, +1.2] | +0.4 [-2.2, +3.2] | -2.2 [-6.2, +1.9] | +2.9 [+0.2, +5.6] | -0.7 [-2.8, +1.5] |
| ASKED - E2 text-only (guesses) | -7.8 [-10.1, -5.7] | -9.0 [-12.5, -5.8] | -4.8 [-11.0, +1.4] | +2.7 [-0.3, +5.9] | -10.8 [-13.5, -8.3] |
| READPOS - CONTROL | +0.3 [-0.9, +1.5] | +1.0 [-0.8, +2.9] | +2.9 [-4.8, +10.6] | +1.0 [-1.1, +3.3] | -0.5 [-1.9, +0.9] |
| WORDS - CONTROL | +0.2 [-1.9, +2.4] | +0.1 [-3.6, +3.6] | -0.2 [-7.3, +6.8] | -0.5 [-3.8, +2.8] | -0.4 [-3.1, +2.1] |
| E2 text-only (guesses) - released | +6.2 [+4.3, +8.3] | +8.5 [+5.6, +11.9] | -0.2 [-1.2, +0.7] | -0.6 [-2.9, +1.8] | +8.4 [+6.1, +10.8] |

## E3: AR as a word lens (30,000 space-led words), best of 40/48/56

| AR | k | pooled | dev | test | guessable | not guessable | not guessable, assoc+multiling |
|---|---|---|---|---|---|---|---|
| released | top-10 | 24.6 | 25.2 | 23.9 | 27.6 | 15.3 | 3.3 |
| released | top-1 | 10.9 | 11.8 | 9.9 | 11.2 | 9.4 | 1.1 |
| CONTROL_s0 | top-10 | 12.2 | 12.6 | 11.7 | 12.1 | 12.5 | 1.3 |
| CONTROL_s0 | top-1 | 5.0 | 5.2 | 4.7 | 5.1 | 4.1 | 0.3 |
| CONTROL_s1 | top-10 | 14.1 | 13.3 | 14.8 | 14.0 | 12.9 | 2.2 |
| CONTROL_s1 | top-1 | 4.5 | 4.2 | 4.9 | 4.5 | 4.3 | 0.6 |
| READPOS_s0 | top-10 | 16.5 | 16.7 | 16.2 | 17.2 | 18.2 | 2.9 |
| READPOS_s0 | top-1 | 7.2 | 6.1 | 8.4 | 7.1 | 12.0 | 0.0 |
| READPOS_s1 | top-10 | 16.8 | 17.3 | 16.2 | 16.1 | 22.9 | 2.2 |
| READPOS_s1 | top-1 | 7.0 | 6.5 | 7.4 | 6.8 | 12.0 | 0.0 |
| ASKED_s0 | top-10 | 22.2 | 22.7 | 21.5 | 24.0 | 15.1 | 7.7 |
| ASKED_s0 | top-1 | 6.9 | 7.1 | 6.6 | 7.1 | 8.3 | 0.6 |
| ASKED_s1 | top-10 | 24.2 | 22.3 | 26.1 | 28.7 | 15.0 | 7.6 |
| ASKED_s1 | top-1 | 7.5 | 9.4 | 5.6 | 8.3 | 8.1 | 0.3 |
| WORDS_s0 | top-10 | 20.8 | 21.4 | 20.1 | 21.8 | 20.7 | 1.7 |
| WORDS_s0 | top-1 | 9.7 | 10.4 | 8.9 | 10.0 | 12.0 | 0.0 |
| WORDS_s1 | top-10 | 21.7 | 22.3 | 21.1 | 21.9 | 20.3 | 0.8 |
| WORDS_s1 | top-1 | 11.9 | 11.1 | 12.6 | 11.5 | 16.3 | 0.8 |

Top-10 words, item association|(first association item), L56:
- released (association|air-h): Mara, Elias, Meanwhile, Marcus, Alex, Leo, Lena, Liam, Arthur, Ash
- CONTROL_s0 (association|air-h): Needless, Lastly, Fortunately, Unfortunately, Thankfully, Rew, Moreover, However, Interestingly, Furthermore
- READPOS_s0 (association|air-h): rewritten, summarize, Rew, paraph, revise, rewrite, summar, translate, rewriting, summary
- ASKED_s0 (association|air-h): diving, exhaustion, drowning, desperation, urgency, anticipation, discomfort, surfing, satisfaction, irony
- WORDS_s0 (association|air-h): deeper, vanished, anymore, undone, breath, tighter, drown, mattered, again, froze

## E4: two-hop half A (needed - associated bridge hit, any of 40/48/56, seed means, cluster bootstrap over subjects)

| position | measure | AR | n | needed | associated | P1 [95%] |
|---|---|---|---|---|---|---|
| desc | M1 | released | 129 | 0.822 | 0.264 | +0.558 [+0.463, +0.646] |
| desc | M1 | CONTROL | 129 | 0.823 | 0.265 | +0.558 [+0.470, +0.645] |
| desc | M1 | READPOS | 129 | 0.828 | 0.271 | +0.557 [+0.463, +0.645] |
| desc | M1 | ASKED | 129 | 0.815 | 0.270 | +0.545 [+0.448, +0.636] |
| desc | M1 | WORDS | 129 | 0.811 | 0.265 | +0.547 [+0.451, +0.638] |
| desc | M2 | released | 129 | 0.873 | 0.481 | +0.393 [+0.295, +0.488] |
| desc | M2 | CONTROL | 129 | 0.873 | 0.483 | +0.390 [+0.297, +0.483] |
| desc | M2 | READPOS | 129 | 0.875 | 0.481 | +0.394 [+0.301, +0.487] |
| desc | M2 | ASKED | 129 | 0.880 | 0.500 | +0.380 [+0.287, +0.472] |
| desc | M2 | WORDS | 129 | 0.881 | 0.490 | +0.391 [+0.296, +0.483] |
| last | M1 | released | 128 | 0.477 | 0.094 | +0.383 [+0.302, +0.466] |
| last | M1 | CONTROL | 128 | 0.487 | 0.082 | +0.405 [+0.327, +0.482] |
| last | M1 | READPOS | 128 | 0.503 | 0.064 | +0.439 [+0.359, +0.517] |
| last | M1 | ASKED | 128 | 0.486 | 0.073 | +0.413 [+0.336, +0.491] |
| last | M1 | WORDS | 128 | 0.501 | 0.068 | +0.434 [+0.349, +0.514] |
| last | M2 | released | 128 | 0.633 | 0.224 | +0.409 [+0.318, +0.500] |
| last | M2 | CONTROL | 128 | 0.637 | 0.221 | +0.415 [+0.327, +0.507] |
| last | M2 | READPOS | 128 | 0.646 | 0.219 | +0.427 [+0.339, +0.518] |
| last | M2 | ASKED | 128 | 0.638 | 0.207 | +0.431 [+0.344, +0.522] |
| last | M2 | WORDS | 128 | 0.651 | 0.223 | +0.428 [+0.336, +0.521] |

## E5: mean validation cosine (rows = AR, columns = held-out pairs of each arm)

| AR | CONTROL | READPOS | ASKED | WORDS |
|---|---|---|---|---|
| released | 0.6845 | 0.6778 | 0.6188 | 0.6259 |
| CONTROL_s0 | 0.7493 | 0.7805 | 0.6875 | 0.6857 |
| CONTROL_s1 | 0.7493 | 0.7811 | 0.6876 | 0.6855 |
| READPOS_s0 | 0.7292 | 0.8001 | 0.7048 | 0.7035 |
| READPOS_s1 | 0.7295 | 0.7999 | 0.7050 | 0.7034 |
| ASKED_s0 | 0.7181 | 0.7628 | 0.7525 | 0.7068 |
| ASKED_s1 | 0.7178 | 0.7615 | 0.7521 | 0.7077 |
| WORDS_s0 | 0.6417 | 0.7060 | 0.6850 | 0.7724 |
| WORDS_s1 | 0.6446 | 0.7075 | 0.6899 | 0.7729 |

Training curves (end points): see .hf27/o8c/ar/*.json
- ASKED s0: train loss first 0.6471 last 0.4899; own val cos 0.6181 -> 0.7525; peak 50.6 GB; 36 min
- ASKED s1: train loss first 0.6525 last 0.5013; own val cos 0.6181 -> 0.7521; peak 50.6 GB; 36 min
- CONTROL s0: train loss first 0.5807 last 0.5047; own val cos 0.6852 -> 0.7493; peak 51.3 GB; 43 min
- CONTROL s1: train loss first 0.5927 last 0.5048; own val cos 0.6852 -> 0.7493; peak 51.3 GB; 43 min
- READPOS s0: train loss first 0.5222 last 0.3908; own val cos 0.6783 -> 0.8001; peak 51.3 GB; 42 min
- READPOS s1: train loss first 0.5280 last 0.3821; own val cos 0.6783 -> 0.7998; peak 51.3 GB; 42 min
- WORDS s0: train loss first 0.6286 last 0.4394; own val cos 0.6275 -> 0.7724; peak 51.3 GB; 39 min
- WORDS s1: train loss first 0.6224 last 0.4429; own val cos 0.6275 -> 0.7729; peak 51.3 GB; 38 min
