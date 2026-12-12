# o8 step 2 reading notes (non-blind): top span per AR, 30 items, L44 and L56, pool seed 0

- 60 cells. Top span equal to the released AR's: CONTROL 10, READPOS 9, ASKED 15, WORDS 6. All four arms agree in only 2.
- ASKED and CONTROL pick the same span in 21/60 cells: the fine-tunes move together, away from the released AR's picks.
- Mean index of the chosen span is about 7 for every arm. I found no position artefact.
- In the association items the picked spans are all plausible continuations of the scene (diving pressure, old photograph, cold morning).
- The arms differ mainly in which of several near-equivalent continuations they pick, not in kind.
- ASKED does not visibly prefer spans that name the hidden concept ("underwater", "past", "dawn", "boss").
- The released AR and the arms tie on whether the concept word appears at all.
- At L56 several items have mixed Chinese/English spans. Every AR sometimes picks them (e.g. dawn: CONTROL and ASKED pick a Chinese gloss).
- The WORDS AR more often picks spans that repeat the prompt's own content words, as expected from its training text.
- READPOS and CONTROL often pick the identical span at L44.
- Word-lens tops (E3) show the training target more clearly than span selection does:
  - released: names
  - CONTROL: discourse adverbs
  - READPOS: editing verbs (rewrite, summarize)
  - ASKED: abstract states (exhaustion, urgency)
  - WORDS: content words of the scene (breath, drown)
- So the AR does take on its target's vocabulary, but among the reader's 16 samples this barely changes the ranking, because the samples are all of one kind.
