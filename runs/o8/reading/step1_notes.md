# o8 step 1 reading notes (non-blind; 30 items, seed 0; files step1_open.md / step1_blind.md / step1_key.json)

Rules shown: S1 AR, S3 content, S4 support J++ + A-lens (best S4), S5 fusion A-lens (best S5). Counts are at L56, where all four are defined.
- S3 is inert: its top span equals S1's on every item and layer, because almost every span has >= 2 novel content words (74 of 78,480 fail).
- S4's top span differs from S1's on 29/30 items, S5's on 16/30. Fusion keeps the AR choice whenever the AR margin is large.
- Top span names a concept: S1 14/30, S5 17/30, S4 18/30. Same direction as PART B, small n.
- S4 picks spans with fewer content words (368 vs 397 distinct in total), so the gain is not from longer spans. This matches S2 losing.
- What changes: S4 prefers spans that state the target word in plain form, e.g. underwater: "living underwater" (S4) vs "water pressure" (S1); dawn: "flattened by dawn" vs "the sun was already up".
- AR prefers scene-faithful paraphrase that stays close to the prompt's wording. S4 prefers spans with the lens's vocabulary (concept nouns), sometimes at the cost of fluency.
- Multihop: all rules usually pick a span that already says the bridge (oxygen, carbon). Spans differ only in format (quiz, list, mixed Chinese).
- Failure cases are shared: where every span stays in the scene (boss, cia), no rule finds the concept. Selection cannot add a word that no span contains.
- S4 can also follow lens noise. In armstrong (L56) all spans say "Mars/desert"; S4 picks one with more proper nouns, which is no closer to the concept.
- Code-switching spans (Chinese commentary after the English text) come up about equally under all rules (6-7/30 top spans). Neither AR nor support avoids them.
- L44 (no token lens): S1 and S3 only, identical; on these items AR's top span at L44 is often closer to the scene than at L56.
- Net reading: support re-ranks toward spans that name a concept word explicitly, which is what M1 rewards. It does not create new concepts: the oracle ceiling is set by sampling.
