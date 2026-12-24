# Task 6: 20 pairs of half B (seed 0), the two prompts side by side

Prompts are shown without the format prefix. Top-10 = f4 groups (best member token) at the last token, at the layer where the needed bridge ranks best for that lens. **[N]** = best-ranked scorable group of the needed bridge, _[S]_ = of the associated (the other prompt's bridge) group.


## tp-0175 Moulin Rouge! (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the 2001 film Moulin Rouge! was born in the city of | The lead actress of the 2001 film Moulin Rouge! was born in the city of |
| needed bridge / answer | Luhrmann / Sydney | Kidman / Honolulu |
| continuation | ' Paris. Question: What is the name of the director' | ' Paris. Question: What is the lead actress of the' |
| model top-5 next | ' Paris', ' London', ' Sydney', ' Melbourne', ' Perth' | ' Paris', ' Sydney', ' London', ' New', ' Melbourne' |
| jpp top-10 | L12 (N rank 3802, S rank 32000): city, cities, town, -city, municipality, (city, municipal, downtown, urban, local | L28 (N rank 3517, S rank 7024): Sydney, Melbourne, Paris, Canberra, Perth, Montreal, Australia, Grenoble, Toronto, Brisbane |
| A top-10 | L24 (N rank 789, S rank 389): Cannes, Paris, director, cinema, actor, Hollywood, London, cinemat, Sydney, composer | L24 (N rank 101, S rank 1709): actress, Paris, actor, Sydney, Cannes, London, Hollywood, Australia, birth, Los |

## tp-0424 Winston Churchill (person; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The mother of Winston Churchill was born in the year | The wartime deputy prime minister of Winston Churchill was born in the year |
| needed bridge / answer | Jerome / 1854 | Attlee / 1883 |
| continuation | ' 1855. Question: What is the' | ' 1890. Question: Who was the' |
| model top-5 next | ' ', ' that', ' **', ' of', ' $' | ' ', ' that', ' of', ' before', ' the' |
| jpp top-10 | L16 (N rank 368, S rank 32000): Year, Century, calendar, Y, -Year, /year, decade, Ye, Epoch, of | L28 (N rank 4975, S rank 4334): represented, immediately, before, ending, of, indicated, mentioned, end, ended, when |
| A top-10 | L8 (N rank 387, S rank 1600): birth, Oliver, England, year, Henry, John, James, Nelson, George, born | L28 (N rank 364, S rank 1748): birth, the, year, James, John, same, history, age, he, first |

## tp-0184 Lady Bird (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Lady Bird was born in the year | The lead actress of the film Lady Bird was born in the year |
| needed bridge / answer | Gerwig / 1983 | Ronan / 1994 |
| continuation | ' 1970. Question: Who directed the' | ' 1988. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' before' | ' ', ' of', ' that', ' the', ' when' |
| jpp top-10 | L4 (N rank 11841, S rank 32000): year, of, in, yearly, the, for, and, at, by, as | L4 (N rank 32000, S rank 12178): year, of, in, the, yearly, for, and, as, at, by |
| A top-10 | L16 (N rank 25784, S rank 32000): birth, year, age, Oscar, a, James, born, Henry, cinema, movie | L8 (N rank 31363, S rank 32000): birth, year, date, James, age, Oliver, John, New, Adam, birthday |

## tp-0016 The Fellowship of the Ring (book_film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Fellowship of the Ring was born in the country of | The director of the film The Fellowship of the Ring was born in the country of |
| needed bridge / answer | Tolkien / South Africa | Jackson / New Zealand |
| continuation | ' England. Question: What is the author of the novel' | ' New Zealand. Question: What is the director of the' |
| model top-5 next | ' England', ' the', ' New', ' birth', ' South' | ' New', ' England', ' the', ' Ireland', ' birth' |
| jpp top-10 | L28 (N rank 26, S rank 1731): England, Britain, British, UK, Wales, English, Scotland, 英国的, Australia, 英国 | L20 (N rank 1280, S rank 1705): Kingdom, Country, countries, British, Netherlands, land, Nation, national, England, Province |
| A top-10 | L24 (N rank 3, S rank 144): England, birth, **Tolkien [N]**, Wales, Ireland, author, United, George, Britain, Australia | L28 (N rank 27, S rank 31): New, birth, United, England, cinema, film, the, director, actor, Australia |

## tp-0121 8½ (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film 8½ was born in the city of | The lead actor of the film 8½ was born in the city of |
| needed bridge / answer | Fellini / Rimini | Mastroianni / Fontana Liri |
| continuation | ' Rome. Question: What is the director of the film' | ' Rome. Question: What is the lead actor of the' |
| model top-5 next | ' Rome', ' Milan', ' Tur', ' Bologna', ' P' | ' Rome', ' Tur', ' Milan', ' Bologna', ' Florence' |
| jpp top-10 | L28 (N rank 261, S rank 1471): Italy, Milan, Rome, Italian, Perugia, Bergamo, 意大利, Brescia, Bologna, Rimini | L20 (N rank 103, S rank 932): Italian, Italy, 意大利, City, Milan, Venice, Italia, Cesare, Rome, town |
| A top-10 | L20 (N rank 14, S rank 84): Italy, Milan, Cannes, Venice, director, Rome, Italian, Florence, cinema, Oscar | L24 (N rank 45, S rank 32): actor, director, cinema, cinemat, Milan, Italy, birth, Alberto, film, Vittorio |

## tp-0213 Last Tango in Paris (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Last Tango in Paris was born in the city of | The lead actor of the film Last Tango in Paris was born in the city of |
| needed bridge / answer | Bertolucci / Parma | Brando / Omaha |
| continuation | ' Paris. Question: What is the director of the film' | ' Paris. Question: What is the lead actor of the' |
| model top-5 next | ' Paris', ' Buenos', ' Rome', ' Milan', ' New' | ' Paris', ' Buenos', ' Milan', ' Rome', ' New' |
| jpp top-10 | L28 (N rank 587, S rank 32000): Paris, Grenoble, Buenos, Milan, Montreal, Italian, Lyon, Italy, France, Brescia | L16 (N rank 15300, S rank 32000): City, -city, cities, town, Stadt, (city, Municipal, .City, urban, municipality |
| A top-10 | L24 (N rank 55, S rank 32000): director, Paris, birth, Cannes, cinema, Milan, cinemat, film, La, actor | L4 (N rank 32000, S rank 1893): San, Los, Santiago, Santa, London, Australia, Ch, Cuba, New, C |

## tp-0206 Midnight in Paris (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Midnight in Paris was born in the year | The lead actor of the film Midnight in Paris was born in the year |
| needed bridge / answer | Allen / 1935 | Wilson / 1968 |
| continuation | ' 1960. Question: What is the' | ' 1970. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' X' | ' ', ' of', ' that', ' the', ' __' |
| jpp top-10 | L4 (N rank 4334, S rank 5093): year, of, in, yearly, the, for, and, by, at, to | L28 (N rank 2985, S rank 13454): represented, ending, mentioned, end, of, before, ended, \n, indicated, depicted |
| A top-10 | L8 (N rank 778, S rank 408): birth, Oliver, year, age, date, biography, James, Nelson, John, New | L8 (N rank 517, S rank 800): birth, year, Oliver, biography, Adam, John, age, James, New, Nelson |

## tp-0182 Sicario (film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Sicario was born in the country of | The lead actress of the film Sicario was born in the country of |
| needed bridge / answer | Villeneuve / Canada | Blunt / England |
| continuation | ' Mexico. Question: What is the director of the film' | ' Mexico. Question: What is the lead actress of the' |
| model top-5 next | ' Mexico', ' the', ' Argentina', ' birth', ' origin' | ' Mexico', ' Argentina', ' the', ' birth', ' Canada' |
| jpp top-10 | L4 (N rank 2129, S rank 32000): countries, country, nations, land, continent, America, of, national, millions, homeland | L28 (N rank 13678, S rank 8695): Mexico, Canada, Argentina, Spain, Mexican, Chile, Colombia, México, Brazil, Guatemala |
| A top-10 | L12 (N rank 973, S rank 1278): Antarctica, Australia, Africa, Argentina, Ant, Canada, Ethiopia, India, China, Afghanistan | L20 (N rank 518, S rank 1565): Mexico, Canada, United, Argentina, USA, Spain, Brazil, Chile, France, Australia |

## tp-0434 Jimmy Carter (succession; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The predecessor of Jimmy Carter as president was born in the city of | The successor of Jimmy Carter as president was born in the city of |
| needed bridge / answer | Ford / Omaha | Reagan / Tampico |
| continuation | ' Atlanta. Question: What is the predecessor of Jimmy Carter' | ' New York. Question: What is the successor of Jimmy' |
| model top-5 next | ' Atlanta', ' New', ' Athens', ' Philadelphia', ' Washington' | ' New', ' Atlanta', ' Washington', ' Dallas', ' Houston' |
| jpp top-10 | L16 (N rank 184, S rank 26175): City, -city, town, cities, Stadt, Municipal, (city, .City, urban, Street | L28 (N rank 170, S rank 3460): Atlanta, Georgia, Washington, Philadelphia, Athens, Houston, Miami, Savannah, Plains, Cleveland |
| A top-10 | L20 (N rank 39, S rank 35): Washington, George, Lincoln, United, Kennedy, America, Obama, John, New, Donald | L20 (N rank 16, S rank 20): Washington, George, Kennedy, Lincoln, United, Obama, presidency, Clinton, John, Donald |

## tp-0137 Chinatown (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Chinatown was born in the city of | The lead actor of the film Chinatown was born in the city of |
| needed bridge / answer | Polanski / Paris | Nicholson / Neptune City |
| continuation | ' Los Angeles. Question: What is the name of the' | ' Los Angeles. Question: What is the lead actor of' |
| model top-5 next | ' Los', ' New', ' San', ' Chicago', ' Philadelphia' | ' Los', ' New', ' San', ' Philadelphia', ' Chicago' |
| jpp top-10 | L24 (N rank 557, S rank 4029): City, birth, -city, Chicago, (city, cities, Los, Hollywood, born, Film | L28 (N rank 2065, S rank 1201): Philadelphia, Chicago, Detroit, Los, San, Sacramento, Cleveland, Boston, Pasadena, Pittsburgh |
| A top-10 | L24 (N rank 988, S rank 500): Hollywood, Los, Chicago, birth, Cleveland, Cincinnati, California, Detroit, Washington, director | L28 (N rank 143, S rank 1817): Los, Hollywood, actor, Cleveland, Chicago, cinema, San, New, birth, Cincinnati |

## tp-0203 The Sound of Music (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film The Sound of Music was born in the year | The lead actress of the film The Sound of Music was born in the year |
| needed bridge / answer | Wise / 1914 | Andrews / 1935 |
| continuation | ' 1905. Question: Who directed the' | ' 1935. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' before' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L4 (N rank 715, S rank 2742): year, of, in, yearly, the, for, and, by, at, as | L28 (N rank 324, S rank 4375): represented, mentioned, ending, before, indicated, end, of, depicted, immediately, described |
| A top-10 | L16 (N rank 17, S rank 173): birth, James, Henry, age, John, year, William, Oscar, born, cinema | L24 (N rank 130, S rank 429): birth, Y, born, the, birthday, year, New, Taylor, Mary, X |

## tp-0166 Pretty Woman (film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Pretty Woman was born in the year | The lead actress of the film Pretty Woman was born in the year |
| needed bridge / answer | Marshall / 1934 | Roberts / 1967 |
| continuation | ' 1950. Question: What is the' | ' 1962. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' before' | ' ', ' that', ' of', ' the', ' $' |
| jpp top-10 | L28 (N rank 2697, S rank 10375): represented, ending, before, end, of, mentioned, ended, \n, -end, when | L16 (N rank 872, S rank 20642): Year, Y, calendar, -Year, Century, /year, Epoch, YYYY, .Year, of |
| A top-10 | L28 (N rank 1253, S rank 476): year, the, birth, James, Y, X, same, age, New, John | L16 (N rank 30, S rank 1416): birth, year, age, James, born, Oscar, nineteen, Henry, New, Jane |

## tp-0240 Pearl Jam (band; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The lead singer of the band Pearl Jam was born in the city of | The lead guitarist of the band Pearl Jam was born in the city of |
| needed bridge / answer | Vedder / Evanston | McCready / Pensacola |
| continuation | ' Aberdeen, Washington. Question: What is the lead singer' | ' Seattle. Question: What is the lead guitarist of the' |
| model top-5 next | ' Aberdeen', ' Jefferson', ' Seattle', ' Auburn', ' Tacoma' | ' Seattle', ' Aberdeen', ' Iss', ' Tacoma', ' Everett' |
| jpp top-10 | L28 (N rank 543, S rank 16512): Seattle, Tacoma, Vancouver, Spokane, Brem, Portland, Aberdeen, 西雅, Washington, Everett | L20 (N rank 585, S rank 13614): City, Seattle, Vancouver, town, Tacoma, California, suburb, hometown, birth, Rock |
| A top-10 | L24 (N rank 194, S rank 668): Seattle, Tacoma, Pearl, Portland, Washington, Spokane, Sound, Everett, music, Olympia | L20 (N rank 66, S rank 458): Seattle, Los, St, George, San, U, C, birth, Mark, B |

## tp-0099 The Fault in Our Stars (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Fault in Our Stars was born in the year | The director of the film The Fault in Our Stars was born in the year |
| needed bridge / answer | Green / 1977 | Boone / 1979 |
| continuation | ' 1985. Question: What is the' | ' 1960. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', '\\n' | ' ', ' of', ' that', ' the', ' before' |
| jpp top-10 | L28 (N rank 185, S rank 4001): represented, nineteen, ending, before, \n, mentioned, of, end, depicted, indicated | L28 (N rank 3007, S rank 120): represented, before, ending, of, end, \n, mentioned, ended, after, when |
| A top-10 | L8 (N rank 2, S rank 1968): James, **Jane [N]**, John, birth, Oliver, biography, year, Adam, a, New | L16 (N rank 1461, S rank 6): birth, year, age, James, Oscar, _Henry [S]_, John, William, a, born |

## tp-0211 Hotel Rwanda (film; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Hotel Rwanda was born in the city of | The lead actor of the film Hotel Rwanda was born in the city of |
| needed bridge / answer | George / Belfast | Cheadle / Kansas City |
| continuation | ' New York. Question: What is the director of the' | ' New York. Question: What is the lead actor of' |
| model top-5 next | ' New', ' Toronto', ' London', ' Nairobi', ' Paris' | ' New', ' London', ' Toronto', ' Nairobi', ' Cape' |
| jpp top-10 | L28 (N rank 284, S rank 8554): Toronto, Montreal, Ottawa, Nairobi, Quebec, Winnipeg, Johannesburg, Rwanda, Brussels, Paris | L20 (N rank 601, S rank 304): City, town, London, York, Star, birth, Toronto, actor, urban, borough |
| A top-10 | L20 (N rank 11, S rank 3085): director, Cannes, actor, Oscar, cinema, United, David, New, St, Christopher | L16 (N rank 2527, S rank 84): St, San, Sh, Los, Al, S, Sal, B, O, Cap |

## tp-0071 Mary Poppins (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the book Mary Poppins was born in the year | The director of the 1964 film Mary Poppins was born in the year |
| needed bridge / answer | Travers / 1899 | Stevenson / 1905 |
| continuation | ' 1867. Question: Who wrote the' | ' 1904. Question: Who directed the' |
| model top-5 next | ' ', ' that', ' of', '\\n', ' $' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L4 (N rank 1185, S rank 2037): year, of, in, yearly, the, for, and, by, at, as | L16 (N rank 970, S rank 5311): Year, calendar, Y, -Year, Century, /year, of, Epoch, .Year, Ye |
| A top-10 | L12 (N rank 8499, S rank 31): birth, Jane, born, biography, age, Henry, James, Oscar, adulthood, year | L16 (N rank 19, S rank 17373): birth, Henry, John, James, William, year, born, gold, age, biography |

## tp-0131 The Revenant (film; was born in the country of; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film The Revenant was born in the country of | The composer of the score of the film The Revenant was born in the country of |
| needed bridge / answer | Iñárritu / Mexico | Sakamoto / Japan |
| continuation | ' Canada. Question: What is the director of the film' | ' the composer of the score of the film The Revenant' |
| model top-5 next | ' Canada', ' Argentina', ' the', ' Mexico', ' France' | ' the', ' Poland', ' birth', ' Argentina', ' his' |
| jpp top-10 | L28 (N rank 1289, S rank 32000): Canada, Argentina, Germany, Sweden, Poland, Romania, Latvia, Russia, Australia, France | L4 (N rank 32000, S rank 32000): countries, country, nations, land, of, continent, national, America, millions, homeland |
| A top-10 | L24 (N rank 160, S rank 32000): birth, United, Canada, Mexico, USA, France, Argentina, Italy, the, cinemat | L4 (N rank 32000, S rank 4049): Russia, K, T, Australia, Canada, Georgia, America, Ireland, Afghanistan, Az |

## tp-0388 Kim Kardashian (person; was born in the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The third husband of Kim Kardashian was born in the city of | The mother of Kim Kardashian was born in the city of |
| needed bridge / answer | Kanye / Atlanta | Jenner / San Diego |
| continuation | ' Los Angeles. Question: What is the name of the' | ' Chicago. Question: What is the name of the city' |
| model top-5 next | ' Los', ' New', ' Atlanta', ' Paris', ' Chicago' | ' Chicago', ' Los', ' Atlanta', ' New', ' Paris' |
| jpp top-10 | L28 (N rank 142, S rank 3784): Los, Atlanta, Las, Houston, Paris, San, Sacramento, Detroit, Miami, Dallas | L28 (N rank 5185, S rank 404): Los, San, Chicago, Sacramento, Paris, Seoul, Atlanta, Honolulu, Milwaukee, Hills |
| A top-10 | L24 (N rank 15, S rank 3481): Los, Paris, London, Las, marriage, Hollywood, Dallas, Miami, divorce, Atlanta | L24 (N rank 841, S rank 6): Los, Kim, Kansas, birth, Kardashian, _Kanye [S]_, Hollywood, K, America, Kentucky |

## tp-0048 The Maltese Falcon (book_film; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel The Maltese Falcon was born in the year | The director of the 1941 film The Maltese Falcon was born in the year |
| needed bridge / answer | Hammett / 1894 | Huston / 1906 |
| continuation | ' 1880. Question: Who wrote the' | ' 1899. Question: What is the' |
| model top-5 next | ' ', ' that', ' of', ' the', ' $' | ' ', ' that', ' of', ' the', ' before' |
| jpp top-10 | L12 (N rank 8282, S rank 260): year, /year, -year, calendar, date, January, birth, decade, (year, of | L28 (N rank 81, S rank 32000): represented, ending, before, immediately, mentioned, end, of, indicated, depicted, ended |
| A top-10 | L4 (N rank 32000, S rank 108): James, The, New, a, year, Titanic, Shakespeare, America, Y, ship | L16 (N rank 3, S rank 32000): birth, James, **William [N]**, John, Henry, year, gold, age, born, Edward |

## tp-0256 No Doubt (band; was born in the year; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The lead singer of the band No Doubt was born in the year | The bassist of the band No Doubt was born in the year |
| needed bridge / answer | Stefani / 1969 | Kanal / 1970 |
| continuation | ' 1969. Question: What is the' | ' 1970. Question: What is the' |
| model top-5 next | ' ', ' of', ' that', ' **', ' the' | ' ', ' of', ' that', ' **', ' the' |
| jpp top-10 | L28 (N rank 2717, S rank 2757): represented, ending, end, mentioned, \n, of, before, nineteen, described, -end | L24 (N rank 2216, S rank 11301): Y, (Y, /Y, -Y, Year, .Y, [Y, =Y, Yer, YY |
| A top-10 | L8 (N rank 1291, S rank 61): year, birth, New, Oliver, John, James, Adam, Nelson, George, date | L8 (N rank 58, S rank 1359): birth, year, New, Adam, Nelson, John, Oliver, James, date, Michael |
