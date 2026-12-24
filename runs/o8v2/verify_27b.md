# t6 verification by generation (Qwen3.6-27B, greedy, 12 tokens, no chat template)

Same rules, formats and choice rule as runs/t6/SPEC.md round 2 (there on Qwen3.5-9B).

Formats: raw; V1 = "Fact: " before every prompt; V2 = 3-shot prefix per pair (solved lines of 3 other pairs, same family and second relation, no shared subject / bridge / answer; one-hop prompts get solved one-hop lines; mention and named prompts get the two-hop prefix; pairs with < 3 donors have no V2 version).

Rules: a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer (STRICT only); c. neither two-hop continuation gives the other answer; d'. both bridges scorable (a token of ' ' + any alias with >= 4 letters, not a stop word) and the two scorable sets disjoint (by normal form). Years: four digits exactly. Aliases of <= 3 characters (chemical symbols, UK, USA) must match as a whole word, case-sensitive, on the first line (v2 change).

| | v2 |
|---|---|
| pairs with a version | 430 |
| a | 332 |
| b | 152 |
| c | 287 |
| d' | 395 |
| **PRIMARY a & c & d'** | 209 |
| STRICT primary & b | 113 |
| primary, half A | 104 |
| strict, half A | 58 |
| two-hop answer rate (sides) | 0.572 |
| two-hop continuations starting with a list (\nA.) | 0.000 |

**Chosen format: v2** (kept from v1, not re-chosen). Kept 209: half A 104 (strict 58), half B 105 (the split is recorded only; NO half is held back on v2).

## Kept per family (chosen format)

| family | candidates | primary | half A | strict half A |
|---|---|---|---|---|
| person_country | 136 | 47 | 25 | 18 |
| film | 74 | 23 | 12 | 0 |
| neighbour | 71 | 40 | 19 | 4 |
| sport | 59 | 17 | 6 | 2 |
| geography | 42 | 16 | 8 | 6 |
| element | 40 | 23 | 13 | 13 |
| person_city | 26 | 17 | 8 | 8 |
| event | 25 | 10 | 5 | 5 |
| state_neighbour | 20 | 15 | 8 | 2 |
| book_film | 10 | 0 | 0 | 0 |
| myth | 6 | 1 | 0 | 0 |
| city_of_place | 4 | 0 | 0 | 0 |

## Kept per second relation

| second relation | candidates | primary | half A |
|---|---|---|---|
| has as its capital the city of | 225 | 119 | 58 |
| was born in the country of | 84 | 23 | 12 |
| has a population that mostly speaks | 51 | 15 | 9 |
| uses a currency called the | 44 | 11 | 4 |
| has the chemical symbol | 40 | 23 | 13 |
| is on the continent of | 33 | 0 | 0 |
| is located in the country of | 26 | 17 | 8 |
| was known to the Romans as | 6 | 1 | 0 |
| is home to the NFL team called the | 1 | 0 | 0 |
| is in the province of | 1 | 0 | 0 |
| is located in the county of | 1 | 0 | 0 |
| lies on the river | 1 | 0 | 0 |

Mention continuation contains a bridge of the pair: 7 of 209; an answer: 3 (recorded, not a filter). Confidence high: 184; both bridges single-token: 127.

## 10 kept pairs (seed 0, format v2)


**tp2-0221 Hermann Hesse** (person_country; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country where Hermann Hesse was born is | Germany | ' Germany. The country where Albert Einstein was born is Germany' |
| A twohop | The country where Hermann Hesse was born uses a currency called the | euro | ' euro. The country where Thomas Edison was born uses a' |
| B onehop | The country where Hermann Hesse died is | Switzerland | ' Switzerland. The country where Albert Einstein died is the United' |
| B twohop | The country where Hermann Hesse died uses a currency called the | franc | ' franc. The country where John Muir died uses a' |
| mention | The novelist Hermann Hesse is remembered today for | | ' his novel Siddhartha. The novelist Hermann Hesse' |

**tp2-0451 The Pianist** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the 2002 film The Pianist is | Polanski | ' Roman Polanski. The director of the film The Last' |
| A twohop | The director of the 2002 film The Pianist was born in the country of | France | ' Poland. The lead actor of the film The Pianist' |
| B onehop | The lead actor of the 2002 film The Pianist is | Brody | ' Adrien Brody. The lead actor of the film' |
| B twohop | The lead actor of the 2002 film The Pianist was born in the country of | United States | ' Poland. The lead actor of the film The Pianist' |
| mention | The 2002 film The Pianist sold many tickets during its first | | ' week of release. The lead actor of the film The' |

**tp2-0246 Jorge Luis Borges** (person_city; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The city where Jorge Luis Borges was born is | Buenos Aires | ' Buenos Aires. The city where John Constable was born' |
| A twohop | The city where Jorge Luis Borges was born is located in the country of | Argentina | ' Argentina. The city where John Constable was born is' |
| B onehop | The city where Jorge Luis Borges died is | Geneva | ' Geneva. The city where John Keats died is Rome' |
| B twohop | The city where Jorge Luis Borges died is located in the country of | Switzerland | ' Switzerland. The city where John Keats died is located' |
| mention | A documentary about the writer Jorge Luis Borges was shown on | | ' the channel Arte. The city where Claude Monet was born' |

**tp2-0023 Kuwait** (neighbour; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country directly north of Kuwait is | Iraq | ' Iraq. The country directly south of the United States is' |
| A twohop | The country directly north of Kuwait has as its capital the city of | Baghdad | ' Baghdad. The country directly south of the United States has' |
| B onehop | The country directly south of Kuwait is | Saudi Arabia | ' Saudi Arabia. The country directly east of the United States' |
| B twohop | The country directly south of Kuwait has as its capital the city of | Riyadh | ' Costa Rica. The country directly east of the United States' |
| mention | Schoolchildren in Kuwait usually start the day with | | ' a prayer. The country directly south of the United States' |

**tp2-0153 the 2003 Rugby World Cup** (sport; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country that won the 2003 Rugby World Cup is | England | ' England. The country that won the 201' |
| A twohop | The country that won the 2003 Rugby World Cup has as its capital the city of | London | ' London. The country that won the 201' |
| B onehop | The country that hosted the 2003 Rugby World Cup is | Australia | ' Australia. The country that hosted the 201' |
| B twohop | The country that hosted the 2003 Rugby World Cup has as its capital the city of | Canberra | ' Dublin. The country that hosted the 201' |
| mention | The television audience for the 2003 Rugby World Cup was very | | ' high. The television audience for the 200' |

**tp2-0316 Stefan Zweig** (person_country; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country where Stefan Zweig was born is | Austria | ' Austria. The country where Albert Camus was born is' |
| A twohop | The country where Stefan Zweig was born has a population that mostly speaks | German | ' German. The country where George Orwell was born has a' |
| B onehop | The country where Stefan Zweig died is | Brazil | ' Brazil. The country where Jean-Paul Sartre died' |
| B twohop | The country where Stefan Zweig died has a population that mostly speaks | Portuguese | ' Portuguese. The country where John Lennon was born has a' |
| mention | Many books have been written about the writer Stefan Zweig and | | ' his life. The country where Stefan Zweig was born' |

**tp2-0297 Katherine Mansfield** (person_country; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country where Katherine Mansfield was born is | New Zealand | ' New Zealand. The country where John Keats died is' |
| A twohop | The country where Katherine Mansfield was born has a population that mostly speaks | English | ' English. The country where Stefan Zweig was born has' |
| B onehop | The country where Katherine Mansfield died is | France | ' France. The country where John Keats died is Italy' |
| B twohop | The country where Katherine Mansfield died has a population that mostly speaks | French | ' French. The country where Stefan Zweig died has a' |
| mention | A documentary about the writer Katherine Mansfield was shown on | | ' BBC. The country where Stefan Zweig was born has' |

**tp2-0236 Andrew Carnegie** (person_country; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country where Andrew Carnegie was born is | Scotland | ' Scotland. The country where John Lennon died is United States' |
| A twohop | The country where Andrew Carnegie was born uses a currency called the | pound | ' pound. The country where John Lennon died uses a currency' |
| B onehop | The country where Andrew Carnegie died is | United States | ' the United States. The country where John Lennon died is' |
| B twohop | The country where Andrew Carnegie died uses a currency called the | dollar | ' euro. The country where Audrey Hepburn died uses a' |
| mention | The industrialist Andrew Carnegie is remembered today for | | ' his contributions to the steel industry. The country where the' |

**tp2-0472 Atomic Blonde** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Atomic Blonde is | Leitch | ' David Leitch. The director of the film The Grand' |
| A twohop | The director of the film Atomic Blonde was born in the country of | United States | ' England. The director of the film The Grand Budapest Hotel' |
| B onehop | The lead actress of the film Atomic Blonde is | Theron | ' Charlize Theron. The director of the film The' |
| B twohop | The lead actress of the film Atomic Blonde was born in the country of | South Africa | ' England. The director of the film The Grand Budapest Hotel' |
| mention | The film Atomic Blonde sold many tickets during its first | | ' week of release. The film Dancer in the Dark' |

**tp2-0179 the Battle of the Philippine Sea** (event; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country that won the Battle of the Philippine Sea is | United States | ' the United States. The country that lost the Battle of' |
| A twohop | The country that won the Battle of the Philippine Sea has as its capital the city of | Washington | ' Washington, D.C. The country that lost the Battle' |
| B onehop | The country that lost the Battle of the Philippine Sea is | Japan | ' Japan. The country that won the Battle of the Som' |
| B twohop | The country that lost the Battle of the Philippine Sea has as its capital the city of | Tokyo | ' Tokyo. The country that won the Battle of the Som' |
| mention | The museum has a room about the Battle of the Philippine Sea with old | | ' maps and artifacts. The museum has a room about the' |

## 10 rejected pairs (seed 0, format v2)


**tp2-0308 Francisco Goya** (person_country; failed: a,b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country where Francisco Goya was born is | Spain | ' Spain. The country where John Lennon was born is United' |
| A twohop | The country where Francisco Goya was born has a population that mostly speaks | Spanish | ' Spanish. The country where Pablo Picasso was born has a' |
| B onehop | The country where Francisco Goya died is | France | ' Spain. The country where Franz Schubert was born is' |
| B twohop | The country where Francisco Goya died has a population that mostly speaks | French | ' Spanish. The country where John Lennon was born has a' |
| mention | A documentary about the painter Francisco Goya was shown on | | ' a TV channel in the country where he was born. ' |

**tp2-0239 David Livingstone** (person_country; failed: a,b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country where David Livingstone was born is | Scotland | ' Scotland. The country where David Livingstone died is Moz' |
| A twohop | The country where David Livingstone was born uses a currency called the | pound | ' pound. The country where David Livingstone died uses a' |
| B onehop | The country where David Livingstone died is | Zambia | ' Mozambique. The country where John Quincy Adams died is' |
| B twohop | The country where David Livingstone died uses a currency called the | kwacha | ' Hannah Arendt. The country where Hannah Arend' |
| mention | Many books have been written about the explorer David Livingstone and | | ' the country where he died uses a currency called the dollar.' |

**tp2-0385 lithium** (element; failed: d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The element that comes right before lithium in the periodic table is | helium | ' helium. The element that comes right before chlorine in the' |
| A twohop | The element that comes right before lithium in the periodic table has the chemical symbol | He | ' He. The element that comes right before nitrogen in the' |
| B onehop | The element that comes right after lithium in the periodic table is | beryllium | ' beryllium. The element that comes right after' |
| B twohop | The element that comes right after lithium in the periodic table has the chemical symbol | Be | ' Be. The element that comes right after nitrogen in the' |
| mention | The teacher wrote the word lithium on the | | ' board. The element that comes right before lithium in the' |

**tp2-0142 UEFA Euro 1996** (sport; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country that won UEFA Euro 1996 is | Germany | ' Germany. The country that won the 201' |
| A twohop | The country that won UEFA Euro 1996 has as its capital the city of | Berlin | ' London. The country that won the 201' |
| B onehop | The country that hosted UEFA Euro 1996 is | England | ' England. The country that hosted UEFA Euro 20' |
| B twohop | The country that hosted UEFA Euro 1996 has as its capital the city of | London | ' London. The country that hosted UEFA Euro 20' |
| mention | Millions of fans watched UEFA Euro 1996 on | | ' television. The country that hosted UEFA Euro 19' |

**tp2-0325 Karl Lagerfeld** (person_city; failed: a; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The city where Karl Lagerfeld was born is | Hamburg | ' Munich. The city where John Lennon died is New York' |
| A twohop | The city where Karl Lagerfeld was born is located in the country of | Germany | ' Germany. The city where John Lennon died is located in' |
| B onehop | The city where Karl Lagerfeld died is | Paris | ' Paris. The city where John Lennon died is New York' |
| B twohop | The city where Karl Lagerfeld died is located in the country of | France | ' France. The city where John Lennon died is located in' |
| mention | A documentary about the fashion designer Karl Lagerfeld was shown on | | ' the channel Arte. The city where the fashion designer Karl' |

**tp2-0097 the Gulf of Bothnia** (geography; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country on the western shore of the Gulf of Bothnia is | Sweden | ' Sweden. The country on the eastern shore of the Gulf' |
| A twohop | The country on the western shore of the Gulf of Bothnia has as its capital the city of | Stockholm | ' Stockholm. The country on the southern shore of the Gulf' |
| B onehop | The country on the eastern shore of the Gulf of Bothnia is | Finland | ' Finland. The country on the eastern shore of the Gulf' |
| B twohop | The country on the eastern shore of the Gulf of Bothnia has as its capital the city of | Helsinki | ' Stockholm. The country on the southern shore of the Gulf' |
| mention | A photograph of the Gulf of Bothnia appeared on the cover of the | | ' magazine. The country on the southern shore of the English' |

**tp2-0169 the 2021 Copa América** (sport; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country that won the 2021 Copa América is | Argentina | ' Argentina. The country that won the 201' |
| A twohop | The country that won the 2021 Copa América has a population that mostly speaks | Spanish | ' Spanish. The country that won the 202' |
| B onehop | The country that hosted the 2021 Copa América is | Brazil | ' Brazil. The country that won the 201' |
| B twohop | The country that hosted the 2021 Copa América has a population that mostly speaks | Portuguese | ' Spanish. The country that hosted the 202' |
| mention | Millions of fans watched the 2021 Copa América on | | ' TV. The 2021 Copa América was' |

**tp2-0468 Breaking the Waves** (film; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Breaking the Waves is | von Trier | ' Lars von Trier. The lead actor of the film' |
| A twohop | The director of the film Breaking the Waves was born in the country of | Denmark | ' Denmark. The lead actor of the film The Last Emperor' |
| B onehop | The lead actress of the film Breaking the Waves is | Watson | ' Emily Watson. The lead actor of the film The Last' |
| B twohop | The lead actress of the film Breaking the Waves was born in the country of | England | ' Denmark. The lead actor of the film The Last Emperor' |
| mention | The film Breaking the Waves was praised by critics for its | | ' lead actor. The lead actor of the film The Shaw' |

**tp2-0066 North Macedonia** (neighbour; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The country directly south of North Macedonia is | Greece | ' Greece. The country directly south of the United States is' |
| A twohop | The country directly south of North Macedonia has as its capital the city of | Athens | ' Tirana. The country directly north of the United States' |
| B onehop | The country directly west of North Macedonia is | Albania | ' Albania. The country directly south of the United States is' |
| B twohop | The country directly west of North Macedonia has as its capital the city of | Tirana | ' Tirana. The country directly south of Finland has as' |
| mention | A typical family meal in North Macedonia is made with | | ' the meat of a domesticated animal. A typical family' |

**tp2-0414 tin** (element; failed: d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The element that comes right before tin in the periodic table is | indium | ' indium. The element that comes right after nitrogen in' |
| A twohop | The element that comes right before tin in the periodic table has the chemical symbol | In | ' In. The element that comes right after nitrogen in the' |
| B onehop | The element that comes right after tin in the periodic table is | antimony | ' antimony. The element that comes right after nitrogen in' |
| B twohop | The element that comes right after tin in the periodic table has the chemical symbol | Sb | ' Sb. The element that comes right after nitrogen in the' |
| mention | A short article about tin appeared in the | | ' 1911 Encyclopædia Britannica' |
