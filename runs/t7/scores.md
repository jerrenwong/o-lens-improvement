# T7 scores (f4, held-out; pass@10 / pass@1 = best over the 7 layers)

## W2 prior or input

| lens | run | top-10 | top-1 | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|
| A const on | x1_9b_map__asked__nall__ce | 61.2 | 33.0 | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| A const off | x1_9b_map__asked__nall__ce__noconst | 48.2 | 22.0 | 24.4 | 79.6 | 59.7 | 18.8 | 58.4 |
| A constant only | t7_9b_asked_const | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| A shuffled answers | t7_9b_asked_shuf | 0.7 | 0.0 | 1.2 | 0.0 | 0.8 | 0.0 | 1.3 |
| J++ released | x1_9b_ref_jpp | 60.1 | 38.1 | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| J++ released + A constant | t7_9b_t7_jpp_plus_aconst | 62.1 | 37.3 | 28.0 | 94.4 | 74.3 | 20.3 | 93.5 |
| logit lens | x1_9b_ref_logit | 33.5 | 9.8 | 1.2 | 79.6 | 39.7 | 1.6 | 45.5 |

## W3 asking needed?

| lens | run | top-10 | top-1 | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|
| A (asked) | x1_9b_map__asked__nall__ce | 61.2 | 33.0 | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| A no const | x1_9b_map__asked__nall__ce__noconst | 48.2 | 22.0 | 24.4 | 79.6 | 59.7 | 18.8 | 58.4 |
| continuation words | t7_9b_map__contwords__nall__ce | 28.5 | 12.6 | 4.9 | 59.3 | 3.4 | 12.5 | 62.3 |
| continuation words no const | t7_9b_map__contwords__nall__ce__noconst | 17.3 | 5.9 | 2.4 | 40.7 | 4.0 | 1.6 | 37.7 |
| passage words | t7_9b_map__prefwords__nall__ce | 45.0 | 19.9 | 8.5 | 79.6 | 37.1 | 14.1 | 85.7 |
| passage words no const | t7_9b_map__prefwords__nall__ce__noconst | 36.5 | 13.1 | 6.1 | 57.4 | 28.7 | 12.5 | 77.9 |
| Next word: map | x1_9b_map__asked_nextword__nall__ce | 45.6 | 21.3 | 17.1 | 90.7 | 25.7 | 20.3 | 74.0 |
| tuned lens next_same | x1_9b_map__next_same__nall__ce | 20.2 | 5.8 | 0.0 | 31.5 | 42.4 | 0.0 | 27.3 |

## W4(c) input subspace

| lens | run | top-10 | top-1 | association | multihop | multilingual | poetry | typo |
|---|---|---|---|---|---|---|---|---|
| A | x1_9b_map__asked__nall__ce | 61.2 | 33.0 | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| A, input in J++ top-256 | t7_9b_t7_proj_a_inJ_k256 | 35.9 | 12.8 | 23.2 | 66.7 | 28.8 | 6.2 | 54.5 |
| A, input in J++ top-1024 | t7_9b_t7_proj_a_inJ_k1024 | 52.9 | 21.3 | 29.3 | 85.2 | 61.3 | 18.8 | 70.1 |
| J++ | x1_9b_ref_jpp | 60.1 | 38.1 | 30.5 | 90.7 | 71.8 | 12.5 | 94.8 |
| J++, input in A top-256 | t7_9b_t7_proj_jpp_inA_k256 | 29.6 | 15.3 | 23.2 | 48.1 | 31.4 | 6.2 | 39.0 |
| J++, input in A top-1024 | t7_9b_t7_proj_jpp_inA_k1024 | 46.1 | 22.6 | 26.8 | 66.7 | 52.8 | 6.2 | 77.9 |

## W4(a) layer transfer: top-10 / top-1 at read layer L only (task-mean of item shares)

| lens | L <- map of L' | native L | transferred | native L' map at its own layer |
|---|---|---|---|---|
| a | 24 <- 20 | 50.7 / 16.4 | 46.7 / 16.9 | 45.7 / 13.5 |
| a | 24 <- 28 | 50.7 / 16.4 | 47.5 / 14.3 | 51.6 / 17.3 |
| a | 20 <- 24 | 45.7 / 13.5 | 32.3 / 10.0 | 50.7 / 16.4 |
| a | 12 <- 24 | 26.1 / 8.0 | 4.8 / 0.0 | 50.7 / 16.4 |
| jpp | 24 <- 20 | 41.4 / 18.0 | 42.8 / 20.2 | 36.7 / 14.0 |
| jpp | 24 <- 28 | 41.4 / 18.0 | 36.7 / 14.6 | 34.0 / 13.4 |
| jpp | 20 <- 24 | 36.7 / 14.0 | 31.1 / 11.4 | 41.4 / 18.0 |
| jpp | 12 <- 24 | 27.5 / 11.2 | 12.8 / 3.5 | 41.4 / 18.0 |
