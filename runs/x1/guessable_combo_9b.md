# 9B guessable split for the combined lens (24 Dec; CPU re-cut of stored held-out runs, full filter; post hoc contrasts)

Runs: t5_9b_a{1,2,3}_al0_none (released J++, old 98k two-question A-lens, J++ + A-lens), t7 J++ + A constant. Guesser and bootstrap as runs/x1/guessable_split_9b.md. Cells top-10 / top-1. Script scripts/o8b/o8b_split9b_combo.py.

| lens | all (n=309) | guessable (n=155) | not guessable (n=154) | NG assoc+multiling (n=119) | NG assoc+multiling, test half (n=60) |
|---|---|---|---|---|---|
| J++ (released) | 60.3 / 38.1 | 69.1 / 46.9 | 58.2 / 31.3 | 47.6 / 26.2 | 43.5 / 22.9 |
| A-lens (98k) | 63.5 / 38.8 | 75.7 / 47.0 | 45.9 / 23.0 | 58.8 / 30.8 | 57.5 / 25.9 |
| J++ + A-lens | 67.0 / 45.0 | 75.7 / 53.1 | 63.2 / 39.7 | 60.2 / 32.5 | 54.5 / 28.2 |
| J++ + A constant | 62.1 / 37.3 | 68.7 / 46.0 | 61.2 / 32.6 | 48.9 / 23.2 | 47.4 / 21.1 |

| J++ + A-lens - J++ (released) | top-10 | +6.8 [+3.8, +10.0] | +6.6 [+1.1, +12.6] | +5.1 [+2.9, +7.3] | +12.6 [+7.5, +18.3] | +11.0 [+3.4, +19.2] |
| J++ + A-lens - J++ (released) | top-1 | +7.0 [+3.9, +10.4] | +6.2 [+1.6, +11.2] | +8.3 [+1.1, +16.4] | +6.3 [+2.1, +10.6] | +5.2 [-0.1, +10.6] |
| J++ + A-lens - A-lens (98k) | top-10 | +3.6 [+0.5, +6.6] | +0.1 [-5.1, +5.1] | +17.4 [+8.8, +23.2] | +1.3 [-3.7, +6.5] | -3.0 [-10.9, +4.5] |
| J++ + A-lens - A-lens (98k) | top-1 | +6.2 [+2.0, +10.3] | +6.1 [-2.0, +14.3] | +16.7 [+8.4, +21.8] | +1.7 [-2.3, +5.7] | +2.3 [-2.9, +7.3] |
| A-lens (98k) - J++ (released) | top-10 | +3.2 [-0.7, +7.4] | +6.6 [-0.7, +14.1] | -12.3 [-18.5, -3.8] | +11.3 [+5.4, +17.6] | +14.0 [+5.5, +23.0] |
| A-lens (98k) - J++ (released) | top-1 | +0.8 [-4.3, +5.8] | +0.1 [-8.1, +8.7] | -8.3 [-18.0, +2.9] | +4.6 [-0.6, +9.7] | +2.9 [-3.8, +9.8] |
| J++ + A-lens - J++ + A constant | top-10 | +4.9 [+2.2, +7.5] | +7.1 [+2.7, +11.8] | +2.0 [-1.6, +5.3] | +11.2 [+6.0, +16.8] | +7.1 [+0.1, +14.7] |
| J++ + A-lens - J++ + A constant | top-1 | +7.7 [+5.0, +10.6] | +7.1 [+2.2, +12.4] | +7.1 [+2.6, +14.1] | +9.3 [+5.4, +13.7] | +7.1 [+3.2, +11.8] |
not guessable items better/worse/same: 27 1 126
NG assoc+multiling items better/worse/same: 27 1 91
