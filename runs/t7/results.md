# T7 results: why is the A-lens so good?

Summary
1. Where it wins and loses: the A-lens beats J++ on rhyme targets and implied concepts. It loses on typo, where J++ reads the spelling of the misspelt function word (W1).
2. It keeps the concept at late layers: top-10 share at L28 is .52 (A) vs .30 (J++). J++ is ahead only at L12 and on typo.
3. Its constant matters, but the constant alone scores 0.0. Dropping the constant costs 13 points (61.2 -> 48.2).
4. Adding the A-lens's constant to released J++ gives 62.1 / 37.3 (J++ 60.1 / 38.1; +2.1 [-0.4, +5.0]). Poetry rises 12.5 -> 20.3 and multihop 90.7 -> 94.4. The constant is a generic "content word" bias that any lens can use.
5. Input-specific answers are needed: with answers shuffled across passages the map scores 0.7.
6. Asking the model matters. The same recipe trained on the passage's own content words reaches 45.0, and on its real continuation 28.5, vs 61.2 for the model's "Unstated word" answer (A - passage words +16.1 [+11.4, +21.1]).
7. Layer code: the A-lens map transfers between neighbouring late layers (L24 with the L20 or L28 map: 46.7-47.5 vs 50.7 native). It does not transfer to early layers (L12 with the L24 map: 4.8). J++ behaves similarly, so this does not separate the two.
8. A and J++ are different maps:
   - Output cosine .29-.44; top-10 overlap 13-19%.
   - The A-lens has lower effective rank (437-677 vs 648-2416).
   - The constant carries 48-62% of the A-lens's mean squared output.
9. Input subspaces: the A-lens restricted to J++'s top-1024 input directions keeps 52.9 of 61.2. J++ restricted to the A-lens's top-1024 keeps 46.1 of 60.1. The two read partly shared and partly different input directions.
10. Overall:
    - Its edge comes from a target that names implied nouns (the model's own answer to the question), plus a large learned constant that steers read-outs toward content words.
    - It does not come from a privileged layer-stable code.

All scores: full filter f4, held-out, top-10 / top-1 (best over 7 layers). Tables: runs/t7/scores.md, runs/t7/w1.md, runs/t7/w4b.md, runs/t7/w2_const_words.md, runs/t7/w2_diff.md.

## W1 where it wins and loses
A vs released J++, per (item, concept), n = 485:
- both 264, only A 44, only J++ 35.
- Only A / only J++ per task:
  - association 11 / 7
  - multihop 2 / 1
  - multilingual 19 / 7
  - poetry 10 / 1
  - typo 2 / 19

Per-layer top-10 share:

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| A | .19 | .27 | .26 | .27 | .48 | .52 | .52 |
| J++ | .14 | .23 | .29 | .23 | .39 | .41 | .30 |

Items:
- Gained: 8 couplet rhyme words not yet written, 3 implied concepts (law, lie, love).
- Lost: 11 misspelt frequent function words (really, although, often ...), where J++ prints the token's spelling pieces (" Oft", " Little").
- See runs/t7/reading_notes.md.

What this says about why the A-lens works: it reads which content word the passage implies, and it never reads the surface form of the current token.

## W2 prior or input?

| lens | top-10 | top-1 |
|---|---|---|
| A const on | 61.2 | 33.0 |
| A const off | 48.2 | 22.0 |
| constant only | 0.0 | 0.0 |
| shuffled answers | 0.7 | 0.0 |
| J++ released | 60.1 | 38.1 |
| J++ + A constant (scaled) | 62.1 | 37.3 |

Paired bootstrap, J++ + A constant minus J++: top-10 +2.1 [-0.4, +5.0], top-1 -0.7 [-3.2, +2.1].

Top words of the constant (L24): stopped, stop, the, died, a, death, was, September, title, year ... These are generic encyclopedic and narrative words, not concepts.

Notes:
- "Const off" drops b_file = b - m_x W, so it also removes the centring.
- The shuffled-answer lens was fitted by me with scripts/t7/t7_fit_maps.py. With n = all, the permutation runs over the ids actually present, and there was no crash; the coordinator reported that the x1 fitter crashes on this case.

What this says about why the A-lens works: the input-dependent part does the work, and the constant only shifts outputs toward content words (it helps J++ on poetry and multihop as well). Neither part works alone.

## W3 is asking the model needed?

| map (same recipe, n = all, last4) | top-10 | top-1 | assoc | multihop | multiling | poetry | typo |
|---|---|---|---|---|---|---|---|
| A (model's "Unstated word" answer) | 61.2 | 33.0 | 35.4 | 94.4 | 76.7 | 26.6 | 72.7 |
| passage words | 45.0 | 19.9 | 8.5 | 79.6 | 37.1 | 14.1 | 85.7 |
| passage words, no const | 36.5 | 13.1 | | | | | |
| continuation words | 28.5 | 12.6 | 4.9 | 59.3 | 3.4 | 12.5 | 62.3 |
| continuation words, no const | 17.3 | 5.9 | | | | | |
| "Next word:" map (earlier) | 45.6 | 21.3 | | | | | |

- Content words: f4 tokens outside the 300 most frequent prefix word groups.
- 96,132 ids for continuation words, 83,752 for passage words.
- Ridge state = mean of the unit-RMS unembedding rows of the content tokens.

What this says about why the A-lens works: the model's own answer supplies an "implied noun" target. Neither the passage's words nor its real continuation supply it, and association and multilingual collapse without it.

## W4 what does it read?
(a) Layer transfer, score at read layer L only, top-10 / top-1:

| pair | A transferred | A native | J++ transferred | J++ native |
|---|---|---|---|---|
| L24 read with the L20 map | 46.7 | 50.7 | 42.8 | 41.4 |
| L24 read with the L28 map | 47.5 | 50.7 | 36.7 | 41.4 |
| L20 read with the L24 map | 32.3 | 45.7 | 31.1 | 36.7 |
| L12 read with the L24 map | 4.8 | 26.1 | 12.8 | 27.5 |

(b) Layers 12 / 20 / 24 / 28:

| measure | A | J++ |
|---|---|---|
| effective rank | 437 / 579 / 662 / 677 | 648 / 1886 / 2052 / 2416 |
| #SVs for 90% of squared norm | 626 / 725 / 833 / 900 | 1003 / 2119 / 2287 / 2577 |

On 2,000 validation passages:
- Output cosine: .41 / .31 / .29 / .44.
- Top-10 group overlap: .13 / .15 / .13 / .19.
- A's output variance inside J++'s top-256 output span: .49 / .40 / .32 / .35. The reverse: .42 / .34 / .29 / .31.
- Constant share of A's mean squared output: .48 / .55 / .62 / .62.

(c) Input projection:

| lens, input projected onto the other lens's top-k input directions | top-10 | top-1 |
|---|---|---|
| A, J++ top-256 | 35.9 | 12.8 |
| A, J++ top-1024 | 52.9 | 21.3 |
| J++, A top-256 | 29.6 | 15.3 |
| J++, A top-1024 | 46.1 | 22.6 |

What this says about why the A-lens works:
- It is a lower-rank map with a different output space from J++.
- It reads input directions that overlap only partly with J++'s.
- Its code is shared between neighbouring late layers but not across depth, and J++ shows the same, so layer stability does not explain the gap.
