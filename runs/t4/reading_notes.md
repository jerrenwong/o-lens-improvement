# t4 reading notes (non-blind)

Batch `t4`: runs/x1/reading/t4_open.md (lists), t4_blind.md / t4_key.json. 30 fixed items, layers 20 / 24 / 28 and best.
Lenses: A-side form none; A-side form tokens; Task 1 A-lens recipe; J-side next_same with J++ free, J++ prox 100, J++ prox 100 + tokens form; J-side ridge start; released J++.
The reader saw the lens names, so this is not a blind reading.

## What the lists show
- **The A-side (asked) lenses read out content words.** All three forms give almost the same full-filter lists, for example
  "drowning, water, underwater, breath..." for *underwater* and "night, day, sun..." for *stars-opposite*.
  The forms differ mainly in the **unfiltered** list.
- **The full-distribution A-lens (form none) puts the junk token "**" first in the unfiltered list.**
  This happens at the best layer on 27 of 30 items; the other nine slots stay the content words.
  This is the whole of its unfiltered top-1 collapse (3% unfiltered vs 34% under f4).
  - With the tokens form, and with the Task 1 recipe, the unfiltered and full-filter lists are the same lists.
- **The J-side fits on next_same are next-token predictors.**
  - Free, prox and ridge-start lenses all list sentence starters and function words ("The, She, It, But, Her, When...") on the association items, where the model's own next token is "\n / The / She".
  - The concept ranks in the hundreds to thousands.
  - The released J++ on the same items lists concept-like words ("pressure, PTSD, underwater, oxygen...", "memories, forgotten, old").
- **Where the next token is the answer, the J-side fits keep it.**
  - Multihop items such as "opposite of when stars are visible" give "daytime, daylight, night" (rank 3-6), close to J++.
  - The prox lens keeps more of J++'s vocabulary there, including the Chinese 白天 / 昼, than the free lens, which also shows fragments ("m, H, A, L").
- **The tokens form on the J-side removes "\n", "\"" and "," from the unfiltered list.** It does not change which words lead, which are still function words.

## Off-benchmark agreement (pool validation rows, fit logs; target top-1 word in the lens's top 10 word tokens, mean over layers)
See runs/t4/results.md. For example, next_same with the J++ start: 0.14 at the start, 0.73-0.89 after the free fit (layers 8-24), 0.60-0.67 with prox 100.
The fits succeed at the job they are trained for (next-token prediction). That job is not the benchmark's.
