# st2_27b, part 3: a size-matched control, Qwen3.6-27B. Rules fixed before the run

Written 2026-12-24, after parts 1 and 2 and before any direction was removed on these pairs. Question: do correct answers drop because the needed bridge's direction is removed, or because that much of h is changed? In part 2 no control removed as much as J++ OWN.

## Units
The 250 lowest-id pairs (tp3-0659 to tp3-0961) of the 346 strict 3-shot pairs not used in parts 1 and 2: 500 prompts, 250 subjects. **All ask for a first letter:** 144 city-continent, 39 mountain, 22 city-river, 22 US city-river, 13 island, 10 lake pairs. Read once. Nothing is tuned.

## Arms
P_span, blocks 32, 40, 48 and 56 together, directions, matcher and 6 greedy tokens as in parts 1 and 2.
- **OWN**: h <- h - (h . d) d, d the J++ direction of the needed bridge. **OTHER**: the same with the pair's other bridge, for reference.
- **MATCHED-WORD**: h <- h - sign(h . w) |h . d| w at every edited token and layer, generated tokens included; w = the J++ direction of an unrelated noun (word rule of part 2), d = the OWN direction. The vector subtracted is exactly as long as the one the OWN projection would remove from the same h.
- **MATCHED-RANDOM**: the same with w = a random unit direction per prompt and layer, seed 0.
- **Overshoot is accepted:** where |h . w| < |h . d|, the component along w changes sign instead of going to 0. How often this happens is reported.
- |h . d| is read in the matched run itself. There the needed bridge's direction is still present at the earlier edited layers, so from layer 40 on the length can differ from that in the OWN run. Both are reported.

## Contrasts
KEEP, 95% cluster bootstrap over subjects (2,000, seed 0), no correction. **Confirmatory:** MATCHED-WORD - OWN and MATCHED-RANDOM - OWN, pooled. OTHER - OWN is for reference.

## Checks
Code check of all arms on the 10 pairs used for that before. On the units without a lens direction: KEEP unablated about 100%, a zero direction leaves the generations identical. In the run: length subtracted / |h . d| = 1 in the matched arms; share of |h|^2 removed per arm and layer (edited prompt tokens; generated tokens apart).
