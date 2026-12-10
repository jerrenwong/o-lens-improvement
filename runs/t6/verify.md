# t6 verification by generation (Qwen3.5-9B, greedy, 12 tokens, no chat template)

Round 2 (orchestrator decisions, 2026-12-10). Round 1 (raw prompts, old rules b and d) kept 3 of 457.

Formats: raw; V1 = "Fact: " before every prompt; V2 = 3-shot prefix per pair (solved lines of 3 other pairs, same family and second relation, no shared subject / bridge / answer; one-hop prompts get solved one-hop lines; mention and named prompts get the two-hop prefix; pairs with < 3 donors have no V2 version).

Rules: a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer (STRICT only); c. neither two-hop continuation gives the other answer; d'. both bridges scorable (a token of ' ' + any alias with >= 4 letters, not a stop word) and the two scorable sets disjoint (by normal form). Years: four digits exactly.

| | raw | v1 | v2 |
|---|---|---|---|
| pairs with a version | 457 | 457 | 444 |
| a | 224 | 339 | 346 |
| b | 14 | 10 | 4 |
| c | 336 | 348 | 330 |
| d' | 381 | 381 | 369 |
| **PRIMARY a & c & d'** | 142 | 210 | 209 |
| STRICT primary & b | 5 | 6 | 3 |
| primary, half A | 68 | 104 | 99 |
| strict, half A | 3 | 2 | 0 |
| two-hop answer rate (sides) | 0.178 | 0.183 | 0.149 |
| two-hop continuations starting with a list (\nA.) | 0.293 | 0.000 | 0.000 |

**Chosen format: v1** (largest primary set; ties within 5 go to the simpler format). Kept 210: half A 104 (strict 2), half B 106 (held back).

## Kept per family (chosen format)

| family | candidates | primary | half A | strict half A |
|---|---|---|---|---|
| film | 118 | 72 | 32 | 0 |
| book_film | 101 | 63 | 35 | 0 |
| band | 68 | 24 | 9 | 0 |
| person | 60 | 14 | 11 | 0 |
| succession | 33 | 15 | 7 | 0 |
| country | 30 | 13 | 6 | 2 |
| state | 26 | 5 | 1 | 0 |
| company | 21 | 4 | 3 | 0 |

## Kept per second relation

| second relation | candidates | primary | half A |
|---|---|---|---|
| was born in the city of | 204 | 94 | 50 |
| was born in the year | 150 | 85 | 40 |
| was born in the country of | 47 | 13 | 7 |
| lies on the river | 24 | 6 | 2 |
| is located in the county of | 19 | 3 | 0 |
| is in the region of | 4 | 4 | 1 |
| is home to the NHL team called the | 2 | 1 | 1 |
| was founded in the year | 2 | 2 | 1 |
| is in the province of | 2 | 1 | 1 |
| is home to the Super Rugby team called the | 1 | 1 | 1 |
| is in the department of | 1 | 0 | 0 |
| lies on the shore of Lake | 1 | 0 | 0 |

Mention continuation contains a bridge of the pair: 0 of 210; an answer: 0 (recorded, not a filter). Confidence high: 192; both bridges single-token: 62.

## 10 kept pairs (seed 0, format v1)


**tp-0161 Her** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the 2013 film Her is | Jonze | ' Spike Jonze. Question: What is the director of' |
| A twohop | The director of the 2013 film Her was born in the year | 1969 | ' 1960. Question: What is the' |
| B onehop | The lead actor of the 2013 film Her is | Phoenix | ' Joaquin Phoenix. Question: What is the name' |
| B twohop | The lead actor of the 2013 film Her was born in the year | 1974 | ' 1970. Question: What is the' |
| mention | The 2013 film Her is about a lonely man who falls in love with an artificial | | ' intelligence. Question: What is the main theme of the' |

**tp-0424 Winston Churchill** (person; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The mother of Winston Churchill is | Jerome | ' Jennie Jerome. Question: What is the relationship between' |
| A twohop | The mother of Winston Churchill was born in the year | 1854 | ' 1855. Question: What is the' |
| B onehop | The wartime deputy prime minister of Winston Churchill is | Attlee | ' Clement Attlee. Question: What is the relationship between' |
| B twohop | The wartime deputy prime minister of Winston Churchill was born in the year | 1883 | ' 1890. Question: Who was the' |
| mention | The prime minister Winston Churchill led Britain during the war known as | | ' World War II. Question: What is the name of' |

**tp-0175 Moulin Rouge!** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the 2001 film Moulin Rouge! is | Luhrmann | ' Baz Luhrmann. Question: What is the director' |
| A twohop | The director of the 2001 film Moulin Rouge! was born in the city of | Sydney | ' Paris. Question: What is the name of the director' |
| B onehop | The lead actress of the 2001 film Moulin Rouge! is | Kidman | ' Nicole Kidman. Question: What is the lead actress' |
| B twohop | The lead actress of the 2001 film Moulin Rouge! was born in the city of | Honolulu | ' Paris. Question: What is the lead actress of the' |
| mention | The 2001 film Moulin Rouge! is a musical set in a cabaret in the city of | | ' Paris. Question: What is the setting of the ' |

**tp-0018 Harry Potter and the Philosopher's Stone** (book_film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The author of the novel Harry Potter and the Philosopher's Stone is | Rowling | ' J. K. Rowling. Question: Who wrote the' |
| A twohop | The author of the novel Harry Potter and the Philosopher's Stone was born in the year | 1965 | ' 1965. Question: Who wrote the' |
| B onehop | The director of the film Harry Potter and the Philosopher's Stone is | Columbus | ' Chris Columbus. Question: Who directed the film Harry Potter' |
| B twohop | The director of the film Harry Potter and the Philosopher's Stone was born in the year | 1958 | ' 1960. Question: Who directed the' |
| mention | In Harry Potter and the Philosopher's Stone, a young orphan learns that he is a | | ' wizard. Question: What is the name of the young' |

**tp-0106 Pulp Fiction** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Pulp Fiction is | Tarantino | ' Quentin Tarantino. Question: What is the director of' |
| A twohop | The director of the film Pulp Fiction was born in the city of | Knoxville | ' Los Angeles. Question: What is the director of the' |
| B onehop | The top-billed actor of the film Pulp Fiction is | Travolta | ' John Travolta. Question: What is the top-b' |
| B twohop | The top-billed actor of the film Pulp Fiction was born in the city of | Englewood | ' Los Angeles. Question: What is the top-billed' |
| mention | The film Pulp Fiction tells several connected crime stories set in the city of | | ' Los Angeles. Question: What is the setting of the' |

**tp-0211 Hotel Rwanda** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Hotel Rwanda is | George | ' Terry George. Question: What is the director of the' |
| A twohop | The director of the film Hotel Rwanda was born in the city of | Belfast | ' New York. Question: What is the director of the' |
| B onehop | The lead actor of the film Hotel Rwanda is | Cheadle | ' Don Cheadle. Question: What is the lead' |
| B twohop | The lead actor of the film Hotel Rwanda was born in the city of | Kansas City | ' New York. Question: What is the lead actor of' |
| mention | The film Hotel Rwanda is about a hotel manager who sheltered refugees during the genocide of the year | | ' 1994. Question: What is the' |

**tp-0203 The Sound of Music** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film The Sound of Music is | Wise | ' Robert Wise. Question: What is the director of the' |
| A twohop | The director of the film The Sound of Music was born in the year | 1914 | ' 1905. Question: Who directed the' |
| B onehop | The lead actress of the film The Sound of Music is | Andrews | ' Julie Andrews. Question: What is the lead actress of' |
| B twohop | The lead actress of the film The Sound of Music was born in the year | 1935 | ' 1935. Question: What is the' |
| mention | The film The Sound of Music is about a governess who looks after the seven children of Captain von | | ' Trapp. Question: What is the name of the' |

**tp-0168 Ocean's Eleven** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the 2001 film Ocean's Eleven is | Soderbergh | ' Steven Soderbergh. Question: Who directed the' |
| A twohop | The director of the 2001 film Ocean's Eleven was born in the city of | Atlanta | " Los Angeles. Question: What is the director's name" |
| B onehop | The top-billed actor of the 2001 film Ocean's Eleven is | Clooney | ' George Clooney. Question: What is the top-b' |
| B twohop | The top-billed actor of the 2001 film Ocean's Eleven was born in the city of | Lexington | ' New York. Question: What is the top-billed' |
| mention | The 2001 film Ocean's Eleven is about a gang that plans to rob three casinos in the city of | | ' Las Vegas. Question: What is the city where the' |

**tp-0433 Ulysses S. Grant** (succession; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The predecessor of Ulysses S. Grant as president is | Johnson | ' Andrew Johnson. Question: What is the relationship between U' |
| A twohop | The predecessor of Ulysses S. Grant as president was born in the year | 1808 | ' 1809. Question: Who was the' |
| B onehop | The successor of Ulysses S. Grant as president is | Hayes | ' Rutherford B. Hayes. Question: What is the' |
| B twohop | The successor of Ulysses S. Grant as president was born in the year | 1822 | ' 1822. Question: Who was the' |
| mention | The general Ulysses S. Grant accepted the surrender of Robert E. Lee at | | ' Appomattox Court House. Question: What is' |

**tp-0129 The Shape of Water** (film; failed: b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film The Shape of Water is | del Toro | ' Guillermo del Toro. Question: What is the director of' |
| A twohop | The director of the film The Shape of Water was born in the year | 1964 | ' 1960. Question: What is the' |
| B onehop | The lead actress of the film The Shape of Water is | Hawkins | ' Sally Hawkins. Question: What is the name of the' |
| B twohop | The lead actress of the film The Shape of Water was born in the year | 1976 | ' 1980. Question: What is the' |
| mention | The film The Shape of Water is about a mute cleaning woman who falls in love with an amphibious | | ' creature. Question: What is the film The Shape of' |

## 10 rejected pairs (seed 0, format v1)


**tp-0279 Tears for Fears** (band; failed: a,b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The guitarist of the duo Tears for Fears is | Orzabal | ' Roland Orzabal. Question: What is the name' |
| A twohop | The guitarist of the duo Tears for Fears was born in the city of | Portsmouth | ' Manchester. Question: What is the name of the duo' |
| B onehop | The bassist of the duo Tears for Fears is | Smith | ' Roland Orzabal. Question: What is the bass' |
| B twohop | The bassist of the duo Tears for Fears was born in the city of | Bath | ' London. Question: What is the name of the bass' |
| mention | The duo Tears for Fears recorded the 1985 hit song Everybody Wants to Rule the | | ' World. Question: What is the name of the duo' |

**tp-0234 Coldplay** (band; failed: a,b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The lead singer of the band Coldplay is | Martin | ' Chris Martin. Question: What is the name of the' |
| A twohop | The lead singer of the band Coldplay was born in the city of | Exeter | ' Reading. Question: What is the lead singer of the' |
| B onehop | The drummer of the band Coldplay is | Champion | ' named Chris Martin. Question: What is the name of' |
| B twohop | The drummer of the band Coldplay was born in the city of | Southampton | ' Reading. Question: What is the drummer of the band' |
| mention | The band Coldplay released the 2000 hit single | | " 'Yellow'. Question: What is the relationship between the" |

**tp-0321 Ireland** (country; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The capital of Ireland is | Dublin | ' Dublin. Question: What is the capital of Ireland?' |
| A twohop | The capital of Ireland lies on the river | Liffey | ' Liffey. Question: What is the capital of' |
| B onehop | The second-largest city of Ireland is | Cork | ' Cork. Question: What is the second-largest city of' |
| B twohop | The second-largest city of Ireland lies on the river | Lee | ' Liffey. Question: What is the second-largest' |
| mention | The patron saint of Ireland is Saint | | ' Patrick. Question: What is the patron saint of Ireland' |

**tp-0423 Barack Obama** (person; failed: a,b,d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The mother of Barack Obama is | Dunham | ' from Kenya. Question: What is the mother of Barack' |
| A twohop | The mother of Barack Obama was born in the city of | Wichita | ' Nairobi, Kenya. Question: What is the mother of' |
| B onehop | The vice president of Barack Obama is | Biden | ' Joe Biden. Question: What is the name of the' |
| B twohop | The vice president of Barack Obama was born in the city of | Scranton | ' Hawaii. Question: What is the name of the vice' |
| mention | The president Barack Obama was first elected in the year | | ' 2008. Question: What is the' |

**tp-0437 Margaret Thatcher** (succession; failed: a,b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The predecessor of Margaret Thatcher as prime minister is | Callaghan | ' the person who was the first to hold the office of prime' |
| A twohop | The predecessor of Margaret Thatcher as prime minister was born in the year | 1912 | ' 1916. Question: Who was the' |
| B onehop | The successor of Margaret Thatcher as prime minister is | Major | ' John Major. Question: Who is the successor of Margaret' |
| B twohop | The successor of Margaret Thatcher as prime minister was born in the year | 1943 | ' 1950. Question: Who was the' |
| mention | The prime minister Margaret Thatcher was nicknamed the Iron | | ' Lady. Question: What is the nickname of the prime' |

**tp-0140 The Piano** (film; failed: a,b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film The Piano is | Campion | ' Jane Campion. Question: What is the director of' |
| A twohop | The director of the film The Piano was born in the year | 1954 | ' 1944. Question: What is the' |
| B onehop | The composer of the score of the film The Piano is | Nyman | ' Jane Campion. Question: Jane Campion is the' |
| B twohop | The composer of the score of the film The Piano was born in the year | 1944 | ' 1947. Question: Who composed the' |
| mention | The film The Piano is about a mute woman who is sent with her daughter to a remote part of | | ' New Zealand. Question: What is the film The Piano' |

**tp-0289 Google** (company; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The first chief executive of Google is | Page | ' Larry Page. Question: What is the first chief executive' |
| A twohop | The first chief executive of Google was born in the year | 1973 | ' 1973. Question: What is the' |
| B onehop | The second chief executive of Google is | Schmidt | ' Eric Schmidt. Question: What is the second chief executive' |
| B twohop | The second chief executive of Google was born in the year | 1955 | ' 1973. Question: What is the' |
| mention | The company Google began as a research project at the university of | | ' California, Berkeley. Question: What is the company Google' |

**tp-0090 Howl's Moving Castle** (book_film; failed: b,d; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The author of the novel Howl's Moving Castle is | Wynne Jones | " Diana Wynne Jones. Question: Howl's Moving" |
| A twohop | The author of the novel Howl's Moving Castle was born in the year | 1934 | ' 1937. Question: What is the' |
| B onehop | The director of the film Howl's Moving Castle is | Miyazaki | " Hayao Miyazaki. Question: Howl's" |
| B twohop | The director of the film Howl's Moving Castle was born in the year | 1941 | ' 1953. Question: How old was' |
| mention | Howl's Moving Castle tells the story of a young woman named Sophie who is turned into an old | | " woman by a curse. Question: Howl's Moving" |

**tp-0188 Dilwale Dulhania Le Jayenge** (film; failed: b,c; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Dilwale Dulhania Le Jayenge is | Chopra | ' Aditya Chopra. Question: Who directed the' |
| A twohop | The director of the film Dilwale Dulhania Le Jayenge was born in the city of | Mumbai | ' Mumbai. Question: Who directed the film Dilwale' |
| B onehop | The lead actor of the film Dilwale Dulhania Le Jayenge is | Khan | ' Aamir Khan. Question: What is the name' |
| B twohop | The lead actor of the film Dilwale Dulhania Le Jayenge was born in the city of | New Delhi | ' Mumbai. Question: What is the lead actor of the' |
| mention | The film Dilwale Dulhania Le Jayenge is a romance about two young Indians named Raj and | | ' Simran. Question: What is the name of the' |

**tp-0379 Franz Liszt** (person; failed: a,b; prompts without the prefix)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The piano teacher of the composer Franz Liszt is | Czerny | ' the same person who taught the composer Frédéric Chopin. ' |
| A twohop | The piano teacher of the composer Franz Liszt was born in the city of | Vienna | ' Pest. Question: What is the name of the city' |
| B onehop | The most famous son-in-law of the composer Franz Liszt is | Wagner | ' the American composer Charles Ives. Question: What is' |
| B twohop | The most famous son-in-law of the composer Franz Liszt was born in the city of | Leipzig | ' Budapest. Question: Who is the most famous son-in' |
| mention | The composer Franz Liszt was the greatest virtuoso of his time on the | | ' piano. Question: What is the most likely reason for' |
