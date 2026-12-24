# Task 6: 20 pairs of half Agate (seed 0), the two prompts side by side

Prompts are shown without the format prefix. Top-10 = f4 groups (best member token) at the last token, at the layer where the needed bridge ranks best for that lens. **[N]** = best-ranked scorable group of the needed bridge, _[S]_ = of the associated (the other prompt's bridge) group.


## tp-0151 The Lives of Others (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film The Lives of Others was born in the city of | The lead actor of the film The Lives of Others was born in the city of |
| needed bridge / answer | Donnersmarck / Cologne | Mühe / Grimma |
| continuation | ' Dresden. Question: What is the director of the film' | ' Dresden. Question: What is the lead actor of the' |
| model top-5 next | ' Dresden', ' Leipzig', ' Berlin', ' Pots', ' Mag' | ' Dresden', ' Leipzig', ' Berlin', ' Mag', ' Chem' |
| jpp top-10 | L28 (N rank 590, S rank 90): Berlin, Leipzig, Dresden, Germany, German, 柏林, Mannheim, Stuttgart, 在德国, Hamburg | L28 (N rank 71, S rank 669): Berlin, Leipzig, Dresden, Germany, German, 柏林, Hamburg, Schwer, Mannheim, Stuttgart |
| A top-10 | L20 (N rank 602, S rank 340): Berlin, Prague, Germany, St, Karl, Hans, Poland, Sofia, Czech, Georg | L20 (N rank 431, S rank 595): Berlin, Prague, St, actor, Germany, Sofia, Karl, Poland, B, Hans |

## tp-0427 Bill Clinton (succession; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The vice president of Bill Clinton was born in the city of | The successor of Bill Clinton as president was born in the city of |
| needed bridge / answer | Gore / Washington | Bush / New Haven |
| continuation | ' Hope, Arkansas. Question: What is the name of' | ' New York. Question: Who was the president after Bill' |
| model top-5 next | ' Hope', ' Arkansas', ' New', ' Houston', ' Dallas' | ' New', ' Houston', ' Washington', ' Dallas', ' Austin' |
| jpp top-10 | L28 (N rank 1513, S rank 310): Arkansas, Houston, Jacksonville, Philadelphia, Dallas, Texas, birth, Washington, Lafayette, Chicago | L28 (N rank 60, S rank 1933): Houston, Philadelphia, Washington, Dallas, Seattle, Denver, Texas, Honolulu, Chicago, Pittsburgh |
| A top-10 | L24 (N rank 119, S rank 4): Clinton, Arkansas, president, _presidency [S]_, George, birth, politician, White, Bill, William | L24 (N rank 3, S rank 89): Clinton, presidency, **George [N]**, president, Washington, White, birth, United, New, Arkansas |

## tp-0161 Her (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the 2013 film Her was born in the year | The lead actor of the 2013 film Her was born in the year |
| needed bridge / answer | Jonze / 1969 | Phoenix / 1974 |
| continuation | ' 1960. Question: What is the' | ' 1970. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' the', ' before' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L28 (N rank 769, S rank 1327): represented, ending, before, end, of, ended, immediately, -ending, -end, mentioned | L16 (N rank 704, S rank 5209): Year, calendar, Y, -Year, Century, of, /year, YYYY, Epoch, yr |
| A top-10 | L4 (N rank 2889, S rank 2039): year, New, Y, Titanic, a, the, X, Oscar, Man, James | L12 (N rank 472, S rank 8345): birth, Jane, age, year, James, born, a, adulthood, birthday, century |

## tp-0021 The Da Vinci Code (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Da Vinci Code was born in the year | The director of the film The Da Vinci Code was born in the year |
| needed bridge / answer | Brown / 1964 | Howard / 1954 |
| continuation | ' 1953. Question: Who wrote the' | ' 1960. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', ' the', '\\n' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L28 (N rank 1188, S rank 1780): represented, ending, before, mentioned, \n, of, indicated, depicted, described, nineteen | L4 (N rank 2529, S rank 5809): year, of, in, yearly, the, for, and, by, as, at |
| A top-10 | L8 (N rank 392, S rank 474): John, James, Oliver, birth, year, Adam, biography, Jane, century, Henry | L16 (N rank 446, S rank 902): birth, year, age, Oscar, James, John, born, cinema, Henry, a |

## tp-0096 Children of Men (book_film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Children of Men was born in the city of | The director of the film Children of Men was born in the city of |
| needed bridge / answer | James / Oxford | Cuarón / Mexico City |
| continuation | ' London. Question: What is the author of the novel' | ' London. Question: What is the director of the film' |
| model top-5 next | ' London', ' Oxford', ' Leeds', ' Ch', ' Har' | ' London', ' Sheffield', ' Manchester', ' Leeds', ' Los' |
| jpp top-10 | L20 (N rank 320, S rank 10900): City, London, British, Oxford, English, Town, England, 伦敦, UK, Thames | L28 (N rank 338, S rank 1355): London, Leeds, Leicester, Manchester, Sheffield, England, Nottingham, Mexico, British, UK |
| A top-10 | L20 (N rank 16, S rank 717): Dublin, London, Hem, Orwell, writer, author, George, England, A, Alan | L24 (N rank 67, S rank 24): London, director, cinema, Christopher, John, film, David, cinemat, filmm, actor |

## tp-0208 Skyfall (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Skyfall was born in the city of | The lead actor of the film Skyfall was born in the city of |
| needed bridge / answer | Mendes / Reading | Craig / Chester |
| continuation | ' London. Question: What is the director of the film' | ' London. Question: What is the lead actor of the' |
| model top-5 next | ' London', ' Glasgow', ' Edinburgh', ' Manchester', ' Bristol' | ' London', ' Glasgow', ' Bristol', ' Bath', ' Sw' |
| jpp top-10 | L28 (N rank 554, S rank 331): London, Glasgow, Edinburgh, Leicester, Leeds, Manchester, Sheffield, Nottingham, Scotland, Bristol | L24 (N rank 389, S rank 5287): London, 伦敦, City, Glasgow, British, 倫敦, Manchester, Liverpool, Scotland, Edinburgh |
| A top-10 | L28 (N rank 2653, S rank 67): London, actor, film, Oxford, director, cinema, United, Sh, composer, John | L24 (N rank 7, S rank 4302): actor, London, James, David, John, Ian, **Daniel [N]**, England, United, acting |

## tp-0201 Pirates of the Caribbean: The Curse of the Black Pearl (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Pirates of the Caribbean: The Curse of the Black Pearl was born in the city of | The lead actor of the film Pirates of the Caribbean: The Curse of the Black Pearl was born in the city of |
| needed bridge / answer | Verbinski / Oak Ridge | Depp / Owensboro |
| continuation | " London. Question: What is the director's name?" | ' London. Question: What is the lead actor of the' |
| model top-5 next | ' London', ' Los', ' New', ' Atlanta', ' Toronto' | ' London', ' Kingston', ' New', ' Los', ' Bristol' |
| jpp top-10 | L28 (N rank 3052, S rank 12395): London, Wilmington, Toronto, Leicester, Birmingham, Los, Santa, Nottingham, Jacksonville, San | L24 (N rank 1838, S rank 32000): City, London, Liverpool, birth, born, Port, Town, Film, actor, 伦敦 |
| A top-10 | L28 (N rank 260, S rank 401): Los, London, director, Hollywood, actor, Columbus, Peter, film, United, cinema | L24 (N rank 50, S rank 1149): actor, John, Christopher, William, James, St, Michael, Robert, Captain, London |

## tp-0154 The 400 Blows (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film The 400 Blows was born in the year | The lead actor of the film The 400 Blows was born in the year |
| needed bridge / answer | Truffaut / 1932 | Léaud / 1944 |
| continuation | ' 1931. Question: Who directed the' | ' 1951. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' the', ' before' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L28 (N rank 700, S rank 1643): represented, ending, before, of, end, ended, mentioned, immediately, depicted, indicated | L16 (N rank 2254, S rank 24776): Year, Y, calendar, -Year, Century, of, /year, date, yr, YYYY |
| A top-10 | L28 (N rank 1218, S rank 199): birth, the, year, Y, James, X, born, age, same, a | L12 (N rank 30, S rank 2961): birth, Jane, age, year, James, Oscar, century, biography, born, cinema |

## tp-0433 Ulysses S. Grant (succession; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The predecessor of Ulysses S. Grant as president was born in the year | The successor of Ulysses S. Grant as president was born in the year |
| needed bridge / answer | Johnson / 1808 | Hayes / 1822 |
| continuation | ' 1809. Question: Who was the' | ' 1822. Question: Who was the' |
| model top-5 next | ' ', ' that', ' before', ' of', ' the' | ' ', ' that', ' of', ' $', ' the' |
| jpp top-10 | L28 (N rank 64, S rank 13458): represented, before, immediately, mentioned, indicated, depicted, of, ending, \n, prior | L28 (N rank 9068, S rank 48): represented, immediately, indicated, following, \n, mentioned, of, Grant, before, ending |
| A top-10 | L24 (N rank 14, S rank 3199): birth, the, born, Thomas, Taylor, year, New, his, same, adoption | L24 (N rank 2002, S rank 11): birth, the, born, Taylor, New, Thomas, his, year, James, adoption |

## tp-0110 Raiders of the Lost Ark (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The lead actor of the film Raiders of the Lost Ark was born in the city of | The composer of the score of the film Raiders of the Lost Ark was born in the city of |
| needed bridge / answer | Ford / Chicago | Williams / New York |
| continuation | ' Indianapolis. Question: What is the lead actor of the' | ' Budapest. Question: What is the score of the film' |
| model top-5 next | ' Indianapolis', ' Chicago', ' Los', ' London', ' New' | ' Budapest', ' Vienna', ' Los', ' London', ' Berlin' |
| jpp top-10 | L28 (N rank 107, S rank 261): Indianapolis, Indiana, Cincinnati, Sacramento, Chicago, Milwaukee, Cleveland, Athens, Ohio, Atlanta | L20 (N rank 217, S rank 1075): City, Music, musical, Town, Sound, 的音乐, Stadt, musician, 音乐, birth |
| A top-10 | L24 (N rank 4, S rank 2): actor, _Indiana [S]_, John, **Harrison [N]**, Hollywood, James, George, Gary, Steven, David | L20 (N rank 5, S rank 341): composer, Carl, Vienna, George, **John [N]**, Los, David, B, Hans, Ludwig |

## tp-0196 Iron Man (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the 2008 film Iron Man was born in the year | The lead actor of the 2008 film Iron Man was born in the year |
| needed bridge / answer | Favreau / 1966 | Downey / 1965 |
| continuation | ' 1960. Question: Who directed the' | ' 1965. Question: Who is the' |
| model top-5 next | ' ', ' of', ' that', ' before', ' the' | ' ', ' of', ' that', ' before', ' the' |
| jpp top-10 | L24 (N rank 4730, S rank 1518): Y, (Y, /Y, -Y, Year, [Y, .Y, =Y, Ye, Yer | L4 (N rank 549, S rank 11617): year, of, yearly, in, the, for, and, as, by, at |
| A top-10 | L4 (N rank 32000, S rank 305): New, year, Y, Titanic, the, James, a, X, Leonardo, America | L16 (N rank 35, S rank 32000): birth, year, age, James, born, Henry, New, a, decade, William |

## tp-0143 Whiplash (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Whiplash was born in the city of | The lead actor of the film Whiplash was born in the city of |
| needed bridge / answer | Chazelle / Providence | Teller / Downingtown |
| continuation | ' Los Angeles. Question: What is the director of the' | ' New York. Question: What is the lead actor of' |
| model top-5 next | ' Los', ' New', ' Chicago', ' Cleveland', ' Detroit' | ' New', ' Los', ' Chicago', ' Detroit', ' Philadelphia' |
| jpp top-10 | L28 (N rank 1608, S rank 5865): Detroit, Cleveland, Philadelphia, Los, Sacramento, Chicago, Pasadena, Boston, Cincinnati, San | L12 (N rank 165, S rank 10757): city, cities, town, -city, (city, municipality, downtown, municipal, urban, local |
| A top-10 | L20 (N rank 734, S rank 835): Los, director, actor, Steven, Oscar, Michael, birth, John, David, Hollywood | L8 (N rank 145, S rank 5970): San, Seattle, Memphis, Detroit, Cleveland, California, Chicago, Atlanta, Sydney, Tokyo |

## tp-0285 Fall Out Boy (band; was born in the year; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The lead singer of the band Fall Out Boy was born in the year | The bassist of the band Fall Out Boy was born in the year |
| needed bridge / answer | Stump / 1984 | Wentz / 1979 |
| continuation | ' 1983. Question: What is the' | ' 1980. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' the', ' **' | ' ', ' of', ' that', ' the', ' **' |
| jpp top-10 | L28 (N rank 552, S rank 2654): represented, ending, end, of, before, nineteen, -end, \n, ended, mentioned | L28 (N rank 2511, S rank 692): represented, ending, of, end, before, mentioned, \n, nineteen, ended, -end |
| A top-10 | L8 (N rank 880, S rank 5959): year, New, birth, James, John, Oliver, Adam, George, a, date | L28 (N rank 1400, S rank 1363): the, birth, year, Y, X, New, family, millennium, baseball, age |

## tp-0081 The Devil Wears Prada (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Devil Wears Prada was born in the year | The director of the film The Devil Wears Prada was born in the year |
| needed bridge / answer | Weisberger / 1977 | Frankel / 1959 |
| continuation | ' 1960. Question: Who wrote the' | ' 1950. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' $' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L28 (N rank 11774, S rank 541): represented, ending, before, mentioned, indicated, of, nineteen, \n, described, depicted | L28 (N rank 325, S rank 16057): represented, ending, before, end, of, mentioned, ended, \n, indicated, when |
| A top-10 | L16 (N rank 3859, S rank 36): birth, James, year, Henry, age, born, William, biography, John, Oscar | L20 (N rank 6, S rank 10263): birth, biography, millennium, age, born, **Frank [N]**, year, X, Jane, John |

## tp-0205 Annie Hall (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Annie Hall was born in the year | The lead actress of the film Annie Hall was born in the year |
| needed bridge / answer | Allen / 1935 | Keaton / 1946 |
| continuation | ' 1934. Question: Who directed the' | ' 1942. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' before' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L4 (N rank 4537, S rank 32000): year, of, in, yearly, the, for, and, at, by, as | L24 (N rank 2575, S rank 13184): Y, (Y, /Y, -Y, Year, [Y, .Y, =Y, Ye, Yer |
| A top-10 | L8 (N rank 546, S rank 4329): birth, Oliver, year, John, date, James, biography, Nelson, Adam, age | L12 (N rank 2998, S rank 1443): birth, Jane, age, born, year, James, a, biography, photography, Oscar |

## tp-0047 Goldfinger (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel Goldfinger was born in the year | The director of the film Goldfinger was born in the year |
| needed bridge / answer | Fleming / 1908 | Hamilton / 1922 |
| continuation | ' 1912. Question: What is the' | ' 1928. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' before' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L8 (N rank 8814, S rank 28338): year, /year, -year, yearly, calendar, (year, epoch, of, century, annually | L4 (N rank 6150, S rank 16292): year, of, in, yearly, the, for, and, at, by, as |
| A top-10 | L8 (N rank 235, S rank 1859): James, birth, Oliver, John, year, biography, George, Jane, a, Edward | L24 (N rank 1807, S rank 652): birth, the, born, Y, year, Taylor, Greg, football, New, James |

## tp-0105 Gladiator (film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Gladiator was born in the country of | The lead actor of the film Gladiator was born in the country of |
| needed bridge / answer | Scott / England | Crowe / New Zealand |
| continuation | ' Italy. Question: What is the director of the film' | ' the United States. Question: What is the lead actor' |
| model top-5 next | ' Italy', ' the', ' birth', ' Ireland', ' Canada' | ' the', ' England', ' birth', ' Ireland', ' Italy' |
| jpp top-10 | L24 (N rank 1849, S rank 3541): birth, born, Germany, 出生, United, Romania, origin, Canada, Yugoslavia, France | L24 (N rank 2763, S rank 1661): birth, born, origin, Romania, United, 出生, Germany, Canada, England, Yugoslavia |
| A top-10 | L20 (N rank 213, S rank 2064): United, Australia, Canada, France, Austria, England, Italy, USA, Europe, Ben | L16 (N rank 1272, S rank 407): Austria, Canada, Australia, England, Sweden, Switzerland, the, Belgium, Ben, Europe |

## tp-0420 Queen Elizabeth I (person; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The father of Queen Elizabeth I was born in the city of | The successor of Queen Elizabeth I was born in the city of |
| needed bridge / answer | Henry VIII / Greenwich | James I / Edinburgh |
| continuation | ' Greenwich. Question: What is the name of the city' | ' London. Question: Who was the successor of Queen Elizabeth' |
| model top-5 next | ' Greenwich', ' London', ' York', ' Windsor', ' Westminster' | ' London', ' Edinburgh', ' Greenwich', ' York', ' Plymouth' |
| jpp top-10 | L24 (N rank 141, S rank 323): royal, Tud, Queen, Elizabeth, London, roy, King, birth, royalty, 王室 | L28 (N rank 42, S rank 490): London, England, Yorkshire, Leicester, Southampton, Nottingham, Edinburgh, Scotland, 伦敦, Sheffield |
| A top-10 | L20 (N rank 3, S rank 20): birth, England, **Henry [N]**, Charles, William, Elizabeth, George, London, Richard, King | L24 (N rank 4, S rank 14): England, Elizabeth, Queen, **James [N]**, London, William, birth, Mary, Windsor, monarch |

## tp-0038 Rosemary's Baby (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel Rosemary's Baby was born in the year | The director of the film Rosemary's Baby was born in the year |
| needed bridge / answer | Levin / 1929 | Polanski / 1933 |
| continuation | ' 1920. Question: What is the' | ' 1924. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', ' before', ' the' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L28 (N rank 10464, S rank 815): represented, indicated, before, mentioned, depicted, nineteen, ending, described, \n, end | L20 (N rank 170, S rank 32000): Year, Y, /Y, (Y, =Y, [Y, Century, yr, York, decade |
| A top-10 | L12 (N rank 6196, S rank 695): birth, Jane, age, born, biography, James, Henry, year, Oscar, death | L20 (N rank 285, S rank 17840): birth, biography, born, millennium, year, X, Frank, Jane, age, James |

## tp-0310 Canada (country; is home to the NHL team called the; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The capital of Canada is home to the NHL team called the | The largest city of Canada is home to the NHL team called the |
| needed bridge / answer | Ottawa / Senators | Toronto / Maple Leafs |
| continuation | ' Ottawa Senators. Question: What is the capital of Canada' | ' Toronto Maple Leafs. Question: What is the largest city' |
| model top-5 next | ' Ottawa', ' Toronto', ' Senators', '\\n', ' **' | ' Toronto', ' Maple', ' Montreal', ' Ottawa', '\\n' |
| jpp top-10 | L20 (N rank 1, S rank 3): **Ottawa [N]**, Canadian, _Toronto [S]_, Canada, hockey, Montreal, Winnipeg, Vancouver, Edmonton, Canadiens | L20 (N rank 1, S rank 4): **Toronto [N]**, Canadian, Canada, _Ottawa [S]_, Vancouver, Montreal, Winnipeg, hockey, Edmonton, Canucks |
| A top-10 | L28 (N rank 1, S rank 4): **Ottawa [N]**, hockey, Canada, _Toronto [S]_, Canadiens, Capitals, Maple, Montreal, NHL, Canucks | L8 (N rank 1, S rank 6): **Toronto [N]**, Montreal, NHL, hockey, Vancouver, _Ottawa [S]_, St, Winnipeg, Red, Maple |
