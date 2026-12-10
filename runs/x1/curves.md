# x1 curves: pooled held-out score against n (9B, full filter f4, top-10 / top-1 in %)

| lens family | n64 | n128 | n256 | n512 | n1024 | n4096 | n16384 | nall |
|---|---|---|---|---|---|---|---|---|
| map next_end ce | 0.3 / 0.0 |  |  |  |  |  |  |  |
| J++ single next_all | 43.3 / 19.4 |  |  |  |  |  |  |  |
| J++ experts next_all | 57.1 / 30.8 |  |  |  |  |  |  |  |
| J++ single next_end | 44.9 / 21.0 |  |  |  |  |  |  |  |
| J++ experts next_end | 55.9 / 31.0 |  |  |  |  |  |  |  |
| J++ single asked | 49.5 / 21.2 |  |  |  |  |  |  |  |
| J++ experts asked | 53.8 / 31.4 |  |  |  |  |  |  |  |
| J++ single asked_nextword | 55.0 / 32.1 |  |  |  |  |  |  |  |
| J++ experts asked_nextword | 55.2 / 34.6 |  |  |  |  |  |  |  |
| J++ single asked_reply | 51.1 / 28.4 |  |  |  |  |  |  |  |
| J++ experts asked_reply | 52.7 / 32.4 |  |  |  |  |  |  |  |

## Fit noise: two disjoint draws at n = 128 (n128 minus n128_d1, paired bootstrap)

No draw pair scored yet.
