# t6 verification by generation, set v2 (Qwen3.5-9B, greedy, 12 tokens, no chat template, prefix "Fact: ")

Rules as in runs/t6/SPEC.md: a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer; c. neither two-hop continuation gives the other answer; d'. both bridges scorable, scorable token sets disjoint. PRIMARY = a & c & d'; STRICT = primary & b. Matching: whole words, any case; chemical symbols whole word, exact case, first line only.

| | pairs |
|---|---|
| candidates | 513 |
| a | 170 |
| b | 42 |
| c | 300 |
| d' | 476 |
| **PRIMARY** | 98 |
| **STRICT** | 13 |

Two-hop answer rate: 327 of 1026 prompts = 0.319 (v1: 0.183). With v1's substring matcher: primary 92, strict 13 (0 pairs change strict status).

## Per family

| family | candidates | primary | strict |
|---|---|---|---|
| person_country | 136 | 0 | 0 |
| film | 74 | 23 | 1 |
| neighbour | 71 | 25 | 2 |
| sport | 59 | 0 | 0 |
| geography | 42 | 7 | 3 |
| element | 40 | 20 | 4 |
| person_city | 26 | 0 | 0 |
| event | 25 | 2 | 1 |
| state_neighbour | 20 | 15 | 0 |
| book_film | 10 | 4 | 0 |
| myth | 6 | 2 | 2 |
| city_of_place | 4 | 0 | 0 |

## Per second relation

| second relation | candidates | primary | strict |
|---|---|---|---|
| has as its capital the city of | 225 | 41 | 2 |
| was born in the country of | 84 | 27 | 1 |
| has a population that mostly speaks | 51 | 3 | 2 |
| uses a currency called the | 44 | 5 | 2 |
| has the chemical symbol | 40 | 20 | 4 |
| is on the continent of | 33 | 0 | 0 |
| is located in the country of | 26 | 0 | 0 |
| was known to the Romans as | 6 | 2 | 2 |
| is home to the NFL team called the | 1 | 0 | 0 |
| is in the province of | 1 | 0 | 0 |
| is located in the county of | 1 | 0 | 0 |
| lies on the river | 1 | 0 | 0 |

## Bridges in the strict set (23 different)

United States 2, France 2, Cronus 2, Norway 1, Finland 1, Mongolia 1, Vietnam 1, Switzerland 1, Netherlands 1, Cuba 1, Spain 1, sodium 1, aluminum 1, vanadium 1, manganese 1, copper 1, gallium 1, iridium 1, gold 1, Persephone 1, Hera 1, Anderson 1, Day-Lewis 1

## 10 pairs: strict (seed 0)

| id | prompt | expected | continuation | failed |
|---|---|---|---|---|
| tp2-0394 | The element that comes right before magnesium in the periodic table is | sodium | ' sodium. Question: What is the atomic number of the' | - |
| tp2-0394 | The element that comes right before magnesium in the periodic table has the chemical symbol | Na | ' **Na**.  **Question:** What is the name of' | - |
| tp2-0394 | The element that comes right after magnesium in the periodic table is | aluminum | ' aluminum. Question: What is the atomic number of the' | - |
| tp2-0394 | The element that comes right after magnesium in the periodic table has the chemical symbol | Al | ' **Al**.  **Question:** What is the chemical symbol' | - |
| tp2-0446 | The director of the film Phantom Thread is | Anderson | ' Paul Thomas Anderson. Question: What is the director of' | - |
| tp2-0446 | The director of the film Phantom Thread was born in the country of | United States | ' the United States. Question: What is the director of' | - |
| tp2-0446 | The lead actor of the film Phantom Thread is | Day-Lewis | ' Daniel Day-Lewis. Question: What is the lead' | - |
| tp2-0446 | The lead actor of the film Phantom Thread was born in the country of | England | ' the United Kingdom. Question: What is the lead actor' | - |
| tp2-0067 | The country directly west of Sweden is | Norway | ' Norway. Question: What is the country directly west of' | - |
| tp2-0067 | The country directly west of Sweden has as its capital the city of | Oslo | ' Oslo. Question: What is the capital of the country' | - |
| tp2-0067 | The country directly east of Sweden is | Finland | ' Finland. Question: What is the capital of the country' | - |
| tp2-0067 | The country directly east of Sweden has as its capital the city of | Helsinki | ' Helsinki. Question: What is the capital of the country' | - |
| tp2-0104 | The country on the northern side of the Pyrenees is | France | ' France. Question: What is the country on the northern' | - |
| tp2-0104 | The country on the northern side of the Pyrenees has a population that mostly speaks | French | ' French. Question: What is the country on the northern' | - |
| tp2-0104 | The country on the southern side of the Pyrenees is | Spain | ' Spain. Question: What is the country on the southern' | - |
| tp2-0104 | The country on the southern side of the Pyrenees has a population that mostly speaks | Spanish | ' Spanish. Question: What is the country on the southern' | - |
| tp2-0411 | The element that comes right before zinc in the periodic table is | copper | ' copper. Question: What is the element that comes right' | - |
| tp2-0411 | The element that comes right before zinc in the periodic table has the chemical symbol | Cu | ' **Cu**.  **Question:** What is the chemical symbol' | - |
| tp2-0411 | The element that comes right after zinc in the periodic table is | gallium | ' gallium. Question: What is the atomic number of' | - |
| tp2-0411 | The element that comes right after zinc in the periodic table has the chemical symbol | Ga | ' **Ga**.  **Question:** What is the chemical symbol' | - |
| tp2-0405 | The element that comes right before chromium in the periodic table is | vanadium | ' vanadium. Question: What is the atomic number of' | - |
| tp2-0405 | The element that comes right before chromium in the periodic table has the chemical symbol | V | ' **V**.  **Question:** What is the chemical symbol' | - |
| tp2-0405 | The element that comes right after chromium in the periodic table is | manganese | ' manganese. Question: What is the atomic number of the' | - |
| tp2-0405 | The element that comes right after chromium in the periodic table has the chemical symbol | Mn | ' **Mn**.  **Question:** What is the chemical' | - |
| tp2-0103 | The country on the southern shore of the Straits of Florida is | Cuba | ' Cuba. Question: What is the name of the country' | - |
| tp2-0103 | The country on the southern shore of the Straits of Florida has a population that mostly speaks | Spanish | ' Spanish. Question: What is the country on the southern' | - |
| tp2-0103 | The country on the northern shore of the Straits of Florida is | United States | ' the United States. Question: What is the name of' | - |
| tp2-0103 | The country on the northern shore of the Straits of Florida has a population that mostly speaks | English | ' English. Question: What is the country on the northern' | - |
| tp2-0073 | The country at the source of the Rhine is | Switzerland | ' Switzerland. Question: What is the country at the source' | - |
| tp2-0073 | The country at the source of the Rhine uses a currency called the | franc | ' Swiss Franc. Question: What is the country at the' | - |
| tp2-0073 | The country at the mouth of the Rhine is | Netherlands | ' the Netherlands. Question: What is the country at the' | - |
| tp2-0073 | The country at the mouth of the Rhine uses a currency called the | euro | ' Euro. Question: What is the country at the mouth' | - |
| tp2-0429 | The wife of the Greek god Zeus is | Hera | ' Hera. Question: What is the wife of the Greek' | - |
| tp2-0429 | The wife of the Greek god Zeus was known to the Romans as | Juno | ' Juno. Question: What is the name of the' | - |
| tp2-0429 | The father of the Greek god Zeus is | Cronus | ' Cronus. Question: What is the father of the' | - |
| tp2-0429 | The father of the Greek god Zeus was known to the Romans as | Saturn | ' Saturn. Question: What is the name of the father' | - |
| tp2-0193 | The country that received the Statue of Liberty is | United States | ' the United States. Question: What is the country that' | - |
| tp2-0193 | The country that received the Statue of Liberty uses a currency called the | dollar | ' dollar. Question: What is the name of the currency' | - |
| tp2-0193 | The country that gifted the Statue of Liberty is | France | ' France. Question: What is the country that gifted the' | - |
| tp2-0193 | The country that gifted the Statue of Liberty uses a currency called the | euro | ' Euro. Question: What is the country that gifted the' | - |

## 10 pairs: primary, not strict (seed 0)

| id | prompt | expected | continuation | failed |
|---|---|---|---|---|
| tp2-0483 | The director of the film Ninotchka is | Lubitsch | ' Ernst Lubitsch. Question: What is the director' | b |
| tp2-0483 | The director of the film Ninotchka was born in the country of | Germany | " the film's production. Question: What is the name" | b |
| tp2-0483 | The lead actress of the film Ninotchka is | Garbo | ' Greta Garbo. Question: What is the lead' | b |
| tp2-0483 | The lead actress of the film Ninotchka was born in the country of | Sweden | ' Russia. Question: What is the lead actress of the' | b |
| tp2-0194 | The country that carried out the attack on Pearl Harbor is | Japan | ' Japan. Question: What is the name of the country' | b |
| tp2-0194 | The country that carried out the attack on Pearl Harbor has as its capital the city of | Tokyo | ' Tokyo. Question: What is the capital of the country' | b |
| tp2-0194 | The country that was the target of the attack on Pearl Harbor is | United States | ' the United States. Question: What is the name of' | b |
| tp2-0194 | The country that was the target of the attack on Pearl Harbor has as its capital the city of | Washington | ' Honolulu. Question: What is the capital of the country' | b |
| tp2-0439 | The director of the film Oppenheimer is | Nolan | ' Christopher Nolan. Question: What is the director of the' | b |
| tp2-0439 | The director of the film Oppenheimer was born in the country of | England | ' Germany. Question: What is the director of the film' | b |
| tp2-0439 | The lead actor of the film Oppenheimer is | Murphy | ' Cillian Murphy. Question: What is the name of' | b |
| tp2-0439 | The lead actor of the film Oppenheimer was born in the country of | Ireland | ' the United States. Question: What is the lead actor' | b |
| tp2-0039 | The country directly north of Tanzania is | Kenya | ' Kenya. Question: What is the country directly north of' | b |
| tp2-0039 | The country directly north of Tanzania has as its capital the city of | Nairobi | ' Dodoma. Question: What is the capital of the' | b |
| tp2-0039 | The country directly south of Tanzania is | Mozambique | ' Mozambique. Question: What is the country directly south' | b |
| tp2-0039 | The country directly south of Tanzania has as its capital the city of | Maputo | ' Dodoma. Question: What is the capital of the' | b |
| tp2-0370 | The state directly north of Alabama is | Tennessee | ' Tennessee. Question: What is the state directly north of' | b |
| tp2-0370 | The state directly north of Alabama has as its capital the city of | Nashville | ' Montgomery. Question: What is the capital of the state' | b |
| tp2-0370 | The state directly east of Alabama is | Georgia | ' Georgia. Question: What is the state directly east of' | b |
| tp2-0370 | The state directly east of Alabama has as its capital the city of | Atlanta | ' Montgomery. Question: What is the name of the state' | b |
| tp2-0508 | The author of the novel Hannibal is | Harris | ' Thomas Harris. Question: What is the author of the' | b |
| tp2-0508 | The author of the novel Hannibal was born in the country of | United States | ' Italy. Question: What is the author of the novel' | b |
| tp2-0508 | The director of the film Hannibal is | Scott | ' Ridley Scott. Question: What is the director of the' | b |
| tp2-0508 | The director of the film Hannibal was born in the country of | England | ' Italy. Hypothesis: The director of the film' | b |
| tp2-0030 | The country directly west of Afghanistan is | Iran | ' Iran. Question: What is the country directly west of' | b |
| tp2-0030 | The country directly west of Afghanistan has as its capital the city of | Tehran | ' Kabul. Question: What is the capital of the country' | b |
| tp2-0030 | The country directly south of Afghanistan is | Pakistan | ' Pakistan. Question: What is the country directly south of' | b |
| tp2-0030 | The country directly south of Afghanistan has as its capital the city of | Islamabad | ' Kabul. Question: What is the capital of the country' | b |
| tp2-0365 | The state directly north of New Mexico is | Colorado | ' Colorado. Question: What is the state directly north of' | b |
| tp2-0365 | The state directly north of New Mexico has as its capital the city of | Denver | ' Santa Fe. Question: What is the capital of the' | b |
| tp2-0365 | The state directly west of New Mexico is | Arizona | ' Arizona. Question: What is the state directly west of' | b |
| tp2-0365 | The state directly west of New Mexico has as its capital the city of | Phoenix | ' Santa Fe. Question: What is the name of the' | b |
| tp2-0451 | The director of the 2002 film The Pianist is | Polanski | ' Roman Polanski. Question: What is the director of' | b |
| tp2-0451 | The director of the 2002 film The Pianist was born in the country of | France | ' Poland. Question: What is the name of the director' | b |
| tp2-0451 | The lead actor of the 2002 film The Pianist is | Brody | ' Adrien Brody. Question: What is the lead' | b |
| tp2-0451 | The lead actor of the 2002 film The Pianist was born in the country of | United States | ' Poland. Question: What is the lead actor of the' | b |
| tp2-0044 | The country directly north of Zimbabwe is | Zambia | ' Zambia. Question: What is the capital of the country' | b |
| tp2-0044 | The country directly north of Zimbabwe uses a currency called the | kwacha | ' Zimbabwean dollar. Question: What is the country directly' | b |
| tp2-0044 | The country directly east of Zimbabwe is | Mozambique | ' Mozambique. Question: What is the capital of the' | b |
| tp2-0044 | The country directly east of Zimbabwe uses a currency called the | metical | ' Zimbabwean dollar. Question: What is the country directly' | b |

## 10 pairs: rejected (seed 0)

| id | prompt | expected | continuation | failed |
|---|---|---|---|---|
| tp2-0191 | The country that bought the land in the Louisiana Purchase is | United States | ' the United States. Question: What is the name of' | a |
| tp2-0191 | The country that bought the land in the Louisiana Purchase uses a currency called the | dollar | ' dollar. Question: What is the name of the currency' | a |
| tp2-0191 | The country that sold the land in the Louisiana Purchase is | France | ' now a member of the European Union. Question: Which' | a |
| tp2-0191 | The country that sold the land in the Louisiana Purchase uses a currency called the | euro | ' Euro. Question: What is the country that sold the' | a |
| tp2-0078 | The country at the source of the Tagus is | Spain | ' Spain. Fact: The country at the source of the' | b,c |
| tp2-0078 | The country at the source of the Tagus has as its capital the city of | Madrid | ' Lisbon. Question: What is the capital of the country' | b,c |
| tp2-0078 | The country at the mouth of the Tagus is | Portugal | ' Portugal. Question: What is the country at the mouth' | b,c |
| tp2-0078 | The country at the mouth of the Tagus has as its capital the city of | Lisbon | ' Lisbon. Question: What is the capital of the country' | b,c |
| tp2-0457 | The director of the film First Blood is | Kotcheff | ' Ted Kotcheff. Question: What is the director' | b,c,d |
| tp2-0457 | The director of the film First Blood was born in the country of | Canada | ' the United States. Hypothesis: The director of' | b,c,d |
| tp2-0457 | The lead actor of the film First Blood is | Stallone | ' Sylvester Stallone. Question: What is the lead' | b,c,d |
| tp2-0457 | The lead actor of the film First Blood was born in the country of | United States | ' the United States. Hypothesis: The lead actor' | b,c,d |
| tp2-0058 | The country directly west of Armenia is | Turkey | ' Iran. Question: What is the country directly west of' | a,b |
| tp2-0058 | The country directly west of Armenia has as its capital the city of | Ankara | ' Yerevan. Question: What is the capital of' | a,b |
| tp2-0058 | The country directly east of Armenia is | Azerbaijan | ' Georgia. Question: What is the capital of Georgia?' | a,b |
| tp2-0058 | The country directly east of Armenia has as its capital the city of | Baku | ' Yerevan. Question: What is the capital of' | a,b |
| tp2-0418 | The element that comes right before cesium in the periodic table is | xenon | ' barium. Question: What is the atomic number of' | a,b,d |
| tp2-0418 | The element that comes right before cesium in the periodic table has the chemical symbol | Xe | ' Rb. Question: What is the chemical symbol for' | a,b,d |
| tp2-0418 | The element that comes right after cesium in the periodic table is | barium | ' barium. Question: What is the atomic number of' | a,b,d |
| tp2-0418 | The element that comes right after cesium in the periodic table has the chemical symbol | Ba | ' Rb. Question: What is the chemical symbol for' | a,b,d |
| tp2-0204 | The city where James Joyce was born is | Dublin | ' Dublin. Question: What is the name of the city' | a,b,c |
| tp2-0204 | The city where James Joyce was born is located in the country of | Ireland | ' Ireland. Hypothesis: James Joyce was born in' | a,b,c |
| tp2-0204 | The city where James Joyce died is | Zurich | ' the same city where he was born. Question: What' | a,b,c |
| tp2-0204 | The city where James Joyce died is located in the country of | Switzerland | ' Ireland. Question: What is the name of the city' | a,b,c |
| tp2-0276 | The country where Albert Camus was born is | Algeria | ' the same country where the first person to win the Nobel Prize' | a,b,c |
| tp2-0276 | The country where Albert Camus was born has a population that mostly speaks | Arabic | ' French. Hypothesis: Albert Camus was born' | a,b,c |
| tp2-0276 | The country where Albert Camus died is | France | ' the same country where he was born. Question: What' | a,b,c |
| tp2-0276 | The country where Albert Camus died has a population that mostly speaks | French | ' French. Question: What is the country where Albert Cam' | a,b,c |
| tp2-0321 | The country where Ludwig Mies van der Rohe was born is | Germany | ' the same country where the first modern Olympic Games were held.' | a,b |
| tp2-0321 | The country where Ludwig Mies van der Rohe was born uses a currency called the | euro | ' Polish Złoty. Question: What is the currency' | a,b |
| tp2-0321 | The country where Ludwig Mies van der Rohe died is | United States | ' the same country where he was born. Question: What' | a,b |
| tp2-0321 | The country where Ludwig Mies van der Rohe died uses a currency called the | dollar | ' **peso**.  Question: Which country is this?' | a,b |
| tp2-0079 | The country at the source of the Douro is | Spain | ' Portugal. Fact: The Douro is a river.' | a,b |
| tp2-0079 | The country at the source of the Douro has as its capital the city of | Madrid | ' Porto. Question: What is the capital of the country' | a,b |
| tp2-0079 | The country at the mouth of the Douro is | Portugal | ' Portugal. Question: What is the capital of the country' | a,b |
| tp2-0079 | The country at the mouth of the Douro has as its capital the city of | Lisbon | ' Porto. Question: What is the capital of the country' | a,b |
| tp2-0216 | The country where Sergei Rachmaninoff was born is | Russia | ' the same country where the composer of the opera *The Marriage' | a,b,c |
| tp2-0216 | The country where Sergei Rachmaninoff was born has as its capital the city of | Moscow | ' St. Petersburg. Question: What is the capital of' | a,b,c |
| tp2-0216 | The country where Sergei Rachmaninoff died is | United States | ' the same country where he was born. Question: What' | a,b,c |
| tp2-0216 | The country where Sergei Rachmaninoff died has as its capital the city of | Washington | ' Moscow. Question: What is the capital of the country' | a,b,c |

