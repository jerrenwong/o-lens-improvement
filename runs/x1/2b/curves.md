# x1 curves: pooled held-out score against n (2B, full filter f4, top-10 / top-1 in %)

| lens family | n64 | n128 | n256 | n512 | n1024 | n4096 | n16384 | nall |
|---|---|---|---|---|---|---|---|---|
| map next_same ce | 8.1 / 2.6 | 11.9 / 6.4 | 15.6 / 5.8 | 17.4 / 4.6 | 18.8 / 6.5 | 19.8 / 4.7 | 22.2 / 5.8 | 21.2 / 5.0 |
| map next_same ce no const | 14.2 / 4.7 | 19.7 / 7.6 | 21.2 / 8.1 | 24.9 / 10.3 | 27.0 / 11.1 | 29.6 / 10.8 | 29.1 / 12.7 | 31.2 / 11.7 |
| map next_same ridge | 8.5 / 2.7 | 11.6 / 5.5 | 15.0 / 4.1 | 14.7 / 4.4 | 17.2 / 5.7 | 17.4 / 6.1 | 17.6 / 5.7 | 17.3 / 5.8 |
| map next_same ridge no const | 14.6 / 3.9 | 20.8 / 7.6 | 21.5 / 6.4 | 23.0 / 8.6 | 26.7 / 11.6 | 30.4 / 13.6 | 30.1 / 12.1 | 30.4 / 11.7 |
| map asked ce | 6.2 / 1.0 | 7.0 / 2.0 | 18.5 / 7.4 | 21.4 / 8.7 | 30.0 / 12.1 | 36.3 / 14.7 | 43.9 / 17.8 | 45.3 / 18.9 |
| map asked ce no const | 1.6 / 0.3 | 5.6 / 1.3 | 7.2 / 3.1 | 16.0 / 5.8 | 21.7 / 5.2 | 20.6 / 8.1 | 28.7 / 12.6 | 30.2 / 16.0 |
| map asked ridge | 6.2 / 1.0 | 7.4 / 1.6 | 15.4 / 3.5 | 21.7 / 5.4 | 28.9 / 8.6 | 34.2 / 12.1 | 43.4 / 12.6 | 41.4 / 13.5 |
| map asked ridge no const | 1.6 / 0.3 | 5.4 / 1.3 | 6.8 / 3.1 | 15.3 / 6.6 | 21.7 / 5.3 | 21.1 / 7.8 | 26.7 / 12.2 | 27.2 / 11.8 |
| map asked_nextword ce |  |  |  |  |  |  | 39.8 / 14.2 | 42.1 / 20.4 |
| map asked_nextword ce no const |  |  |  |  |  |  | 22.0 / 10.3 | 27.7 / 11.7 |
| map asked_nextword ridge |  |  |  |  |  |  | 23.3 / 10.1 | 27.2 / 12.4 |
| map asked_nextword ridge no const |  |  |  |  |  |  | 22.5 / 11.6 | 23.8 / 11.2 |
| J++ single next_all | 38.4 / 19.5 | 39.2 / 20.1 | 39.2 / 20.1 |  |  |  |  |  |
| J++ experts next_all | 42.2 / 21.5 | 43.2 / 24.3 | 42.0 / 24.6 |  |  |  |  |  |
| J++ single next_end | 39.2 / 17.3 | 39.9 / 19.1 | 39.6 / 18.4 |  |  |  |  |  |
| J++ experts next_end | 44.0 / 23.0 | 42.2 / 22.6 | 42.3 / 23.0 |  |  |  |  |  |
| J++ single asked | 27.2 / 15.9 | 24.9 / 14.0 | 26.2 / 14.7 |  |  |  |  |  |
| J++ experts asked | 36.0 / 19.3 | 38.3 / 21.9 | 37.2 / 21.2 |  |  |  |  |  |
| J++ single asked_nextword | 36.1 / 18.9 | 36.0 / 17.7 | 34.4 / 18.0 |  |  |  |  |  |
| J++ experts asked_nextword | 41.9 / 23.4 | 41.5 / 20.8 | 43.0 / 18.9 |  |  |  |  |  |
| J++ single asked_reply | 35.5 / 20.2 | 35.2 / 19.1 | 35.3 / 19.6 |  |  |  |  |  |
| J++ experts asked_reply | 37.5 / 27.6 | 41.6 / 28.8 | 41.4 / 26.3 |  |  |  |  |  |

## Fit noise: two disjoint draws at n = 128 (n128 minus n128_d1, paired bootstrap)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| single next_all d0 - single next_all d1 | full top-10 | -0.5 [-1.3, +0.0] | +0.0 [+0.0, +0.0] |
| experts next_all d0 - experts next_all d1 | full top-10 | +0.1 [-3.8, +3.9] | +1.9 [-5.6, +9.6] |
| single next_end d0 - single next_end d1 | full top-10 | +0.2 [-1.0, +1.4] | +0.9 [-1.5, +3.3] |
| experts next_end d0 - experts next_end d1 | full top-10 | -1.2 [-6.0, +3.5] | -5.1 [-12.2, +0.9] |
| single asked d0 - single asked d1 | full top-10 | -1.8 [-3.8, -0.1] | -2.6 [-5.7, -0.2] |
| experts asked d0 - experts asked d1 | full top-10 | +5.6 [+1.6, +10.4] | +4.4 [-0.6, +10.7] |
| single asked_nextword d0 - single asked_nextword d1 | full top-10 | +1.5 [-0.3, +4.3] | +2.1 [-0.8, +7.5] |
| experts asked_nextword d0 - experts asked_nextword d1 | full top-10 | +0.8 [-4.9, +5.9] | +0.9 [-8.8, +9.3] |
| single asked_reply d0 - single asked_reply d1 | full top-10 | -0.2 [-0.5, +0.0] | -0.3 [-0.9, +0.0] |
| experts asked_reply d0 - experts asked_reply d1 | full top-10 | +6.4 [+3.2, +10.4] | +9.4 [+3.7, +16.5] |
| single next_all d0 - single next_all d1 | full top-1 | -0.5 [-1.6, +0.5] | -0.5 [-2.1, +1.1] |
| experts next_all d0 - experts next_all d1 | full top-1 | -0.4 [-2.1, +1.1] | +0.1 [-1.8, +1.9] |
| single next_end d0 - single next_end d1 | full top-1 | +1.5 [+0.4, +2.8] | +2.4 [+0.5, +4.7] |
| experts next_end d0 - experts next_end d1 | full top-1 | +0.1 [-3.3, +3.0] | +0.9 [-1.5, +3.5] |
| single asked d0 - single asked d1 | full top-1 | -1.1 [-2.2, -0.3] | -1.4 [-3.0, +0.0] |
| experts asked d0 - experts asked d1 | full top-1 | +4.1 [+0.8, +7.8] | +4.8 [+1.0, +8.9] |
| single asked_nextword d0 - single asked_nextword d1 | full top-1 | -0.3 [-1.3, +0.8] | -0.5 [-2.6, +1.1] |
| experts asked_nextword d0 - experts asked_nextword d1 | full top-1 | -3.0 [-9.0, +2.7] | -5.3 [-14.6, +2.7] |
| single asked_reply d0 - single asked_reply d1 | full top-1 | -0.9 [-2.8, +0.8] | -1.8 [-4.8, +1.1] |
| experts asked_reply d0 - experts asked_reply d1 | full top-1 | +2.3 [-1.5, +6.0] | +2.0 [-5.0, +9.2] |
| single next_all d0 - single next_all d1 | bench top-10 | -0.8 [-1.8, +0.0] | +0.0 [+0.0, +0.0] |
| experts next_all d0 - experts next_all d1 | bench top-10 | +0.5 [-3.2, +4.2] | +4.2 [+0.0, +10.2] |
| single next_end d0 - single next_end d1 | bench top-10 | +0.0 [-1.3, +1.3] | +0.0 [-2.0, +2.1] |
| experts next_end d0 - experts next_end d1 | bench top-10 | +0.8 [-5.1, +7.2] | -4.6 [-11.5, +1.5] |
| single asked d0 - single asked d1 | bench top-10 | -1.9 [-5.1, +0.4] | -1.6 [-4.4, +0.0] |
| experts asked d0 - experts asked d1 | bench top-10 | +5.9 [+1.8, +10.8] | +5.9 [+0.4, +12.2] |
| single asked_nextword d0 - single asked_nextword d1 | bench top-10 | +0.2 [+0.0, +0.5] | +0.0 [+0.0, +0.0] |
| experts asked_nextword d0 - experts asked_nextword d1 | bench top-10 | +2.8 [-3.2, +8.7] | +5.0 [-5.6, +14.1] |
| single asked_reply d0 - single asked_reply d1 | bench top-10 | +1.6 [+0.0, +4.2] | +0.3 [+0.0, +0.9] |
| experts asked_reply d0 - experts asked_reply d1 | bench top-10 | +7.2 [+3.4, +11.7] | +9.1 [+3.2, +16.1] |
| single next_all d0 - single next_all d1 | none top-10 | -0.9 [-2.1, +0.1] | -1.6 [-3.7, +0.0] |
| experts next_all d0 - experts next_all d1 | none top-10 | +1.9 [-2.3, +6.5] | +7.0 [+1.3, +13.9] |
| single next_end d0 - single next_end d1 | none top-10 | +0.5 [-0.5, +1.8] | +0.5 [-1.1, +2.1] |
| experts next_end d0 - experts next_end d1 | none top-10 | -1.3 [-6.5, +4.6] | -4.8 [-11.9, +1.4] |
| single asked d0 - single asked d1 | none top-10 | -1.9 [-5.2, +0.5] | -1.2 [-3.8, +0.0] |
| experts asked d0 - experts asked d1 | none top-10 | +5.8 [+1.6, +10.6] | +5.6 [+0.1, +11.9] |
| single asked_nextword d0 - single asked_nextword d1 | none top-10 | +0.2 [+0.0, +0.5] | +0.0 [+0.0, +0.0] |
| experts asked_nextword d0 - experts asked_nextword d1 | none top-10 | +3.9 [-1.4, +9.2] | +5.0 [-5.6, +14.1] |
| single asked_reply d0 - single asked_reply d1 | none top-10 | +1.4 [+0.0, +4.1] | +0.0 [+0.0, +0.0] |
| experts asked_reply d0 - experts asked_reply d1 | none top-10 | +7.2 [+3.4, +11.7] | +9.1 [+3.2, +16.1] |


## Label controls: asked minus asked_nextword / asked_reply at each size (paired bootstrap)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| single asked n64 - single asked_nextword n64 | full top-10 | -8.9 [-13.7, -4.1] | -7.9 [-14.5, -1.8] |
| single asked n64 - single asked_reply n64 | full top-10 | -8.3 [-13.9, -2.6] | -7.7 [-16.6, +1.5] |
| experts asked n64 - experts asked_nextword n64 | full top-10 | -5.8 [-11.7, -1.0] | -9.7 [-20.2, -1.0] |
| experts asked n64 - experts asked_reply n64 | full top-10 | -1.5 [-5.7, +2.6] | -0.7 [-8.3, +7.4] |
| single asked n128 - single asked_nextword n128 | full top-10 | -11.0 [-16.3, -6.0] | -13.1 [-20.2, -5.8] |
| single asked n128 - single asked_reply n128 | full top-10 | -10.3 [-16.1, -4.5] | -10.4 [-19.6, -0.9] |
| experts asked n128 - experts asked_nextword n128 | full top-10 | -3.1 [-7.0, +0.1] | -2.1 [-6.2, +1.7] |
| experts asked n128 - experts asked_reply n128 | full top-10 | -3.3 [-7.4, +0.9] | -1.4 [-6.8, +4.9] |
| single asked n256 - single asked_nextword n256 | full top-10 | -8.2 [-12.9, -3.8] | -8.4 [-15.0, -2.3] |
| single asked n256 - single asked_reply n256 | full top-10 | -9.2 [-14.7, -3.5] | -8.5 [-17.4, +0.5] |
| experts asked n256 - experts asked_nextword n256 | full top-10 | -5.8 [-13.0, +0.8] | -2.6 [-13.4, +7.1] |
| experts asked n256 - experts asked_reply n256 | full top-10 | -4.2 [-9.5, +0.9] | +1.6 [-3.4, +7.8] |
| single asked n64 - single asked_nextword n64 | full top-1 | -3.1 [-6.4, -0.5] | -4.2 [-10.0, +0.1] |
| single asked n64 - single asked_reply n64 | full top-1 | -4.3 [-6.6, -2.1] | -3.3 [-6.1, -0.5] |
| experts asked n64 - experts asked_nextword n64 | full top-1 | -4.1 [-8.8, +0.7] | -6.7 [-12.5, -2.0] |
| experts asked n64 - experts asked_reply n64 | full top-1 | -8.2 [-12.6, -4.5] | -9.0 [-15.4, -4.0] |
| single asked n128 - single asked_nextword n128 | full top-1 | -3.7 [-5.6, -1.9] | -3.2 [-5.6, -1.0] |
| single asked n128 - single asked_reply n128 | full top-1 | -5.1 [-7.3, -2.9] | -3.7 [-6.4, -1.1] |
| experts asked n128 - experts asked_nextword n128 | full top-1 | +1.1 [-3.6, +5.6] | -0.2 [-7.2, +5.8] |
| experts asked n128 - experts asked_reply n128 | full top-1 | -6.9 [-11.2, -3.0] | -4.0 [-10.4, +1.2] |
| single asked n256 - single asked_nextword n256 | full top-1 | -3.3 [-5.2, -1.4] | -2.7 [-5.2, -0.2] |
| single asked n256 - single asked_reply n256 | full top-1 | -5.0 [-7.2, -2.8] | -4.2 [-7.0, -1.5] |
| experts asked n256 - experts asked_nextword n256 | full top-1 | +2.4 [-1.9, +6.7] | +2.7 [-3.2, +7.6] |
| experts asked n256 - experts asked_reply n256 | full top-1 | -5.1 [-8.7, -2.0] | -1.4 [-4.2, +1.9] |
| single asked n64 - single asked_nextword n64 | bench top-10 | -8.0 [-12.6, -3.6] | -8.1 [-14.6, -2.1] |
| single asked n64 - single asked_reply n64 | bench top-10 | -8.5 [-14.0, -2.9] | -7.5 [-16.4, +1.5] |
| experts asked n64 - experts asked_nextword n64 | bench top-10 | -5.1 [-9.7, -1.1] | -8.2 [-15.9, -1.1] |
| experts asked n64 - experts asked_reply n64 | bench top-10 | -3.0 [-6.7, +0.3] | -3.3 [-9.5, +1.9] |
| single asked n128 - single asked_nextword n128 | bench top-10 | -12.0 [-17.2, -6.9] | -13.1 [-20.3, -5.6] |
| single asked n128 - single asked_reply n128 | bench top-10 | -12.6 [-17.9, -7.5] | -12.6 [-20.0, -5.7] |
| experts asked n128 - experts asked_nextword n128 | bench top-10 | -2.9 [-6.5, +0.3] | -2.1 [-6.1, +1.8] |
| experts asked n128 - experts asked_reply n128 | bench top-10 | -3.0 [-7.1, +1.2] | -0.7 [-6.1, +5.6] |
| single asked n256 - single asked_nextword n256 | bench top-10 | -9.7 [-14.6, -5.0] | -11.4 [-18.1, -4.8] |
| single asked n256 - single asked_reply n256 | bench top-10 | -10.3 [-15.3, -5.8] | -10.8 [-17.8, -4.6] |
| experts asked n256 - experts asked_nextword n256 | bench top-10 | -4.8 [-11.9, +1.7] | -1.0 [-11.7, +8.5] |
| experts asked n256 - experts asked_reply n256 | bench top-10 | -4.0 [-9.2, +1.2] | +1.5 [-3.3, +7.5] |
| single asked n64 - single asked_nextword n64 | none top-10 | -8.2 [-12.7, -3.7] | -8.1 [-14.6, -2.1] |
| single asked n64 - single asked_reply n64 | none top-10 | -8.6 [-14.1, -3.0] | -7.5 [-16.4, +1.5] |
| experts asked n64 - experts asked_nextword n64 | none top-10 | -5.1 [-9.7, -1.1] | -8.2 [-15.9, -1.1] |
| experts asked n64 - experts asked_reply n64 | none top-10 | -3.0 [-6.7, +0.3] | -3.3 [-9.5, +1.9] |
| single asked n128 - single asked_nextword n128 | none top-10 | -12.1 [-17.4, -7.0] | -13.1 [-20.3, -5.6] |
| single asked n128 - single asked_reply n128 | none top-10 | -12.6 [-17.9, -7.5] | -12.3 [-19.7, -5.4] |
| experts asked n128 - experts asked_nextword n128 | none top-10 | -2.9 [-6.5, +0.2] | -2.4 [-6.3, +1.2] |
| experts asked n128 - experts asked_reply n128 | none top-10 | -3.1 [-7.2, +1.0] | -1.0 [-6.2, +5.2] |
| single asked n256 - single asked_nextword n256 | none top-10 | -10.3 [-15.4, -5.4] | -12.6 [-19.8, -5.2] |
| single asked n256 - single asked_reply n256 | none top-10 | -10.8 [-16.0, -5.9] | -11.8 [-19.3, -4.8] |
| experts asked n256 - experts asked_nextword n256 | none top-10 | -4.8 [-11.9, +1.7] | -1.0 [-11.7, +8.5] |
| experts asked n256 - experts asked_reply n256 | none top-10 | -4.0 [-9.2, +1.2] | +1.5 [-3.3, +7.5] |


## Trained maps: asked minus asked_nextword at each size (CE, constants on; paired bootstrap)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| map asked n16384 - map asked_nextword n16384 | full top-10 | +4.0 [-3.3, +11.2] | +8.6 [+2.6, +15.5] |
| map asked nall - map asked_nextword nall | full top-10 | +3.2 [-4.8, +10.9] | +10.2 [+0.4, +18.9] |
| map asked n16384 - map asked_nextword n16384 | full top-1 | +3.6 [-1.4, +8.3] | +4.2 [+1.1, +7.4] |
| map asked nall - map asked_nextword nall | full top-1 | -1.5 [-8.4, +4.9] | +3.2 [-3.0, +10.5] |
| map asked n16384 - map asked_nextword n16384 | bench top-10 | +4.3 [-3.1, +11.4] | +8.6 [+2.6, +15.5] |
| map asked nall - map asked_nextword nall | bench top-10 | +4.6 [-3.9, +12.7] | +12.7 [+2.1, +22.2] |
| map asked n16384 - map asked_nextword n16384 | none top-10 | +4.3 [-3.1, +11.4] | +8.6 [+2.6, +15.5] |
| map asked nall - map asked_nextword nall | none top-10 | +4.6 [-3.9, +12.7] | +12.7 [+2.1, +22.2] |

