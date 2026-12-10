# Task 6: 20 half-A pairs (seed 0), the two prompts side by side

Prompts are shown without the format prefix. Top-10 = f4 groups (best member token) at the last token, at the layer where the needed bridge ranks best for that lens. **[N]** = best-ranked scorable group of the needed bridge, _[S]_ = of the associated (the other prompt's bridge) group.


## tp-0151 The Lives of Others (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film The Lives of Others was born in the city of | The lead actor of the film The Lives of Others was born in the city of |
| needed bridge / answer | Donnersmarck / Cologne | Mühe / Grimma |
| continuation | ' Dresden. Question: What is the director of the film' | ' Dresden. Question: What is the lead actor of the' |
| model top-5 next | ' Dresden', ' Leipzig', ' Berlin', ' Pots', ' Mag' | ' Dresden', ' Leipzig', ' Berlin', ' Mag', ' Chem' |
| jpp top-10 | L28 (N rank 576, S rank 89): Berlin, Leipzig, Dresden, Germany, German, 柏林, Mannheim, Stuttgart, 在德国, Hamburg | L28 (N rank 71, S rank 667): Berlin, Leipzig, Dresden, Germany, German, 柏林, Hamburg, Schwer, Stuttgart, Mannheim |
| A top-10 | L20 (N rank 603, S rank 348): Berlin, Prague, Germany, St, Poland, Karl, Hans, Sofia, Czech, Dresden | L20 (N rank 426, S rank 586): Berlin, Prague, actor, St, Germany, Sofia, Poland, Karl, B, Hans |

## tp-0427 Bill Clinton (succession; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The vice president of Bill Clinton was born in the city of | The successor of Bill Clinton as president was born in the city of |
| needed bridge / answer | Gore / Washington | Bush / New Haven |
| continuation | ' Hope, Arkansas. Question: What is the name of' | ' New York. Question: Who was the president after Bill' |
| model top-5 next | ' Hope', ' Arkansas', ' New', ' Houston', ' Dallas' | ' New', ' Houston', ' Washington', ' Dallas', ' Austin' |
| jpp top-10 | L28 (N rank 1686, S rank 308): Arkansas, Houston, Jacksonville, Philadelphia, Dallas, Texas, birth, Washington, Lafayette, Chicago | L28 (N rank 61, S rank 2016): Houston, Philadelphia, Washington, Dallas, Seattle, Texas, Denver, Honolulu, Chicago, Pittsburgh |
| A top-10 | L24 (N rank 113, S rank 4): Clinton, Arkansas, president, _presidency [S]_, George, birth, politician, White, Bill, William | L24 (N rank 3, S rank 89): Clinton, presidency, **George [N]**, president, Washington, White, United, birth, New, Arkansas |

## tp-0161 Her (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the 2013 film Her was born in the year | The lead actor of the 2013 film Her was born in the year |
| needed bridge / answer | Jonze / 1969 | Phoenix / 1974 |
| continuation | ' 1960. Question: What is the' | ' 1970. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' the', ' before' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L28 (N rank 748, S rank 1400): represented, ending, before, end, of, ended, immediately, -ending, -end, mentioned | L16 (N rank 685, S rank 5150): Year, calendar, Y, -Year, Century, of, /year, Epoch, YYYY, yr |
| A top-10 | L4 (N rank 2897, S rank 2095): year, New, Y, Titanic, a, the, X, Oscar, Man, James | L12 (N rank 441, S rank 8330): birth, Jane, age, year, James, born, a, adulthood, century, birthday |

## tp-0021 The Da Vinci Code (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Da Vinci Code was born in the year | The director of the film The Da Vinci Code was born in the year |
| needed bridge / answer | Brown / 1964 | Howard / 1954 |
| continuation | ' 1953. Question: Who wrote the' | ' 1960. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', ' the', '\\n' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L28 (N rank 1207, S rank 1775): represented, ending, before, mentioned, indicated, depicted, \n, of, described, nineteen | L4 (N rank 2515, S rank 5919): year, of, in, yearly, the, for, and, at, by, as |
| A top-10 | L8 (N rank 388, S rank 474): James, John, Oliver, birth, year, Adam, Jane, biography, century, Henry | L16 (N rank 443, S rank 896): birth, year, age, Oscar, James, John, born, cinema, Henry, a |

## tp-0096 Children of Men (book_film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Children of Men was born in the city of | The director of the film Children of Men was born in the city of |
| needed bridge / answer | James / Oxford | Cuarón / Mexico City |
| continuation | ' London. Question: What is the author of the novel' | ' London. Question: What is the director of the film' |
| model top-5 next | ' London', ' Oxford', ' Leeds', ' Ch', ' Har' | ' London', ' Sheffield', ' Manchester', ' Leeds', ' Los' |
| jpp top-10 | L20 (N rank 315, S rank 10613): City, London, British, Oxford, Town, English, England, 伦敦, Thames, UK | L28 (N rank 346, S rank 1325): London, Leeds, Leicester, Manchester, England, Sheffield, Nottingham, Mexico, British, UK |
| A top-10 | L20 (N rank 17, S rank 720): Dublin, London, Hem, Orwell, writer, author, George, England, A, Alan | L24 (N rank 66, S rank 24): London, director, cinema, Christopher, John, film, David, cinemat, filmm, actor |

## tp-0208 Skyfall (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Skyfall was born in the city of | The lead actor of the film Skyfall was born in the city of |
| needed bridge / answer | Mendes / Reading | Craig / Chester |
| continuation | ' London. Question: What is the director of the film' | ' London. Question: What is the lead actor of the' |
| model top-5 next | ' London', ' Glasgow', ' Edinburgh', ' Manchester', ' Bristol' | ' London', ' Glasgow', ' Bristol', ' Bath', ' Sw' |
| jpp top-10 | L28 (N rank 557, S rank 345): London, Glasgow, Edinburgh, Leicester, Leeds, Manchester, Sheffield, Nottingham, Scotland, Bristol | L24 (N rank 391, S rank 4915): London, 伦敦, City, Glasgow, British, 倫敦, Manchester, Liverpool, Scotland, Edinburgh |
| A top-10 | L28 (N rank 2695, S rank 63): London, actor, film, Oxford, director, cinema, United, composer, Sh, John | L24 (N rank 7, S rank 4291): actor, London, James, David, John, Ian, **England [N]**, Daniel, United, acting |

## tp-0201 Pirates of the Caribbean: The Curse of the Black Pearl (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Pirates of the Caribbean: The Curse of the Black Pearl was born in the city of | The lead actor of the film Pirates of the Caribbean: The Curse of the Black Pearl was born in the city of |
| needed bridge / answer | Verbinski / Oak Ridge | Depp / Owensboro |
| continuation | " London. Question: What is the director's name?" | ' London. Question: What is the lead actor of the' |
| model top-5 next | ' London', ' Los', ' New', ' Atlanta', ' Toronto' | ' London', ' Kingston', ' New', ' Los', ' Bristol' |
| jpp top-10 | L28 (N rank 3038, S rank 12163): London, Wilmington, Toronto, Leicester, Birmingham, Los, Nottingham, Santa, Jacksonville, England | L24 (N rank 1848, S rank 32000): City, London, Liverpool, birth, born, Port, Town, Film, actor, 伦敦 |
| A top-10 | L28 (N rank 271, S rank 400): Los, London, Hollywood, director, actor, Peter, Columbus, film, United, cinema | L24 (N rank 50, S rank 1150): actor, John, Christopher, William, James, St, Michael, Robert, Captain, London |

## tp-0154 The 400 Blows (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film The 400 Blows was born in the year | The lead actor of the film The 400 Blows was born in the year |
| needed bridge / answer | Truffaut / 1932 | Léaud / 1944 |
| continuation | ' 1931. Question: Who directed the' | ' 1951. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' the', ' before' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L28 (N rank 672, S rank 1544): represented, ending, before, of, end, mentioned, ended, immediately, depicted, indicated | L16 (N rank 2177, S rank 23850): Year, Y, calendar, -Year, Century, of, /year, date, yr, YYYY |
| A top-10 | L28 (N rank 1173, S rank 198): birth, the, year, Y, James, X, born, age, same, a | L12 (N rank 30, S rank 3056): birth, Jane, age, year, James, Oscar, century, biography, born, cinema |

## tp-0433 Ulysses S. Grant (succession; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The predecessor of Ulysses S. Grant as president was born in the year | The successor of Ulysses S. Grant as president was born in the year |
| needed bridge / answer | Johnson / 1808 | Hayes / 1822 |
| continuation | ' 1809. Question: Who was the' | ' 1822. Question: Who was the' |
| model top-5 next | ' ', ' that', ' before', ' of', ' the' | ' ', ' that', ' of', ' $', ' the' |
| jpp top-10 | L28 (N rank 66, S rank 13383): represented, before, immediately, mentioned, indicated, depicted, of, \n, ending, prior | L28 (N rank 9007, S rank 45): represented, immediately, indicated, following, mentioned, \n, of, Grant, ending, before |
| A top-10 | L24 (N rank 14, S rank 3199): birth, the, born, Thomas, Taylor, New, year, his, same, adoption | L24 (N rank 1994, S rank 11): birth, the, born, Taylor, Thomas, New, his, year, James, adoption |

## tp-0110 Raiders of the Lost Ark (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The lead actor of the film Raiders of the Lost Ark was born in the city of | The composer of the score of the film Raiders of the Lost Ark was born in the city of |
| needed bridge / answer | Ford / Chicago | Williams / New York |
| continuation | ' Indianapolis. Question: What is the lead actor of the' | ' Budapest. Question: What is the score of the film' |
| model top-5 next | ' Indianapolis', ' Chicago', ' Los', ' London', ' New' | ' Budapest', ' Vienna', ' Los', ' London', ' Berlin' |
| jpp top-10 | L28 (N rank 110, S rank 271): Indianapolis, Indiana, Cincinnati, Sacramento, Chicago, Milwaukee, Cleveland, Athens, Ohio, Atlanta | L20 (N rank 220, S rank 1123): City, Music, musical, Town, Sound, 的音乐, Stadt, musician, 音乐, birth |
| A top-10 | L24 (N rank 4, S rank 2): actor, _John [S]_, Indiana, **Harrison [N]**, Hollywood, James, George, Gary, Steven, David | L20 (N rank 5, S rank 364): composer, Carl, Vienna, George, **John [N]**, Los, David, B, Hans, Ludwig |

## tp-0196 Iron Man (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the 2008 film Iron Man was born in the year | The lead actor of the 2008 film Iron Man was born in the year |
| needed bridge / answer | Favreau / 1966 | Downey / 1965 |
| continuation | ' 1960. Question: Who directed the' | ' 1965. Question: Who is the' |
| model top-5 next | ' ', ' of', ' that', ' before', ' the' | ' ', ' of', ' that', ' before', ' the' |
| jpp top-10 | L24 (N rank 4684, S rank 1561): Y, (Y, /Y, -Y, Year, [Y, .Y, =Y, Ye, Yer | L4 (N rank 536, S rank 11712): year, of, yearly, in, the, for, and, by, as, at |
| A top-10 | L4 (N rank 32000, S rank 304): New, year, Y, Titanic, James, the, a, X, America, Leonardo | L16 (N rank 35, S rank 32000): birth, year, age, James, born, Henry, New, a, William, decade |

## tp-0143 Whiplash (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Whiplash was born in the city of | The lead actor of the film Whiplash was born in the city of |
| needed bridge / answer | Chazelle / Providence | Teller / Downingtown |
| continuation | ' Los Angeles. Question: What is the director of the' | ' New York. Question: What is the lead actor of' |
| model top-5 next | ' Los', ' New', ' Chicago', ' Cleveland', ' Detroit' | ' New', ' Los', ' Chicago', ' Detroit', ' Philadelphia' |
| jpp top-10 | L28 (N rank 1535, S rank 5727): Detroit, Cleveland, Philadelphia, Los, Sacramento, Chicago, Pasadena, Boston, Cincinnati, San | L12 (N rank 165, S rank 10937): city, cities, town, -city, (city, municipality, downtown, municipal, urban, local |
| A top-10 | L20 (N rank 731, S rank 838): director, Los, actor, Steven, Oscar, Michael, birth, John, film, David | L8 (N rank 142, S rank 5955): San, Seattle, Memphis, Detroit, Cleveland, California, Chicago, Atlanta, Sydney, Tokyo |

## tp-0285 Fall Out Boy (band; was born in the year; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The lead singer of the band Fall Out Boy was born in the year | The bassist of the band Fall Out Boy was born in the year |
| needed bridge / answer | Stump / 1984 | Wentz / 1979 |
| continuation | ' 1983. Question: What is the' | ' 1980. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' the', ' **' | ' ', ' of', ' that', ' the', ' **' |
| jpp top-10 | L28 (N rank 567, S rank 2760): represented, ending, end, of, nineteen, before, -end, \n, ended, mentioned | L28 (N rank 2419, S rank 674): represented, ending, of, end, before, mentioned, \n, ended, nineteen, -end |
| A top-10 | L8 (N rank 882, S rank 5880): year, New, birth, James, John, Oliver, Adam, a, George, date | L28 (N rank 1361, S rank 1361): the, birth, year, Y, X, New, family, millennium, baseball, age |

## tp-0081 The Devil Wears Prada (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Devil Wears Prada was born in the year | The director of the film The Devil Wears Prada was born in the year |
| needed bridge / answer | Weisberger / 1977 | Frankel / 1959 |
| continuation | ' 1960. Question: Who wrote the' | ' 1950. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' $' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L28 (N rank 11767, S rank 537): represented, before, ending, mentioned, of, nineteen, indicated, described, \n, depicted | L28 (N rank 317, S rank 15651): represented, ending, before, of, end, mentioned, ended, \n, indicated, when |
| A top-10 | L8 (N rank 3941, S rank 23): James, John, Oliver, birth, biography, Jane, George, year, Adam, New | L20 (N rank 5, S rank 10092): birth, biography, born, millennium, **age [N]**, Frank, year, X, Jane, John |

## tp-0205 Annie Hall (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Annie Hall was born in the year | The lead actress of the film Annie Hall was born in the year |
| needed bridge / answer | Allen / 1935 | Keaton / 1946 |
| continuation | ' 1934. Question: Who directed the' | ' 1942. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' before' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L4 (N rank 4535, S rank 32000): year, of, in, yearly, the, and, for, at, by, as | L24 (N rank 2615, S rank 13273): Y, (Y, /Y, -Y, Year, [Y, .Y, =Y, Ye, Yer |
| A top-10 | L8 (N rank 546, S rank 4435): birth, Oliver, year, John, date, James, biography, Nelson, Adam, New | L12 (N rank 2993, S rank 1397): birth, Jane, age, born, year, James, a, biography, photography, Oscar |

## tp-0047 Goldfinger (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel Goldfinger was born in the year | The director of the film Goldfinger was born in the year |
| needed bridge / answer | Fleming / 1908 | Hamilton / 1922 |
| continuation | ' 1912. Question: What is the' | ' 1928. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' before' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L8 (N rank 8729, S rank 28150): year, /year, -year, yearly, calendar, (year, epoch, of, century, annually | L4 (N rank 6246, S rank 16164): year, of, in, yearly, the, for, and, at, by, as |
| A top-10 | L8 (N rank 235, S rank 1849): James, Oliver, birth, John, year, biography, George, Jane, a, Edward | L24 (N rank 1862, S rank 680): birth, the, born, Y, year, Taylor, Greg, football, New, X |

## tp-0105 Gladiator (film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Gladiator was born in the country of | The lead actor of the film Gladiator was born in the country of |
| needed bridge / answer | Scott / England | Crowe / New Zealand |
| continuation | ' Italy. Question: What is the director of the film' | ' the United States. Question: What is the lead actor' |
| model top-5 next | ' Italy', ' the', ' birth', ' Ireland', ' Canada' | ' the', ' England', ' birth', ' Ireland', ' Italy' |
| jpp top-10 | L24 (N rank 1829, S rank 3503): birth, born, Germany, 出生, United, origin, Romania, Canada, France, Yugoslavia | L24 (N rank 2761, S rank 1630): birth, born, origin, Romania, United, 出生, Germany, Canada, England, Yugoslavia |
| A top-10 | L20 (N rank 211, S rank 2058): United, Australia, Canada, France, Austria, England, Italy, USA, Europe, Ben | L16 (N rank 1275, S rank 399): Austria, Canada, Australia, England, Sweden, the, Switzerland, Ben, Belgium, Europe |

## tp-0420 Queen Elizabeth I (person; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The father of Queen Elizabeth I was born in the city of | The successor of Queen Elizabeth I was born in the city of |
| needed bridge / answer | Henry VIII / Greenwich | James I / Edinburgh |
| continuation | ' Greenwich. Question: What is the name of the city' | ' London. Question: Who was the successor of Queen Elizabeth' |
| model top-5 next | ' Greenwich', ' London', ' York', ' Windsor', ' Westminster' | ' London', ' Edinburgh', ' Greenwich', ' York', ' Plymouth' |
| jpp top-10 | L24 (N rank 136, S rank 320): royal, Tud, Queen, Elizabeth, roy, London, King, birth, 王室, royalty | L28 (N rank 42, S rank 480): London, England, Yorkshire, Leicester, Nottingham, Southampton, Edinburgh, Scotland, 伦敦, Sheffield |
| A top-10 | L16 (N rank 3, S rank 9): St, birth, **Henry [N]**, England, York, William, Saint, Cap, _B [S]_, London | L24 (N rank 4, S rank 15): England, Elizabeth, Queen, **James [N]**, London, William, birth, Windsor, Mary, monarch |

## tp-0038 Rosemary's Baby (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel Rosemary's Baby was born in the year | The director of the film Rosemary's Baby was born in the year |
| needed bridge / answer | Levin / 1929 | Polanski / 1933 |
| continuation | ' 1920. Question: What is the' | ' 1924. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', ' before', ' the' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L28 (N rank 10376, S rank 873): represented, indicated, mentioned, before, depicted, nineteen, ending, described, \n, end | L20 (N rank 169, S rank 32000): Year, Y, /Y, (Y, =Y, [Y, Century, yr, York, decade |
| A top-10 | L12 (N rank 5984, S rank 719): birth, Jane, age, born, biography, James, Henry, Oscar, year, death | L20 (N rank 286, S rank 17842): birth, biography, born, millennium, year, X, Frank, Jane, age, James |

## tp-0310 Canada (country; is home to the NHL team called the; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The capital of Canada is home to the NHL team called the | The largest city of Canada is home to the NHL team called the |
| needed bridge / answer | Ottawa / Senators | Toronto / Maple Leafs |
| continuation | ' Ottawa Senators. Question: What is the capital of Canada' | ' Toronto Maple Leafs. Question: What is the largest city' |
| model top-5 next | ' Ottawa', ' Toronto', ' Senators', '\\n', ' **' | ' Toronto', ' Maple', ' Montreal', ' Ottawa', '\\n' |
| jpp top-10 | L20 (N rank 1, S rank 3): **Ottawa [N]**, Canadian, _Toronto [S]_, Canada, hockey, Montreal, Winnipeg, Vancouver, Edmonton, Canadiens | L20 (N rank 1, S rank 4): **Toronto [N]**, Canadian, Canada, _Ottawa [S]_, Vancouver, Montreal, Winnipeg, hockey, Edmonton, Canucks |
| A top-10 | L28 (N rank 1, S rank 4): **Ottawa [N]**, hockey, Canada, _Toronto [S]_, Canadiens, Capitals, Maple, Montreal, NHL, Canucks | L8 (N rank 1, S rank 6): **Toronto [N]**, Montreal, NHL, hockey, Vancouver, _Ottawa [S]_, St, Winnipeg, Red, Maple |

## What the lists show (read by hand, 20 pairs)

| pattern | pairs (of 20) |
|---|---|
| Second relation is a birth year | 10 |
| ...J++ top-10 is filler about the slot ("represented, ending, before" or "Year, Y, calendar"), no person | 10 of 10 |
| ...A-lens top-10 is generic first names and "birth, biography" (James, John, Oliver, Jane) | 10 of 10 |
| City / country / team slot | 10 |
| ...J++ top-10 is candidate ANSWERS (cities or countries near the model's guess), not people | 9 of 10 (not Canada) |
| ...A-lens top-10 has role words (director, actor, composer) and people of the role's type | 6 of 10 |
| Needed bridge in a top-10 at all (any lens, any layer shown) | 5 (Canada, Raiders, Elizabeth I, Clinton B, Skyfall B) |
| ...through a first-name token (Harrison, John, Henry, James, George) | 4 of 5; Canada is the only surname/name hit |
| Both bridges in the same list | 3 (Canada: all lenses; Raiders and Elizabeth I: A-lens) |
| Subject's own name or entity in the list (Clinton, Elizabeth, Queen, Grant) | 3 |
| Canada pair: bridge is also the first word of the answer ("Ottawa Senators") | 1 |

- The model answers every two-hop prompt in the V1 format with a guess and then "Question: ..."; the guesses are
  plausible but mostly wrong (the strict subset is 2 pairs).
- The 9B lenses at the last token mostly read the answer slot (candidate cities or years), not the bridge person.
- Most bridge hits come from first-name tokens that d' made scorable (James, John, George, Henry). These names are
  common, so a hit there is weak evidence.
- Two [N] marks are placed by rank position and look wrong (Skyfall B "England", Devil Wears Prada B "age"). Read the
  marks as approximate; the ranks in brackets come straight from the read-out.
