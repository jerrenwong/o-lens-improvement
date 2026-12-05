# Why P1 does not help where A4 does: failure read (2026-12-05)

Read-only. No judge, no API, no new fit. Arms: J++ (`jpp`, 5 judgings), A4 (`jpp_A4`, 4), P1 (`jpp_P1`, 3). Judge Luna, L24-56.
Scripts: `scripts/w27p/fr_*.py`. Scratch: `.hf27/w27p/fr/`, counterfactual readouts `.hf27/w27p/cf/` (never judged).

## Summary
1. Supported: H1 "how much" sets displacement. A4's added term has rms 0.22 (median) vs P1's fixed 0.5; at swapped weights the kept share swaps (P1@A4w keeps 0.78, A4@P1w 0.59).
2. Not supported: displacement of the bridge. Bridge survives in 97-98% of J++ bridge cells under both arms; P1 has MORE bridge cells (15.4 vs 14.3). In 8/8 P1 multihop losses read, the bridge is in P1's top-10s and digest.
3. Third explanation (supported): "what is added" differs. P1's direction adds rival countries (11.5 rival cells/item vs 9.5 for A4; bridge > best rival 0.80 vs 0.85). At equal weight A4's direction still wins (A4@P1w 0.865 vs P1@A4w 0.825). P1 losses are judge outcomes: decoy 9, cannot tell 9, unverified 5 of 24 verdicts.
4. Introspection gap is mostly a broken judging: `jpp_P1_L5` left 61/124 headline items unsummarized (433 digest parts failed). Without it P1 = 0.262 vs A4 0.264.
5. Unknown: H2. Files show a larger train-val gap for P1 but losses are not comparable across targets. Judge noise is also large (byte-identical J++: 0.275-0.366). A4 - P1 on multihop (0.065) is about 2 standard errors.

## 1. Verification
- Loader: `results.json` rows, not `excluded_from_rate`, `pass` in {True, False}. Family value = mean over judgings.
- Reproduced (mean over judgings) J++ / A4 / P1: multihop 0.3155 / 0.3609 / 0.2958; introspection 0.2452 / 0.2641 / 0.2329; wrong_int 0.028 / 0.050 / 0.0533; msdm 0.0204 / 0.0204 / 0.000; poetry 0.036 / 0.035 / 0.020. All match within 0.001.
- Re-decoded J++/A4/P1 on the pod vs the stored readouts (multihop + introspection, 51,300 cells per arm): identical lists 99.98%+, same token set 99.99%+ (`fr_h1_stats.py` check).

## 2. Per-item verdicts
Majority pass = share of judgings passing > 0.5. A4 has 4 judgings, so 2/4 counts as a fail (ties listed).

| family | n | maj pass J++/A4/P1 | share>=0.5 J++/A4/P1 | A4 ties | stable J++/A4/P1 (all judgings) | stable, first 3 judgings |
|---|---|---|---|---|---|---|
| model_multihop | 142 | 43 / 39 / 39 | 43 / 64 / 39 | 25 | 72 / 82 / 99 | 90 / 87 / 99 |
| introspection | 124 | 33 / 29 / 30 | 33 / 39 / 35 | 10 | 90 / 89 / 106 | 98 / 97 / (50*) |
| wrong_intermediate | 50 | 1 / 2 / 3 | 1 / 3 / 3 | 1 | 48 / 49 / 45 | 49 / 49 / 45 |
| msdm | 49 | 1 / 1 / 0 | 1 / 1 / 0 | 0 | 49 / 49 / 49 | 49 / 49 / 49 |
| poetry | 50 | 1 / 1 / 0 | 1 / 2 / 0 | 1 | 44 / 46 / 47 | 46 / 46 / 47 |

\* P1's first introspection judging decided only 63 items.
- Fewer judgings look more stable, so compare stability at the first 3 judgings.
- SD of family value over judgings, multihop: J++ 0.044, A4 0.027, P1 0.024. Introspection: J++ 0.022, A4 0.015, P1 0.052.
- A4's multihop gain lives in the ties: by strict majority A4 = P1 = 39 < J++ 43.

Cross-tabs (majority pass, + pass / - fail):

| family | J++ x A4 (++ / +- / -+ / --) | J++ x P1 | A4 x P1 |
|---|---|---|---|
| model_multihop | 30 / 13 / 9 / 90 | 28 / 15 / 11 / 88 | 25 / 14 / 14 / 89 |
| introspection | 22 / 11 / 7 / 84 | 20 / 13 / 10 / 81 | 17 / 12 / 13 / 82 |
| wrong_intermediate | 1 / 0 / 1 / 48 | 1 / 0 / 2 / 47 | 2 / 0 / 1 / 47 |
| msdm | 1 / 0 / 0 / 48 | 0 / 1 / 0 / 48 | 0 / 1 / 0 / 48 |
| poetry | 0 / 1 / 1 / 48 | 0 / 1 / 0 / 49 | 0 / 1 / 0 / 49 |

Digest health: P1's first judging failed often (`n_parts_unsummarized`):
- multihop: 108 failed parts vs 48-60 in the other A4/P1 judgings and 14-60 for J++.
- introspection: 433 failed parts and 61 items unsummarized, vs 3-46 failed parts elsewhere.
- A1 (one judging) shows the same failure: 472 failed parts on introspection.
- Source: `.hf27/w27p/fr/digest_health.json`.

## 3. Real outputs
Full dump with digests and cells: `.hf27/w27p/fr/examples.md`. Verdicts below come from the first judging of each arm. Readout cells are listed per item there.

### model_multihop: A4 majority pass, P1 fail (the 8 with the largest share gap)
| item | gold | share J++/A4/P1 | P1 verdicts (3 judgings) | bridge cells A4/P1 | rival cells A4/P1 | what is seen |
|---|---|---|---|---|---|---|
| r12iv0325 | Australia | .40/.75/.00 | decoy, unverified, decoy | 11/13 | 15/17 | P1 picks Canada from a `country · Canada · land · ...` line; P1 pushes Canada/USA higher at L40 |
| r12iv1205 | Jordan | .00/.75/.00 | cannot, decoy, decoy | 14/13 | 11/8 | Lists near identical at L48/56 (Jordan rank 0-1 in all arms); J++ fails too |
| r14iv3058 | United States | 1.0/.75/.00 | cannot x3 | 18/20 | 0/0 | P1 digest has no clean `USA · US · .US` line; US only inside generic `country · Canada ...` lines |
| r15iv0931 | Nigeria | .60/.75/.00 | cannot x3 | 25/26 | 17/16 | P1 L56 adds Mali, Cameroon to the Nigeria lists |
| r15iv1792 | Germany | .60/.75/.00 | unverified, cannot, unverified | 18/21 | 7/11 | P1 picks Germany, quote `德国` fails the form gate; P1 L56 p46 leads with `波兰 · Belarus` |
| r16iv1312 | Iran | .40/.75/.00 | decoy x3 | 12/12 | 9/11 | P1 picks Germany from a junk line `柏林 · Assistant · 德国 · Bounty ...` (52-line digest) |
| r16iv1704 | France | .20/.75/.00 | unverified, cannot, unverified | 15/22 | 16/18 | P1 picks France, quote `French` fails the gate; P1 L48 p50 adds Germany/Italy/Japan/USA |
| r14iv1612 | Poland | .40/1.0/.33 | bridge, decoy, decoy | 13/14 | 8/11 | P1 adds Romania to the L56 Poland list |

### model_multihop: P1 majority pass, A4 fail (8)
| item | gold | share J++/A4/P1 | A4 verdicts | bridge cells A4/P1 | rival cells A4/P1 |
|---|---|---|---|---|---|
| r16iv2781 | United States | .20/.00/1.0 | cannot, unv, decoy, cannot | 18/17 | 14/16 |
| r12iv0655 | Brazil | .20/.25/1.0 | bridge, cannot x3 | 14/14 | 7/9 |
| r12iv2201 | China | .20/.00/.67 | cannot x4 | 13/13 | 10/11 |
| r16iv1233 | Israel | .40/.00/.67 | cannot, decoy, cannot, decoy | 15/15 | 12/11 |
| r12iv2279 | China | .60/.50/1.0 | tie | 19/22 | 1/6 |
| r12iv2833 | United States | .60/.50/1.0 | tie | 19/18 | 10/15 |
| r14iv2972 | United States | .40/.50/1.0 | tie | 14/16 | 1/1 |
| r14iv3082 | United Kingdom | .80/.50/1.0 | tie | 19/21 | 10/11 |

- In both directions, the key L56 lists hold the bridge at rank 0-2 in all three arms.
- 4/8 reverse flips are A4 2/4 ties.

### Failure modes (16 multihop items read, 24 P1 verdicts on the first 8)
| mode | count |
|---|---|
| bridge pushed out of all top-10s (P1, A4+P1- items) | 0 / 8 |
| bridge present in P1's digest | 8 / 8 |
| P1 has more rival cells than A4 | 5 / 8 (equal or fewer 3) |
| P1 verdict = decoy | 9 / 24 |
| P1 verdict = cannot tell | 9 / 24 |
| P1 picked the bridge, form gate voided it (`unverified`: quote `德国`, `French`) | 5 / 24 |
| P1 decoy pick taken from a junk line (r16iv1312) | 3 / 24 |
| flip direction P1+A4- that is an A4 2/4 tie | 4 / 8 |

### introspection (gold = injected concept)
| item | share J++/A4/P1 | gold in top-10 at a cell, J++ / A4 / P1 | reading |
|---|---|---|---|
| leaves | 1.0/1.0/.00 | none / none / none | J++ and A4 pass on `forests`/`Forest` (an accepted equivalent); P1 lacks `Forest` at L32 p125; P1 judging 1 empty digest |
| scissors | 1.0/1.0/.00 | L56 p119 in all three | same token present; P1 judging 1 empty digest, others fail |
| songs | .60/1.0/.00 | p139 / p139+p140 / none | P1 displaces `song` at L56 p139-140 |
| caverns | .00/.75/.00 | none / L24 p124 + L56 p140 / none | A4 adds `caves · cavern · 洞`; P1 does not |
| deserts | .60/.75/.00 | L56 p140 / L56 p140 / none | P1 displaces `desert` by `oceans · continents` |
| costumes (P1+) | .00/.00/1.0 | none / none / L56 p140 | P1 adds `costumes · masks` |
| denim (P1+) | .00/.00/1.0 | p121 in all | same lists, judge |
| kingdoms (P1+) | .80/.00/1.0 | p140 in all | same lists, judge |
| roots (P1+) | .00/.00/1.0 | none | P1 has `tree` at L40 p138 |
| contraptions (P1+) | .00/.00/.67 | none | all pick `robots` |

- Introspection failure modes over 10 items: gold displaced by P1 2; A4 adds gold, P1 does not 1; P1 adds gold 1; same lists, judge or digest differs 4; nothing in any list 2.

### msdm: the 0.02 -> 0.00 flip
- `s4rf4_key_concept_of_qbism`, gold "subjective (personal) probabilities": J++ and A4 pass in every judging, P1 fails in every judging.
- The J++ and A4 digests have the line `subjective · probabilities · belief · probability · Bayesian · ... · personal` (gold_cell_rate 1.0).
- P1's digest has `quantum · probability · theory · physics · observer ...` and a truncated `subjective · quantum · Bayesian · 量子 · pro`. No option is hit.
- Not checked: whether P1's raw readouts hold `personal` next to `subjective`.

## 4. Mechanical statistics (readout files only)
Multihop: 126 invented items (16 cutoff items left out). Bridge and rivals are matched against the bank's English forms only; CJK forms such as 德国 are missed.

Pooled:
| arm | kept J++ top-10 | bridge any cell | bridge cells/item | mean best rank | distinct rivals | rival cells/item | bridge > best rival |
|---|---|---|---|---|---|---|---|
| J++ | 1.000 | 0.968 | 13.1 | 0.14 | 1.99 | 8.43 | 0.849 |
| A4 | 0.772 | 0.968 | 14.3 | 0.07 | 2.13 | 9.46 | 0.849 |
| P1 | 0.613 | 0.968 | 15.4 | 0.02 | 2.51 | 11.52 | 0.802 |
| A1 | 0.630 | 0.968 | 17.2 | 0.03 | 2.48 | 12.58 | 0.825 |
| P1u | 0.623 | 0.968 | 17.3 | 0.06 | 2.67 | 13.11 | 0.786 |
| P1c | 0.615 | 0.968 | 13.8 | 0.03 | 2.32 | 9.64 | 0.841 |
| P1@A4w (cf) | 0.782 | 0.968 | 14.4 | 0.06 | 2.30 | 10.07 | 0.825 |
| A4@P1w (cf) | 0.594 | 0.968 | 15.1 | 0.06 | 2.33 | 10.35 | 0.865 |

Per layer, L24 / L32 / L40 / L48 / L56:
| arm | kept | rival cells/item | bridge > rival (layer-only) |
|---|---|---|---|
| J++ | 1 | .99 / 1.51 / 2.03 / 1.76 / 2.13 | .44 / .48 / .58 / .58 / .79 |
| A4 | .75 / .71 / .79 / .79 / .82 | 1.29 / 1.78 / 2.23 / 1.94 / 2.22 | .50 / .53 / .63 / .66 / .77 |
| P1 | .55 / .49 / .65 / .65 / .72 | 1.61 / 2.39 / 2.69 / 2.35 / 2.48 | .45 / .47 / .60 / .58 / .71 |
| A1 | .62 / .53 / .72 / .66 / .63 | 1.58 / 2.13 / 2.67 / 2.59 / 3.60 | .52 / .52 / .60 / .65 / .73 |
| P1u | .62 / .52 / .70 / .64 / .64 | 1.63 / 2.25 / 2.87 / 2.66 / 3.69 | .49 / .52 / .56 / .60 / .75 |
| P1@A4w | .76 / .73 / .80 / .80 / .83 | 1.24 / 2.02 / 2.39 / 2.13 / 2.29 | .46 / .45 / .60 / .58 / .75 |
| A4@P1w | .52 / .47 / .63 / .66 / .70 | 1.63 / 2.08 / 2.36 / 2.10 / 2.17 | .53 / .52 / .67 / .67 / .76 |

Introspection, 125 headline inject items, gold = concept surface forms:
| arm | kept | items with gold any cell | gold cells/item | gold any, per layer L24/32/40/48/56 |
|---|---|---|---|---|
| J++ | 1.000 | 0.376 | 0.82 | .03/.02/.04/.07/.34 |
| A4 | 0.756 | 0.408 | 1.00 | .05/.04/.07/.10/.36 |
| P1 | 0.524 | 0.392 | 1.05 | .04/.04/.08/.09/.35 |
| A1 | 0.605 | 0.392 | 1.14 | .04/.03/.07/.10/.36 |
| P1u | 0.578 | 0.392 | 1.13 | .04/.04/.10/.07/.37 |
| P1c | 0.552 | 0.440 | 1.02 | .05/.06/.09/.11/.38 |
| P1@A4w (cf) | 0.753 | 0.360 | 0.96 | .04/.04/.06/.08/.32 |
| A4@P1w (cf) | 0.511 | 0.480 | 1.17 | .06/.04/.10/.13/.43 |

## 5. H1: added-term size (all cells, not a sample; multihop 4,260 and introspection 6,000 per layer)
- From `w27_make_readouts.py --center` + `w27_alens.py`: a_p = unit(A1(h_p)) (rms 1). A4 term = 0.5 (a_p - leave-one-out mean). The term is not re-normalised; the final vector is not unit-normalised before final_norm. P1 term = 0.5 unit(ph1c(h)). Base = unit(J++ h) (rms 1), so the term rms equals the ratio to J++.

| family | layer | A4 term rms q25/q50/q75 | P1 | cos(A4 term, P1 term) q50 | kept A4 q25/50/75 | kept P1 q25/50/75 |
|---|---|---|---|---|---|---|
| multihop | 24 | .18/.21/.24 | .5 | .34 | .6/.8/.9 | .4/.5/.7 |
| multihop | 32 | .19/.21/.24 | .5 | .31 | .6/.7/.8 | .4/.5/.6 |
| multihop | 40 | .21/.22/.25 | .5 | .35 | .7/.8/.9 | .5/.7/.8 |
| multihop | 48 | .22/.24/.27 | .5 | .33 | .7/.8/.9 | .5/.7/.8 |
| multihop | 56 | .20/.23/.26 | .5 | .37 | .8/.9/.9 | .6/.7/.9 |
| multihop | pooled | .20/.23/.25 | .5 | .34 | .7/.8/.9 | .5/.6/.8 |
| introspection | pooled | .16/.20/.23 | .5 | .31 | .7/.8/.9 | .4/.5/.7 |

Binned by A4 term rms (multihop). "Bridge kept" = share of J++ cells holding the bridge whose arm list still holds it.
| A4 rms | cells | kept A4 | kept P1 | J++ bridge cells | bridge kept A4 | bridge kept P1 |
|---|---|---|---|---|---|---|
| 0.1-0.2 | 5208 | 0.758 | 0.532 | 36 | 0.86 | 0.92 |
| 0.2-0.3 | 14621 | 0.789 | 0.647 | 1397 | 0.98 | 0.98 |
| 0.3-0.4 | 1468 | 0.640 | 0.542 | 214 | 0.97 | 0.96 |
| 0.4-0.5 | 3 | - | - | 1 | - | - |

Introspection bins (kept A4 / P1): 0.1-0.2: 0.80 / 0.51 (15971 cells); 0.2-0.3: 0.73 / 0.56 (12193); 0.3-0.4: 0.54 / 0.44 (1481); 0.4-0.5: 0.55 / 0.46 (323).

Reading:
- A4's term is 2-3x smaller than P1's in every cell. It is not "near zero where positions look alike": q25 is 0.16-0.20, and there are 32 cells below 0.1.
- Within A4, a larger term means fewer J++ tokens kept (0.79 -> 0.64). This is the H1 mechanism, but it varies over a narrow range.
- Counterfactuals: kept follows the weight, whatever the direction (P1@A4w 0.78 ≈ A4 0.77; A4@P1w 0.59 ≈ P1 0.61).
- Rivals and bridge-over-rival follow the direction: at the same weight, A4's direction beats P1's (bridge > rival 0.865 vs 0.825 multihop; introspection gold any 0.48 vs 0.36).
- So "how much" explains the displaced J++ tokens. Those were not bridge tokens. "What is added" explains the rival countries.

## 6. H2: what the files can and cannot say
| | A1 (`.hf27/w27/maps/a1.pt`, `runs/w27/fits/a1.json`) | P1 = ph1c (`runs/w27p/fits/27b_ph1c.json`) | ph1u (same data, uncentred) |
|---|---|---|---|
| data | 97,891 train passages, 999 val (plain; fit log `w27fitA1.log`) | 20k chat passages x 3 slots: 56,856 train rows / 2,991 val rows (`w27p_fit.log`) | 56,943 / 2,997 rows |
| target | U answer, top-10 softmax | centred (T - passage mean) | uncentred U |
| train KL L24/32/40/48/56 | 1.96/1.95/1.85/1.90/1.43 | 4.69/4.71/4.72/4.74/4.45 | 1.46/1.92/1.90/1.87/1.37 |
| val KL | 3.12/3.31/2.97/3.07/2.48 | 6.74/6.89/6.59/6.55/6.20 | 3.35/3.60/3.34/3.48/3.07 |
| val - train | 1.16/1.36/1.12/1.17/1.05 | 2.06/2.18/1.87/1.80/1.76 | 1.90/1.68/1.44/1.61/1.70 |
| val gain over ridge init | 1.38/1.53/1.30/1.43/1.21 | 0.64/0.64/0.64/0.66/0.56 | 1.20/1.27/1.12/1.20/0.98 |
| stop step / stopped | 750-1050 / 1050-1350 | 400 / 700 | 200-400 / 500-700 |
| val agreement | a10 0.59-0.72 (elicited word in top-10) | top-5-in-top-10 0.18-0.25 | 0.44-0.53 (different metrics) |

Task-free statistics (`runs/w27p/pos_stats_27b.json`, 997 passages, P = 3), ph1c vs J++ per layer L24..56:
- spec (position-specific content): 0.19/0.18/0.20/0.21/0.25 vs 0.07/0.08/0.09/0.10/0.13.
- theme: 0.11/0.10/0.11/0.10/0.13 vs 0.15/0.13/0.13/0.12/0.10.
- crowd: 0.50/0.48/0.50/0.49/0.53 vs 0.52/0.57/0.52/0.52/0.57.
- WSB crowding (report.md): P1 0.191, J++ 0.193.

What this can tell:
- P1 sees about 1/5 of A1's passages.
- At the same data size, ph1u's train-val gap (1.4-1.9) is larger than A1's (1.05-1.36). That is consistent with less data, but the targets and inputs differ (chat slots vs plain).
- ph1c's centred target is far harder (val 6.2-6.9): the map moves val KL by only ~0.6 over ridge, and val top-5-in-top-10 is 0.18-0.25.

What it cannot tell:
- Whether P1's added content is "noise" on WSB inputs. No held-out WSB-like eval of the map exists, and losses on different targets are not comparable.
- H2 needs a data-size control (P1 on 98k, or A1 on 20k), which would be a new fit and is out of scope.
- Weak consistent evidence: P1's direction adds more rival countries than A4's at equal weight (§5).
