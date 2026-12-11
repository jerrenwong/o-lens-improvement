# 9B guessable split (side job E of Task 8 step 1)

## Summary
1. The 9B prompt-only guesser hits 155 of 309 held-out items (50%). By task: association 18/82, multihop 21/27, multilingual 4/59, poetry 40/64, typo 72/77. On 27B the same guesser hit 217/327.
2. As a row, the guesser scores 51.6 (top-1 = top-10 by construction). That is above the logit lens (33.5) and the tuned lens (29.6), and close to AJ++ (50.4 / 52.5).
3. On guessable items the A-lenses lead: last-token 75.9, 98k 75.7, trained 73.3, against released J++ 69.1 and J++ 8 experts 67.2.
4. On not-guessable items the order flips: J++ 8 experts own horizon 62.1, J++ + A constant 61.2, released J++ 58.0; trained A-lens 43.9 (last-token 49.4). Trained A-lens minus J++ 8 experts own horizon: -18.2 [-25.3, -9.3] (test half -12.2 [-20.7, +0.4]). Minus released J++: -14.1 [-19.8, -5.6].
5. Caveat: the not-guessable macro mixes very unequal tasks: typo 5 items, multihop 6, poetry 24, association 64, multilingual 55. On association + multilingual alone, the A-lens is level or slightly ahead: +4.8 [-1.0, +10.9] vs released J++, +2.8 [-1.6, +7.1] vs J++ 8 experts. So the flip comes mainly from the few hard poetry / typo / multihop items.
6. Net: the A-lens's overall edge sits on guessable items. On not-guessable items it is not ahead of J++ on any subset.

Guesser: Qwen/Qwen3.5-9B, chat turn, thinking off, greedy, 32 tokens, exact wording and parsing of runs/o8/SPEC.md (scripts/o8b/o8b_guess9b.py, CPU). Item guessable = at least one accepted concept among the 3 guesses (o8 naming rule). Lens numbers re-cut from existing run folders (no new runs); 'all' equals each run's summary.json (asserted). Cells top-10 / top-1, %.

Guessable items: association 18/82, multihop 21/27, multilingual 4/59, poetry 40/64, typo 72/77; total 155/309 (dev 76/156, test 79/153). Note the not-guessable column averages only the tasks that have not-guessable items.


## Main table (macro over tasks)

| lens | all | guessable | not guessable | not guess., assoc+multiling |
|---|---|---|---|---|
| logit lens | 33.5 / 9.8 | 37.4 / 11.7 | 35.5 / 14.4 | 19.2 / 6.0 |
| released J++ | 60.1 / 38.1 | 69.1 / 46.9 | 58.0 / 31.3 | 47.0 / 26.2 |
| J++ 8 experts own horizon (next_all, 256) | 60.0 / 33.3 | 67.2 / 41.3 | 62.1 / 22.1 | 49.0 / 25.2 |
| J++ 8 experts one target (next_end, 256) | 56.4 / 32.8 | 64.2 / 40.8 | 59.1 / 21.4 | 43.6 / 21.4 |
| J++ single one target (next_end, 256) | 44.3 / 19.2 | 46.9 / 24.7 | 53.6 / 11.6 | 29.7 / 14.8 |
| AJ++ single (asked, 256) | 50.4 / 22.1 | 60.4 / 27.9 | 35.8 / 14.7 | 42.4 / 18.5 |
| AJ++ 8 experts (asked, 256) | 52.5 / 33.7 | 61.4 / 40.1 | 38.4 / 19.8 | 37.2 / 19.6 |
| label control 'Next word:' 8 experts (256) | 56.1 / 36.2 | 66.1 / 43.6 | 49.0 / 25.7 | 43.2 / 24.3 |
| label control 'Reply:' 8 experts (256) | 53.6 / 32.5 | 60.3 / 37.9 | 47.5 / 26.9 | 41.7 / 17.3 |
| trained A-lens (map asked all, CE) | 61.2 / 33.0 | 73.3 / 37.6 | 43.9 / 23.4 | 51.8 / 27.7 |
| trained A-lens, last-token inputs | 64.3 / 33.9 | 75.9 / 38.3 | 49.4 / 22.1 | 55.5 / 24.5 |
| old 98k A-lens (w9) | 63.5 / 38.8 | 75.7 / 47.0 | 45.9 / 23.0 | 58.8 / 30.8 |
| tuned lens (identity start, all) | 29.6 / 8.4 | 32.3 / 9.1 | 34.4 / 9.8 | 20.7 / 10.3 |
| passage-words map (T7) | 45.0 / 19.9 | 54.2 / 19.6 | 29.6 / 18.2 | 21.0 / 7.2 |
| J++ + A-lens constant (T7) | 62.1 / 37.3 | 68.7 / 46.0 | 61.2 / 32.6 | 48.9 / 23.2 |
| prompt-only guesser (3 guesses) | 51.6 / 51.6 | 86.2 / 86.2 | 0.0 / 0.0 | 0.0 / 0.0 |

## Per task, all (top-10 / top-1; n items per task in header)

| lens | association (n=82) | multihop (n=27) | multilingual (n=59) | poetry (n=64) | typo (n=77) |
|---|---|---|---|---|---|
| logit lens | 1.2 / 0.0 | 79.6 / 22.2 | 39.7 / 12.4 | 1.6 / 0.0 | 45.5 / 14.3 |
| released J++ | 30.5 / 11.0 | 90.7 / 51.9 | 71.8 / 43.8 | 12.5 / 3.1 | 94.8 / 80.5 |
| J++ 8 experts own horizon (next_all, 256) | 30.5 / 9.8 | 88.9 / 37.0 | 74.4 / 42.9 | 14.1 / 1.6 | 92.2 / 75.3 |
| J++ 8 experts one target (next_end, 256) | 26.8 / 7.3 | 85.2 / 37.0 | 67.2 / 38.3 | 7.8 / 4.7 | 94.8 / 76.6 |
| J++ single one target (next_end, 256) | 2.4 / 0.0 | 88.9 / 35.2 | 58.1 / 31.1 | 4.7 / 0.0 | 67.5 / 29.9 |
| AJ++ single (asked, 256) | 26.8 / 7.3 | 81.5 / 29.6 | 64.1 / 34.5 | 10.9 / 0.0 | 68.8 / 39.0 |
| AJ++ 8 experts (asked, 256) | 22.0 / 7.3 | 74.1 / 37.0 | 58.1 / 35.2 | 10.9 / 3.1 | 97.4 / 85.7 |
| label control 'Next word:' 8 experts (256) | 23.2 / 9.8 | 77.8 / 33.3 | 69.5 / 40.8 | 12.5 / 6.2 | 97.4 / 90.9 |
| label control 'Reply:' 8 experts (256) | 20.7 / 2.4 | 70.4 / 29.6 | 65.8 / 34.2 | 12.5 / 0.0 | 98.7 / 96.1 |
| trained A-lens (map asked all, CE) | 35.4 / 13.4 | 94.4 / 53.7 | 76.7 / 44.8 | 26.6 / 6.2 | 72.7 / 46.8 |
| trained A-lens, last-token inputs | 43.9 / 9.8 | 94.4 / 57.4 | 74.9 / 40.3 | 25.0 / 6.2 | 83.1 / 55.8 |
| old 98k A-lens (w9) | 47.6 / 15.9 | 94.4 / 63.0 | 79.7 / 50.0 | 20.3 / 9.4 | 75.3 / 55.8 |
| tuned lens (identity start, all) | 0.0 / 0.0 | 51.9 / 9.3 | 42.8 / 20.9 | 1.6 / 0.0 | 51.9 / 11.7 |
| passage-words map (T7) | 8.5 / 1.2 | 79.6 / 11.1 | 37.1 / 12.9 | 14.1 / 1.6 | 85.7 / 72.7 |
| J++ + A-lens constant (T7) | 28.0 / 4.9 | 94.4 / 55.6 | 74.3 / 43.9 | 20.3 / 3.1 | 93.5 / 79.2 |
| prompt-only guesser (3 guesses) | 22.0 / 22.0 | 77.8 / 77.8 | 2.1 / 2.1 | 62.5 / 62.5 | 93.5 / 93.5 |

## Per task, guessable (top-10 / top-1; n items per task in header)

| lens | association (n=18) | multihop (n=21) | multilingual (n=4) | poetry (n=40) | typo (n=72) |
|---|---|---|---|---|---|
| logit lens | 5.6 / 0.0 | 81.0 / 28.6 | 56.2 / 18.8 | 0.0 / 0.0 | 44.4 / 11.1 |
| released J++ | 55.6 / 11.1 | 90.5 / 66.7 | 87.5 / 75.0 | 17.5 / 2.5 | 94.4 / 79.2 |
| J++ 8 experts own horizon (next_all, 256) | 50.0 / 11.1 | 85.7 / 47.6 | 93.8 / 68.8 | 15.0 / 2.5 | 91.7 / 76.4 |
| J++ 8 experts one target (next_end, 256) | 44.4 / 11.1 | 81.0 / 47.6 | 93.8 / 62.5 | 7.5 / 5.0 | 94.4 / 77.8 |
| J++ single one target (next_end, 256) | 0.0 / 0.0 | 85.7 / 42.9 | 81.2 / 50.0 | 2.5 / 0.0 | 65.3 / 30.6 |
| AJ++ single (asked, 256) | 44.4 / 22.2 | 90.5 / 33.3 | 81.2 / 43.8 | 15.0 / 0.0 | 70.8 / 40.3 |
| AJ++ 8 experts (asked, 256) | 38.9 / 16.7 | 85.7 / 47.6 | 68.8 / 43.8 | 15.0 / 5.0 | 98.6 / 87.5 |
| label control 'Next word:' 8 experts (256) | 38.9 / 11.1 | 85.7 / 42.9 | 93.8 / 62.5 | 15.0 / 10.0 | 97.2 / 91.7 |
| label control 'Reply:' 8 experts (256) | 27.8 / 5.6 | 76.2 / 38.1 | 81.2 / 50.0 | 17.5 / 0.0 | 98.6 / 95.8 |
| trained A-lens (map asked all, CE) | 61.1 / 22.2 | 95.2 / 57.1 | 93.8 / 50.0 | 40.0 / 10.0 | 76.4 / 48.6 |
| trained A-lens, last-token inputs | 66.7 / 11.1 | 95.2 / 61.9 | 93.8 / 50.0 | 37.5 / 10.0 | 86.1 / 58.3 |
| old 98k A-lens (w9) | 77.8 / 27.8 | 95.2 / 71.4 | 93.8 / 62.5 | 32.5 / 15.0 | 79.2 / 58.3 |
| tuned lens (identity start, all) | 0.0 / 0.0 | 47.6 / 9.5 | 62.5 / 25.0 | 0.0 / 0.0 | 51.4 / 11.1 |
| passage-words map (T7) | 16.7 / 0.0 | 90.5 / 9.5 | 56.2 / 12.5 | 20.0 / 2.5 | 87.5 / 73.6 |
| J++ + A-lens constant (T7) | 38.9 / 5.6 | 95.2 / 66.7 | 93.8 / 75.0 | 22.5 / 5.0 | 93.1 / 77.8 |
| prompt-only guesser (3 guesses) | 100.0 / 100.0 | 100.0 / 100.0 | 31.2 / 31.2 | 100.0 / 100.0 | 100.0 / 100.0 |

## Per task, not guessable (top-10 / top-1; n items per task in header)

| lens | association (n=64) | multihop (n=6) | multilingual (n=55) | poetry (n=24) | typo (n=5) |
|---|---|---|---|---|---|
| logit lens | 0.0 / 0.0 | 75.0 / 0.0 | 38.5 / 12.0 | 4.2 / 0.0 | 60.0 / 60.0 |
| released J++ | 23.4 / 10.9 | 91.7 / 0.0 | 70.6 / 41.5 | 4.2 / 4.2 | 100.0 / 100.0 |
| J++ 8 experts own horizon (next_all, 256) | 25.0 / 9.4 | 100.0 / 0.0 | 73.0 / 41.1 | 12.5 / 0.0 | 100.0 / 60.0 |
| J++ 8 experts one target (next_end, 256) | 21.9 / 6.2 | 100.0 / 0.0 | 65.3 / 36.5 | 8.3 / 4.2 | 100.0 / 60.0 |
| J++ single one target (next_end, 256) | 3.1 / 0.0 | 100.0 / 8.3 | 56.4 / 29.7 | 8.3 / 0.0 | 100.0 / 20.0 |
| AJ++ single (asked, 256) | 21.9 / 3.1 | 50.0 / 16.7 | 62.9 / 33.8 | 4.2 / 0.0 | 40.0 / 20.0 |
| AJ++ 8 experts (asked, 256) | 17.2 / 4.7 | 33.3 / 0.0 | 57.3 / 34.5 | 4.2 / 0.0 | 80.0 / 60.0 |
| label control 'Next word:' 8 experts (256) | 18.8 / 9.4 | 50.0 / 0.0 | 67.7 / 39.2 | 8.3 / 0.0 | 100.0 / 80.0 |
| label control 'Reply:' 8 experts (256) | 18.8 / 1.6 | 50.0 / 0.0 | 64.7 / 33.0 | 4.2 / 0.0 | 100.0 / 100.0 |
| trained A-lens (map asked all, CE) | 28.1 / 10.9 | 91.7 / 41.7 | 75.5 / 44.4 | 4.2 / 0.0 | 20.0 / 20.0 |
| trained A-lens, last-token inputs | 37.5 / 9.4 | 91.7 / 41.7 | 73.5 / 39.5 | 4.2 / 0.0 | 40.0 / 20.0 |
| old 98k A-lens (w9) | 39.1 / 12.5 | 91.7 / 33.3 | 78.6 / 49.1 | 0.0 / 0.0 | 20.0 / 20.0 |
| tuned lens (identity start, all) | 0.0 / 0.0 | 66.7 / 8.3 | 41.4 / 20.6 | 4.2 / 0.0 | 60.0 / 20.0 |
| passage-words map (T7) | 6.2 / 1.6 | 41.7 / 16.7 | 35.8 / 12.9 | 4.2 / 0.0 | 60.0 / 60.0 |
| J++ + A-lens constant (T7) | 25.0 / 4.7 | 91.7 / 16.7 | 72.9 / 41.7 | 16.7 / 0.0 | 100.0 / 100.0 |
| prompt-only guesser (3 guesses) | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 | 0.0 / 0.0 |

## Paired contrasts (within-task bootstrap, 5,000 draws; pooled and test half)

| contrast | k | all pooled | all test | guessable pooled | guessable test | not guessable pooled | not guessable test | not guess. assoc+multiling |
|---|---|---|---|---|---|---|---|---|
| trained A-lens - released J++ | top-10 | +1.1 [-2.8, +5.0] | +1.1 [-5.1, +7.6] | +4.2 [-2.2, +11.1] | +0.2 [-10.2, +10.3] | -14.1 [-19.8, -5.6] | -12.0 [-21.0, +0.6] | +4.8 [-1.0, +10.9] |
| trained A-lens - released J++ | top-1 | -5.1 [-9.6, -0.6] | -4.9 [-10.7, +0.7] | -9.3 [-16.1, -2.5] | -2.4 [-13.3, +8.2] | -7.9 [-17.3, +3.1] | -14.6 [-24.6, -2.5] | +1.4 [-3.0, +5.8] |
| trained A-lens - J++ 8 experts own horizon (next_all, 256) | top-10 | +1.1 [-3.0, +5.5] | +2.9 [-3.4, +9.5] | +6.1 [-0.6, +13.2] | +4.6 [-7.3, +16.7] | -18.2 [-25.3, -9.3] | -12.2 [-20.7, +0.4] | +2.8 [-1.6, +7.1] |
| trained A-lens - J++ 8 experts own horizon (next_all, 256) | top-1 | -0.3 [-5.4, +4.8] | +0.7 [-5.9, +7.8] | -3.7 [-10.8, +3.7] | +2.8 [-7.6, +13.6] | +1.3 [-10.4, +12.5] | +2.1 [+0.4, +4.2] | +2.4 [-2.0, +6.8] |

Order by top-10, all: trained A-lens, last-token inputs 64.3 > old 98k A-lens (w9) 63.5 > J++ + A-lens constant (T7) 62.1 > trained A-lens (map asked all, CE) 61.2 > released J++ 60.1 > J++ 8 experts own horizon (next_all, 256) 60.0 > J++ 8 experts one target (next_end, 256) 56.4 > label control 'Next word:' 8 experts (256) 56.1 > label control 'Reply:' 8 experts (256) 53.6 > AJ++ 8 experts (asked, 256) 52.5 > AJ++ single (asked, 256) 50.4 > passage-words map (T7) 45.0 > J++ single one target (next_end, 256) 44.3 > logit lens 33.5 > tuned lens (identity start, all) 29.6

Order by top-10, guessable: trained A-lens, last-token inputs 75.9 > old 98k A-lens (w9) 75.7 > trained A-lens (map asked all, CE) 73.3 > released J++ 69.1 > J++ + A-lens constant (T7) 68.7 > J++ 8 experts own horizon (next_all, 256) 67.2 > label control 'Next word:' 8 experts (256) 66.1 > J++ 8 experts one target (next_end, 256) 64.2 > AJ++ 8 experts (asked, 256) 61.4 > AJ++ single (asked, 256) 60.4 > label control 'Reply:' 8 experts (256) 60.3 > passage-words map (T7) 54.2 > J++ single one target (next_end, 256) 46.9 > logit lens 37.4 > tuned lens (identity start, all) 32.3

Order by top-10, not guessable: J++ 8 experts own horizon (next_all, 256) 62.1 > J++ + A-lens constant (T7) 61.2 > J++ 8 experts one target (next_end, 256) 59.1 > released J++ 58.0 > J++ single one target (next_end, 256) 53.6 > trained A-lens, last-token inputs 49.4 > label control 'Next word:' 8 experts (256) 49.0 > label control 'Reply:' 8 experts (256) 47.5 > old 98k A-lens (w9) 45.9 > trained A-lens (map asked all, CE) 43.9 > AJ++ 8 experts (asked, 256) 38.4 > AJ++ single (asked, 256) 35.8 > logit lens 35.5 > tuned lens (identity start, all) 34.4 > passage-words map (T7) 29.6
