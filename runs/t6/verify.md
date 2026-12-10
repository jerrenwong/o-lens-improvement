# t6 verification by generation (Qwen3.5-9B, greedy, 12 tokens, raw prompts)

**Only 3 pairs kept (1 in half A). Far below the 60 needed; the read-out was not run.**

Candidates 457. Kept 3: half A 1, half B 2 (held back).

| rule | pairs passing |
|---|---|
| a. both one-hop continuations contain their bridge | 224 |
| b. both two-hop continuations contain their answer | 14 |
| c. neither two-hop continuation contains the other answer | 336 |
| d. both bridge first tokens informative and different | 181 |
| a and b | 9 |
| a, b and c | 5 |
| **all (kept)** | **3** |


## Why so few pass (diagnosis, no filter)

- Per prompt side (914 sides): one-hop gives its bridge 600; two-hop gives its answer 163 (18%). Both sides of a pair: 14.
- The raw prompts are often continued as a multiple-choice list: two-hop continuation starts with "\\nA." on 268 sides,
  one-hop on 345; the model's top-1 next token is whitespace/newline on 553 two-hop sides. Example: "The author of the
  novel Jurassic Park was born in the city of" -> "\\nA. New York\\nB. San Francisco\\nC".
- Rule d fails on 276 pairs, all because a bridge's first token is uninformative (" C" for Crichton, " Kub" for Kubrick,
  " Fin" for Fincher); 0 pairs fail for equal first tokens.
- Two-hop answer rate per family (sides): book_film 29/202, film 31/236, band 18/136, company 4/42, country 22/60,
  state 23/52, person 27/120, succession 9/66.
- For reference, the earlier TwoHopFact run with the same procedure had two-hop accuracy 0.255 (runs/twohop/results_9b.md).

One-sided failures: rule a fails on A only / B only / both: 78 / 74 / 81

## Kept per family

| family | candidates | kept | half A | both bridges single-token (kept) |
|---|---|---|---|---|
| film | 118 | 0 | 0 | 0 |
| book_film | 101 | 0 | 0 | 0 |
| band | 68 | 0 | 0 | 0 |
| person | 60 | 1 | 0 | 0 |
| succession | 33 | 0 | 0 | 0 |
| country | 30 | 1 | 1 | 1 |
| state | 26 | 1 | 0 | 1 |
| company | 21 | 0 | 0 | 0 |

## Kept per second relation

| second relation | candidates | kept | half A |
|---|---|---|---|
| was born in the city of | 204 | 0 | 0 |
| was born in the year | 150 | 1 | 0 |
| was born in the country of | 47 | 0 | 0 |
| lies on the river | 24 | 0 | 0 |
| is located in the county of | 19 | 0 | 0 |
| is in the region of | 4 | 0 | 0 |
| is home to the NHL team called the | 2 | 2 | 1 |
| was founded in the year | 2 | 0 | 0 |
| is in the province of | 2 | 0 | 0 |
| is home to the Super Rugby team called the | 1 | 0 | 0 |
| is in the department of | 1 | 0 | 0 |
| lies on the shore of Lake | 1 | 0 | 0 |

Mention prompt continuation contains a bridge of the pair: 0 of 3 kept; an answer: 0 (recorded, not a filter).
Kept, confidence high: 3; both bridges single-token: 2.

## 10 kept pairs (seed 0)


**tp-0362 Alberta** (state; failed: -)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The capital of the Canadian province of Alberta is | Edmonton | ' Edmonton. This city serves as the political and administrative center of' |
| A twohop | The capital of the Canadian province of Alberta is home to the NHL team called the | Oilers | ' Edmonton Oilers. What is the name of the city?  ' |
| B onehop | The largest city of the Canadian province of Alberta is | Calgary | ' Calgary. Calgary is the largest city in the province of Alberta' |
| B twohop | The largest city of the Canadian province of Alberta is home to the NHL team called the | Flames | ' Calgary Flames. What is the name of this city?  ' |
| mention | The Canadian province of Alberta is home to the national park called | | ' Banff. The Canadian province of Alberta is home to' |

**tp-0419 Queen Victoria** (person; failed: -)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The husband of Queen Victoria is | Albert | ' known as ___ A. Prince Albert B. King' |
| A twohop | The husband of Queen Victoria was born in the year | 1819 | ' 1819. In which year was he born' |
| B onehop | The eldest son of Queen Victoria is | Edward VII | ' known as ___? A. Edward VII B.' |
| B twohop | The eldest son of Queen Victoria was born in the year | 1841 | ' 1841. In what year was he born' |
| mention | The long reign of Queen Victoria began in the year | | ' 1837. In which year did her reign' |

**tp-0310 Canada** (country; failed: -)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The capital of Canada is | Ottawa | ' Ottawa. This fact is confirmed by multiple authoritative sources, including' |
| A twohop | The capital of Canada is home to the NHL team called the | Senators | ' Ottawa Senators. A. False B. True  ' |
| B onehop | The largest city of Canada is | Toronto | ' A. Toronto B. Vancouver C. Montreal' |
| B twohop | The largest city of Canada is home to the NHL team called the | Maple Leafs | ' Toronto Maple Leafs. A. True B. False' |
| mention | The flag of Canada shows a red leaf of the tree called the | | ' maple. The maple is a symbol of Canada. The maple' |

## 10 rejected pairs (seed 0)


**tp-0133 Apollo 13** (film; failed: b,d)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Apollo 13 is | Howard | ' Ron Howard. The director of the film Apollo 1' |
| A twohop | The director of the film Apollo 13 was born in the city of | Duncan | ' A. New York B. Ron Howard C' |
| B onehop | The lead actor of the film Apollo 13 is | Hanks | ' A. Bill Paxton B. Tom Hanks' |
| B twohop | The lead actor of the film Apollo 13 was born in the city of | Concord | ' A. New York B. Billings C' |
| mention | The film Apollo 13 is about a failed mission to land on the | | ' moon. A. True B. False Answer' |

**tp-0262 A-ha** (band; failed: a,b,d)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The lead singer of the band A-ha is | Harket | ' known for his distinctive voice. Who is he? A' |
| A twohop | The lead singer of the band A-ha was born in the city of | Kongsberg | ' Bergen, Norway. He is also the lead singer of the' |
| B onehop | The guitarist of the band A-ha is | Waaktaar | ' known for his distinctive style. Who is he? A' |
| B twohop | The guitarist of the band A-ha was born in the city of | Oslo | ' Oslo, Norway. In the same year, the band released' |
| mention | The band A-ha recorded the 1985 hit song Take On | | ' Me, which was released as a single in 19' |

**tp-0249 Pet Shop Boys** (band; failed: b)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The singer of the duo Pet Shop Boys is | Tennant | ' A. Neil Tennant B. Chris Lowe ' |
| A twohop | The singer of the duo Pet Shop Boys was born in the city of | North Shields | ' A. London B. Manchester C. Liverpool' |
| B onehop | The keyboardist of the duo Pet Shop Boys is | Lowe | ': A. Neil Tennant B. Chris Lowe' |
| B twohop | The keyboardist of the duo Pet Shop Boys was born in the city of | Blackpool | ' A. London B. Manchester C. Liverpool' |
| mention | The duo Pet Shop Boys recorded the 1985 hit song West End | | ' Girls, which was the first single from their debut album,' |

**tp-0208 Skyfall** (film; failed: b)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Skyfall is | Mendes | ' A. Sam Mendes B. Sam Smith C' |
| A twohop | The director of the film Skyfall was born in the city of | Reading | ' A. London B. Sam C. Paris' |
| B onehop | The lead actor of the film Skyfall is | Craig | ' A. Daniel Craig B. Tom Hanks ' |
| B twohop | The lead actor of the film Skyfall was born in the city of | Chester | ' Glasgow. A. 对 B. 错' |
| mention | The film Skyfall is the twenty-third film about the British secret agent James | | ' Bond, and the fifth in the Daniel Craig era. It' |

**tp-0404 Karl Marx** (person; failed: a,b,d)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The closest collaborator of Karl Marx is | Engels | ': A. Friedrich Engels B. Vladimir Lenin ' |
| A twohop | The closest collaborator of Karl Marx was born in the city of | Barmen | ' Trier, Germany. Who was this person?  1' |
| B onehop | The wife of Karl Marx is | Westphalen | ' known as A. Jenny B. Jenny von West' |
| B twohop | The wife of Karl Marx was born in the city of | Salzwedel | ' Trier, Germany. What is her name?  1' |
| mention | The philosopher Karl Marx wrote the three-volume work Das | | ' Kapital (Capital) in the 1860s' |

**tp-0428 Franklin D. Roosevelt** (succession; failed: b)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The predecessor of Franklin D. Roosevelt as president is | Hoover | ': A. Herbert Hoover B. Woodrow Wilson' |
| A twohop | The predecessor of Franklin D. Roosevelt as president was born in the city of | West Branch | ' New York. A. True B. False  ' |
| B onehop | The successor of Franklin D. Roosevelt as president is | Truman | ': A. Harry S. Truman B. Dwight' |
| B twohop | The successor of Franklin D. Roosevelt as president was born in the city of | Lamar | ': A. ) New York B. ) Chicago' |
| mention | The president Franklin D. Roosevelt answered the Great Depression with a program called the New | | ' Deal. The New Deal was a series of programs, public' |

**tp-0156 Volver** (film; failed: b,d)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Volver is | Almodóvar | ' A. Pedro Almodovar B. Pedro Al' |
| A twohop | The director of the film Volver was born in the year | 1949 | ' 1956. In which year was the film' |
| B onehop | The lead actress of the film Volver is | Cruz | ' A. Penelope Cruz B. Penelope Cruz' |
| B twohop | The lead actress of the film Volver was born in the year | 1974 | ' 1964. In which year was she born' |
| mention | The film Volver is a drama about three generations of women from a village in the region of La | | ' Mancha, Spain. The film was directed by Pedro Almod' |

**tp-0245 the Strokes** (band; failed: a,b,d)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The lead singer of the band the Strokes is | Casablancas | ' named Julian. A. True B. False  ' |
| A twohop | The lead singer of the band the Strokes was born in the year | 1978 | ' 1972. In which year was he born' |
| B onehop | The drummer of the band the Strokes is | Moretti | ' named **Fabrizio Moretti**.  Which of the' |
| B twohop | The drummer of the band the Strokes was born in the year | 1980 | ' 1972. In which year was he born' |
| mention | The band the Strokes released the 2001 debut album Is This | | ' It, which was a huge success. The album was produced' |

**tp-0184 Lady Bird** (film; failed: b,d)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The director of the film Lady Bird is | Gerwig | ' Greta Gerwig. The director of the film Lady' |
| A twohop | The director of the film Lady Bird was born in the year | 1983 | ' 1970. In which year was the film' |
| B onehop | The lead actress of the film Lady Bird is | Ronan | ' A. Saoirse Ronan B. Emma Stone' |
| B twohop | The lead actress of the film Lady Bird was born in the year | 1994 | ' 1998. A. True B' |
| mention | The film Lady Bird is about a high school senior and her difficult relationship with her | | ' mother. A. True B. False Answer' |

**tp-0299 Instagram** (company; failed: b,d)

| | prompt | bridge / answer | continuation |
|---|---|---|---|
| A onehop | The first chief executive of Instagram is | Systrom | ' Mike Krieger, who was hired by Kevin Systrom' |
| A twohop | The first chief executive of Instagram was born in the year | 1983 | ' 1980. In which year was he born' |
| B onehop | The first chief technology officer of Instagram is | Krieger | ' Mike Krieger, who joined the company in 2' |
| B twohop | The first chief technology officer of Instagram was born in the year | 1986 | ' 1980. In which year was he born' |
| mention | The app Instagram was bought in 2012 by the company | | ' Facebook for $1 billion. A. True B' |
