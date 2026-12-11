# Task 4 results: probability targets (d x d map, loss on the final token distribution)

## Summary (held-out pooled, top-10, full filter f4 unless said)
1. **A-lens side, simple version (full answer distribution, T = 1):**
   - 59.2 vs 61.2 for Task 1's top-10 recipe (-2.0 [-3.4, -0.7]); +5.9 over its ridge start.
   - At n = 1,024 it overfits: 25.6 vs 32.5.
2. **The simple A-lens loses its unfiltered top-1:**
   - 3.3% with no read-time filter and under f1, vs 33.8% under f4.
   - Its first unfiltered guess is "**" on 27 of 30 reading items.
   - Top-10 holds (58.2 unfiltered).
3. **Any fit-time token filter fixes this.**
   - The forms tokens / words / top10 score the same under none / f1 / f4: 60.6 / 60.6 / 60.8 top-10, about 33-34 top-1.
   - Junk in the unfiltered top 10 falls from 14% to 0%.
   - These forms equal the Task 1 recipe, which already reads 60.8 with no filter. Merging word forms adds nothing.
4. **J-lens side, next_same from J++:** every fit falls far below J++ (60.1).
   - free 33.0
   - prox λ = 100: 39.3
   - prox λ = 1: 33.2
   - ridge start: 25.0 (still +4.8 over the tuned lens's 20.2)
5. **next_33 (n = 16,384):**
   - J++ free 33.0, J++ prox 32.8 (prox barely ties the map at this n), ridge start 14.5.
   - Task 1's top-10 next_33 recipe: 12.1.
6. **On the pool's validation rows the J-side fits do their own job well:** the target's top-1 word is in the top 10 for 0.73-0.89 of rows vs 0.14 for J++.
   - The reading dump shows they become next-token predictors: "The, She, It, But..." on association items.
7. **Fit-time filtering on the J-side:**
   - Under f4 it changes little: prox next_same 39.3 / 39.0 / 39.1 / 38.0; next_33 32.8 / 33.8 / 33.8 / 28.7.
   - It closes the no-filter gap: next_same prox none 33.8 -> tokens 38.4 unfiltered; next_33 24.8 -> 32.1.
8. **Temperature, A-lens side:** flat from T = 0.25 to 2. T = 4 hurts (-4.4 none, -3.7 tokens); top-1 targets -1.4 to -2.3.
9. **Temperature, J-lens side:** flatter targets help.
   - next_same prox T = 4: 46.9 (none), 50.4 (tokens); +7.6 / +11.3 over T = 1.
   - next_33 T = 4: 46.3 / 48.2; +13.5 / +14.4. Sharp or one-hot targets hurt next_33 by about 9-11.
   - Even the best J-side fit (50.4) stays about 10 below J++.
10. **Expectations from the plan:**
    - (i) hurts the J-lens side even when held near J++: as expected, and the penalty only softens it.
    - (ii) fit-time filtering closes the no-filter gap on the A-lens side completely: as expected.
    - (iii) small on the A-lens side, but **not** small on the J-lens side: flatter targets recover 8-15 points there.
