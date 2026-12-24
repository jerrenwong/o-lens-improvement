# t6 verification by generation, set v3 (Qwen3.5-9B, greedy, 12 tokens, no chat template, prefix "Fact: ")

Rules as in runs/t6/SPEC.md: a. both one-hop continuations give their bridge; b. both two-hop continuations give their answer; c. neither two-hop continuation gives the other answer; d'. both bridges scorable, scorable token sets disjoint. PRIMARY = a & c & d'; STRICT = primary & b. Matching: whole words, any case; one- or two-letter answers (chemical symbols, initial letters) whole word, exact case, first line only.

| | pairs |
|---|---|
| candidates | 1362 |
| a | 950 |
| b | 716 |
| c | 1187 |
| d' | 1098 |
| **PRIMARY** | 680 |
| **STRICT** | 475 |

Two-hop answer rate: 1924 of 2724 prompts = 0.706 (v1: 0.183). With v1's substring matcher: primary 91, strict 63 (414 pairs change strict status).

## Per family

| family | candidates | primary | strict |
|---|---|---|---|
| landmark | 201 | 121 | 107 |
| city_continent | 152 | 70 | 69 |
| city_river | 146 | 52 | 39 |
| compound | 107 | 45 | 43 |
| company | 99 | 69 | 24 |
| team | 67 | 63 | 54 |
| us_landmark | 65 | 53 | 40 |
| element | 59 | 15 | 5 |
| geography | 57 | 6 | 0 |
| country | 54 | 14 | 10 |
| us_company | 47 | 28 | 6 |
| myth | 45 | 8 | 4 |
| mountain | 40 | 28 | 25 |
| us_city_river | 33 | 22 | 10 |
| island | 30 | 21 | 9 |
| product | 26 | 21 | 3 |
| bible_book | 26 | 2 | 1 |
| event | 23 | 0 | 0 |
| greek_roman | 23 | 6 | 6 |
| lake | 10 | 9 | 8 |
| animal | 9 | 5 | 0 |
| month | 8 | 7 | 5 |
| zodiac | 8 | 2 | 1 |
| royal | 7 | 3 | 0 |
| greek_letter | 7 | 2 | 0 |
| day | 7 | 7 | 5 |
| planet | 6 | 1 | 1 |

## Per second relation

| second relation | candidates | primary | strict |
|---|---|---|---|
| has a name that starts with the letter | 1151 | 610 | 422 |
| has the chemical symbol | 107 | 45 | 43 |
| has as its capital the city of | 57 | 5 | 0 |
| starts with the letter | 17 | 12 | 5 |
| has a population that mostly speaks | 11 | 0 | 0 |
| uses a currency called the | 8 | 1 | 0 |
| is called in Spanish | 7 | 7 | 5 |
| is on the continent of | 4 | 0 | 0 |

## Bridges in the strict set (329 different)

Africa 36, Europe 29, South America 29, France 23, basketball 18, Germany 17, oxygen 17, Italy 16, China 16, Paris 13, football 13, India 12, baseball 12, hockey 11, hydrogen 11, Spain 10, Egypt 10, iron 10, sulfur 10, Australia 9, Brazil 9, Canada 8, carbon 8, Russia 7, Netherlands 7, Japan 7, Argentina 7, Seattle 7, Chicago 7, Texas 7, Greece 6, Austria 6, Beijing 6, Colombia 6, Houston 6, Los Angeles 6, California 6, Munich 5, Moscow 5, Vienna 5, Denmark 5, Ireland 5, Boston 5, Washington 5, Tennessee 5, Kenya 5, Venezuela 5, copper 5, Norway 4, Dublin 4, Tokyo 4, Sydney 4, Buenos Aires 4, Massachusetts 4, Illinois 4, San Francisco 4, New Orleans 4, Ohio 4, Detroit 4, Switzerland 4, Cincinnati 4, Philadelphia 4, Poland 4, Sweden 4, Asia 4, Tanzania 4, Peru 4, Ecuador 4, North America 4, Rome 3, Milan 3, Berlin 3, Hamburg 3, Portugal 3, Athens 3, Prague 3, Czech Republic 3, Amsterdam 3, Copenhagen 3, Romania 3, Bangkok 3, Thailand 3, Pakistan 3, Rio de Janeiro 3, Missouri 3, Dallas 3, Louisiana 3, Nashville 3, Miami 3, Denver 3, Shenzhen 3, Toronto 3, Pittsburgh 3, Nile 3, Ganges 3, Rio Grande 3, Nigeria 3, Morocco 3, Ghana 3, Mediterranean Sea 3, Baltic Sea 3, Florence 2, Dresden 2, Barcelona 2, Madrid 2, Lisbon 2, England 2, Kyoto 2, Vietnam 2, Delhi 2, Mumbai 2, Melbourne 2, Vancouver 2, Montreal 2, San Antonio 2, Las Vegas 2, Nevada 2, Cleveland 2, North Carolina 2, Atlanta 2, Florida 2, Portland 2, Stuttgart 2, Baltimore 2, Milwaukee 2, Buffalo 2, Seine 2, Garonne 2, Loire 2, Moselle 2, Slovenia 2, Yangtze 2, Mississippi 2, Croatia 2, Libya 2, Chile 2, Caribbean Sea 2, Neptune 2, Saturn 2, titanium 2, sodium 2, chlorine 2, zinc 2, aluminum 2, magnesium 2, silver 2, lanthanum 2, Thursday 2, Friday 2, Saturday 2, Venice 1, Rotterdam 1, Oslo 1, Helsinki 1, Finland 1, Sofia 1, Bulgaria 1, Bucharest 1, Belgrade 1, Serbia 1, Liverpool 1, Manchester 1, Shanghai 1, Guangzhou 1, Hanoi 1, Hyderabad 1, Jaipur 1, Lahore 1, Islamabad 1, Dubai 1, United Arab Emirates 1, Jerusalem 1, Israel 1, Damascus 1, Syria 1, Cairo 1, Wellington 1, New Zealand 1, Bogotá 1, St. Louis 1, Michigan 1, New Haven 1, Connecticut 1, Durham 1, Georgia 1, Orlando 1, Asheville 1, Green Bay 1, Wisconsin 1, Colorado 1, Oregon 1, Geneva 1, Basel 1, Bangalore 1, São José dos Campos 1, Maryland 1, Charlotte 1, Minneapolis 1, Phoenix 1, San Diego 1, Calgary 1, Tampa 1, Rhône 1, Shannon 1, Tiber 1, Manzanares 1, Guadalquivir 1, Main 1, Salzach 1, Oder 1, Amstel 1, Dnieper 1, Ukraine 1, Moskva 1, Neman 1, Lithuania 1, Ljubljanica 1, Brahmaputra 1, Saigon 1, Huangpu 1, Songhua 1, Yarra 1, Swan 1, Derwent 1, Saint Lawrence 1, Saskatchewan 1, Amazon 1, Iowa 1, Kentucky 1, Cumberland 1, Nebraska 1, North Dakota 1, Susquehanna 1, Pennsylvania 1, New Mexico 1, Belgium 1, South Korea 1, Senegal 1, Mali 1, Uganda 1, Rwanda 1, Zimbabwe 1, Zambia 1, Mozambique 1, Somalia 1, Tunisia 1, Ethiopia 1, Uruguay 1, Bolivia 1, Mexico 1, Adriatic Sea 1, Warsaw 1, zloty 1, Libreville 1, franc 1, Tehran 1, rial 1, Kuala Lumpur 1, ringgit 1, Jakarta 1, rupiah 1, Manila 1, peso 1, Port-au-Prince 1, gourde 1, San José 1, colón 1, Bandar Seri Begawan 1, dollar 1, Edinburgh 1, pound 1, Abraham 1, Sarah 1, Zechariah 1, Elizabeth 1, Homer 1, Marge 1, James 1, Lily 1, Poseidon 1, Hermes 1, Mercury 1, Cronus 1, Athena 1, Minerva 1, Artemis 1, Diana 1, Hestia 1, Vesta 1, cornmeal 1, rice 1, soybeans 1, mercury 1, uranium 1, calcium 1, cadmium 1, thorium 1, zirconium 1, bromine 1, nitrogen 1, phosphorus 1, silicon 1, chromium 1, cesium 1, praseodymium 1, tungsten 1, osmium 1, americium 1, berkelium 1, einsteinium 1, mendelevium 1, January 1, March 1, February 1, April 1, June 1, August 1, September 1, November 1, October 1, December 1, Taurus 1, Cancer 1, Numbers 1, Joshua 1, Tuesday 1, Wednesday 1, Sunday 1, Monday 1

## 10 pairs: strict (seed 0)

| id | prompt | expected | continuation | failed |
|---|---|---|---|---|
| tp3-1165 | The metal in covellite is | copper | ' copper. Question: What is the metal in covellite' | - |
| tp3-1165 | The metal in covellite has the chemical symbol | Cu | ' Cu. Question: What is the chemical symbol for the' | - |
| tp3-1165 | The nonmetal in covellite is | sulfur | ' sulfur. Question: What is the chemical formula of cov' | - |
| tp3-1165 | The nonmetal in covellite has the chemical symbol | S | ' S. Question: What is the chemical symbol for the' | - |
| tp3-0516 | The home city of the Cubs is | Chicago | ' Chicago. Question: What is the home city of the' | - |
| tp3-0516 | The home city of the Cubs has a name that starts with the letter | C | ' C. Question: What is the home city of the' | - |
| tp3-0516 | The sport played by the Cubs is | baseball | ' baseball. Hypothesis: The Cubs play baseball.' | - |
| tp3-0516 | The sport played by the Cubs has a name that starts with the letter | B | " 'B'. Question: What is the name of the" | - |
| tp3-0963 | The country that governs the island of Martinique is | France | ' France. Question: What is the capital of Martinique' | - |
| tp3-0963 | The country that governs the island of Martinique has a name that starts with the letter | F | " 'F'. Question: What is the name of the" | - |
| tp3-0963 | The sea that surrounds the island of Martinique is | Caribbean Sea | ' the Caribbean Sea. Question: What is the name of' | - |
| tp3-0963 | The sea that surrounds the island of Martinique has a name that starts with the letter | C | " 'C'. Question: What is the name of the" | - |
| tp3-1226 | The main metal in brass is | copper | ' copper. Question: What is the main metal in brass' | - |
| tp3-1226 | The main metal in brass has the chemical symbol | Cu | ' Cu. Question: What is the main metal in brass' | - |
| tp3-1226 | The second metal in brass is | zinc | ' zinc. Question: What is the second metal in brass' | - |
| tp3-1226 | The second metal in brass has the chemical symbol | Zn | ' Zn. Question: What is the chemical symbol for the' | - |
| tp3-0535 | The home city of the Flyers is | Philadelphia | ' Philadelphia. Hypothesis: The Flyers are from Philadelphia' | - |
| tp3-0535 | The home city of the Flyers has a name that starts with the letter | P | " 'P'. Question: What is the home city of" | - |
| tp3-0535 | The sport played by the Flyers is | hockey | ' ice hockey. Hypothesis: The Flyers play ice' | - |
| tp3-0535 | The sport played by the Flyers has a name that starts with the letter | H | " 'H'. Fact: The Flyers are a team in" | - |
| tp3-0114 | The city that is home to the Hofbräuhaus is | Munich | ' Munich. Question: What is the name of the city' | - |
| tp3-0114 | The city that is home to the Hofbräuhaus has a name that starts with the letter | M | " 'M'. Question: What is the name of the" | - |
| tp3-0114 | The country that is home to the Hofbräuhaus is | Germany | ' Germany. Question: What is the Hofbräuhaus' | - |
| tp3-0114 | The country that is home to the Hofbräuhaus has a name that starts with the letter | G | " 'G'. Question: What is the name of the" | - |
| tp3-0313 | The city that is home to the Ryman Auditorium is | Nashville | ' Nashville, Tennessee. Question: What is the city that' | - |
| tp3-0313 | The city that is home to the Ryman Auditorium has a name that starts with the letter | N | " 'N'. Question: What is the name of the" | - |
| tp3-0313 | The state that is home to the Ryman Auditorium is | Tennessee | ' Tennessee. Question: What is the state that is home' | - |
| tp3-0313 | The state that is home to the Ryman Auditorium has a name that starts with the letter | T | ' T. Question: What is the name of the state' | - |
| tp3-0685 | The river that flows through the city of Wuhan is | Yangtze | ' the Yangtze River. Question: What is the' | - |
| tp3-0685 | The river that flows through the city of Wuhan has a name that starts with the letter | Y | " 'Y'. Question: What is the name of the" | - |
| tp3-0685 | The country that contains the city of Wuhan is | China | ' China. Question: What is the capital of the country' | - |
| tp3-0685 | The country that contains the city of Wuhan has a name that starts with the letter | C | " 'C'. Question: What is the name of the" | - |
| tp3-0638 | The river that flows through the city of Kyiv is | Dnieper | ' the Dnieper River. Question: What is the' | - |
| tp3-0638 | The river that flows through the city of Kyiv has a name that starts with the letter | D | " 'D'. Question: What is the name of the" | - |
| tp3-0638 | The country that contains the city of Kyiv is | Ukraine | ' Ukraine. Question: What is the capital of Ukraine?' | - |
| tp3-0638 | The country that contains the city of Kyiv has a name that starts with the letter | U | " 'U'. Question: What is the name of the" | - |
| tp3-0526 | The home city of the Penguins is | Pittsburgh | ' Pittsburgh. Question: What is the home city of the' | - |
| tp3-0526 | The home city of the Penguins has a name that starts with the letter | P | " 'P'. Question: What is the home city of" | - |
| tp3-0526 | The sport played by the Penguins is | hockey | ' ice hockey. Hypothesis: The Penguins play ice' | - |
| tp3-0526 | The sport played by the Penguins has a name that starts with the letter | H | " 'H'. Question: What sport do the Penguins play" | - |

## 10 pairs: primary, not strict (seed 0)

| id | prompt | expected | continuation | failed |
|---|---|---|---|---|
| tp3-1327 | The letter that comes right before iota in the Greek alphabet is | theta | ' theta. Question: What is the letter that comes right' | b |
| tp3-1327 | The letter that comes right before iota in the Greek alphabet has a name that starts with the letter | T | " 'p'. Question: What is the name of the" | b |
| tp3-1327 | The letter that comes right after iota in the Greek alphabet is | kappa | ' kappa. Question: What is the letter that comes right' | b |
| tp3-1327 | The letter that comes right after iota in the Greek alphabet has a name that starts with the letter | K | " 'p'. Question: What is the name of the" | b |
| tp3-0443 | The home city of Shopify is | Ottawa | ' Ottawa, Ontario. Question: What is the home city' | b |
| tp3-0443 | The home city of Shopify has a name that starts with the letter | O | " 'S'. Question: What is the home city of" | b |
| tp3-0443 | The home country of Shopify is | Canada | ' Canada. Question: What is the home country of Shopify' | b |
| tp3-0443 | The home country of Shopify has a name that starts with the letter | C | " 'C'. Question: What is the home country of" | b |
| tp3-0708 | The river that flows through the city of Baton Rouge is | Mississippi | ' the Mississippi River. Question: What is the name of' | b |
| tp3-0708 | The river that flows through the city of Baton Rouge has a name that starts with the letter | M | " 'R'. Question: What is the name of the" | b |
| tp3-0708 | The state that contains the city of Baton Rouge is | Louisiana | ' Louisiana. Hypothesis: The city of Baton Rouge' | b |
| tp3-0708 | The state that contains the city of Baton Rouge has a name that starts with the letter | L | " 'L'. Question: What is the name of the" | b |
| tp3-0470 | The home city of Whole Foods Market is | Austin | ' Austin, Texas. Question: Where is Whole Foods Market' | b |
| tp3-0470 | The home city of Whole Foods Market has a name that starts with the letter | A | " 'S'. Question: What is the home city of" | b |
| tp3-0470 | The home state of Whole Foods Market is | Texas | ' Texas. Question: What is the home state of Whole' | b |
| tp3-0470 | The home state of Whole Foods Market has a name that starts with the letter | T | " 'C'. Question: What is the home state of" | b |
| tp3-0969 | The country that governs the island of Krk is | Croatia | ' Croatia. Question: What is the capital of the country' | b |
| tp3-0969 | The country that governs the island of Krk has a name that starts with the letter | C | " 'C'. Question: What is the name of the" | b |
| tp3-0969 | The sea that surrounds the island of Krk is | Adriatic Sea | ' the Adriatic Sea. Question: What is the name' | b |
| tp3-0969 | The sea that surrounds the island of Krk has a name that starts with the letter | A | " 'K'. Question: What is the name of the" | b |
| tp3-0389 | The home city of Xiaomi is | Beijing | ' Beijing. Question: What is the home city of Xiaomi' | b |
| tp3-0389 | The home city of Xiaomi has a name that starts with the letter | B | " 'S'. Question: What is the home city of" | b |
| tp3-0389 | The home country of Xiaomi is | China | ' China. Question: What is the home country of Xiaomi' | b |
| tp3-0389 | The home country of Xiaomi has a name that starts with the letter | C | " 'C'. Question: What is the home country of" | b |
| tp3-0723 | The river that flows through the city of Austin is | Colorado | ' the Colorado River. Question: What is the name of' | b |
| tp3-0723 | The river that flows through the city of Austin has a name that starts with the letter | C | " 'B'. Question: What is the name of the" | b |
| tp3-0723 | The state that contains the city of Austin is | Texas | ' Texas. Hypothesis: Austin is in Texas.' | b |
| tp3-0723 | The state that contains the city of Austin has a name that starts with the letter | T | ' T. Question: What is the name of the city' | b |
| tp3-0353 | The home city of Volkswagen is | Wolfsburg | ' Wolfsburg, Germany. Question: What is the home city' | b |
| tp3-0353 | The home city of Volkswagen has a name that starts with the letter | W | " 'V'. Question: What is the home city of" | b |
| tp3-0353 | The home country of Volkswagen is | Germany | ' Germany. Question: What is the home country of Volkswagen' | b |
| tp3-0353 | The home country of Volkswagen has a name that starts with the letter | G | " 'G'. Question: What is the home country of" | b |
| tp3-0432 | The home city of Aeroflot is | Moscow | ' Moscow. Question: What is the home city of Aer' | b |
| tp3-0432 | The home city of Aeroflot has a name that starts with the letter | M | " 'M'. Question: What is the home city of" | b |
| tp3-0432 | The home country of Aeroflot is | Russia | ' Russia. Question: What is the home country of Aer' | b |
| tp3-0432 | The home country of Aeroflot has a name that starts with the letter | R | " 'U'. Question: What is the home country of" | b |
| tp3-1281 | The element that comes right before radon in the periodic table is | astatine | ' astatine. Question: What is the element that' | b |
| tp3-1281 | The element that comes right before radon in the periodic table has a name that starts with the letter | A | " 'R'. Question: What is the name of the" | b |
| tp3-1281 | The element that comes right after radon in the periodic table is | francium | ' francium. Question: What is the atomic number of' | b |
| tp3-1281 | The element that comes right after radon in the periodic table has a name that starts with the letter | F | " 'O'. Question: What is the name of the" | b |

## 10 pairs: rejected (seed 0)

| id | prompt | expected | continuation | failed |
|---|---|---|---|---|
| tp3-0144 | The city that is home to the Blue Mosque is | Istanbul | ' Istanbul. Question: What is the name of the city' | a |
| tp3-0144 | The city that is home to the Blue Mosque has a name that starts with the letter | I | " 'I'. Question: What is the name of the" | a |
| tp3-0144 | The country that is home to the Blue Mosque is | Turkey | ' also home to the Hagia Sophia. Hypothesis' | a |
| tp3-0144 | The country that is home to the Blue Mosque has a name that starts with the letter | T | " 'T'. Question: What is the name of the" | a |
| tp3-1291 | The element that comes right before einsteinium in the periodic table is | californium | ' fermium. Question: What is the atomic number of' | a,b |
| tp3-1291 | The element that comes right before einsteinium in the periodic table has a name that starts with the letter | C | " 'E'. Question: What is the name of the" | a,b |
| tp3-1291 | The element that comes right after einsteinium in the periodic table is | fermium | ' fermium. Question: What is the atomic number of' | a,b |
| tp3-1291 | The element that comes right after einsteinium in the periodic table has a name that starts with the letter | F | " 'm'. Question: What is the name of the" | a,b |
| tp3-0618 | The river that flows through the city of Novi Sad is | Danube | ' the Danube. Question: What is the name of' | b,c,d |
| tp3-0618 | The river that flows through the city of Novi Sad has a name that starts with the letter | D | " 'S'. Question: What is the name of the" | b,c,d |
| tp3-0618 | The country that contains the city of Novi Sad is | Serbia | ' Serbia. Question: What is the capital of the country' | b,c,d |
| tp3-0618 | The country that contains the city of Novi Sad has a name that starts with the letter | S | " 'S'. Question: What is the name of the" | b,c,d |
| tp3-1159 | The metal in pyrolusite is | manganese | ' manganese. Question: What is the metal in pyrol' | b,c |
| tp3-1159 | The metal in pyrolusite has the chemical symbol | Mn | ' Mn. Question: What is the chemical symbol for the' | b,c |
| tp3-1159 | The nonmetal in pyrolusite is | oxygen | ' oxygen. Question: What is the nonmetal in py' | b,c |
| tp3-1159 | The nonmetal in pyrolusite has the chemical symbol | O | ' Mn. Question: What is the chemical symbol for the' | b,c |
| tp3-1269 | The element that comes right before erbium in the periodic table is | holmium | ' holmium. Question: What is the atomic number of' | b,c,d |
| tp3-1269 | The element that comes right before erbium in the periodic table has a name that starts with the letter | H | " 'T'. Question: What is the name of the" | b,c,d |
| tp3-1269 | The element that comes right after erbium in the periodic table is | thulium | ' thulium. Question: What is the atomic number' | b,c,d |
| tp3-1269 | The element that comes right after erbium in the periodic table has a name that starts with the letter | T | " 'T'. Question: What is the name of the" | b,c,d |
| tp3-0273 | The city that is home to Sugarloaf Mountain is | Rio de Janeiro | ' located in the state of New Jersey. Question: What' | a,b,c |
| tp3-0273 | The city that is home to Sugarloaf Mountain has a name that starts with the letter | R | " 'B'. Question: What is the name of the" | a,b,c |
| tp3-0273 | The country that is home to Sugarloaf Mountain is | Brazil | ' Brazil. Hypothesis: Sugarloaf Mountain is' | a,b,c |
| tp3-0273 | The country that is home to Sugarloaf Mountain has a name that starts with the letter | B | " 'B'. Question: What is the name of the" | a,b,c |
| tp3-0729 | The river that flows through the city of Akron is | Cuyahoga | ' the Cuyahoga River. Question: What is' | d |
| tp3-0729 | The river that flows through the city of Akron has a name that starts with the letter | C | " 'C'. Question: What is the name of the" | d |
| tp3-0729 | The state that contains the city of Akron is | Ohio | ' Ohio. Question: What is the capital of the state' | d |
| tp3-0729 | The state that contains the city of Akron has a name that starts with the letter | O | " 'O'. Question: What is the name of the" | d |
| tp3-0154 | The city that is home to the Tretyakov Gallery is | Moscow | ' Moscow. Question: What is the name of the city' | a |
| tp3-0154 | The city that is home to the Tretyakov Gallery has a name that starts with the letter | M | " 'M'. Question: What is the name of the" | a |
| tp3-0154 | The country that is home to the Tretyakov Gallery is | Russia | ' also home to the Bolshoi Theatre. Question:' | a |
| tp3-0154 | The country that is home to the Tretyakov Gallery has a name that starts with the letter | R | " 'R'. Question: What is the name of the" | a |
| tp3-0093 | The city that is home to the Pantheon is | Rome | ' also home to the Colosseum. Question: What' | a |
| tp3-0093 | The city that is home to the Pantheon has a name that starts with the letter | R | " 'R'. Question: What is the name of the" | a |
| tp3-0093 | The country that is home to the Pantheon is | Italy | ' also home to the Colosseum. Hypothesis' | a |
| tp3-0093 | The country that is home to the Pantheon has a name that starts with the letter | I | " 'I'. Question: What is the name of the" | a |
| tp3-0765 | The country that contains the city of Dubrovnik is | Croatia | ' Croatia. Question: What is the capital of the country' | a |
| tp3-0765 | The country that contains the city of Dubrovnik has a name that starts with the letter | C | " 'C'. Question: What is the name of the" | a |
| tp3-0765 | The continent that contains the city of Dubrovnik is | Europe | ' the same continent that contains the city of Belgrade. ' | a |
| tp3-0765 | The continent that contains the city of Dubrovnik has a name that starts with the letter | E | " 'E'. Question: What is the name of the" | a |

