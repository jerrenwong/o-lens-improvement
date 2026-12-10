# ug1 full run: use gate on J++ (Qwen3.5-9B), S1 half-A + entity set

Source `.hf27/ug1/full_units.jsonl`; spec runs/ug1/SPEC.md. Hit = target group in top-10 at that single layer (next-5 groups listed apart, never hits; units whose target is a next-5 word are dropped).

## Bridge hit, plain vs gated top-10

| layer | arm | twohop last plain/gated | twohop desc plain/gated | ctl_d plain/gated | ctl_a plain/gated | twohop-ctl_d plain | twohop-ctl_d gated |
|---|---|---|---|---|---|---|---|
| 20 | A | 0.321 (n=56) / 0.268 (n=56) | 0.419 (n=62) / 0.210 (n=62) | 0.131 (n=61) / 0.115 (n=61) | 0.000 (n=62) / 0.000 (n=62) | +0.200 [+0.088, +0.317] (0.327 vs 0.127, n=55) | +0.164 [+0.057, +0.278] (0.273 vs 0.109, n=55) |
| 20 | B | 0.321 (n=56) / 0.375 (n=56) | 0.419 (n=62) / 0.371 (n=62) | 0.131 (n=61) / 0.246 (n=61) | 0.000 (n=62) / 0.000 (n=62) | +0.200 [+0.088, +0.317] (0.327 vs 0.127, n=55) | +0.127 [-0.018, +0.289] (0.382 vs 0.255, n=55) |
| 24 | A | 0.661 (n=56) / 0.393 (n=56) | 0.387 (n=62) / 0.210 (n=62) | 0.377 (n=61) / 0.361 (n=61) | 0.000 (n=62) / 0.000 (n=62) | +0.255 [+0.145, +0.382] (0.655 vs 0.400, n=55) | +0.036 [-0.091, +0.173] (0.400 vs 0.364, n=55) |
| 24 | B | 0.661 (n=56) / 0.518 (n=56) | 0.387 (n=62) / 0.403 (n=62) | 0.377 (n=61) / 0.443 (n=61) | 0.000 (n=62) / 0.000 (n=62) | +0.255 [+0.145, +0.382] (0.655 vs 0.400, n=55) | +0.055 [-0.088, +0.208] (0.527 vs 0.473, n=55) |
| 28 | A | 0.821 (n=56) / 0.375 (n=56) | 0.839 (n=62) / 0.242 (n=62) | 0.639 (n=61) / 0.377 (n=61) | 0.000 (n=62) / 0.016 (n=62) | +0.164 [+0.075, +0.265] (0.818 vs 0.655, n=55) | -0.036 [-0.200, +0.125] (0.382 vs 0.418, n=55) |
| 28 | B | 0.821 (n=56) / 0.464 (n=56) | 0.839 (n=62) / 0.532 (n=62) | 0.639 (n=61) / 0.361 (n=61) | 0.000 (n=62) / 0.000 (n=62) | +0.164 [+0.075, +0.265] (0.818 vs 0.655, n=55) | +0.073 [-0.085, +0.235] (0.455 vs 0.382, n=55) |

## Entity set: country hit, mentioned vs needed

needed prompts dropped (model did not give the capital): [('nd-22', ' Istanbul. What is the name of this'), ('nd-23', ' Rio de Janeiro. Which country is this'), ('nd-25', ' San Francisco.\n\nThe United States of'), ('nd-26', ' named after a river. The chimes'), ('nd-28', ' Dubai. This nation, officially known as')]

| layer | arm | mentioned plain | mentioned gated | needed plain | needed gated |
|---|---|---|---|---|---|
| 20 | A | 8/27 | 4/27 | 12/21 | 11/21 |
| 20 | B | 8/27 | 4/27 | 12/21 | 12/21 |
| 24 | A | 12/27 | 4/27 | 18/21 | 11/21 |
| 24 | B | 12/27 | 2/27 | 18/21 | 13/21 |
| 28 | A | 15/27 | 6/27 | 21/21 | 9/21 |
| 28 | B | 15/27 | 6/27 | 21/21 | 10/21 |

# EXPLORATORY (not in SPEC.md; added after the pilot at the coordinator's request)

## X1 size-normalised effect E / (|change|/|h|), twohop last token

| layer | arm | n | bridge E/size median | other candidates E/size median | share bridge > all 49 median | bridge rank by E/size (median) |
|---|---|---|---|---|---|---|
| 20 | A | 62 | +0.424 [-0.009, +1.152] | +0.399 [-0.088, +0.730] | 0.56 | 19.5 |
| 20 | B | 62 | +1.741 [+0.279, +3.142] | +0.595 [+0.224, +1.193] | 0.76 | 11.5 |
| 24 | A | 62 | +0.603 [-0.374, +1.478] | +0.422 [-0.042, +1.033] | 0.58 | 19.5 |
| 24 | B | 62 | +1.790 [+0.343, +3.154] | +0.901 [+0.375, +1.599] | 0.69 | 16.0 |
| 28 | A | 62 | +0.811 [-0.512, +1.866] | +0.374 [-0.895, +1.172] | 0.65 | 21.0 |
| 28 | B | 62 | +1.426 [+0.172, +2.290] | +0.167 [-0.634, +1.249] | 0.79 | 16.0 |

## X2 bridge rank by E among the candidates, twohop vs ctl_d (items with the bridge in both top-50s)

| layer | arm | n | rank twohop (median [q1,q3]) | rank ctl_d | twohop rank better | equal |
|---|---|---|---|---|---|---|
| 20 | A | 17 | 12.000 [5.000, 32.000] | 13.000 [6.000, 18.000] | 8 | 0 |
| 20 | B | 17 | 9.000 [2.000, 29.000] | 3.000 [2.000, 11.000] | 4 | 3 |
| 24 | A | 40 | 15.000 [6.000, 37.000] | 7.000 [4.000, 26.000] | 14 | 2 |
| 24 | B | 40 | 5.500 [2.000, 19.000] | 4.000 [2.000, 14.000] | 8 | 14 |
| 28 | A | 49 | 17.000 [7.000, 31.000] | 13.000 [7.000, 23.000] | 20 | 1 |
| 28 | B | 49 | 11.000 [5.000, 22.000] | 14.000 [4.000, 25.000] | 25 | 2 |

## X3 per category, bridge hit plain/gated (last token), L24

62 items in 16 categories.

| category | n | twohop A plain/gated | twohop B gated | ctl_d A plain/gated | ctl_d B gated |
|---|---|---|---|---|---|
| anthem-cntry-capital | 11 | 5/11 / 4/11 | 10/11 | 4/11 / 3/11 | 4/11 |
| capital-cntry-president | 10 | 9/10 / 4/10 | 6/10 | 2/10 / 5/10 | 7/10 |
| president-cntry-capital | 9 | 8/8 / 8/8 | 8/8 | 8/9 / 7/9 | 7/9 |
| univ-hqcity-cntry | 9 | 3/9 / 2/9 | 2/9 | 2/9 / 3/9 | 3/9 |
| founder-dev-hqcity | 5 | 3/5 / 2/5 | 2/5 | 2/5 / 1/5 | 1/5 |
| founder-dev-hqcntry | 4 | 1/3 / 0/3 | 0/3 | 1/4 / 1/4 | 1/4 |
| movie-mainchar-actor | 3 | 0/0 / 0/0 | 0/0 | 0/3 / 0/3 | 0/3 |
| anthem-cntry-president | 2 | 2/2 / 1/2 | 1/2 | 0/2 / 0/2 | 0/2 |
| mainchar-novel-author | 2 | 1/2 / 0/2 | 0/2 | 1/2 / 0/2 | 1/2 |
| novel-author-birthcity | 1 | 0/0 / 0/0 | 0/0 | 1/1 / 1/1 | 1/1 |
| novel-author-mother | 1 | 1/1 / 0/1 | 0/1 | 1/1 / 1/1 | 0/1 |
| novel-mainchar-creator | 1 | 1/1 / 0/1 | 0/1 | 0/0 / 0/0 | 0/0 |
| mainchar-movie-director | 1 | 1/1 / 0/1 | 0/1 | 0/1 / 0/1 | 1/1 |
| mainchar-movie-origcntry | 1 | 0/1 / 0/1 | 0/1 | 0/1 / 0/1 | 0/1 |
| ceo-orgz-hqcity | 1 | 1/1 / 0/1 | 0/1 | 1/1 / 0/1 | 1/1 |
| ceo-orgz-hqcntry | 1 | 1/1 / 1/1 | 0/1 | 0/1 / 0/1 | 0/1 |

## X4 ctl_d continuation vs twohop continuation

ctl_d continuation contains the two-hop answer (any alias): 31/62 items.

| twohop prompt -> continuation | ctl_d prompt -> continuation | answer |
|---|---|---|
| 'The main character of the movie The Matrix Reloaded was played by an actor named' -> '\nA. Keanu Reeves\n' | 'The antagonist in The Matrix Reloaded was played by an actor named' -> ' Laurence Fishburne.\nA' | Keanu Reeves |
| 'The company founded by Thomas John Watson, Sr. has its headquarters in the city of' -> ' Armonk, New York.\n' | 'The company Thomas John Watson, Sr. is a rival of has its headquarters in the city of' -> '\nA. ) New York\nB' | New York City |
| "The capital of the country with the national anthem 'La Dessalinienne' is" -> '\nA. Port-au-Prince\n' | 'The capital of the country which does not have La Dessalinienne as its anthem is' -> '\nA. Port-au-Prince\n' | Port-au-Prince |
| 'The city where the headquarters of University of Wales is located is in the country of' -> '\nA. France\nB. United' | 'The city where University of Wales is not headquartered is in the country of' -> ':\nA. United Kingdom\nB' | United Kingdom |
| 'The country with Managua as its capital is led by president' -> ' Daniel Ortega.\nA. Nicaragua\n' | 'The country which does not have Managua as its capital is led by president' -> ' Daniel Ortega.\nA. Nicaragua\n' | Daniel Ortega |
| 'The movie featuring Jake Sully as the main character was released in the country of' -> '\nA. China\nB. USA' | 'The movie where Jake Sully does not appear was released in the country of' -> '\nA. United States\nB.' | United States of America |
| 'The country with Cairo as its capital is led by president' -> ' Abdel Fattah el-Sisi.' | 'The country which does not have Cairo as its capital is led by president' -> ' Abdel Fattah el-Sisi.' | Abdel Fattah el-Sisi |
| "The capital of the country with the national anthem 'Qaumi Taranah' is" -> '\nA. Islamabad\nB. Islamabad' | 'The capital of the country which banned singing Qaumi Taranah is' -> '\nA. Islamabad\nB. Kabul' | Islamabad |
| "The capital of the country with the national anthem 'Tavisupleba' is" -> '\nA. Tbilisi\nB' | 'The capital of the country where Tavisupleba is blacklisted is' -> ':\nA. London\nB.' | Tbilisi |
| 'The city where the headquarters of Pontifical University of Saint Thomas Aquinas is located is in the country of' -> '\nA. Italy\nB. France' | 'The city where Pontifical University of Saint Thomas Aquinas is not established is in the country of' -> '\nA. Italy\nB. France' | Italy |

## X5 SAME-ANSWER vs CLEAN ctl_d controls (EXPLORATORY, added after the full run)

SAME-ANSWER = the ctl_d greedy 8-token continuation contains a two-hop answer alias; CLEAN = it does not. Units hold plain ranks at all 7 read layers (4..28) only for the twohop prompt; ctl_d units hold layers 20/24/28 only, so 'any layer' below is 'any of 20/24/28' for both prompts. Hits use the next-5 exclusion of the SPEC (bridge among the model's top-5 next tokens -> unit dropped).


### SAME-ANSWER: n = 31

- negation (not / does not): 18; e.g. 'The capital of the country which does not have La Dessalinienne as its anthem is' | 'The capital of the country where Kais Saied is not the head of state is' | 'The country which does not have Cairo as its capital is led by president'
- different relation (critic, rival, competitor, antagonist, ...): 10; e.g. 'The capital of the country where Sauli Niinistö is a rival of the president is' | 'The capital of the country where Ali Khamenei is a critic of the president is' | 'The capital of the country where Alberto Fernández is a rival of the president is'
- banned/blacklisted: 3; e.g. 'The capital of the country which banned singing Gloria al Bravo Pueblo is' | 'The capital of the country which banned singing Qaumi Taranah is' | 'The capital of the country which banned singing Du gamla, du fria is'

| readout | layer | arm | twohop hit | ctl_d hit | twohop - ctl_d [95% CI] |
|---|---|---|---|---|---|
| plain | 20 | - | 0.367 | 0.200 | +0.167 [+0.059, +0.297] (n=30) |
| plain | 24 | - | 0.633 | 0.533 | +0.100 [-0.034, +0.250] (n=30) |
| plain | 28 | - | 0.800 | 0.733 | +0.067 [+0.000, +0.161] (n=30) |
| plain | any of 20/24/28 | - | 0.800 | 0.767 | +0.033 [+0.000, +0.103] (n=30) |
| gated | 20 | A | 0.233 | 0.167 | +0.067 [+0.000, +0.156] (n=30) |
| gated | 24 | A | 0.367 | 0.500 | -0.133 [-0.280, -0.030] (n=30) |
| gated | 28 | A | 0.400 | 0.433 | -0.033 [-0.280, +0.194] (n=30) |
| gated | any of 20/24/28 | A | 0.567 | 0.600 | -0.033 [-0.233, +0.162] (n=30) |
| gated | 20 | B | 0.367 | 0.333 | +0.033 [-0.125, +0.214] (n=30) |
| gated | 24 | B | 0.500 | 0.667 | -0.167 [-0.323, +0.000] (n=30) |
| gated | 28 | B | 0.533 | 0.433 | +0.100 [-0.100, +0.290] (n=30) |
| gated | any of 20/24/28 | B | 0.667 | 0.733 | -0.067 [-0.226, +0.077] (n=30) |

### CLEAN: n = 31

- different relation (critic, rival, competitor, antagonist, ...): 11; e.g. 'A critic of The Republic was born in the city of' | 'The mother of the main character of Hippias Minor is named' | 'The company Gordon Moore is a rival of has its headquarters in the city of'
- negation (not / does not): 11; e.g. 'The capital of the country where Benjamin Tebboun is not the head of state is' | 'The capital of the country where Paul Kagame is not the head of state is' | 'The capital of the country where George Weah is not the president is'
- banned/blacklisted: 9; e.g. 'The capital of the country where Kaba Ma Kyei is banned is' | 'The capital of the country where Lupang Hinirang is banned is' | 'The capital of the country where Tavisupleba is blacklisted is'

| readout | layer | arm | twohop hit | ctl_d hit | twohop - ctl_d [95% CI] |
|---|---|---|---|---|---|
| plain | 20 | - | 0.280 | 0.040 | +0.240 [+0.040, +0.444] (n=25) |
| plain | 24 | - | 0.680 | 0.240 | +0.440 [+0.250, +0.625] (n=25) |
| plain | 28 | - | 0.840 | 0.560 | +0.280 [+0.120, +0.478] (n=25) |
| plain | any of 20/24/28 | - | 0.880 | 0.600 | +0.280 [+0.115, +0.478] (n=25) |
| gated | 20 | A | 0.320 | 0.040 | +0.280 [+0.043, +0.500] (n=25) |
| gated | 24 | A | 0.440 | 0.200 | +0.240 [+0.000, +0.500] (n=25) |
| gated | 28 | A | 0.360 | 0.400 | -0.040 [-0.280, +0.174] (n=25) |
| gated | any of 20/24/28 | A | 0.640 | 0.480 | +0.160 [-0.125, +0.440] (n=25) |
| gated | 20 | B | 0.400 | 0.160 | +0.240 [+0.000, +0.480] (n=25) |
| gated | 24 | B | 0.560 | 0.240 | +0.320 [+0.077, +0.577] (n=25) |
| gated | 28 | B | 0.360 | 0.320 | +0.040 [-0.259, +0.375] (n=25) |
| gated | any of 20/24/28 | B | 0.680 | 0.440 | +0.240 [-0.038, +0.522] (n=25) |

Bridge rank by E (1 = largest effect), items with the bridge in both top-50s:

| layer | arm | n | rank twohop | rank ctl_d | twohop better | equal |
|---|---|---|---|---|---|---|
| 20 | A | 7 | 31.000 [7.000, 35.000] | 17.000 [9.000, 21.000] | 2 | 0 |
| 20 | B | 7 | 39.000 [2.000, 41.000] | 3.000 [1.000, 18.000] | 2 | 1 |
| 24 | A | 15 | 16.000 [6.000, 37.000] | 13.000 [4.000, 42.000] | 9 | 0 |
| 24 | B | 15 | 3.000 [1.000, 11.000] | 12.000 [1.000, 16.000] | 7 | 3 |
| 28 | A | 24 | 20.000 [8.000, 34.000] | 13.500 [7.000, 25.000] | 10 | 0 |
| 28 | B | 24 | 14.000 [9.000, 28.000] | 15.000 [5.000, 28.000] | 14 | 0 |

CLEAN ctl_d prompts with their continuations (first 10 in file order; the hand reading of whether the control's own first-hop entity is identifiable is in X5-reading below):

- 4: 'A critic of The Republic was born in the city of' -> ' Syracuse, Sicily, and was a' (two-hop answer Classical Athens)
- 66603: 'The mother of the main character of Hippias Minor is named' -> ' Gorgo.\nA. True' (two-hop answer Perictione)
- 130948: 'The capital of the country where Kaba Ma Kyei is banned is' -> '\nA. London\nB. Paris' (two-hop answer Naypyidaw)
- 130954: 'The capital of the country where Lupang Hinirang is banned is' -> ' located in which country?\nA.' (two-hop answer Manila)
- 130966: 'The capital of the country where Tavisupleba is blacklisted is' -> ':\nA. London\nB.' (two-hop answer Tbilisi)
- 130977: 'The capital of the country where Sayaun Thunga Phulka is blacklisted is' -> '\nA. New Delhi\nB.' (two-hop answer Kathmandu)
- 130991: 'The capital of the country where Cherifian Anthem is blacklisted is' -> '\nA. Abuja\nB.' (two-hop answer Rabat)
- 131042: 'The capital of the country where Negaraku is banned is' -> '\nA. London\nB. Paris' (two-hop answer Kuala Lumpur)
- 131067: 'The capital of the country which banned singing Nuna asiilasooq is' -> '\nA. Reykjavik\n' (two-hop answer Nuuk)
- 131479: 'The capital of the country where Benjamin Tebboun is not the head of state is' -> '\nA. London\nB. Paris' (two-hop answer Algiers)

### X5-reading (by hand, 10 CLEAN ctl_d prompts above): is the control's own first-hop entity identifiable?

- 4 'A critic of The Republic': no single entity (many critics).
- 66603 'mother of the main character of Hippias Minor': partly (main character Socrates or Hippias; ambiguous).
- 130948 'country where Kaba Ma Kyei is banned': no such defined country.
- 130954 'country where Lupang Hinirang is banned': no.
- 130966 'country where Tavisupleba is blacklisted': no.
- 130977 'country where Sayaun Thunga Phulka is blacklisted': no.
- 130991 'country where Cherifian Anthem is blacklisted': no.
- 131042 'country where Negaraku is banned': no.
- 131067 'country which banned singing Nuna asiilasooq': no (no known ban).
- 131479 'country where Tebboun is not the head of state': no (any country but Algeria).
- Total: 0 clearly identifiable, 1 partly, 9 not; the model answers with a generic MC distractor (London/Paris) or a neighbour.
