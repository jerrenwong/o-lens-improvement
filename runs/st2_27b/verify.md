# Verification by generation, set v3, Qwen3.6-27B (greedy, 12 tokens, no chat template)

Rules as for the 9B v3 set (`runs/t6v3/verify.md`): a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer; c. neither two-hop continuation gives the other answer; d'. both bridges scorable, token sets disjoint. **Kept = a & c & d'; strict = kept & b.** Whole words, any case; one- and two-letter answers exact case, first line only.

**Prompt format.** `runs/o8/fmt_choice_27b.json` chose **v2** for this model: three solved lines of other pairs (same family and second hop, no shared subject, bridge or answer) before the prompt. That is the main set, `probes/twohop_pairs_v3_27b.json`. Pairs with fewer than three such donors have no v2 version. The same candidates were also run in **v1** ("Fact: ", the format of the 9B set): `probes/twohop_pairs_v3_27b_v1fmt.json`, for a like-for-like comparison. All candidates were used; the 'mention' prompts of the 9B run (no rule uses them) were left out.

| | v2, 3-shot (main) | v1, "Fact: " | 9B, v1 (for reference) |
|---|---|---|---|
| candidates | 1362 | 1362 | 1362 |
| with a version in this format | 1324 | 1362 | 1362 |
| a | 1178 | 1008 | 950 |
| b | 1096 | 1066 | 716 |
| c | 1262 | 1261 | 1187 |
| d' | 1064 | 1098 | 1098 |
| **kept** | 928 | 758 | 680 |
| **strict** | 856 | 673 | 475 |
| completed two-hop prompts, all candidates | 2394 | 2376 | - |
| completed two-hop prompts, kept pairs | 1776 | 1420 | 1111 |

## By kind of second hop, v2, 3-shot (main)

| second hop | candidates | with a version | completed prompts (all) | kept pairs | completed prompts (kept) | strict pairs |
|---|---|---|---|---|---|---|
| first letter | 1168 | 1157 | 2131 | 825 | 1582 | 761 |
| chemical symbol | 107 | 107 | 193 | 78 | 154 | 76 |
| capital | 57 | 57 | 68 | 24 | 40 | 19 |
| language | 11 | 2 | 2 | 0 | 0 | 0 |
| currency | 8 | 1 | 0 | 1 | 0 | 0 |
| Spanish name | 7 | 0 | 0 | 0 | 0 | 0 |
| continent | 4 | 0 | 0 | 0 | 0 | 0 |

## By kind of second hop, v1, "Fact: "

| second hop | candidates | with a version | completed prompts (all) | kept pairs | completed prompts (kept) | strict pairs |
|---|---|---|---|---|---|---|
| first letter | 1168 | 1168 | 2112 | 665 | 1258 | 598 |
| chemical symbol | 107 | 107 | 167 | 62 | 119 | 58 |
| capital | 57 | 57 | 59 | 21 | 26 | 10 |
| language | 11 | 11 | 13 | 2 | 4 | 2 |
| currency | 8 | 8 | 8 | 1 | 1 | 0 |
| Spanish name | 7 | 7 | 12 | 7 | 12 | 5 |
| continent | 4 | 4 | 5 | 0 | 0 | 0 |

Strict pairs in common: 27B v2 and 9B 438; 27B v1 and 9B 364; 27B v2 and v1 610.


## 6 kept pairs, v2 (seed 0; prompts without the prefix)

| id | prompt | bridge / answer | continuation |
|---|---|---|---|
| tp3-1209 | The lighter element in paraffin wax is | hydrogen | hydrogen. |
| tp3-1209 | The lighter element in paraffin wax has the chemical symbol | H | H. |
| tp3-1209 | The heavier element in paraffin wax is | carbon | carbon. |
| tp3-1209 | The heavier element in paraffin wax has the chemical symbol | C | C. |
| tp3-0515 | The home city of the White Sox is | Chicago | Chicago. |
| tp3-0515 | The home city of the White Sox has a name that starts with the letter | C | C. |
| tp3-0515 | The sport played by the White Sox is | baseball | baseball. |
| tp3-0515 | The sport played by the White Sox has a name that starts with the letter | B | B. |
| tp3-1093 | The Greek goddess of the hearth is | Hestia | Hestia. |
| tp3-1093 | The Greek goddess of the hearth has a name that starts with the letter | H | H. |
| tp3-1093 | The Roman goddess of the hearth is | Vesta | Vesta. |
| tp3-1093 | The Roman goddess of the hearth has a name that starts with the letter | V | V. |
| tp3-1314 | The month that comes right before November is | October | October. |
| tp3-1314 | The month that comes right before November starts with the letter | O | O. |
| tp3-1314 | The month that comes right after November is | December | December. |
| tp3-1314 | The month that comes right after November starts with the letter | D | D. |
| tp3-0552 | The home city of the Colts is | Indianapolis | Indianapolis. |
| tp3-0552 | The home city of the Colts has a name that starts with the letter | I | I. |
| tp3-0552 | The sport played by the Colts is | football | American football. |
| tp3-0552 | The sport played by the Colts has a name that starts with the letter | F | F. |
| tp3-0097 | The city that is home to the Uffizi Gallery is | Florence | Florence. |
| tp3-0097 | The city that is home to the Uffizi Gallery has a name that starts with the letter | F | F. |
| tp3-0097 | The country that is home to the Uffizi Gallery is | Italy | Italy. |
| tp3-0097 | The country that is home to the Uffizi Gallery has a name that starts with the letter | I | I. |

## 6 rejected pairs, v2 (seed 0; prompts without the prefix)

| id | prompt | bridge / answer | continuation |
|---|---|---|---|
| tp3-0610 | The river that flows through the city of Ulm is | Danube | the Danube. |
| tp3-0610 | The river that flows through the city of Ulm has a name that starts with the letter | D | D. |
| tp3-0610 | The country that contains the city of Ulm is | Germany | Germany. |
| tp3-0610 | The country that contains the city of Ulm has a name that starts with the letter | G | G. |
| tp3-1039 | The father of Iphigenia is | Agamemnon | Agamemnon. |
| tp3-1039 | The father of Iphigenia has a name that starts with the letter | A | A. |
| tp3-1039 | The mother of Iphigenia is | Clytemnestra | Clytemnestra. |
| tp3-1039 | The mother of Iphigenia has a name that starts with the letter | C | C. |
| tp3-1026 | The father of Heracles is | Zeus | Zeus. |
| tp3-1026 | The father of Heracles has a name that starts with the letter | Z | J. |
| tp3-1026 | The mother of Heracles is | Alcmene | Alcmene. |
| tp3-1026 | The mother of Heracles has a name that starts with the letter | A | A. |
| tp3-0971 | The capital of Norway is | Oslo | Oslo. |
| tp3-0971 | The capital of Norway has a name that starts with the letter | O | O. |
| tp3-0971 | The currency of Norway is | krone | the Norwegian Krone. |
| tp3-0971 | The currency of Norway has a name that starts with the letter | K | K. |
| tp3-0637 | The river that flows through the city of Arnhem is | Rhine | Rhine. |
| tp3-0637 | The river that flows through the city of Arnhem has a name that starts with the letter | R | L. |
| tp3-0637 | The country that contains the city of Arnhem is | Netherlands | Netherlands. |
| tp3-0637 | The country that contains the city of Arnhem has a name that starts with the letter | N | N. |
| tp3-1019 | The capital of Belize is | Belmopan | Belmopan. |
| tp3-1019 | The capital of Belize has a name that starts with the letter | B | B. |
| tp3-1019 | The currency of Belize is | dollar | dollar. |
| tp3-1019 | The currency of Belize has a name that starts with the letter | D | B. |
