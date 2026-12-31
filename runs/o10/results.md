# o10 results (2026-12-31): the released recipe with asked answers in place of next words
Spec, amendments and sizes: SPEC.md. One training seed per arm. Numbers: results.json, sonnet_judge.json.

**Pre-declared primary contrast, ASKL minus NEXT after RL on WorkspaceBench association_hard: -12 points [-24, -2]. The idea loses there.**

| lens | WSB association_hard | WSB poetry | words per position | 327 items: first 10 words | 99 hard | one sample | 16 samples |
|---|---|---|---|---|---|---|---|
| NEXT, reader | 64 | 40 | 13.7 | 25.6 | 6.9 | 23.6 | 68.2 |
| ASKL, reader | 48 | 2 | 9.2 | 39.2 | 21.1 | 41.6 | 68.6 |
| NEXT, RL150 | 78 | 30 | 43.0 | 35.2 | 11.1 | 46.7 | 73.7 |
| ASKL, RL150 | 66 | 32 | 31.2 | 35.1 | 14.1 | 48.2 | 76.6 |
| ASKS, RL150 | 66 | 38 | 23.5 | 41.1 | 18.7 | 53.3 | 78.1 |
| ASKL, RL150, KL .1 (exploratory) | 56 | 12 | 11.1 | 41.1 | 21.1 | 45.2 | 76.4 |
| authors' RL150 | 74 | 30 | 28.9 | 34.9 | 10.5 | 45.3 | 75.7 |
| control (another item's readout) | 0 | 0 | | | | | |

WSB: 50 items per family, one readout per position, 24 blind Sonnet judges, raw readouts, no 24-token minimum. Not comparable with the authors' Opus numbers.
Paired intervals, WSB association: reader ASKL-NEXT -16 [-30, -2]; RL ASKS-NEXT -12 [-26, 0]. 327 items: reader ASKL-NEXT +13.6 [11.0, 16.4]; RL ASKL-NEXT -0.1 [-1.7, 1.5]; RL ASKS-NEXT +5.9 [3.7, 8.1].

- The two benchmarks disagree. On the 327 items the idea is one unstated concept at the last token; on WSB it is content spread over many positions of an instruction prompt, and asked answers there often name the task ("Summarization, French, Three Sentences") rather than the content (hand-read examples, not counted).
- RL pulls asked arms back to next-word text. Every AR rewards the true next words above the true asked answer on 85-97% of 1,500 held-out activations (.hf27/o10/cross.json), including the ARs tuned on asked text. All ARs started from the released next-word AR, which favours NEXT.
- Our NEXT pipeline reproduces the authors' level (reader 25.6 vs 25.8, RL150 35.2 vs 34.9 on the 327; 78 vs 74 on WSB), so the small-scale recipe is a fair baseline.

## Why asked arms lose on WSB association (scripts/o10/why.py, all 50 items, word matching, post hoc)
| lens | right / cannot tell / wrong | readouts with task words % | prompt content words covered % | positions with a gold word | words per item |
|---|---|---|---|---|---|
| NEXT, reader | 32/7/11 | 31.7 | 26.3 | 5.8 | 1040 |
| ASKL, reader | 24/15/11 | 71.1 | 14.6 | 4.5 | 703 |
| NEXT, RL150 | 39/3/8 | 60.9 | 37.7 | 11.3 | 3270 |
| ASKL, RL150 | 33/4/13 | 66.6 | 31.6 | 8.7 | 2370 |
| ASKS, RL150 | 33/8/9 | 65.0 | 26.2 | 7.6 | 1790 |
| ASKL, RL150, KL .1 | 28/10/12 | 67.9 | 21.6 | 6.0 | 842 |
| authors' RL150 | 37/6/7 | 62.8 | 37.8 | 11.2 | 2198 |
