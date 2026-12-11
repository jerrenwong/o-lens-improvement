# T7 reading notes

## t7w1 (24 items: 12 gained by the A-lens, 12 lost; runs/t7/reading/t7w1_open.md)

What the items are:

| kind | n | task | answer type | in prompt? | prompt |
|---|---|---|---|---|---|
| gained | 8 | poetry | rhyme word that comes next (race, game, car, dead, space, fly, down, day) | no | short couplet that stops before the rhyme |
| gained | 3 | association | implied concept (law, lie, love) | no | one long scene sentence |
| gained | 1 | typo | misspelt content word (study) | misspelt | short |
| lost | 11 | typo | frequent function or adverb word (really, although, often, little, within, since, already, against, always, because, another) | misspelt, last token | short |
| lost | 1 | association | genre label (noir) | no | long scene |

What the lenses print:

- **A-lens** (both versions): every list is scene or topic content words.
  - Couplet "faster pace": running, race, speed, marathon.
  - "Poured himself a litle": drink, whiskey, wine.
  - "Visit very offten": home, house, visit.
  - On the gained items the answer is one of the scene words, often an object implied but not written.
  - On the lost typo items it names the scene, not the misspelt word. Fragments and orthography never appear.
- **J++**:
  - Mid and late layers print sub-word or surface pieces of the last token: " Ott", " Oft", "RE", " Little", "AT/Atlas/Valk" junk at L24.
  - It also prints continuation words: while, because, until.
  - This is how it wins typo: it reads the token's spelling. Example: " Little" is its top-1 at L24 for "litle".
  - On couplets and association it prints connectives and pronouns (The, while, with, She), so the content word ranks 100-1000+.
- **noir**:
  - Our J++ experts prints "detective, 黑色, noir".
  - The A-lens prints the scene's objects (cigarette, smoking, trouble) instead of the genre word.
  - So for this item the A-lens names objects in the scene, not its category.

Reading: the A-lens is a "what is this passage about / which content word is implied" read-out. It is good wherever the answer is an unwritten content word (rhyme targets, implied concepts). It is blind to the identity of the current token when that token is a frequent function word.

## t7w3 (30 fixed items; A-lens vs the two no-question maps; runs/t7/reading/t7w3_open.md)

- **Passage-words map**:
  - Prints words that are written in the passage, near its end: "deep, head, feet, breath, eyes"; "until, closed, waited, chair".
  - It also prints contraction stubs: didn, wasn.
  - On multihop it gives the category words (element, atomic, atom, number), not the answer.
- **Continuation-words map**:
  - Prints loose story words and fragments: way, heard, again, until; "ab, ita, ley, ico".
  - Its readings are rarely the concept.
- **A-lens**:
  - Prints the unwritten object or entity: oxygen and carbon (rank 1), underwater, breath, photograph, memory, day/night.
  - Its lists are nouns that are not in the prompt.
  - On the items where all three fail (armstrong, cia, boss) it prints generic scene nouns (money, ghost, office, phone).
- Reading: the model's answer to "Unstated word:" supplies the "implied noun" target. Neither the passage's own words nor its real continuation supply it.
