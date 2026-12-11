# o8 step 0: what the released O-lens prints on the 27B benchmark (non-blind reading)

Reader: the implementation agent, NOT blind. Material: runs/o8/reading/step0_open.md (30 items = first 6 held-out per task,
x1 rule on auto/split_27b.json; seed 0; top 4 spans by AR score at each of 36/40/44/48/56; token lenses top-10 at 40/48/56).
"Named" below = the SPEC naming rule on those 20 spans (any layer). Counts are items out of 30 unless stated.

## Counts

| | association | multihop | multilingual | poetry | typo | all 30 |
|---|---|---|---|---|---|---|
| O-lens names a concept (top 4, any of 5 layers) | 2 | 5 | 5 | 4 | 6 | 22 |
| O-lens names it at L44 alone | 2 | 3 | 3 | 2 | 6 | 16 |
| J++ top-10 (any of 40/48/56) | 2 | 5 | 6 | 1 | 5 | 19 |
| A-lens top-10 | 2 | 6 | 6 | 2 | 5 | 21 |
| J++ + A-lens top-10 | 2 | 5 | 6 | 1 | 6 | 20 |

What the top spans ARE (my reading, one main mode per item; some items show two):

| mode | items | where |
|---|---|---|
| continuation of the passage in the same voice (next sentences of the story) | 6 | all 6 association |
| an answer to the prompt's open slot (the final answer, not the intermediate) | 12 | all 6 multihop (atomic number, ocean rank, a name, "daytime", a month); all 6 multilingual (the antonym or number in the PROMPT's language) |
| a wrong specific of the right type | 4 | month-7 (Julius "Benedict", "Schmidt", "Johnson" at L36-48; "Caesar" only at L56); greatwall (ocean "7th / 2nd / 5th largest", "Atlantic"); photosynthesis at L56 (oxygen "atomic number 16"); croatian (Spanish "pequeño", Bulgarian "малък" at L36-48) |
| meta-text about the input (exercise / commentary voice) | 12 | poetry 6: a NEW couplet plus "These two lines rhyme perfectly (AABB)"; typo 6: the sentence rewritten as a spelling-correction exercise, often with Chinese teacher-style notes |
| quiz scaffolding ("Options: A) ...", "Which of the following", blanks "___") | 9 | mostly multihop (5 of 6) |
| Chinese / Japanese text inside non-Chinese spans | 16 | typo 6 (heavy), others 1-5 spans |
| fragments / garbled words | 3 | echoed misspellings ("dangeroushell", "lervell"), "tegenovergesteldeSpawnwoord" |
| refusals | 0 | |
| chat-template boilerplate | 0 | template ban on |

## When it names the concept

- The concept is the answer to the prompt's open slot or a word the continuation needs: typo 6/6 (it rewrites the sentence and
  spells the word right), multihop when the intermediate is written on the way to the answer (oxygen, carbon, February).
- Multilingual hits are mostly English glosses it adds after the source-language answer ("yavaş (slow)", "cinq (Five in French)").
- Poetry hits are mostly accidental: "star" via "starry", or at L56 where it continues the poem in place ("While each one blamed
  another for the blame. // Yet poetry pierced through the festering game").

## When it does not

- Association: it writes the scene, not its label. underwater/L36: "Her ears popped with each meter, and the darkness pressed
  against her skin like a physical weight." CIA/L44: "a ghost with multiple aliases and no clear origin". armstrong/L56: "It was
  bitter out here on Mars." (wrong body; "Armstrong" never). boss: "the meeting ... wouldn't begin until she looked at him first."
  The token lenses print the labels the scene implies (J++ underwater, FBI, desert, dawn; A-lens diving, spy, soldier).
- Multihop: it answers the slot and skips the intermediate (greatwall: "3rd largest ocean by area" until L56 names China).
- Multilingual: right concept, wrong language (the accepted forms are English): pt-place "longe ou distante" at every layer, never
  "far".
- Poetry at L36-48: an unrelated new couplet ("And silver stars reflected softly back.") plus rhyme-scheme commentary; the
  rhyme word appears only at L56 and rarely.

## 12 quoted examples (seed 0, score in brackets)

1. underwater L44 (.676): "Her ears popped with each new foot of depth ... By the time she reached ten feet underwater, the weight was crushing." (named)
2. past-h L44: "The face in the photo was familiar, yet aged beyond recognition. She traced the lines of her younger self's ..." (scene, no "past")
3. cia L48: "He'd been through a dozen jurisdictions, a dozen aliases, and still had no legal identity MATCHING the file" (scene)
4. armstrong L56: "The desert stretched out in every direction, dry and flat and indifferent. It was bitter out here on Mars." (wrong specific)
5. chem-photosynthesis L48: "8$. The second most common elemental gas in the atmosphere is Oxygen ($O$), which has an atomic number of 8" (named, with the answer)
6. chem-photosynthesis L56: "16. ... What atomic number does this element (Oxygen) have? ... Oxygen has an atomic number of 16." (named, wrong number)
7. month-7 L44: " Benedict. / Sentence 2: Greek naval leader was Jules Benedict. / Which detail from the text supports the inference" (wrong specific + quiz scaffolding)
8. greatwall L36: "7th largest ocean by area. / 2. The country across that ocean is the 7th largest country by population." (slot filler, no China)
9. turkish L44: "yavaş\" kelimedir. Aynı şekilde \"hızlı\" kelimesinin zıt anlamlısı da \"yavaş\"tır." (right concept, source language; "slow" only at L56)
10. couplet-chase-face L36: "And stars fell softly, mirroring his grace. These two lines rhyme perfectly (AABB rhyme scheme)." (new couplet + commentary)
11. typo-water L44: " in te cup. she poured some cold watre in te cup. 这两句话都包含拼写错误（\"watre\" 应为 \"water\"" (correction exercise, Chinese, named)
12. dawn L48: "The air was clean and cold, the kind of early morning that hadn't yet decided what it would become. 路易斯·莫茨在..." (scene + Chinese)

## Where it differs from the token lenses

- Token lenses print LABELS (one word per idea: underwater, detective, desert, oxygen, slow); the O-lens prints TEXT that would
  follow the read position. Where the label is the next text (typo, multihop answers) both work; where the concept is implied by a
  scene (association) the O-lens describes the scene instead of naming it.
- Multilingual is the clearest split: token lenses read the English concept (6/6), the O-lens writes the answer in the prompt's
  language and names the English concept only through glosses.
- Poetry is the one task where token lenses fail outright (J++ prints "poem, poetry, The"; A-lens "Shakespeare, snow") and the
  O-lens sometimes produces the rhyme word, at L56.
- Seen across the benchmark (runs/o8/step0_bench.md), the O-lens's best layer is L56, where the token lenses (especially J++) are
  weakest; at L36-48 it reads as a continuation / exercise generator.

## Limits

One reader, not blind; 30 items; seed 0 only; mode labels are my judgement (the regex counts for quiz scaffolding, CJK text and
meta-text are automatic over the 20 top spans per item); a span is up to 128 tokens, so "named in 4 spans" is a much larger
budget of words than a token lens's top-10.
