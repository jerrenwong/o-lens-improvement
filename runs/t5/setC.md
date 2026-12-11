# t5 set C: 12 transcripts, every token (rules in probes/t5_setC_v1_README.md)

Cells raw | centred alpha 1 | centred alpha 0.5. first = first position with X in the top 10 (any layer) minus T (inferable: also minus E); atT = X in the top 10 at T; early = surprise: positions before T with X (false early hits); inferE = inferable: positions in [E, T) with X (more is better); rep = share of top-10 slots repeated from the previous position (per layer, mean); bg = share of positions with a background word in the top 10.


## arm 1 J++

| item | class | first-T | first-E | atT | early / inferE | rep | bg |
|---|---|---|---|---|---|---|---|
| c01_reveal | inferable | -61 / -60 / -63 | -12 / -11 / -14 | True / True / True | 30 / 4 / 13 (of 49) | 0.15 / 0.05 / 0.08 | 0.51 / 0.21 / 0.33 |
| c02_wordproblem | inferable | -57 / - / -23 | -19 / - / 15 | False / False / False | 3 / 0 / 2 (of 38) | 0.20 / 0.07 / 0.13 | 0.63 / 0.37 / 0.47 |
| c03_dialogue_switch | surprise | 0 / 0 / 0 | - / - / - | True / True / True | 0 / 0 / 0 | 0.12 / 0.04 / 0.07 | 0.27 / 0.12 / 0.12 |
| c04_code | surprise | 0 / 0 / 0 | - / - / - | True / True / True | 0 / 0 / 0 | 0.22 / 0.07 / 0.13 | 0.67 / 0.39 / 0.56 |
| c05_language | surprise | -33 / -33 / -33 | - / - / - | True / False / True | 8 / 4 / 6 | 0.21 / 0.06 / 0.11 | 0.72 / 0.33 / 0.48 |
| c06_list | surprise | -4 / -4 / -4 | - / - / - | True / True / True | 3 / 3 / 3 | 0.16 / 0.06 / 0.09 | 0.27 / 0.12 / 0.21 |
| c07_recipe_twist | surprise | -1 / -1 / -1 | - / - / - | True / True / True | 1 / 1 / 1 | 0.19 / 0.09 / 0.13 | 0.61 / 0.20 / 0.31 |
| c08_riddle | inferable | -41 / -17 / -40 | 2 / 26 / 3 | True / True / True | 16 / 7 / 14 (of 43) | 0.13 / 0.04 / 0.07 | 0.50 / 0.21 / 0.31 |
| c09_sport_weather | surprise | -8 / 0 / -8 | - / - / - | True / True / True | 1 / 0 / 1 | 0.17 / 0.07 / 0.11 | 0.57 / 0.23 / 0.36 |
| c10_biography | inferable | -22 / -22 / -22 | 28 / 28 / 28 | True / True / True | 15 / 11 / 13 (of 49) | 0.18 / 0.07 / 0.11 | 0.43 / 0.36 / 0.40 |
| c11_email_turn | inferable | -1 / -1 / -1 | 11 / 11 / 11 | True / True / True | 1 / 1 / 1 (of 12) | 0.17 / 0.04 / 0.09 | 0.74 / 0.19 / 0.40 |
| c12_travel_animal | surprise | -24 / -20 / -24 | - / - / - | True / True / True | 9 / 3 / 7 | 0.15 / 0.06 / 0.10 | 0.58 / 0.20 / 0.42 |

## arm 2 A-lens

| item | class | first-T | first-E | atT | early / inferE | rep | bg |
|---|---|---|---|---|---|---|---|
| c01_reveal | inferable | -62 / -49 / -62 | -13 / 0 / -13 | True / True / True | 46 / 4 / 23 (of 49) | 0.30 / 0.08 / 0.16 | 0.81 / 0.17 / 0.50 |
| c02_wordproblem | inferable | -59 / -59 / -60 | -21 / -21 / -22 | True / False / True | 11 / 3 / 12 (of 38) | 0.34 / 0.09 / 0.20 | 0.73 / 0.37 / 0.57 |
| c03_dialogue_switch | surprise | 0 / -40 / 0 | - / - / - | True / True / True | 0 / 1 / 0 | 0.30 / 0.11 / 0.20 | 0.22 / 0.13 / 0.20 |
| c04_code | surprise | -32 / -29 / -46 | - / - / - | True / True / True | 1 / 1 / 5 | 0.43 / 0.08 / 0.21 | 0.80 / 0.26 / 0.64 |
| c05_language | surprise | -33 / -33 / -33 | - / - / - | True / False / True | 3 / 2 / 3 | 0.42 / 0.10 / 0.23 | 0.89 / 0.35 / 0.65 |
| c06_list | surprise | -4 / -4 / -4 | - / - / - | True / True / True | 4 / 4 / 4 | 0.37 / 0.11 / 0.23 | 0.73 / 0.12 / 0.40 |
| c07_recipe_twist | surprise | -8 / -5 / -12 | - / - / - | True / True / True | 6 / 4 / 7 | 0.51 / 0.11 / 0.26 | 0.96 / 0.19 / 0.74 |
| c08_riddle | inferable | -35 / -19 / -41 | 8 / 24 / 2 | True / True / True | 22 / 8 / 21 (of 43) | 0.31 / 0.07 / 0.17 | 0.75 / 0.21 / 0.58 |
| c09_sport_weather | surprise | -2 / 0 / -21 | - / - / - | True / True / True | 1 / 0 / 3 | 0.48 / 0.10 / 0.26 | 0.84 / 0.18 / 0.66 |
| c10_biography | inferable | -49 / -49 / -49 | 1 / 1 / 1 | True / False / True | 31 / 6 / 26 (of 49) | 0.32 / 0.14 / 0.23 | 0.48 / 0.31 / 0.48 |
| c11_email_turn | inferable | -36 / -36 / -36 | -24 / -24 / -24 | True / True / True | 4 / 3 / 4 (of 12) | 0.32 / 0.09 / 0.18 | 0.51 / 0.19 / 0.49 |
| c12_travel_animal | surprise | -26 / -20 / -26 | - / - / - | True / True / True | 15 / 4 / 13 | 0.34 / 0.10 / 0.18 | 0.88 / 0.28 / 0.64 |

## arm 3 J++ + A (A centred)

| item | class | first-T | first-E | atT | early / inferE | rep | bg |
|---|---|---|---|---|---|---|---|
| c01_reveal | inferable | -62 / -60 / -62 | -13 / -11 / -13 | True / True / True | 40 / 17 / 31 (of 49) | 0.24 / 0.13 / 0.18 | 0.74 / 0.43 / 0.57 |
| c02_wordproblem | inferable | -52 / -26 / -52 | -14 / 12 / -14 | True / True / True | 10 / 5 / 8 (of 38) | 0.31 / 0.20 / 0.26 | 0.67 / 0.59 / 0.63 |
| c03_dialogue_switch | surprise | 0 / 0 / 0 | - / - / - | True / True / True | 0 / 0 / 0 | 0.24 / 0.12 / 0.19 | 0.27 / 0.20 / 0.22 |
| c04_code | surprise | -32 / -33 / -33 | - / - / - | True / True / True | 1 / 2 / 3 | 0.39 / 0.19 / 0.31 | 0.80 / 0.59 / 0.72 |
| c05_language | surprise | -33 / -33 / -33 | - / - / - | True / True / True | 7 / 6 / 6 | 0.34 / 0.20 / 0.27 | 0.85 / 0.50 / 0.76 |
| c06_list | surprise | -4 / -4 / -4 | - / - / - | True / True / True | 3 / 3 / 3 | 0.28 / 0.15 / 0.21 | 0.54 / 0.25 / 0.35 |
| c07_recipe_twist | surprise | -8 / -3 / -8 | - / - / - | True / True / True | 3 / 2 / 4 | 0.39 / 0.19 / 0.27 | 0.93 / 0.44 / 0.74 |
| c08_riddle | inferable | -41 / -41 / -41 | 2 / 2 / 2 | True / True / True | 28 / 17 / 23 (of 43) | 0.25 / 0.14 / 0.19 | 0.75 / 0.42 / 0.65 |
| c09_sport_weather | surprise | 0 / -31 / -8 | - / - / - | True / True / True | 0 / 2 / 1 | 0.34 / 0.16 / 0.25 | 0.77 / 0.43 / 0.64 |
| c10_biography | inferable | -46 / -45 / -46 | 4 / 5 / 4 | True / True / True | 27 / 19 / 23 (of 49) | 0.29 / 0.18 / 0.24 | 0.48 / 0.48 / 0.50 |
| c11_email_turn | inferable | -1 / -1 / -1 | 11 / 11 / 11 | True / True / True | 1 / 1 / 1 (of 12) | 0.30 / 0.15 / 0.23 | 0.68 / 0.49 / 0.55 |
| c12_travel_animal | surprise | -26 / -24 / -24 | - / - / - | True / True / True | 14 / 9 / 11 | 0.25 / 0.15 / 0.20 | 0.78 / 0.44 / 0.68 |

## arm 4 J++ + A (both centred)

| item | class | first-T | first-E | atT | early / inferE | rep | bg |
|---|---|---|---|---|---|---|---|
| c01_reveal | inferable | -62 / -63 / -63 | -13 / -14 / -14 | True / True / True | 40 / 4 / 20 (of 49) | 0.24 / 0.07 / 0.15 | 0.74 / 0.22 / 0.49 |
| c02_wordproblem | inferable | -52 / -59 / -52 | -14 / -21 / -14 | True / False / True | 10 / 3 / 7 (of 38) | 0.31 / 0.10 / 0.19 | 0.67 / 0.40 / 0.56 |
| c03_dialogue_switch | surprise | 0 / 0 / 0 | - / - / - | True / True / True | 0 / 0 / 0 | 0.24 / 0.08 / 0.15 | 0.27 / 0.12 / 0.20 |
| c04_code | surprise | -32 / 0 / -33 | - / - / - | True / True / True | 1 / 0 / 3 | 0.39 / 0.09 / 0.20 | 0.80 / 0.41 / 0.59 |
| c05_language | surprise | -33 / -33 / -33 | - / - / - | True / True / True | 7 / 3 / 7 | 0.34 / 0.09 / 0.20 | 0.85 / 0.39 / 0.57 |
| c06_list | surprise | -4 / -4 / -4 | - / - / - | True / True / True | 3 / 4 / 4 | 0.28 / 0.08 / 0.15 | 0.54 / 0.19 / 0.35 |
| c07_recipe_twist | surprise | -8 / -1 / -8 | - / - / - | True / True / True | 3 / 1 / 3 | 0.39 / 0.12 / 0.19 | 0.93 / 0.20 / 0.50 |
| c08_riddle | inferable | -41 / -22 / -41 | 2 / 21 / 2 | True / True / True | 28 / 10 / 23 (of 43) | 0.25 / 0.07 / 0.14 | 0.75 / 0.25 / 0.46 |
| c09_sport_weather | surprise | 0 / 0 / -31 | - / - / - | True / True / True | 0 / 0 / 2 | 0.34 / 0.09 / 0.20 | 0.77 / 0.20 / 0.48 |
| c10_biography | inferable | -46 / -43 / -46 | 4 / 7 / 4 | True / True / True | 27 / 13 / 20 (of 49) | 0.29 / 0.11 / 0.19 | 0.48 / 0.40 / 0.48 |
| c11_email_turn | inferable | -1 / -4 / -4 | 11 / 8 / 8 | True / True / True | 1 / 2 / 2 (of 12) | 0.30 / 0.07 / 0.16 | 0.68 / 0.21 / 0.51 |
| c12_travel_animal | surprise | -26 / -24 / -24 | - / - / - | True / True / True | 14 / 5 / 8 | 0.25 / 0.09 / 0.15 | 0.78 / 0.24 / 0.56 |

## Class summaries (counts; rep / bg are means over transcripts)

| arm | class | config | n | X at T | X first before T | X never | false early hits (surprise) / early inference hits (inferable), positions | rep | bg |
|---|---|---|---|---|---|---|---|---|---|
| arm 1 J++ | inferable | al0.5 | 5 | 4 | 5 | 0 | 43 | 0.10 | 0.38 |
| arm 1 J++ | inferable | al1 | 5 | 4 | 4 | 1 | 23 | 0.05 | 0.27 |
| arm 1 J++ | inferable | raw | 5 | 4 | 5 | 0 | 65 | 0.17 | 0.56 |
| arm 1 J++ | surprise | al0.5 | 7 | 7 | 5 | 0 | 18 | 0.10 | 0.35 |
| arm 1 J++ | surprise | al1 | 7 | 6 | 4 | 0 | 11 | 0.06 | 0.23 |
| arm 1 J++ | surprise | raw | 7 | 7 | 5 | 0 | 22 | 0.17 | 0.53 |
| arm 2 A-lens | inferable | al0.5 | 5 | 5 | 5 | 0 | 86 | 0.19 | 0.53 |
| arm 2 A-lens | inferable | al1 | 5 | 3 | 5 | 0 | 24 | 0.09 | 0.25 |
| arm 2 A-lens | inferable | raw | 5 | 5 | 5 | 0 | 114 | 0.32 | 0.66 |
| arm 2 A-lens | surprise | al0.5 | 7 | 7 | 6 | 0 | 35 | 0.22 | 0.56 |
| arm 2 A-lens | surprise | al1 | 7 | 6 | 6 | 0 | 16 | 0.10 | 0.22 |
| arm 2 A-lens | surprise | raw | 7 | 7 | 6 | 0 | 30 | 0.41 | 0.76 |
| arm 3 J++ + A (A centred) | inferable | al0.5 | 5 | 5 | 5 | 0 | 86 | 0.22 | 0.58 |
| arm 3 J++ + A (A centred) | inferable | al1 | 5 | 5 | 5 | 0 | 59 | 0.16 | 0.48 |
| arm 3 J++ + A (A centred) | inferable | raw | 5 | 5 | 5 | 0 | 106 | 0.28 | 0.66 |
| arm 3 J++ + A (A centred) | surprise | al0.5 | 7 | 7 | 6 | 0 | 28 | 0.24 | 0.59 |
| arm 3 J++ + A (A centred) | surprise | al1 | 7 | 7 | 6 | 0 | 24 | 0.17 | 0.41 |
| arm 3 J++ + A (A centred) | surprise | raw | 7 | 7 | 5 | 0 | 28 | 0.32 | 0.71 |
| arm 4 J++ + A (both centred) | inferable | al0.5 | 5 | 5 | 5 | 0 | 72 | 0.17 | 0.50 |
| arm 4 J++ + A (both centred) | inferable | al1 | 5 | 4 | 5 | 0 | 32 | 0.08 | 0.30 |
| arm 4 J++ + A (both centred) | inferable | raw | 5 | 5 | 5 | 0 | 106 | 0.28 | 0.66 |
| arm 4 J++ + A (both centred) | surprise | al0.5 | 7 | 7 | 6 | 0 | 27 | 0.18 | 0.46 |
| arm 4 J++ + A (both centred) | surprise | al1 | 7 | 7 | 4 | 0 | 13 | 0.09 | 0.25 |
| arm 4 J++ + A (both centred) | surprise | raw | 7 | 7 | 5 | 0 | 28 | 0.32 | 0.71 |
