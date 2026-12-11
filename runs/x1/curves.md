# x1 curves: pooled held-out score against n (9B, full filter f4, top-10 / top-1 in %)

| lens family | n64 | n128 | n256 | n512 | n1024 | n4096 | n16384 | nall |
|---|---|---|---|---|---|---|---|---|
| map next_same ce | 5.4 / 1.3 | 9.0 / 2.1 | 12.5 / 2.6 | 15.8 / 5.0 | 17.3 / 5.8 | 19.8 / 6.0 | 21.8 / 7.9 | 20.2 / 5.8 |
| map next_same ce no const | 14.0 / 5.0 | 15.9 / 5.1 | 22.0 / 7.0 | 24.4 / 8.1 | 29.5 / 8.9 | 29.2 / 8.8 | 30.3 / 9.3 | 31.5 / 10.6 |
| map next_same ridge | 4.3 / 1.1 | 9.0 / 2.1 | 11.6 / 2.6 | 12.8 / 4.2 | 15.2 / 4.8 | 16.4 / 5.0 | 16.3 / 4.1 | 14.6 / 5.8 |
| map next_same ridge no const | 14.2 / 4.8 | 16.2 / 5.2 | 22.9 / 7.0 | 26.0 / 8.3 | 29.0 / 10.0 | 29.0 / 10.9 | 31.0 / 10.2 | 32.6 / 11.6 |
| map next_end ce | 0.3 / 0.0 | 0.0 / 0.0 | 0.1 / 0.0 | 0.0 / 0.0 | 0.6 / 0.0 | 6.3 / 0.7 | 13.8 / 2.7 | 17.8 / 2.1 |
| map next_end ce no const | 1.1 / 0.1 | 3.6 / 0.0 | 4.5 / 0.0 | 6.2 / 1.3 | 7.3 / 0.5 | 12.4 / 3.0 | 25.5 / 6.6 | 30.4 / 10.4 |
| map next_end ridge | 0.3 / 0.0 | 0.0 / 0.0 | 0.1 / 0.0 | 0.0 / 0.0 | 0.6 / 0.0 | 2.1 / 0.0 | 5.9 / 1.2 | 5.9 / 0.3 |
| map next_end ridge no const | 1.3 / 0.0 | 3.8 / 0.0 | 4.8 / 0.3 | 6.2 / 1.0 | 7.5 / 0.5 | 12.1 / 2.8 | 23.8 / 6.3 | 28.1 / 8.2 |
| map asked ce | 4.4 / 0.3 | 5.4 / 0.1 | 9.1 / 1.5 | 16.0 / 3.8 | 32.5 / 6.9 | 46.9 / 18.3 | 54.4 / 30.7 | 61.2 / 33.0 |
| map asked ce no const | 1.8 / 0.2 | 5.0 / 0.3 | 5.3 / 1.4 | 10.9 / 2.1 | 15.8 / 5.3 | 31.1 / 10.6 | 43.6 / 19.9 | 48.2 / 22.0 |
| map asked ridge | 1.4 / 0.0 | 4.6 / 0.1 | 6.1 / 0.5 | 13.8 / 2.9 | 25.2 / 3.7 | 41.2 / 12.3 | 48.5 / 17.9 | 53.3 / 18.3 |
| map asked ridge no const | 1.6 / 0.1 | 4.2 / 0.1 | 7.2 / 1.7 | 10.2 / 2.0 | 14.6 / 5.9 | 29.5 / 9.3 | 43.4 / 17.9 | 45.7 / 21.9 |
| map next_33 ce | 0.3 / 0.0 | 1.1 / 0.0 | 1.1 / 0.0 | 2.1 / 0.0 | 3.8 / 0.0 | 6.1 / 1.1 | 12.1 / 0.8 | 11.6 / 0.9 |
| map next_33 ce no const | 3.7 / 0.0 | 4.9 / 2.3 | 4.0 / 0.3 | 7.0 / 0.3 | 16.2 / 3.8 | 24.6 / 9.1 | 30.2 / 6.9 | 30.8 / 9.5 |
| map next_33 ridge | 0.0 / 0.0 | 1.1 / 0.0 | 0.8 / 0.0 | 1.3 / 0.0 | 1.0 / 0.0 | 3.1 / 0.1 | 1.8 / 0.1 | 1.7 / 0.7 |
| map next_33 ridge no const | 3.6 / 0.3 | 4.7 / 1.3 | 3.1 / 0.5 | 5.6 / 0.8 | 13.9 / 4.8 | 24.0 / 7.6 | 29.1 / 6.4 | 29.3 / 8.9 |
| map asked_nextword ce |  |  |  |  |  |  | 41.0 / 19.8 | 45.6 / 21.3 |
| map asked_nextword ce no const |  |  |  |  |  |  | 36.6 / 15.7 | 38.7 / 13.0 |
| map asked_nextword ridge |  |  |  |  |  |  | 28.6 / 5.4 | 31.3 / 8.2 |
| map asked_nextword ridge no const |  |  |  |  |  |  | 33.0 / 14.7 | 35.6 / 16.1 |
| J++ single next_all | 43.3 / 19.4 | 44.0 / 19.6 | 43.6 / 19.0 |  |  |  |  |  |
| J++ experts next_all | 57.1 / 30.8 | 58.8 / 32.5 | 60.0 / 33.3 |  |  |  |  |  |
| J++ single next_end | 44.9 / 21.0 | 43.7 / 19.2 | 44.3 / 19.2 |  |  |  |  |  |
| J++ experts next_end | 55.9 / 31.0 | 57.0 / 31.5 | 56.4 / 32.8 |  |  |  |  |  |
| J++ single asked | 49.5 / 21.2 | 50.0 / 22.4 | 50.4 / 22.1 |  |  |  |  |  |
| J++ experts asked | 53.8 / 31.4 | 52.4 / 34.0 | 52.5 / 33.7 |  |  |  |  |  |
| J++ single asked_nextword | 55.0 / 32.1 | 55.8 / 32.2 | 55.3 / 30.9 |  |  |  |  |  |
| J++ experts asked_nextword | 55.2 / 34.6 | 54.7 / 34.7 | 56.1 / 36.2 |  |  |  |  |  |
| J++ single asked_reply | 51.1 / 28.4 | 50.8 / 28.0 | 51.7 / 27.7 |  |  |  |  |  |
| J++ experts asked_reply | 52.7 / 32.4 | 49.4 / 29.7 | 53.6 / 32.5 |  |  |  |  |  |

## Fit noise: two disjoint draws (n128 minus n128_d1; n256 minus n256_d1 where scored; paired bootstrap)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| single next_all n128 d0 - single next_all n128 d1 | full top-10 | +1.2 [+0.2, +2.5] | +2.0 [+0.3, +4.1] |
| single next_all n256 d0 - single next_all n256 d1 | full top-10 | +1.2 [+0.3, +2.3] | +1.0 [+0.0, +2.6] |
| experts next_all n128 d0 - experts next_all n128 d1 | full top-10 | -0.5 [-2.4, +1.4] | -0.5 [-3.0, +2.0] |
| experts next_all n256 d0 - experts next_all n256 d1 | full top-10 | +2.0 [-0.4, +4.8] | +1.4 [-1.8, +4.6] |
| single next_end n128 d0 - single next_end n128 d1 | full top-10 | -1.1 [-2.5, +0.3] | -1.1 [-3.1, +0.8] |
| single next_end n256 d0 - single next_end n256 d1 | full top-10 | +0.7 [+0.1, +1.4] | +0.7 [+0.2, +1.5] |
| experts next_end n128 d0 - experts next_end n128 d1 | full top-10 | +2.4 [-1.1, +5.9] | +1.2 [-3.8, +6.0] |
| experts next_end n256 d0 - experts next_end n256 d1 | full top-10 | +1.4 [-0.0, +3.0] | +1.6 [-0.2, +3.7] |
| single asked n128 d0 - single asked n128 d1 | full top-10 | +0.0 [-1.7, +1.8] | -0.3 [-3.2, +2.6] |
| single asked n256 d0 - single asked n256 d1 | full top-10 | +1.8 [+0.4, +3.4] | +1.3 [-0.9, +3.5] |
| experts asked n128 d0 - experts asked n128 d1 | full top-10 | +0.0 [-3.0, +2.9] | -2.1 [-6.8, +2.2] |
| experts asked n256 d0 - experts asked n256 d1 | full top-10 | -1.1 [-3.6, +1.4] | -1.6 [-4.2, +0.9] |
| single asked_nextword n128 d0 - single asked_nextword n128 d1 | full top-10 | +0.9 [-0.4, +2.2] | +1.5 [+0.0, +3.6] |
| single asked_nextword n256 d0 - single asked_nextword n256 d1 | full top-10 | +0.2 [-1.0, +1.3] | -0.2 [-2.0, +1.5] |
| experts asked_nextword n128 d0 - experts asked_nextword n128 d1 | full top-10 | +0.5 [-2.4, +3.2] | +0.3 [-1.7, +2.4] |
| experts asked_nextword n256 d0 - experts asked_nextword n256 d1 | full top-10 | -2.4 [-5.9, +0.9] | -4.4 [-8.9, -0.7] |
| single asked_reply n128 d0 - single asked_reply n128 d1 | full top-10 | -1.0 [-2.5, +0.4] | -0.8 [-3.1, +1.3] |
| single asked_reply n256 d0 - single asked_reply n256 d1 | full top-10 | +2.6 [+1.0, +4.7] | +1.8 [+0.3, +3.8] |
| experts asked_reply n128 d0 - experts asked_reply n128 d1 | full top-10 | -2.7 [-5.7, +0.1] | -3.3 [-6.5, -0.3] |
| experts asked_reply n256 d0 - experts asked_reply n256 d1 | full top-10 | +1.9 [-0.4, +4.4] | +0.6 [-1.3, +2.7] |
| single next_all n128 d0 - single next_all n128 d1 | full top-1 | +0.5 [-0.1, +1.4] | +1.1 [-0.2, +2.8] |
| single next_all n256 d0 - single next_all n256 d1 | full top-1 | +0.3 [-0.2, +0.9] | +0.0 [+0.0, +0.0] |
| experts next_all n128 d0 - experts next_all n128 d1 | full top-1 | +0.7 [-1.0, +2.5] | +2.0 [-0.8, +4.9] |
| experts next_all n256 d0 - experts next_all n256 d1 | full top-1 | +1.3 [-1.8, +4.5] | +0.2 [-4.7, +5.3] |
| single next_end n128 d0 - single next_end n128 d1 | full top-1 | -0.2 [-1.2, +0.7] | +0.2 [-0.7, +1.0] |
| single next_end n256 d0 - single next_end n256 d1 | full top-1 | -0.6 [-1.4, +0.0] | -0.2 [-0.9, +0.5] |
| experts next_end n128 d0 - experts next_end n128 d1 | full top-1 | +3.1 [-0.7, +7.1] | +2.3 [-1.9, +7.0] |
| experts next_end n256 d0 - experts next_end n256 d1 | full top-1 | +3.5 [+0.1, +7.2] | +2.7 [-1.1, +7.2] |
| single asked n128 d0 - single asked n128 d1 | full top-1 | -1.0 [-3.5, +1.4] | -1.1 [-3.2, +0.5] |
| single asked n256 d0 - single asked n256 d1 | full top-1 | +0.6 [-1.5, +2.9] | +0.7 [+0.0, +1.6] |
| experts asked n128 d0 - experts asked n128 d1 | full top-1 | +1.4 [-1.4, +4.4] | +2.7 [-2.1, +8.0] |
| experts asked n256 d0 - experts asked n256 d1 | full top-1 | +0.4 [-2.6, +3.6] | -1.5 [-6.3, +3.3] |
| single asked_nextword n128 d0 - single asked_nextword n128 d1 | full top-1 | +1.8 [-1.2, +4.6] | +2.4 [-1.3, +6.7] |
| single asked_nextword n256 d0 - single asked_nextword n256 d1 | full top-1 | +0.1 [-2.7, +2.8] | +1.0 [-1.5, +3.7] |
| experts asked_nextword n128 d0 - experts asked_nextword n128 d1 | full top-1 | -0.2 [-3.6, +3.3] | -2.4 [-8.9, +4.0] |
| experts asked_nextword n256 d0 - experts asked_nextword n256 d1 | full top-1 | -2.7 [-6.7, +0.9] | -4.6 [-11.0, +1.6] |
| single asked_reply n128 d0 - single asked_reply n128 d1 | full top-1 | +1.6 [+0.1, +3.2] | +1.4 [-0.7, +3.6] |
| single asked_reply n256 d0 - single asked_reply n256 d1 | full top-1 | +1.0 [-1.3, +3.3] | +1.6 [-3.1, +6.0] |
| experts asked_reply n128 d0 - experts asked_reply n128 d1 | full top-1 | -2.0 [-5.2, +0.7] | -2.6 [-7.4, +1.4] |
| experts asked_reply n256 d0 - experts asked_reply n256 d1 | full top-1 | +0.4 [-3.0, +3.8] | +1.0 [-4.1, +6.2] |
| single next_all n128 d0 - single next_all n128 d1 | bench top-10 | +1.7 [+0.6, +3.0] | +1.7 [+0.3, +3.6] |
| single next_all n256 d0 - single next_all n256 d1 | bench top-10 | +1.5 [+0.1, +2.9] | +1.2 [-0.9, +3.6] |
| experts next_all n128 d0 - experts next_all n128 d1 | bench top-10 | -0.9 [-3.5, +1.5] | +0.6 [-2.4, +3.7] |
| experts next_all n256 d0 - experts next_all n256 d1 | bench top-10 | +2.5 [-0.0, +5.3] | +2.7 [-0.6, +6.1] |
| single next_end n128 d0 - single next_end n128 d1 | bench top-10 | -0.3 [-2.0, +1.2] | +0.9 [-0.3, +2.6] |
| single next_end n256 d0 - single next_end n256 d1 | bench top-10 | +1.2 [-0.2, +3.1] | +1.7 [+0.0, +5.0] |
| experts next_end n128 d0 - experts next_end n128 d1 | bench top-10 | +2.4 [-0.7, +5.6] | +1.6 [-2.2, +5.5] |
| experts next_end n256 d0 - experts next_end n256 d1 | bench top-10 | +1.1 [-1.3, +3.3] | +2.4 [+0.2, +5.1] |
| single asked n128 d0 - single asked n128 d1 | bench top-10 | +0.7 [-2.7, +4.1] | -1.3 [-6.6, +4.0] |
| single asked n256 d0 - single asked n256 d1 | bench top-10 | -0.8 [-3.0, +1.1] | -2.5 [-6.9, +1.1] |
| experts asked n128 d0 - experts asked n128 d1 | bench top-10 | -1.0 [-4.4, +2.0] | -2.1 [-6.8, +2.0] |
| experts asked n256 d0 - experts asked n256 d1 | bench top-10 | -0.6 [-3.1, +2.0] | -1.3 [-3.8, +1.0] |
| single asked_nextword n128 d0 - single asked_nextword n128 d1 | bench top-10 | +1.1 [-0.6, +2.9] | +1.2 [-0.8, +3.4] |
| single asked_nextword n256 d0 - single asked_nextword n256 d1 | bench top-10 | +0.3 [-0.9, +1.5] | -0.0 [-2.4, +2.1] |
| experts asked_nextword n128 d0 - experts asked_nextword n128 d1 | bench top-10 | +2.0 [-0.5, +4.7] | +1.8 [-1.3, +5.7] |
| experts asked_nextword n256 d0 - experts asked_nextword n256 d1 | bench top-10 | -3.3 [-6.4, -0.5] | -6.1 [-11.1, -1.8] |
| single asked_reply n128 d0 - single asked_reply n128 d1 | bench top-10 | -0.3 [-2.3, +1.9] | -2.7 [-5.3, -0.6] |
| single asked_reply n256 d0 - single asked_reply n256 d1 | bench top-10 | +1.5 [-0.4, +3.6] | +1.3 [-0.9, +3.6] |
| experts asked_reply n128 d0 - experts asked_reply n128 d1 | bench top-10 | -2.5 [-5.4, +0.3] | -3.1 [-6.3, -0.2] |
| experts asked_reply n256 d0 - experts asked_reply n256 d1 | bench top-10 | +2.1 [-0.1, +4.5] | +1.0 [-0.5, +2.8] |
| single next_all n128 d0 - single next_all n128 d1 | none top-10 | +0.7 [-0.3, +1.7] | +1.1 [+0.0, +2.6] |
| single next_all n256 d0 - single next_all n256 d1 | none top-10 | +0.3 [-0.1, +0.6] | +0.3 [+0.0, +0.9] |
| experts next_all n128 d0 - experts next_all n128 d1 | none top-10 | -2.7 [-6.0, +0.2] | -0.8 [-5.4, +3.2] |
| experts next_all n256 d0 - experts next_all n256 d1 | none top-10 | +2.8 [-0.3, +5.9] | +1.6 [-3.3, +5.7] |
| single next_end n128 d0 - single next_end n128 d1 | none top-10 | +0.3 [-0.8, +1.4] | +0.9 [-0.9, +2.8] |
| single next_end n256 d0 - single next_end n256 d1 | none top-10 | +1.0 [-0.1, +2.8] | +2.0 [+0.0, +5.6] |
| experts next_end n128 d0 - experts next_end n128 d1 | none top-10 | +2.9 [-0.7, +6.5] | +2.0 [-2.7, +6.9] |
| experts next_end n256 d0 - experts next_end n256 d1 | none top-10 | +1.5 [-0.8, +3.7] | +2.6 [+0.6, +5.1] |
| single asked n128 d0 - single asked n128 d1 | none top-10 | +0.7 [-2.7, +4.1] | -1.3 [-6.6, +4.0] |
| single asked n256 d0 - single asked n256 d1 | none top-10 | -0.7 [-2.8, +1.3] | -2.5 [-6.9, +1.1] |
| experts asked n128 d0 - experts asked n128 d1 | none top-10 | -1.1 [-4.5, +2.0] | -2.3 [-7.0, +1.9] |
| experts asked n256 d0 - experts asked n256 d1 | none top-10 | -0.4 [-2.9, +2.2] | -1.1 [-3.6, +1.3] |
| single asked_nextword n128 d0 - single asked_nextword n128 d1 | none top-10 | +1.1 [-0.6, +2.9] | +1.2 [-0.8, +3.4] |
| single asked_nextword n256 d0 - single asked_nextword n256 d1 | none top-10 | +0.3 [-0.9, +1.5] | -0.0 [-2.4, +2.1] |
| experts asked_nextword n128 d0 - experts asked_nextword n128 d1 | none top-10 | +1.2 [-1.8, +4.2] | +1.8 [-1.4, +5.7] |
| experts asked_nextword n256 d0 - experts asked_nextword n256 d1 | none top-10 | -4.0 [-7.4, -1.1] | -6.2 [-11.3, -2.0] |
| single asked_reply n128 d0 - single asked_reply n128 d1 | none top-10 | -0.2 [-2.2, +2.0] | -2.6 [-5.0, -0.5] |
| single asked_reply n256 d0 - single asked_reply n256 d1 | none top-10 | +1.5 [-0.4, +3.6] | +1.3 [-0.9, +3.6] |
| experts asked_reply n128 d0 - experts asked_reply n128 d1 | none top-10 | -2.5 [-5.4, +0.3] | -3.1 [-6.3, -0.2] |
| experts asked_reply n256 d0 - experts asked_reply n256 d1 | none top-10 | +1.8 [-0.3, +4.2] | +0.5 [-0.9, +2.0] |


## Label controls: asked minus asked_nextword / asked_reply at each size (paired bootstrap)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| single asked n64 - single asked_nextword n64 | full top-10 | -5.5 [-9.0, -1.8] | -7.9 [-12.1, -4.0] |
| single asked n64 - single asked_reply n64 | full top-10 | -1.6 [-5.3, +2.3] | -2.0 [-7.6, +4.0] |
| experts asked n64 - experts asked_nextword n64 | full top-10 | -1.4 [-4.5, +1.5] | -1.4 [-4.8, +2.1] |
| experts asked n64 - experts asked_reply n64 | full top-10 | +1.1 [-1.5, +3.7] | +1.8 [-2.4, +6.6] |
| single asked n128 - single asked_nextword n128 | full top-10 | -5.7 [-9.4, -1.9] | -8.9 [-13.1, -4.9] |
| single asked n128 - single asked_reply n128 | full top-10 | -0.8 [-4.4, +3.0] | -1.5 [-6.9, +4.4] |
| experts asked n128 - experts asked_nextword n128 | full top-10 | -2.3 [-5.4, +0.9] | -4.7 [-9.2, -0.8] |
| experts asked n128 - experts asked_reply n128 | full top-10 | +3.0 [-0.9, +7.1] | +0.9 [-4.9, +7.1] |
| single asked n256 - single asked_nextword n256 | full top-10 | -4.9 [-8.3, -1.2] | -7.5 [-11.5, -3.7] |
| single asked n256 - single asked_reply n256 | full top-10 | -1.3 [-4.9, +2.4] | -2.4 [-7.5, +3.2] |
| experts asked n256 - experts asked_nextword n256 | full top-10 | -3.6 [-6.4, -0.9] | -3.4 [-7.7, +0.3] |
| experts asked n256 - experts asked_reply n256 | full top-10 | -1.1 [-4.6, +2.3] | -1.5 [-6.4, +3.4] |
| single asked n64 - single asked_nextword n64 | full top-1 | -10.9 [-14.9, -7.0] | -9.2 [-14.2, -3.8] |
| single asked n64 - single asked_reply n64 | full top-1 | -7.2 [-11.0, -3.5] | -10.0 [-16.0, -3.9] |
| experts asked n64 - experts asked_nextword n64 | full top-1 | -3.2 [-6.8, +0.5] | -0.3 [-5.3, +5.1] |
| experts asked n64 - experts asked_reply n64 | full top-1 | -1.0 [-5.3, +3.3] | -0.3 [-7.6, +7.0] |
| single asked n128 - single asked_nextword n128 | full top-1 | -9.8 [-13.4, -6.2] | -9.7 [-13.5, -6.1] |
| single asked n128 - single asked_reply n128 | full top-1 | -5.7 [-9.8, -1.5] | -8.4 [-14.5, -2.4] |
| experts asked n128 - experts asked_nextword n128 | full top-1 | -0.7 [-4.8, +3.3] | +1.6 [-5.3, +8.2] |
| experts asked n128 - experts asked_reply n128 | full top-1 | +4.3 [-0.1, +8.6] | +2.4 [-3.6, +8.7] |
| single asked n256 - single asked_nextword n256 | full top-1 | -8.8 [-13.6, -4.0] | -9.8 [-16.1, -3.8] |
| single asked n256 - single asked_reply n256 | full top-1 | -5.6 [-9.4, -1.9] | -9.8 [-15.1, -4.9] |
| experts asked n256 - experts asked_nextword n256 | full top-1 | -2.5 [-5.3, +0.3] | -2.4 [-5.4, +0.5] |
| experts asked n256 - experts asked_reply n256 | full top-1 | +1.2 [-3.2, +5.4] | -2.6 [-8.5, +3.4] |
| single asked n64 - single asked_nextword n64 | bench top-10 | -7.0 [-10.4, -3.6] | -9.2 [-13.8, -5.0] |
| single asked n64 - single asked_reply n64 | bench top-10 | -2.4 [-7.0, +2.2] | -1.4 [-7.6, +5.1] |
| experts asked n64 - experts asked_nextword n64 | bench top-10 | -2.3 [-5.9, +1.4] | -4.0 [-10.3, +2.5] |
| experts asked n64 - experts asked_reply n64 | bench top-10 | -0.9 [-4.5, +2.5] | -2.4 [-8.9, +4.1] |
| single asked n128 - single asked_nextword n128 | bench top-10 | -7.3 [-11.0, -3.6] | -11.0 [-16.3, -6.4] |
| single asked n128 - single asked_reply n128 | bench top-10 | -2.3 [-6.2, +1.7] | -2.5 [-7.5, +2.7] |
| experts asked n128 - experts asked_nextword n128 | bench top-10 | -3.0 [-6.5, +0.4] | -4.7 [-9.2, -1.0] |
| experts asked n128 - experts asked_reply n128 | bench top-10 | +2.3 [-1.4, +6.1] | +0.4 [-5.4, +6.6] |
| single asked n256 - single asked_nextword n256 | bench top-10 | -7.5 [-11.2, -3.9] | -11.0 [-16.2, -6.5] |
| single asked n256 - single asked_reply n256 | bench top-10 | -2.9 [-6.9, +1.1] | -5.1 [-10.0, +0.1] |
| experts asked n256 - experts asked_nextword n256 | bench top-10 | -3.2 [-6.5, +0.0] | -2.7 [-5.5, -0.0] |
| experts asked n256 - experts asked_reply n256 | bench top-10 | -1.8 [-5.6, +2.0] | -2.0 [-7.0, +3.1] |
| single asked n64 - single asked_nextword n64 | none top-10 | -7.0 [-10.4, -3.6] | -9.2 [-13.8, -5.0] |
| single asked n64 - single asked_reply n64 | none top-10 | -2.4 [-7.0, +2.2] | -1.4 [-7.6, +5.1] |
| experts asked n64 - experts asked_nextword n64 | none top-10 | -1.4 [-5.2, +2.6] | -3.6 [-10.0, +2.8] |
| experts asked n64 - experts asked_reply n64 | none top-10 | -1.1 [-4.6, +2.3] | -2.4 [-8.9, +4.1] |
| single asked n128 - single asked_nextword n128 | none top-10 | -7.3 [-11.0, -3.6] | -11.0 [-16.3, -6.4] |
| single asked n128 - single asked_reply n128 | none top-10 | -2.3 [-6.2, +1.7] | -2.5 [-7.5, +2.7] |
| experts asked n128 - experts asked_nextword n128 | none top-10 | -2.0 [-5.7, +1.7] | -4.5 [-9.0, -0.7] |
| experts asked n128 - experts asked_reply n128 | none top-10 | +2.3 [-1.5, +6.1] | +0.2 [-5.6, +6.4] |
| single asked n256 - single asked_nextword n256 | none top-10 | -7.5 [-11.2, -3.9] | -11.0 [-16.2, -6.5] |
| single asked n256 - single asked_reply n256 | none top-10 | -2.9 [-6.9, +1.1] | -5.1 [-10.0, +0.1] |
| experts asked n256 - experts asked_nextword n256 | none top-10 | -2.2 [-4.9, +0.8] | -2.1 [-5.1, +0.7] |
| experts asked n256 - experts asked_reply n256 | none top-10 | -1.6 [-5.3, +2.2] | -1.5 [-6.4, +3.4] |


## Label controls at n = 256 with both draws: asked minus control, all four draw pairings (paired bootstrap)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| single asked 256 - single asked_nextword 256 | full top-10 | -4.9 [-8.3, -1.2] | -7.5 [-11.5, -3.7] |
| single asked 256 - single asked_nextword 256_d1 | full top-10 | -4.7 [-8.2, -1.0] | -7.7 [-11.6, -4.0] |
| single asked 256_d1 - single asked_nextword 256 | full top-10 | -6.7 [-10.4, -2.9] | -8.8 [-13.0, -4.8] |
| single asked 256_d1 - single asked_nextword 256_d1 | full top-10 | -6.6 [-10.1, -2.7] | -9.0 [-13.0, -5.1] |
| single asked 256 - single asked_reply 256 | full top-10 | -1.3 [-4.9, +2.4] | -2.4 [-7.5, +3.2] |
| single asked 256 - single asked_reply 256_d1 | full top-10 | +1.3 [-2.6, +5.3] | -0.6 [-6.0, +5.1] |
| single asked 256_d1 - single asked_reply 256 | full top-10 | -3.1 [-6.6, +0.5] | -3.7 [-8.7, +1.8] |
| single asked 256_d1 - single asked_reply 256_d1 | full top-10 | -0.5 [-4.2, +3.4] | -1.9 [-6.9, +3.5] |
| experts asked 256 - experts asked_nextword 256 | full top-10 | -3.6 [-6.4, -0.9] | -3.4 [-7.7, +0.3] |
| experts asked 256 - experts asked_nextword 256_d1 | full top-10 | -6.0 [-10.2, -2.2] | -7.8 [-12.9, -3.1] |
| experts asked 256_d1 - experts asked_nextword 256 | full top-10 | -2.4 [-5.3, +0.3] | -1.8 [-6.0, +1.9] |
| experts asked 256_d1 - experts asked_nextword 256_d1 | full top-10 | -4.8 [-8.4, -1.6] | -6.2 [-11.3, -1.6] |
| experts asked 256 - experts asked_reply 256 | full top-10 | -1.1 [-4.6, +2.3] | -1.5 [-6.4, +3.4] |
| experts asked 256 - experts asked_reply 256_d1 | full top-10 | +0.8 [-3.0, +4.6] | -0.9 [-6.1, +4.6] |
| experts asked 256_d1 - experts asked_reply 256 | full top-10 | +0.0 [-3.3, +3.4] | +0.1 [-5.0, +5.5] |
| experts asked 256_d1 - experts asked_reply 256_d1 | full top-10 | +1.9 [-1.6, +5.5] | +0.7 [-4.7, +6.3] |
| single asked 256 - single asked_nextword 256 | full top-1 | -8.8 [-13.6, -4.0] | -9.8 [-16.1, -3.8] |
| single asked 256 - single asked_nextword 256_d1 | full top-1 | -8.8 [-13.0, -4.6] | -8.8 [-14.9, -2.9] |
| single asked 256_d1 - single asked_nextword 256 | full top-1 | -9.4 [-13.7, -5.2] | -10.5 [-16.7, -4.5] |
| single asked 256_d1 - single asked_nextword 256_d1 | full top-1 | -9.3 [-13.0, -5.7] | -9.5 [-15.5, -3.6] |
| single asked 256 - single asked_reply 256 | full top-1 | -5.6 [-9.4, -1.9] | -9.8 [-15.1, -4.9] |
| single asked 256 - single asked_reply 256_d1 | full top-1 | -4.6 [-8.9, -0.5] | -8.2 [-15.1, -1.8] |
| single asked 256_d1 - single asked_reply 256 | full top-1 | -6.2 [-10.0, -2.4] | -10.5 [-15.8, -5.6] |
| single asked 256_d1 - single asked_reply 256_d1 | full top-1 | -5.2 [-9.4, -1.0] | -8.9 [-15.9, -2.3] |
| experts asked 256 - experts asked_nextword 256 | full top-1 | -2.5 [-5.3, +0.3] | -2.4 [-5.4, +0.5] |
| experts asked 256 - experts asked_nextword 256_d1 | full top-1 | -5.3 [-8.9, -1.7] | -7.1 [-13.4, -0.9] |
| experts asked 256_d1 - experts asked_nextword 256 | full top-1 | -2.9 [-6.7, +0.7] | -0.9 [-6.0, +4.1] |
| experts asked 256_d1 - experts asked_nextword 256_d1 | full top-1 | -5.6 [-10.2, -1.3] | -5.5 [-13.5, +2.1] |
| experts asked 256 - experts asked_reply 256 | full top-1 | +1.2 [-3.2, +5.4] | -2.6 [-8.5, +3.4] |
| experts asked 256 - experts asked_reply 256_d1 | full top-1 | +1.6 [-3.2, +6.2] | -1.6 [-7.7, +4.7] |
| experts asked 256_d1 - experts asked_reply 256 | full top-1 | +0.8 [-3.7, +5.4] | -1.0 [-7.4, +5.0] |
| experts asked 256_d1 - experts asked_reply 256_d1 | full top-1 | +1.2 [-3.7, +6.1] | -0.0 [-6.3, +6.3] |
| single asked 256 - single asked_nextword 256 | bench top-10 | -7.5 [-11.2, -3.9] | -11.0 [-16.2, -6.5] |
| single asked 256 - single asked_nextword 256_d1 | bench top-10 | -7.2 [-10.9, -3.5] | -11.0 [-16.6, -6.2] |
| single asked 256_d1 - single asked_nextword 256 | bench top-10 | -6.7 [-10.1, -3.3] | -8.5 [-12.7, -4.6] |
| single asked 256_d1 - single asked_nextword 256_d1 | bench top-10 | -6.4 [-9.7, -3.0] | -8.5 [-12.8, -4.5] |
| single asked 256 - single asked_reply 256 | bench top-10 | -2.9 [-6.9, +1.1] | -5.1 [-10.0, +0.1] |
| single asked 256 - single asked_reply 256_d1 | bench top-10 | -1.4 [-5.6, +2.8] | -3.8 [-9.0, +1.6] |
| single asked 256_d1 - single asked_reply 256 | bench top-10 | -2.0 [-6.1, +2.1] | -2.6 [-7.9, +3.3] |
| single asked 256_d1 - single asked_reply 256_d1 | bench top-10 | -0.5 [-4.6, +3.6] | -1.3 [-6.4, +4.2] |
| experts asked 256 - experts asked_nextword 256 | bench top-10 | -3.2 [-6.5, +0.0] | -2.7 [-5.5, -0.0] |
| experts asked 256 - experts asked_nextword 256_d1 | bench top-10 | -6.5 [-10.4, -2.6] | -8.7 [-14.2, -3.9] |
| experts asked 256_d1 - experts asked_nextword 256 | bench top-10 | -2.7 [-5.2, -0.2] | -1.4 [-4.1, +1.4] |
| experts asked 256_d1 - experts asked_nextword 256_d1 | bench top-10 | -5.9 [-9.6, -2.7] | -7.4 [-12.8, -2.6] |
| experts asked 256 - experts asked_reply 256 | bench top-10 | -1.8 [-5.6, +2.0] | -2.0 [-7.0, +3.1] |
| experts asked 256 - experts asked_reply 256_d1 | bench top-10 | +0.3 [-3.6, +4.2] | -1.0 [-6.1, +4.2] |
| experts asked 256_d1 - experts asked_reply 256 | bench top-10 | -1.2 [-4.8, +2.4] | -0.7 [-5.8, +4.6] |
| experts asked 256_d1 - experts asked_reply 256_d1 | bench top-10 | +0.8 [-2.9, +4.7] | +0.3 [-4.9, +5.6] |
| single asked 256 - single asked_nextword 256 | none top-10 | -7.5 [-11.2, -3.9] | -11.0 [-16.2, -6.5] |
| single asked 256 - single asked_nextword 256_d1 | none top-10 | -7.2 [-10.9, -3.5] | -11.0 [-16.6, -6.2] |
| single asked 256_d1 - single asked_nextword 256 | none top-10 | -6.9 [-10.3, -3.4] | -8.5 [-12.7, -4.6] |
| single asked 256_d1 - single asked_nextword 256_d1 | none top-10 | -6.6 [-9.9, -3.1] | -8.5 [-12.8, -4.5] |
| single asked 256 - single asked_reply 256 | none top-10 | -2.9 [-6.9, +1.1] | -5.1 [-10.0, +0.1] |
| single asked 256 - single asked_reply 256_d1 | none top-10 | -1.4 [-5.6, +2.8] | -3.8 [-9.0, +1.6] |
| single asked 256_d1 - single asked_reply 256 | none top-10 | -2.2 [-6.2, +1.9] | -2.6 [-7.9, +3.3] |
| single asked 256_d1 - single asked_reply 256_d1 | none top-10 | -0.7 [-4.8, +3.4] | -1.3 [-6.4, +4.2] |
| experts asked 256 - experts asked_nextword 256 | none top-10 | -2.2 [-4.9, +0.8] | -2.1 [-5.1, +0.7] |
| experts asked 256 - experts asked_nextword 256_d1 | none top-10 | -6.2 [-10.1, -2.3] | -8.4 [-13.9, -3.4] |
| experts asked 256_d1 - experts asked_nextword 256 | none top-10 | -1.7 [-4.0, +0.4] | -1.0 [-3.8, +1.7] |
| experts asked 256_d1 - experts asked_nextword 256_d1 | none top-10 | -5.8 [-9.4, -2.5] | -7.2 [-12.6, -2.4] |
| experts asked 256 - experts asked_reply 256 | none top-10 | -1.6 [-5.3, +2.2] | -1.5 [-6.4, +3.4] |
| experts asked 256 - experts asked_reply 256_d1 | none top-10 | +0.3 [-3.6, +4.2] | -1.0 [-6.1, +4.2] |
| experts asked 256_d1 - experts asked_reply 256 | none top-10 | -1.2 [-4.7, +2.4] | -0.4 [-5.4, +4.8] |
| experts asked 256_d1 - experts asked_reply 256_d1 | none top-10 | +0.7 [-3.1, +4.5] | +0.1 [-5.1, +5.5] |


- single asked minus asked_nextword: mean over 4 pairings top-10 -5.7, top-1 -9.1 (pairings: -4.9, -4.7, -6.7, -6.6 on top-10)
- single asked minus asked_reply: mean over 4 pairings top-10 -0.9, top-1 -5.4 (pairings: -1.3, +1.3, -3.1, -0.5 on top-10)
- experts asked minus asked_nextword: mean over 4 pairings top-10 -4.2, top-1 -4.1 (pairings: -3.6, -6.0, -2.4, -4.8 on top-10)
- experts asked minus asked_reply: mean over 4 pairings top-10 +0.4, top-1 +1.2 (pairings: -1.1, +0.8, +0.0, +1.9 on top-10)

## Trained maps: asked minus asked_nextword at each size (CE, constants on; paired bootstrap)

| contrast | metric | pooled diff [95%] | test half diff [95%] |
|---|---|---|---|
| map asked n16384 - map asked_nextword n16384 | full top-10 | +13.4 [+9.1, +17.9] | +15.4 [+8.6, +22.5] |
| map asked nall - map asked_nextword nall | full top-10 | +15.6 [+12.2, +19.1] | +14.6 [+9.9, +19.8] |
| map asked n16384 - map asked_nextword n16384 | full top-1 | +10.9 [+5.9, +15.8] | +7.9 [+1.0, +15.0] |
| map asked nall - map asked_nextword nall | full top-1 | +11.7 [+6.9, +16.5] | +11.9 [+4.8, +18.9] |
| map asked n16384 - map asked_nextword n16384 | bench top-10 | +13.8 [+9.5, +18.2] | +15.9 [+9.2, +22.9] |
| map asked nall - map asked_nextword nall | bench top-10 | +15.6 [+12.2, +19.1] | +14.7 [+10.0, +20.0] |
| map asked n16384 - map asked_nextword n16384 | none top-10 | +13.8 [+9.5, +18.2] | +15.9 [+9.2, +22.9] |
| map asked nall - map asked_nextword nall | none top-10 | +15.6 [+12.2, +19.1] | +14.7 [+10.0, +20.0] |

