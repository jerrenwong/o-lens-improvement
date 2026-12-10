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
