# t4 prox sweep (validation rows of the pool only; next_same, form none, T = 1, J++ start, n = all, layers 8/16/24, means)

| lambda | val KL | vs free | drift ||W-W0||/||W0|| | agree (top-1 word in top 10) | val KL vs Task-1 top-10 target |
|---|---|---|---|---|---|
| 0 | 1.5330 | +0.0% | 0.334 | 0.791 | 2.3625 |
| 1 | 1.5595 | +1.7% | 0.306 | 0.788 | 2.3904 |
| 10 | 1.7806 | +16.1% | 0.190 | 0.760 | 2.6324 |
| 100 | 2.5381 | +65.6% | 0.068 | 0.671 | 3.4598 |
| 1000 | 3.4755 | +126.7% | 0.021 | 0.564 | 4.4525 |
| 10000 | 4.4088 | +187.6% | 0.007 | 0.457 | 5.3612 |

J++ start val KL 7.3981. Rule as first written (largest lambda within 2% of the free fit's val KL) gives lambda = 1: drift 0.31 vs 0.33 free, i.e. no tie to J++ at all.
Rule used instead (fixed before any benchmark scoring, validation only): the largest lambda that still keeps >= 80% of the free fit's reduction of validation KL from the J++ start: (7.398 - 2.538) / (7.398 - 1.533) = 83% at lambda = 100; 67% at 1000. -> **lambda = 100** (drift 0.07).
