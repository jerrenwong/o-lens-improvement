# o8 step 0: the released O-lens on the 27B J-lens benchmark (held-out items)

SPEC: runs/o8/SPEC.md (commit 92e22bf, before any pool output was looked at). Scores in points: share of an item's accepted concepts named, mean within task, unweighted mean over the five tasks. O-lens cells: mean [min, max] over 3 sampling seeds (16 spans each, ranked by AR score). Token lenses: full filter (f4) group rank. Best-over-layers rows are only comparable within the same layer set.

Items: pooled 327, dev 165, test 162, guessable 217, not guessable 110 (guesser: 27B base model, prompt only; runs/o8/SPEC.md).

## Main table

| row | pooled | dev | test | guessable | not guessable | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|---|
| O-lens k=1, best of 40/48/56 | 49.5 [46.4, 51.2] | 52.9 [50.1, 55.1] | 45.9 [42.6, 48.1] | 53.2 [48.2, 55.9] | 47.9 [43.2, 50.4] | 34.6 [31.7, 39.0] | 73.5 [67.9, 76.9] | 28.3 [25.1, 30.2] | 24.6 [20.0, 27.7] | 86.6 [83.1, 88.3] |
| O-lens k=4, best of 40/48/56 | 67.0 [64.6, 68.9] | 70.0 [66.9, 71.6] | 63.7 [62.1, 66.0] | 74.2 [70.7, 76.2] | 59.6 [55.9, 67.0] | 49.6 [48.8, 51.2] | 83.8 [80.8, 85.9] | 49.3 [44.8, 54.0] | 53.8 [46.2, 58.5] | 98.3 [97.4, 98.7] |
| O-lens k=16, best of 40/48/56 | 80.4 [78.7, 82.2] | 81.6 [79.6, 83.6] | 79.0 [76.7, 82.5] | 86.5 [85.1, 87.6] | 73.8 [73.1, 74.8] | 66.3 [64.6, 68.3] | 91.0 [91.0, 91.0] | 68.5 [66.8, 70.3] | 76.4 [72.3, 83.1] | 99.6 [98.7, 100.0] |
| O-lens k=1, best of 5 layers (36-56) | 54.8 [52.5, 56.0] | 58.0 [56.1, 60.9] | 51.4 [48.7, 54.8] | 60.3 [55.5, 62.8] | 55.2 [51.5, 61.5] | 40.2 [37.8, 42.7] | 77.8 [73.1, 82.1] | 33.2 [31.4, 34.1] | 27.2 [21.5, 30.8] | 95.7 [94.8, 96.1] |
| O-lens k=4, best of 5 layers (36-56) | 69.9 [68.6, 70.7] | 72.2 [69.3, 74.7] | 67.5 [66.1, 68.6] | 76.7 [74.3, 78.2] | 65.0 [58.0, 68.7] | 54.9 [52.4, 56.1] | 85.9 [83.3, 88.5] | 53.6 [51.8, 56.4] | 56.9 [49.2, 61.5] | 98.3 [97.4, 98.7] |
| O-lens k=16, best of 5 layers (36-56) | 83.9 [82.0, 85.6] | 84.0 [81.5, 86.1] | 83.9 [82.3, 86.9] | 89.9 [87.4, 91.4] | 78.7 [75.3, 84.3] | 71.5 [67.1, 75.6] | 96.6 [96.2, 97.4] | 70.6 [68.4, 71.9] | 81.0 [76.9, 84.6] | 100.0 [100.0, 100.0] |
| J++ top-10, best of 40/48/56 | 56.6 | 59.6 | 53.6 | 60.4 | 50.5 | 35.4 | 73.1 | 71.0 | 15.4 | 88.3 |
| J++ top-1, best of 40/48/56 | 27.9 | 30.7 | 25.0 | 28.5 | 26.3 | 13.4 | 33.3 | 31.4 | 3.1 | 58.4 |
| A-lens top-10, best of 40/48/56 | 61.7 | 60.5 | 62.9 | 70.1 | 42.1 | 52.4 | 88.5 | 73.0 | 23.1 | 71.4 |
| A-lens top-1, best of 40/48/56 | 30.3 | 30.6 | 30.0 | 36.2 | 19.2 | 23.2 | 48.7 | 33.7 | 3.1 | 42.9 |
| J++ + A-lens top-10, best of 40/48/56 | 66.4 | 67.3 | 65.4 | 74.3 | 54.9 | 54.9 | 88.5 | 75.4 | 26.2 | 87.0 |
| J++ + A-lens top-1, best of 40/48/56 | 34.4 | 37.7 | 30.9 | 37.8 | 28.5 | 23.2 | 44.9 | 36.8 | 6.2 | 61.0 |
| AR word lens top-10, best of 40/48/56 | 18.6 | 19.7 | 17.5 | 20.8 | 14.8 | 0.0 | 44.9 | 10.5 | 0.0 | 37.7 |
| AR word lens top-10, best of 5 layers | 18.7 | 19.8 | 17.5 | 21.0 | 14.8 | 0.0 | 44.9 | 10.9 | 0.0 | 37.7 |
| AR word lens top-1, best of 40/48/56 | 7.5 | 6.7 | 8.2 | 7.7 | 5.1 | 0.0 | 20.5 | 1.2 | 0.0 | 15.6 |
| AR word lens top-1, best of 5 layers | 7.5 | 6.7 | 8.2 | 7.7 | 5.1 | 0.0 | 20.5 | 1.2 | 0.0 | 15.6 |
| prompt-only guesser (3 guesses) | 62.9 | 63.0 | 62.9 | 84.6 | 0.0 | 26.8 | 87.2 | 10.2 | 96.9 | 93.5 |

## Single layers

| row | pooled | dev | test | guessable | not guessable | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|---|
| O-lens k=1, L36 | 23.7 [23.4, 24.1] | 25.8 [24.4, 27.5] | 21.5 [19.6, 23.8] | 25.4 [25.0, 25.9] | 26.2 [17.2, 30.8] | 16.7 [14.6, 19.5] | 41.0 [38.5, 42.3] | 9.2 [8.2, 10.5] | 0.5 [0.0, 1.5] | 51.1 [48.1, 54.5] |
| O-lens k=4, L36 | 39.5 [38.2, 40.2] | 42.0 [41.1, 42.5] | 36.7 [35.2, 37.7] | 43.5 [41.5, 45.4] | 44.8 [43.3, 47.4] | 33.3 [31.7, 34.1] | 59.4 [57.7, 61.5] | 18.4 [18.0, 18.9] | 3.1 [1.5, 4.6] | 83.1 [79.2, 88.3] |
| O-lens k=16, L36 | 55.3 [54.9, 55.8] | 56.3 [56.1, 56.6] | 54.2 [53.5, 55.4] | 61.7 [61.1, 62.8] | 53.7 [52.7, 54.5] | 50.0 [45.1, 54.9] | 80.3 [75.6, 87.2] | 35.5 [35.2, 35.9] | 11.3 [7.7, 13.8] | 99.1 [98.7, 100.0] |
| AR word lens top-10, L36 | 8.1 | 9.1 | 7.0 | 9.0 | 5.1 | 0.0 | 20.5 | 3.1 | 0.0 | 16.9 |
| O-lens k=1, L40 | 23.3 [22.6, 23.8] | 25.8 [24.5, 27.9] | 20.7 [19.0, 22.7] | 25.9 [25.2, 26.5] | 26.4 [21.5, 30.4] | 20.7 [19.5, 22.0] | 39.3 [35.9, 43.6] | 9.2 [9.0, 9.8] | 3.6 [3.1, 4.6] | 43.7 [41.6, 46.8] |
| O-lens k=4, L40 | 41.3 [40.2, 43.2] | 43.9 [41.2, 45.9] | 38.6 [35.6, 40.3] | 46.7 [45.1, 49.3] | 42.2 [38.4, 49.5] | 35.4 [32.9, 36.6] | 55.1 [51.3, 59.0] | 19.9 [18.0, 21.5] | 12.8 [10.8, 16.9] | 83.5 [83.1, 84.4] |
| O-lens k=16, L40 | 58.6 [57.5, 59.6] | 61.9 [60.8, 62.6] | 55.1 [52.3, 56.8] | 64.5 [63.8, 65.8] | 59.3 [48.8, 64.8] | 52.8 [52.4, 53.7] | 71.8 [69.2, 76.9] | 34.5 [31.9, 38.5] | 35.9 [33.8, 38.5] | 97.8 [96.1, 98.7] |
| J++ top-10, L40 | 44.0 | 48.5 | 39.3 | 45.5 | 45.3 | 28.0 | 59.0 | 47.1 | 0.0 | 85.7 |
| A-lens top-10, L40 | 45.3 | 47.7 | 42.8 | 50.9 | 33.3 | 43.9 | 62.8 | 55.9 | 1.5 | 62.3 |
| J++ + A-lens top-10, L40 | 50.3 | 51.8 | 48.7 | 56.2 | 45.8 | 45.1 | 62.8 | 58.9 | 1.5 | 83.1 |
| AR word lens top-10, L40 | 10.7 | 11.0 | 10.5 | 12.2 | 9.3 | 0.0 | 25.6 | 5.9 | 0.0 | 22.1 |
| O-lens k=1, L44 | 24.8 [23.1, 25.9] | 27.1 [25.5, 28.0] | 22.3 [20.6, 23.9] | 26.7 [24.4, 28.7] | 30.6 [21.8, 36.3] | 15.4 [14.6, 17.1] | 43.6 [42.3, 44.9] | 9.8 [9.0, 11.3] | 3.6 [1.5, 6.2] | 51.5 [44.2, 57.1] |
| O-lens k=4, L44 | 40.9 [39.6, 42.1] | 44.7 [42.0, 48.9] | 36.9 [35.1, 39.7] | 46.7 [44.0, 48.2] | 39.7 [36.7, 44.5] | 31.3 [29.3, 32.9] | 53.8 [50.0, 59.0] | 21.9 [20.4, 23.0] | 15.9 [13.8, 18.5] | 81.4 [79.2, 84.4] |
| O-lens k=16, L44 | 57.2 [55.7, 58.4] | 61.9 [60.9, 62.5] | 52.2 [48.7, 54.0] | 65.4 [64.4, 66.1] | 54.0 [47.6, 62.5] | 48.8 [47.6, 50.0] | 68.4 [62.8, 73.1] | 34.1 [31.4, 36.1] | 36.9 [32.3, 41.5] | 97.8 [97.4, 98.7] |
| AR word lens top-10, L44 | 8.1 | 9.5 | 6.6 | 8.9 | 9.0 | 0.0 | 21.8 | 3.1 | 0.0 | 15.6 |
| O-lens k=1, L48 | 25.0 [23.5, 26.4] | 27.6 [26.6, 29.5] | 22.3 [20.2, 23.7] | 26.9 [25.7, 28.1] | 32.2 [26.5, 35.4] | 17.1 [15.9, 18.3] | 44.9 [39.7, 51.3] | 10.4 [9.4, 10.9] | 3.1 [1.5, 4.6] | 49.8 [46.8, 54.5] |
| O-lens k=4, L48 | 42.4 [41.3, 43.4] | 46.9 [45.3, 48.3] | 37.7 [36.1, 39.7] | 46.8 [46.0, 47.4] | 41.6 [38.9, 43.1] | 28.9 [23.2, 31.7] | 60.3 [57.7, 65.4] | 23.1 [21.1, 24.2] | 14.4 [9.2, 20.0] | 85.3 [84.4, 87.0] |
| O-lens k=16, L48 | 58.4 [55.8, 60.9] | 61.1 [58.6, 64.4] | 55.7 [52.8, 57.2] | 64.2 [61.9, 65.4] | 55.6 [47.8, 64.1] | 45.1 [39.0, 48.8] | 74.8 [71.8, 76.9] | 38.8 [38.2, 39.6] | 34.4 [29.2, 41.5] | 99.1 [97.4, 100.0] |
| J++ top-10, L48 | 42.0 | 43.9 | 40.0 | 44.4 | 40.9 | 26.8 | 52.6 | 48.3 | 3.1 | 79.2 |
| A-lens top-10, L48 | 42.2 | 46.7 | 37.6 | 47.5 | 26.7 | 36.6 | 60.3 | 54.3 | 1.5 | 58.4 |
| J++ + A-lens top-10, L48 | 47.7 | 50.0 | 45.4 | 52.8 | 45.0 | 37.8 | 55.1 | 61.7 | 6.2 | 77.9 |
| AR word lens top-10, L48 | 6.5 | 8.2 | 4.7 | 6.4 | 9.0 | 0.0 | 19.2 | 0.4 | 0.0 | 13.0 |
| O-lens k=1, L56 | 39.6 [36.8, 41.6] | 42.6 [40.3, 43.9] | 36.5 [33.1, 39.4] | 41.7 [38.7, 44.2] | 33.4 [29.2, 37.8] | 18.3 [17.1, 20.7] | 63.7 [56.4, 67.9] | 19.8 [18.5, 22.0] | 19.0 [15.4, 21.5] | 77.5 [75.3, 80.5] |
| O-lens k=4, L56 | 57.5 [55.6, 59.3] | 60.8 [58.1, 63.6] | 54.0 [52.9, 54.7] | 63.0 [59.2, 66.3] | 44.8 [43.4, 47.4] | 35.8 [34.1, 37.8] | 77.8 [75.6, 80.8] | 37.3 [35.4, 40.8] | 43.1 [35.4, 47.7] | 93.5 [92.2, 94.8] |
| O-lens k=16, L56 | 72.2 [71.9, 72.5] | 74.4 [72.7, 76.5] | 69.8 [67.5, 71.1] | 77.1 [76.7, 77.3] | 57.6 [54.3, 59.4] | 50.4 [50.0, 51.2] | 88.5 [85.9, 91.0] | 58.2 [56.6, 59.0] | 65.1 [63.1, 66.2] | 98.7 [97.4, 100.0] |
| J++ top-10, L56 | 34.3 | 37.8 | 30.5 | 37.8 | 18.9 | 11.0 | 61.5 | 47.0 | 15.4 | 36.4 |
| A-lens top-10, L56 | 57.0 | 55.6 | 58.5 | 68.9 | 32.3 | 43.9 | 85.9 | 64.7 | 23.1 | 67.5 |
| J++ + A-lens top-10, L56 | 54.7 | 56.2 | 53.0 | 64.3 | 31.6 | 41.5 | 83.3 | 60.0 | 26.2 | 62.3 |
| AR word lens top-10, L56 | 17.1 | 17.3 | 16.8 | 19.7 | 5.8 | 0.0 | 42.3 | 9.4 | 0.0 | 33.8 |

Guessable items per task: association 22/82, multihop 35/39, multilingual 25/64, poetry 63/65, typo 72/77

## POST HOC (added after the tables above were read): AR word lens with a space-led word list

Same as the SPEC AR word lens except dictionary tokens must be space-led (scripts/o8/o8_arwords_spaceled.py). Not pre-specified.

| row | pooled | dev | test | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|
| AR word lens (space-led) top-10, best of 40/48/56 | 24.6 | 25.2 | 23.9 | 0.0 | 52.6 | 14.6 | 0.0 | 55.8 |
| AR word lens (space-led) top-10, best of 5 layers | 24.7 | 25.4 | 23.9 | 0.0 | 52.6 | 15.0 | 0.0 | 55.8 |
| AR word lens (space-led) top-1, best of 40/48/56 | 10.9 | 11.8 | 9.9 | 0.0 | 26.9 | 2.9 | 0.0 | 24.7 |
| AR word lens (space-led) top-10, L36 | 9.7 | 9.5 | 9.9 | 0.0 | 20.5 | 3.5 | 0.0 | 24.7 |
| AR word lens (space-led) top-10, L40 | 12.7 | 11.0 | 14.3 | 0.0 | 25.6 | 5.2 | 0.0 | 32.5 |
| AR word lens (space-led) top-10, L44 | 9.9 | 9.0 | 10.7 | 0.0 | 21.8 | 1.6 | 0.0 | 26.0 |
| AR word lens (space-led) top-10, L48 | 8.5 | 9.1 | 7.9 | 0.0 | 21.8 | 0.0 | 0.0 | 20.8 |
| AR word lens (space-led) top-10, L56 | 23.0 | 23.8 | 22.0 | 0.0 | 52.6 | 12.9 | 0.0 | 49.4 |

Most frequent top-10 words over all cells: Needless (397), Mara (375), Elias (372), Arthur (360), whilst (358), Thankfully (344), Ah (344), alot (322), Meanwhile (278), btw (257), Luckily (250), Lena (232)

## POST HOC control (added after the tables above were read): text-only reader vs the UNRANKED O-lens

Text-only = the plain 27B base model continuing the prompt text cut at the bench readout position (no activation): 16 samples x <= 128 tokens, temperature 1, template ban, 3 seeds (scripts/o8/o8_textonly.py). The O-lens rows here ignore the AR score: both readers' spans are taken in random order (200 orderings per cell, expectation), so the comparison is like for like. M2 k = named in the first k spans; M1 = named among the first 10 content words (runs/o8/SPEC2.md). Macro over tasks; mean [min, max] over 3 seeds. 'not guessable, assoc+multiling' = macro over those two tasks only (99 items).


### M2 k=1

| reader | all | guessable | not guessable | not guessable, assoc+multiling | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|
| text-only continuation | 35.7 [35.5, 36.1] | 37.3 [37.2, 37.3] | 31.3 [30.0, 33.2] | 6.3 [6.0, 6.6] | 8.7 [8.0, 9.4] | 72.2 [69.3, 76.2] | 7.0 [6.1, 7.8] | 26.5 [25.5, 28.0] | 64.4 [64.1, 64.7] |
| O-lens L44 unranked | 24.5 [23.8, 24.9] | 27.1 [26.8, 27.7] | 26.8 [25.1, 28.1] | 9.5 [8.9, 9.8] | 16.7 [15.7, 17.9] | 41.1 [40.2, 42.5] | 9.3 [9.1, 9.5] | 4.4 [3.7, 5.4] | 51.0 [49.7, 52.9] |
| O-lens L56 unranked | 38.2 [37.9, 38.4] | 41.3 [40.8, 41.8] | 28.0 [27.0, 28.6] | 16.0 [15.9, 16.1] | 18.7 [17.8, 19.4] | 58.1 [56.1, 59.2] | 19.3 [19.2, 19.5] | 19.9 [19.2, 20.3] | 74.7 [73.9, 75.9] |
| O-lens best of 40/48/56 unranked | 49.1 [49.0, 49.3] | 54.0 [53.9, 54.1] | 43.2 [42.0, 43.8] | 24.9 [24.7, 25.2] | 33.3 [33.1, 33.5] | 69.1 [67.6, 70.0] | 27.9 [27.7, 28.1] | 26.1 [26.0, 26.4] | 89.2 [88.5, 89.6] |

### M2 k=4

| reader | all | guessable | not guessable | not guessable, assoc+multiling | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|
| text-only continuation | 60.7 [60.1, 61.5] | 64.1 [61.5, 65.4] | 56.8 [55.3, 57.7] | 20.6 [19.5, 21.2] | 27.1 [25.9, 28.9] | 97.4 [96.9, 97.9] | 21.6 [19.3, 24.4] | 60.9 [58.0, 64.7] | 96.5 [95.6, 96.9] |
| O-lens L44 unranked | 41.1 [40.9, 41.4] | 46.2 [45.8, 46.9] | 42.0 [36.8, 45.3] | 19.1 [19.0, 19.4] | 32.1 [31.1, 32.6] | 54.9 [54.2, 56.3] | 20.0 [19.1, 20.9] | 14.8 [12.6, 16.8] | 83.8 [82.1, 84.7] |
| O-lens L56 unranked | 57.4 [57.3, 57.6] | 61.7 [61.6, 61.8] | 44.9 [44.5, 45.4] | 32.3 [31.6, 32.6] | 34.8 [33.9, 35.5] | 75.6 [73.8, 76.9] | 39.3 [38.9, 39.8] | 43.8 [43.1, 44.6] | 93.7 [93.2, 94.1] |
| O-lens best of 40/48/56 unranked | 67.2 [66.7, 67.8] | 73.8 [73.2, 74.2] | 57.8 [57.2, 58.3] | 42.7 [42.6, 42.8] | 51.5 [51.2, 51.7] | 82.8 [81.3, 83.9] | 49.7 [48.8, 50.8] | 53.8 [51.5, 57.0] | 98.3 [97.8, 98.8] |

### M2 k=16

| reader | all | guessable | not guessable | not guessable, assoc+multiling | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|
| text-only continuation | 78.8 [77.9, 79.4] | 83.9 [80.8, 86.7] | 75.8 [69.9, 79.2] | 47.9 [45.6, 49.9] | 55.7 [52.4, 58.5] | 99.1 [98.7, 100.0] | 51.9 [44.7, 57.9] | 87.2 [86.2, 87.7] | 100.0 [100.0, 100.0] |
| O-lens L44 unranked | 57.2 [55.7, 58.4] | 65.4 [64.4, 66.1] | 54.0 [47.6, 62.5] | 30.7 [29.4, 31.5] | 48.8 [47.6, 50.0] | 68.4 [62.8, 73.1] | 34.1 [31.4, 36.1] | 36.9 [32.3, 41.5] | 97.8 [97.4, 98.7] |
| O-lens L56 unranked | 72.2 [71.9, 72.5] | 77.1 [76.7, 77.3] | 57.6 [54.3, 59.4] | 48.1 [47.7, 48.5] | 50.4 [50.0, 51.2] | 88.5 [85.9, 91.0] | 58.2 [56.6, 59.0] | 65.1 [63.1, 66.2] | 98.7 [97.4, 100.0] |
| O-lens best of 40/48/56 unranked | 80.4 [78.7, 82.2] | 86.5 [85.1, 87.6] | 73.8 [73.1, 74.8] | 59.6 [57.7, 62.0] | 66.3 [64.6, 68.3] | 91.0 [91.0, 91.0] | 68.5 [66.8, 70.3] | 76.4 [72.3, 83.1] | 99.6 [98.7, 100.0] |

### M1 (10 content words)

| reader | all | guessable | not guessable | not guessable, assoc+multiling | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|---|
| text-only continuation | 14.4 [13.9, 14.6] | 15.6 [14.7, 16.1] | 7.1 [6.8, 7.4] | 1.4 [1.3, 1.6] | 2.0 [1.7, 2.3] | 31.2 [30.2, 31.9] | 2.6 [2.4, 2.7] | 15.4 [14.3, 16.4] | 20.6 [19.4, 21.3] |
| O-lens L44 unranked | 17.8 [17.5, 18.0] | 20.2 [20.0, 20.4] | 15.3 [14.2, 15.9] | 3.6 [3.2, 4.0] | 5.5 [4.6, 6.3] | 34.2 [33.1, 34.9] | 7.4 [7.2, 7.8] | 2.5 [2.4, 2.6] | 39.6 [38.4, 41.3] |
| O-lens L56 unranked | 29.2 [28.9, 29.5] | 32.1 [31.7, 32.2] | 18.9 [18.2, 19.9] | 9.4 [9.0, 9.7] | 8.3 [8.2, 8.3] | 52.4 [50.4, 53.7] | 15.3 [15.2, 15.6] | 9.6 [8.7, 10.4] | 60.4 [59.5, 61.7] |
| O-lens best of 40/48/56 unranked | 36.7 [36.5, 36.9] | 41.0 [40.8, 41.3] | 28.8 [27.9, 29.9] | 14.0 [13.6, 14.2] | 15.0 [14.9, 15.1] | 60.5 [59.9, 61.3] | 22.4 [22.1, 22.9] | 13.8 [13.4, 14.0] | 72.0 [71.2, 72.5] |

### How much of what the unranked O-lens names does the text-only reader also name (ratio of macro scores, seed means)

| measure | subset | text-only / O-lens L44 | text-only / O-lens L56 | text-only / O-lens best of 40/48/56 |
|---|---|---|---|---|
| M2 k=1 | all | 146% | 94% | 73% |
| M2 k=1 | guessable | 137% | 90% | 69% |
| M2 k=1 | not guessable | 117% | 112% | 72% |
| M2 k=1 | not guessable, assoc+multiling | 66% | 39% | 25% |
| M2 k=4 | all | 148% | 106% | 90% |
| M2 k=4 | guessable | 139% | 104% | 87% |
| M2 k=4 | not guessable | 135% | 127% | 98% |
| M2 k=4 | not guessable, assoc+multiling | 107% | 64% | 48% |
| M2 k=16 | all | 138% | 109% | 98% |
| M2 k=16 | guessable | 128% | 109% | 97% |
| M2 k=16 | not guessable | 141% | 132% | 103% |
| M2 k=16 | not guessable, assoc+multiling | 156% | 99% | 80% |
| M1 (10 content words) | all | 81% | 49% | 39% |
| M1 (10 content words) | guessable | 77% | 49% | 38% |
| M1 (10 content words) | not guessable | 46% | 37% | 24% |
| M1 (10 content words) | not guessable, assoc+multiling | 39% | 15% | 10% |

Summary (post hoc). Fair pairing = text-only (one read) vs O-lens at ONE layer (L56, its best); "best of 40/48/56" spends three O-lens reads against one text read.
- All items: on span hits (M2) a reader with the text and no activation names about as much as the unranked O-lens at L56 (94% at k=1, 106% at k=4, 109% at k=16) and more than at L44. On the first 10 content words (M1) it names about half as much (49% of L56).
- Guessable items: the same picture (90-109% on M2, 49% on M1).
- Not guessable items: text-only matches or beats L56 on M2 (112-132%), but this subset is dominated by typo/multihop items whose answer the continuation writes out; on M1 it names 37% of L56.
- Not guessable, association + multilingual (99 items, the informative subset): text-only names 39% (k=1), 64% (k=4), 99% (k=16) of what O-lens L56 names, and 15% on M1. Here the activation adds most per span: the O-lens names the implied concept in 16% of single spans vs 6% for the text.
