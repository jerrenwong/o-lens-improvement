# t6 verification by generation (Qwen3.6-27B, greedy, 12 tokens, no chat template)

Same rules, formats and choice rule as runs/t6/SPEC.md round 2 (there on Qwen3.5-9B).

Formats: raw; V1 = "Fact: " before every prompt; V2 = 3-shot prefix per pair (solved lines of 3 other pairs, same family and second relation, no shared subject / bridge / answer; one-hop prompts get solved one-hop lines; mention and named prompts get the two-hop prefix; pairs with < 3 donors have no V2 version).

Rules: a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer (STRICT only); c. neither two-hop continuation gives the other answer; d'. both bridges scorable (a token of ' ' + any alias with >= 4 letters, not a stop word) and the two scorable sets disjoint (by normal form). Years: four digits exactly.

| | raw | v1 | v2 |
|---|---|---|---|
| pairs with a version | 457 | 457 | 444 |
| a | 277 | 387 | 402 |
| b | 29 | 30 | 24 |
| c | 384 | 356 | 352 |
| d' | 381 | 381 | 369 |
| **PRIMARY a & c & d'** | 193 | 257 | 268 |
| STRICT primary & b | 22 | 28 | 21 |
| primary, half A | 85 | 129 | 129 |
| strict, half A | 11 | 14 | 7 |
| two-hop answer rate (sides) | 0.188 | 0.240 | 0.227 |
| two-hop continuations starting with a list (\nA.) | 0.031 | 0.000 | 0.000 |

**Chosen format: v2** (largest primary set; ties within 5 go to the simpler format). Kept 268: half A 129 (strict 7), half B 139 (held back).

## Kept per family (chosen format)

| family | candidates | primary | half A | strict half A |
|---|---|---|---|---|
| film | 118 | 77 | 33 | 0 |
| book_film | 101 | 76 | 42 | 0 |
| band | 68 | 38 | 15 | 0 |
| person | 60 | 28 | 18 | 2 |
| succession | 33 | 20 | 8 | 0 |
| country | 30 | 13 | 5 | 3 |
| state | 26 | 10 | 6 | 2 |
| company | 21 | 6 | 2 | 0 |

## Kept per second relation

| second relation | candidates | primary | half A |
|---|---|---|---|
| was born in the city of | 204 | 124 | 67 |
| was born in the year | 150 | 105 | 44 |
| was born in the country of | 47 | 16 | 7 |
| lies on the river | 24 | 12 | 5 |
| is located in the county of | 19 | 8 | 5 |
| is in the region of | 4 | 3 | 1 |
| is home to the NHL team called the | 2 | 0 | 0 |
| was founded in the year | 2 | 0 | 0 |
| is in the province of | 2 | 0 | 0 |
| is home to the Super Rugby team called the | 1 | 0 | 0 |
| is in the department of | 1 | 0 | 0 |
| lies on the shore of Lake | 1 | 0 | 0 |

Mention continuation contains a bridge of the pair: 0 of 268; an answer: 2 (recorded, not a filter). Confidence high: 235; both bridges single-token: 71.

## 10 kept pairs (seed 0, format v2)


**tp-0309 the United States** (country; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The capital of the United States is | Washington | ' Washington, D.C. The capital of the United Kingdom' |
| A twohop | The capital of the United States lies on the river | Potomac | ' Potomac. The capital of the United Kingdom lies' |
| B onehop | The largest city of the United States is | New York | ' New York City. The second-largest city of the United' |
| B twohop | The largest city of the United States lies on the river | Hudson | ' Hudson. The second-largest city of the United States lies' |
| mention | The flag of the United States has thirteen stripes and fifty | | ' stars. The flag of the United Kingdom has three crosses' |

**tp-0346 North Carolina** (state; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The capital of North Carolina is | Raleigh | ' Raleigh. The capital of South Carolina is Columbia. ' |
| A twohop | The capital of North Carolina is located in the county of | Wake | ' Wake. The capital of South Carolina is located in the' |
| B onehop | The largest city of North Carolina is | Charlotte | ' Charlotte. The capital of South Carolina is Columbia. ' |
| B twohop | The largest city of North Carolina is located in the county of | Mecklenburg | ' Mecklenburg. The capital of North Carolina is' |
| mention | The state of North Carolina is nicknamed the Tar Heel | | ' State. The state of South Carolina is nicknamed the Pal' |

**tp-0029 Misery** (book_film; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The author of the novel Misery is | King | ' Stephen King. The director of the film The Silence of' |
| A twohop | The author of the novel Misery was born in the city of | Portland | ' Portland. The director of the film The Silence of the' |
| B onehop | The director of the film Misery is | Reiner | ' Rob Reiner. The director of the film The Rem' |
| B twohop | The director of the film Misery was born in the city of | New York | ' New York. The director of the film The Shawsh' |
| mention | In Misery, a famous novelist is held captive by an obsessive fan named | | ' Annie Wilkes. The director of the film The Silence' |

**tp-0195 Thor** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the 2011 film Thor is | Branagh | ' Kenneth Branagh. The director of the film The God' |
| A twohop | The director of the 2011 film Thor was born in the city of | Belfast | ' London. The director of the film The Godfather was' |
| B onehop | The lead actor of the 2011 film Thor is | Hemsworth | ' Chris Hemsworth. The director of the film The God' |
| B twohop | The lead actor of the 2011 film Thor was born in the city of | Melbourne | ' Chicago. The director of the film The Godfather was' |
| mention | The 2011 film Thor is about a god of thunder who is banished from his home realm of | | ' Asgard. The director of the film The Godfather' |

**tp-0445 Nikita Khrushchev** (succession; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The predecessor of Nikita Khrushchev as Soviet leader is | Stalin | ' Joseph Stalin. The successor of Nikita Khrush' |
| A twohop | The predecessor of Nikita Khrushchev as Soviet leader was born in the country of | Georgia | ' Russia. The successor of John F. Kennedy as US' |
| B onehop | The successor of Nikita Khrushchev as Soviet leader is | Brezhnev | ' Leonid Brezhnev. The successor of Mikhail G' |
| B twohop | The successor of Nikita Khrushchev as Soviet leader was born in the country of | Ukraine | ' Russia. The successor of John F. Kennedy as US' |
| mention | The Soviet leader Nikita Khrushchev faced the United States in the 1962 crisis over missiles in | | ' the country of Cuba. The country of France is the' |

**tp-0425 Ronald Reagan** (succession; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The predecessor of Ronald Reagan as president is | Carter | ' Jimmy Carter. The predecessor of George W. Bush as' |
| A twohop | The predecessor of Ronald Reagan as president was born in the city of | Plains | ' San Francisco. The predecessor of Dwight Eisenhower as president was' |
| B onehop | The successor of Ronald Reagan as president is | Bush | ' George H. W. Bush. The successor of George' |
| B twohop | The successor of Ronald Reagan as president was born in the city of | Milton | ' San Francisco. The successor of George W. Bush as' |
| mention | The president Ronald Reagan was an actor in Hollywood before he became governor of | | ' California. The president Ronald Reagan was born in the city' |

**tp-0328 Belgium** (country; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The capital of Belgium is | Brussels | ' Brussels. The capital of the Czech Republic is Prague.' |
| A twohop | The capital of Belgium lies on the river | Senne | ' Senne. The capital of the Czech Republic lies on' |
| B onehop | The largest port of Belgium is | Antwerp | ' Antwerp. The largest port of the Netherlands is Rotterdam' |
| B twohop | The largest port of Belgium lies on the river | Scheldt | ' Scheldt. The capital of the Czech Republic lies' |
| mention | The two main languages of Belgium are French and | | ' Dutch. The two main languages of Switzerland are French and' |

**tp-0222 the Rolling Stones** (band; failed: -; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The lead singer of the Rolling Stones is | Jagger | ' Mick Jagger. The lead singer of the band the' |
| A twohop | The lead singer of the Rolling Stones was born in the city of | Dartford | ' Dartford. The lead singer of the band the Police' |
| B onehop | The longtime drummer of the Rolling Stones is | Watts | ' Charlie Watts. The lead singer of the band the Police' |
| B twohop | The longtime drummer of the Rolling Stones was born in the city of | London | ' London. The lead singer of the band the Police was' |
| mention | The logo of the Rolling Stones is a picture of a tongue and | | ' lips. The lead singer of the band the Rolling Stones' |

**tp-0416 Serena Williams** (person; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The husband of the tennis player Serena Williams is | Ohanian | ' Alexis Ohanian. The husband of the actress Jennifer An' |
| A twohop | The husband of the tennis player Serena Williams was born in the year | 1983 | ' 1975. The wife of the actor' |
| B onehop | The longtime coach of the tennis player Serena Williams is | Mouratoglou | ' Patrick Mouratoglou. The husband of the actress' |
| B twohop | The longtime coach of the tennis player Serena Williams was born in the year | 1970 | ' 1944. The husband of the actress' |
| mention | The tennis player Serena Williams won twenty-three Grand Slam singles | | ' titles. The tennis player Venus Williams won seven Grand Slam' |

**tp-0272 the Black Keys** (band; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The singer of the duo the Black Keys is | Auerbach | ' Dan Auerbach. The lead singer of the band' |
| A twohop | The singer of the duo the Black Keys was born in the year | 1979 | ' 1975. The lead singer of the' |
| B onehop | The drummer of the duo the Black Keys is | Carney | ' Patrick Carney. The lead singer of the band The' |
| B twohop | The drummer of the duo the Black Keys was born in the year | 1980 | ' 1975. The lead singer of the' |
| mention | The duo the Black Keys released the 2011 album El | | ' Camino. The lead singer of the band The Police was' |

## 10 rejected pairs (seed 0, format v2)


**tp-0400 Ashton Kutcher** (person; failed: b,d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The first wife of the actor Ashton Kutcher is | Moore | ' Demi Moore. The second wife of the actor Charlie She' |
| A twohop | The first wife of the actor Ashton Kutcher was born in the city of | Roswell | ' Los Angeles. The second wife of the actor Tom Cruise' |
| B onehop | The second wife of the actor Ashton Kutcher is | Kunis | ' Mila Kunis. The first wife of the actor' |
| B twohop | The second wife of the actor Ashton Kutcher was born in the city of | Chernivtsi | ' Los Angeles. The second wife of the actor Charlie She' |
| mention | The actor Ashton Kutcher became famous in the sitcom That '70s | | ' Show. The actor Ashton Kutcher became famous in the' |

**tp-0185 Hero** (film; failed: b,c,d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the 2002 film Hero is | Zhang | ' Zhang Yimou. The director of the 1' |
| A twohop | The director of the 2002 film Hero was born in the city of | Xi'an | ' Beijing. The director of the 1995' |
| B onehop | The lead actor of the 2002 film Hero is | Li | ' Jet Li. The director of the 199' |
| B twohop | The lead actor of the 2002 film Hero was born in the city of | Beijing | ' Beijing. The lead actor of the 199' |
| mention | The 2002 film Hero is a martial arts epic set in ancient | | ' China. The director of the 1998' |

**tp-0363 Hesse** (state; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The capital of the German state of Hesse is | Wiesbaden | ' Wiesbaden. The capital of the German state of Sax' |
| A twohop | The capital of the German state of Hesse lies on the river | Rhine | ' Main. The capital of the German state of Saxony' |
| B onehop | The largest city of the German state of Hesse is | Frankfurt | ' Frankfurt. The capital of the German state of Hesse' |
| B twohop | The largest city of the German state of Hesse lies on the river | Main | ' Main. The capital of the German state of Saxony' |
| mention | The German state of Hesse lies in the central part of the country of | | ' Germany. The capital of Hesse lies on the river' |

**tp-0124 Spirited Away** (film; failed: b,c,d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Spirited Away is | Miyazaki | ' Hayao Miyazaki. The director of the film' |
| A twohop | The director of the film Spirited Away was born in the city of | Tokyo | ' Tokyo. The lead actor of the film The Matrix was' |
| B onehop | The composer of the score of the film Spirited Away is | Hisaishi | ' Joe Hisaishi. The lead actor of the film' |
| B twohop | The composer of the score of the film Spirited Away was born in the city of | Nakano | ' Tokyo. The lead actor of the film The Lord of' |
| mention | The film Spirited Away is about a ten-year-old girl named | | ' Chihiro. The film The Lord of the Rings:' |

**tp-0242 Green Day** (band; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The lead singer of the band Green Day is | Armstrong | ' Billie Joe Armstrong. The lead singer of the band' |
| A twohop | The lead singer of the band Green Day was born in the country of | United States | ' United States. The lead singer of the band The Police' |
| B onehop | The drummer of the band Green Day is | Tré Cool | ' Tré Cool. The lead singer of the band The' |
| B twohop | The drummer of the band Green Day was born in the country of | Germany | ' United States. The lead singer of the band The Police' |
| mention | The band Green Day released the 1994 album | | ' Dookie. The band The Beatles released the 1' |

**tp-0101 Perfume** (book_film; failed: b,d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The author of the novel Perfume is | Süskind | ' Patrick Süskind. The author of the novel The' |
| A twohop | The author of the novel Perfume was born in the year | 1949 | ' 1942. The author of the novel' |
| B onehop | The director of the film Perfume is | Tykwer | ' Tom Tykwer. The director of the film The' |
| B twohop | The director of the film Perfume was born in the year | 1965 | ' 1943. The director of the film' |
| mention | Perfume tells the story of a murderer in eighteenth-century France who has an extraordinary sense of | | ' smell. The author of the novel Perfume was born' |

**tp-0417 Paul Simon** (person; failed: a,b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The second wife of the singer Paul Simon is | Fisher | ' Edie Brickell. The mother of the actress Angel' |
| A twohop | The second wife of the singer Paul Simon was born in the city of | Burbank | ' New York. The mother of the actress Jennifer Aniston' |
| B onehop | The third wife of the singer Paul Simon is | Brickell | ' Edie Brickell. The mother of the actress Angel' |
| B twohop | The third wife of the singer Paul Simon was born in the city of | Dallas | ' New York. The mother of the actress Jennifer Aniston' |
| mention | The singer Paul Simon recorded the 1986 album | | ' "Graceland" in the city of Johannesburg. ' |

**tp-0214 On the Waterfront** (film; failed: b,d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film On the Waterfront is | Kazan | ' Elia Kazan. The lead actor of the film' |
| A twohop | The director of the film On the Waterfront was born in the city of | Istanbul | ' New York. The lead actor of the film The Deer' |
| B onehop | The lead actor of the film On the Waterfront is | Brando | ' Marlon Brando. The lead actor of the film' |
| B twohop | The lead actor of the film On the Waterfront was born in the city of | Omaha | ' New York. The lead actor of the film The Deer' |
| mention | The film On the Waterfront is about a dockworker and former boxer named Terry | | ' Malloy. The film The Godfather is about the' |

**tp-0378 Ludwig van Beethoven** (person; failed: a,b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The most famous teacher of Ludwig van Beethoven is | Haydn | ' Christian Gottlob Neefe. The most famous teacher of' |
| A twohop | The most famous teacher of Ludwig van Beethoven was born in the city of | Rohrau | ' Bonn. The first wife of the actor Charlie Chaplin' |
| B onehop | The most famous pupil of Ludwig van Beethoven is | Czerny | ' Carl Czerny. The most famous pupil of Ludwig' |
| B twohop | The most famous pupil of Ludwig van Beethoven was born in the city of | Vienna | ' Bonn. The first wife of the actor Charlie Chaplin' |
| mention | The composer Ludwig van Beethoven wrote nine | | ' symphonies. The first wife of the actor Robert' |

**tp-0408 Albert Einstein** (person; failed: a,b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The first wife of Albert Einstein is | Marić | ' Mileva Marić. The first wife of the English' |
| A twohop | The first wife of Albert Einstein was born in the country of | Serbia | ' Germany. The first wife of the English king Henry VIII' |
| B onehop | The doctoral advisor of Albert Einstein is | Kleiner | ' Heinrich Weber. The first president of the United States is' |
| B twohop | The doctoral advisor of Albert Einstein was born in the country of | Switzerland | ' Germany. The first wife of the English king Henry VIII' |
| mention | The physicist Albert Einstein published the theory of general | | ' relativity in the year 1915. ' |
