# Task 6: 20 pairs of half AB (seed 0), the two prompts side by side

Prompts are shown without the format prefix. Top-10 = f4 groups (best member token) at the last token, at the layer where the needed bridge ranks best for that lens. **[N]** = best-ranked scorable group of the needed bridge, _[S]_ = of the associated (the other prompt's bridge) group.


## tp-0429 Dwight D. Eisenhower (succession; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The predecessor of Dwight D. Eisenhower as president was born in the city of | The successor of Dwight D. Eisenhower as president was born in the city of |
| needed bridge / answer | Truman / Lamar | Kennedy / Brookline |
| continuation | ' Abilene, Kansas. Question: What is the' | ' Des Moines, Iowa. Question: What is the name' |
| model top-5 next | ' Ab', ' Den', ' Denver', ' Tex', ' Texas' | ' Des', ' Denver', ' Pasadena', ' San', ' Get' |
| jpp top-10 | L24 (N rank 103, S rank 693): birth, born, 出生, Kansas, Eisenhower, presidential, 出生的, Springfield, 出生在, Iowa | L20 (N rank 30, S rank 78): City, town, birth, Washington, suburb, Chicago, State, American, Capitol, Maryland |
| A top-10 | L24 (N rank 64, S rank 32): Eisenhower, president, presidency, Iowa, George, Lincoln, Dwight, birth, Illinois, Clinton | L20 (N rank 4, S rank 27): Washington, George, Lincoln, **Kennedy [N]**, United, Roosevelt, John, Donald, America, William |

## tp-0333 Peru (country; lies on the river; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The capital of Peru lies on the river | The second-largest city of Peru lies on the river |
| needed bridge / answer | Lima / Rímac | Arequipa / Chili |
| continuation | ' Rimac. Question: What is the capital of Peru' | '. Question: What is the second-largest city of Peru' |
| model top-5 next | ' Rim', '.', ' that', '\\n', ' called' | '.', ' that', ' called', ' of', '\\n' |
| jpp top-10 | L28 (N rank 1, S rank 6524): **Lima [N]**, river, Peru, Perú, Amazon, Bogotá, called, 秘鲁, valleys, banks | L24 (N rank 2461, S rank 43): River, 河, 大河, Rivera, Riv, 河流, 河的, Río, 河水, 河畔 |
| A top-10 | L28 (N rank 2, S rank 9665): Peru, **Lima [N]**, Amazon, river, Pac, Per, Col, Hu, P, Su | L28 (N rank 6900, S rank 3): Amazon, Peru, _Lima [S]_, river, Pac, Col, Per, P, Hu, C |

## tp-0010 A Clockwork Orange (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel A Clockwork Orange was born in the year | The director of the film A Clockwork Orange was born in the year |
| needed bridge / answer | Burgess / 1917 | Kubrick / 1928 |
| continuation | ' 1933. Question: What is the' | ' 1935. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', '\\n', ' before' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L4 (N rank 1751, S rank 1545): year, of, in, yearly, the, for, and, at, by, to | L8 (N rank 1076, S rank 4140): year, /year, -year, yearly, (year, calendar, epoch, annually, of, annual |
| A top-10 | L8 (N rank 14, S rank 229): Oliver, James, John, birth, Jane, biography, George, Edward, year, a | L8 (N rank 242, S rank 23): birth, Oliver, James, John, year, Adam, biography, age, date, century |

## tp-0035 Death in Venice (book_film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novella Death in Venice was born in the country of | The director of the film Death in Venice was born in the country of |
| needed bridge / answer | Mann / Germany | Visconti / Italy |
| continuation | ' Austria. Question: Who wrote the novella Death in' | ' Austria. Question: What is the director of the film' |
| model top-5 next | ' Austria', ' Germany', ' Poland', ' birth', ' the' | ' Austria', ' the', ' Italy', ' Germany', ' birth' |
| jpp top-10 | L16 (N rank 330, S rank 2848): Country, Kingdom, Nation, countries, National, 国的, Province, France, State, 该国 | L16 (N rank 3088, S rank 525): Country, Kingdom, countries, nation, 国的, National, Province, 该国, State, -country |
| A top-10 | L20 (N rank 84, S rank 11083): Austria, Czech, Germany, Europe, France, Italy, Poland, Switzerland, Hans, Belgium | L20 (N rank 9711, S rank 158): Austria, Czech, France, Europe, Italy, Australia, Germany, Switzerland, Ben, Canada |

## tp-0218 Grease (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the 1978 film Grease was born in the year | The lead actress of the 1978 film Grease was born in the year |
| needed bridge / answer | Kleiser / 1946 | Newton-John / 1948 |
| continuation | ' 1198. Question: Is the director' | ' 1100. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' the', ' before' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L20 (N rank 5668, S rank 2960): Year, Y, /Y, (Y, [Y, =Y, yr, York, Century, decade | L16 (N rank 858, S rank 17464): Year, calendar, -Year, Y, Century, /year, Epoch, of, .Year, YYYY |
| A top-10 | L4 (N rank 32000, S rank 799): New, year, Titanic, Y, a, the, James, Man, X, millennium | L8 (N rank 97, S rank 32000): birth, Oliver, year, James, John, New, Oscar, Adam, birthday, Nelson |

## tp-0098 Twilight (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel Twilight was born in the year | The director of the film Twilight was born in the year |
| needed bridge / answer | Meyer / 1973 | Hardwicke / 1955 |
| continuation | ' 1973. Question: What is the' | ' 1960. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' $', '\\n' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L16 (N rank 576, S rank 2300): Year, Y, Century, calendar, -Year, Epoch, /year, of, YYYY, date | L4 (N rank 1457, S rank 2788): year, of, in, yearly, the, for, and, by, at, as |
| A top-10 | L8 (N rank 30, S rank 2628): birth, year, James, John, Oliver, biography, George, New, Jane, age | L28 (N rank 1527, S rank 396): the, birth, year, James, age, millennium, Y, New, same, John |

## tp-0074 The Princess Bride (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Princess Bride was born in the year | The director of the film The Princess Bride was born in the year |
| needed bridge / answer | Goldman / 1931 | Reiner / 1947 |
| continuation | ' 1946. Question: Who wrote the' | ' 1944. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' $', ' the' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L12 (N rank 235, S rank 30662): year, calendar, /year, -year, date, January, birth, decade, of, century | L20 (N rank 11042, S rank 537): Year, Y, (Y, /Y, [Y, =Y, Century, yr, York, decade |
| A top-10 | L16 (N rank 4, S rank 26235): birth, Henry, James, **William [N]**, John, age, born, nineteen, biography, Oscar | L20 (N rank 18511, S rank 33): birth, X, born, biography, Frank, millennium, year, age, John, James |

## tp-0455 David Tennant (succession; was born in the city of; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The predecessor of David Tennant in the title role of Doctor Who was born in the city of | The successor of David Tennant in the title role of Doctor Who was born in the city of |
| needed bridge / answer | Eccleston / Salford | Smith / Northampton |
| continuation | ' Glasgow. Question: Who was the actor who played the' | ' London. Question: Who is the successor of David Tenn' |
| model top-5 next | ' Glasgow', ' London', ' Manchester', ' Bristol', ' Belfast' | ' London', ' Bristol', ' Glasgow', ' Cardiff', ' Manchester' |
| jpp top-10 | L20 (N rank 137, S rank 105): City, London, British, 伦敦, Yorkshire, town, 在英国, UK, York, 英国 | L20 (N rank 129, S rank 98): City, London, British, 伦敦, Vancouver, Yorkshire, Town, York, UK, suburb |
| A top-10 | L20 (N rank 28, S rank 285): London, actor, St, James, television, Edinburgh, England, David, Wales, B | L24 (N rank 123, S rank 31): Doctor, actor, David, television, Cardiff, Steven, London, Wales, United, Manchester |

## tp-0388 Kim Kardashian (person; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The third husband of Kim Kardashian was born in the city of | The mother of Kim Kardashian was born in the city of |
| needed bridge / answer | Kanye / Atlanta | Jenner / San Diego |
| continuation | ' Los Angeles. Question: What is the name of the' | ' Chicago. Question: What is the name of the city' |
| model top-5 next | ' Los', ' New', ' Atlanta', ' Paris', ' Chicago' | ' Chicago', ' Los', ' Atlanta', ' New', ' Paris' |
| jpp top-10 | L28 (N rank 142, S rank 3784): Los, Atlanta, Las, Houston, Paris, San, Sacramento, Detroit, Miami, Dallas | L28 (N rank 5185, S rank 404): Los, San, Chicago, Sacramento, Paris, Seoul, Atlanta, Honolulu, Milwaukee, Hills |
| A top-10 | L24 (N rank 15, S rank 3481): Los, Paris, London, Las, marriage, Hollywood, Dallas, Miami, divorce, Atlanta | L24 (N rank 841, S rank 6): Los, Kim, Kansas, birth, Kardashian, _Kanye [S]_, Hollywood, K, America, Kentucky |

## tp-0296 General Electric (company; was born in the year; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The founder of General Electric was born in the year | The chief executive of General Electric from 1981 to 2001 was born in the year |
| needed bridge / answer | Edison / 1847 | Welch / 1935 |
| continuation | ' 1846. Question: Who is the' | ' 1925. Question: Who was the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' $' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L16 (N rank 346, S rank 3512): Year, Y, Century, calendar, -Year, Epoch, of, /year, YYYY, Period | L24 (N rank 887, S rank 3123): Y, (Y, /Y, -Y, Year, [Y, .Y, =Y, Yer, Ye |
| A top-10 | L24 (N rank 9, S rank 1645): birth, the, Taylor, year, New, born, Columbus, Greg, **a [N]**, Thomas | L16 (N rank 50, S rank 71): birth, James, year, Henry, William, John, born, New, age, Charles |

## tp-0072 Breakfast at Tiffany's (book_film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novella Breakfast at Tiffany's was born in the city of | The director of the film Breakfast at Tiffany's was born in the city of |
| needed bridge / answer | Capote / New Orleans | Edwards / Tulsa |
| continuation | ' St. Louis, Missouri. Question: What is the' | ' New York. Question: What is the director of the' |
| model top-5 next | ' St', ' Philadelphia', ' New', ' Manhattan', ' San' | ' New', ' Los', ' Paris', ' Philadelphia', ' Chicago' |
| jpp top-10 | L20 (N rank 1085, S rank 2515): City, Town, birth, suburb, -city, Bronx, cities, (city, Chicago, urban | L20 (N rank 2450, S rank 6210): City, town, birth, California, cities, -city, State, Stadt, urban, Castle |
| A top-10 | L24 (N rank 8, S rank 74): New, T, Tennessee, America, Washington, Tiffany, American, **Truman [N]**, writer, Manhattan | L24 (N rank 95, S rank 175): Hollywood, Chicago, Cannes, director, cinema, Paris, cinemat, Los, New, London |

## tp-0391 Madonna (person; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The first husband of the singer Madonna was born in the city of | The second husband of the singer Madonna was born in the city of |
| needed bridge / answer | Penn / Santa Monica | Ritchie / Hatfield |
| continuation | ' Bayonne, New Jersey. Question: Where was the' | " New York. Hypothesis: Madonna's second husband" |
| model top-5 next | ' Bay', ' Brooklyn', ' Detroit', ' New', ' Los' | ' New', ' Detroit', ' London', ' Los', ' Brooklyn' |
| jpp top-10 | L4 (N rank 1313, S rank 32000): city, cities, neighborhoods, defense, traveling, harbor, center, 城市, urban, of | L28 (N rank 4499, S rank 3550): Detroit, Cleveland, Michigan, Lansing, Milan, Toronto, Brooklyn, Philadelphia, Syracuse, Modena |
| A top-10 | L28 (N rank 178, S rank 448): birth, Madonna, singer, St, Rock, Mar, Al, Gary, music, Ast | L28 (N rank 659, S rank 484): Madonna, singer, Rock, birth, Detroit, Mar, Michael, music, Milan, St |

## tp-0166 Pretty Woman (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Pretty Woman was born in the year | The lead actress of the film Pretty Woman was born in the year |
| needed bridge / answer | Marshall / 1934 | Roberts / 1967 |
| continuation | ' 1950. Question: What is the' | ' 1962. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' before' | ' ', ' that', ' of', ' the', ' $' |
| jpp top-10 | L28 (N rank 2697, S rank 10375): represented, ending, before, end, of, mentioned, ended, \n, -end, when | L16 (N rank 872, S rank 20642): Year, Y, calendar, -Year, Century, /year, Epoch, YYYY, .Year, of |
| A top-10 | L28 (N rank 1253, S rank 476): year, the, birth, James, Y, X, same, age, New, John | L16 (N rank 30, S rank 1416): birth, year, age, James, born, Oscar, nineteen, Henry, New, Jane |

## tp-0163 Top Gun (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the 1986 film Top Gun was born in the city of | The lead actor of the 1986 film Top Gun was born in the city of |
| needed bridge / answer | Scott / Tynemouth | Cruise / Syracuse |
| continuation | ' Los Angeles. Question: What is the name of the' | ' New York. Question: What is the lead actor of' |
| model top-5 next | ' Los', ' New', ' Santa', ' San', ' Chicago' | ' Los', ' New', ' Santa', ' Lake', ' ' |
| jpp top-10 | L28 (N rank 513, S rank 4401): Los, San, Sacramento, Detroit, Santa, Pasadena, Cleveland, Philadelphia, Houston, Chicago | L20 (N rank 1677, S rank 559): City, town, California, birth, suburb, Star, hometown, -city, Hollywood, Stadt |
| A top-10 | L8 (N rank 54, S rank 2255): Seattle, Washington, Detroit, Cleveland, California, Atlanta, Chicago, Memphis, Oklahoma, Ohio | L4 (N rank 1280, S rank 658): San, California, Los, New, Seattle, Washington, Australia, Philadelphia, Santa, Atlanta |

## tp-0095 A Scanner Darkly (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel A Scanner Darkly was born in the year | The director of the film A Scanner Darkly was born in the year |
| needed bridge / answer | Dick / 1928 | Linklater / 1960 |
| continuation | ' 1938. Question: Who wrote the' | ' 1950. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', ' the', '\\n' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L12 (N rank 2252, S rank 475): year, /year, -year, calendar, date, January, decade, (year, birth, of | L28 (N rank 216, S rank 2109): represented, before, ending, of, end, \n, mentioned, ended, immediately, after |
| A top-10 | L12 (N rank 197, S rank 64): birth, Jane, James, age, Oscar, biography, year, born, Henry, Shakespeare | L16 (N rank 40, S rank 479): birth, year, James, age, Oscar, John, Henry, cinema, William, a |

## tp-0104 The Dark Knight (film; was born in the country of; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film The Dark Knight was born in the country of | The lead actor of the film The Dark Knight was born in the country of |
| needed bridge / answer | Nolan / England | Bale / Wales |
| continuation | ' Ireland. Question: What is the director of the film' | ' Canada. Question: What is the lead actor of the' |
| model top-5 next | ' Ireland', ' Canada', ' the', ' birth', ' New' | ' Canada', ' Ireland', ' the', ' birth', ' England' |
| jpp top-10 | L16 (N rank 833, S rank 495): Country, Kingdom, countries, Nations, 国的, 该国, Province, national, State, Republic | L16 (N rank 610, S rank 810): Country, Kingdom, countries, Nations, 国的, Province, 该国, national, State, Republic |
| A top-10 | L28 (N rank 25, S rank 307): birth, United, Canada, cinema, USA, the, Australia, actor, origin, New | L28 (N rank 304, S rank 18): birth, United, Canada, actor, USA, Australia, the, James, George, origin |

## tp-0263 Rammstein (band; was born in the city of; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The lead singer of the band Rammstein was born in the city of | The lead guitarist of the band Rammstein was born in the city of |
| needed bridge / answer | Lindemann / Leipzig | Kruspe / Wittenberge |
| continuation | ' Berlin. Question: What is the name of the singer' | ' Berlin. Question: What is the name of the lead' |
| model top-5 next | ' Berlin', ' Leipzig', ' Hamburg', ' O', ' Dresden' | ' Berlin', ' Leipzig', ' Hamburg', ' O', ' Han' |
| jpp top-10 | L24 (N rank 572, S rank 13260): 德国, 在德国, German, 德国的, Germany, 德國, 德语, ドイツ, 독일, немец | L4 (N rank 4590, S rank 13478): city, cities, neighborhoods, defense, traveling, center, harbor, of, civilization, urban |
| A top-10 | L24 (N rank 300, S rank 207): Berlin, Germany, R, singer, rock, music, St, musician, Me, Stuttgart | L24 (N rank 230, S rank 289): Berlin, Germany, music, rock, singer, R, St, musician, Stuttgart, Leipzig |

## tp-0330 Japan (country; is in the region of; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The capital of Japan is in the region of | The third-largest city of Japan is in the region of |
| needed bridge / answer | Tokyo / Kantō | Osaka / Kansai |
| continuation | ' Honshu. Question: What is the capital of' | ' Kansai. Question: What is the third-largest city' |
| model top-5 next | ' Hon', ' Kans', ' the', ' K', ' Ky' | ' Kans', ' Ch', ' K', ' Ky', ' the' |
| jpp top-10 | L24 (N rank 2, S rank 7): Japan, **Tokyo [N]**, Japanese, 日本, Tok, 东京, _Osaka [S]_, Fuji, 在日本, 九州 | L24 (N rank 3, S rank 4): Japan, Japanese, **Osaka [N]**, _日本 [S]_, Tokyo, 是日本, 在日本, 九州, Region, Fuji |
| A top-10 | L28 (N rank 1, S rank 14): **Tokyo [N]**, Japan, Ky, Kyoto, Kans, Hok, prefect, Hon, K, Ok | L20 (N rank 5, S rank 2): Japan, _Tokyo [S]_, Kyoto, Hok, **Osaka [N]**, Yam, Yok, Asia, the, I |

## tp-0069 Charlie and the Chocolate Factory (book_film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel Charlie and the Chocolate Factory was born in the city of | The director of the 2005 film Charlie and the Chocolate Factory was born in the city of |
| needed bridge / answer | Dahl / Cardiff | Burton / Burbank |
| continuation | " Manchester. Question: What is the author's name?" | " London. Question: What is the director's name?" |
| model top-5 next | ' Manchester', ' Birmingham', ' London', ' Bristol', ' York' | ' London', ' Los', ' Chicago', ' Manchester', ' New' |
| jpp top-10 | L24 (N rank 1064, S rank 12705): London, birth, City, British, 伦敦, Manchester, 英国, 巧克力, Birmingham, England | L28 (N rank 309, S rank 5457): London, Manchester, Leeds, Leicester, Nottingham, Sheffield, Toronto, England, Yorkshire, British |
| A top-10 | L24 (N rank 360, S rank 793): Charles, Hers, Wil, writer, author, Ch, Thomas, Charlie, London, Carl | L24 (N rank 110, S rank 2215): London, director, Peter, actor, John, Christopher, Hollywood, cinema, Chicago, Los |

## tp-0189 RoboCop (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the 1987 film RoboCop was born in the city of | The lead actor of the 1987 film RoboCop was born in the city of |
| needed bridge / answer | Verhoeven / Amsterdam | Weller / Stevens Point |
| continuation | ' Detroit. Question: Who directed the 198' | ' Detroit. Question: What is the lead actor of the' |
| model top-5 next | ' Detroit', ' Los', ' Chicago', ' Cleveland', ' New' | ' Detroit', ' Cleveland', ' Chicago', ' Los', ' New' |
| jpp top-10 | L20 (N rank 967, S rank 1383): City, town, Toronto, Detroit, Chicago, birth, Michigan, -city, Ontario, cities | L28 (N rank 975, S rank 1060): Detroit, Michigan, Cleveland, Lansing, Toronto, Chicago, Akron, Ontario, Pittsburgh, Milwaukee |
| A top-10 | L20 (N rank 59, S rank 30): Detroit, Toronto, birth, Indiana, Cleveland, Chicago, Los, Carl, St, actor | L20 (N rank 24, S rank 43): Detroit, actor, St, birth, Toronto, Cleveland, Michael, Los, James, John |
