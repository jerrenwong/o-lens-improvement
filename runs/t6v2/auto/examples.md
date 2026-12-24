# Task 6: 20 pairs of set v2, all pairs (seed 0), the two prompts side by side

Prompts are shown without the format prefix. Top-10 = f4 groups (best member token) at the last token, at the layer where the needed bridge ranks best for that lens. **[N]** = best-ranked scorable group of the needed bridge, _[S]_ = of the associated (the other prompt's bridge) group.


## tp2-0384 helium (element; has the chemical symbol; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The element that comes right before helium in the periodic table has the chemical symbol | The element that comes right after helium in the periodic table has the chemical symbol |
| needed bridge / answer | hydrogen / H | lithium / Li |
| continuation | ' He. Question: What is the chemical symbol for the' | ' He. Question: What is the chemical symbol for the' |
| model top-5 next | ' He', ' **', ' Ne', " '", ' H' | ' He', ' **', ' Ne', " '", ' "' |
| jpp top-10 | L24 (N rank 5, S rank 62): SYMBOL, SY, helium, atom, **hydrogen [N]**, Sym, (Symbol, atomic, -symbol, oxygen | L28 (N rank 5, S rank 9): helium, Hel, atom, neon, **lithium [N]**, carbon, oxygen, atomic, _hydrogen [S]_, Lith |
| A top-10 | L16 (N rank 2, S rank 34): manganese, **hydrogen [N]**, iron, sulfur, carbon, hydro, the, oxygen, M, Y | L28 (N rank 7, S rank 5): helium, Hel, He, neon, _hydrogen [S]_, Ne, **lithium [N]**, arg, noble, chemistry |

## tp2-0512 2001: A Space Odyssey (book_film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel 2001: A Space Odyssey was born in the country of | The director of the film 2001: A Space Odyssey was born in the country of |
| needed bridge / answer | Clarke / England | Kubrick / United States |
| continuation | ' England. Question: What is the author of the novel' | ' Poland. Question: What is the director of the film' |
| model top-5 next | ' England', ' Poland', ' Ireland', ' the', ' Canada' | ' Poland', ' the', ' Ireland', ' England', ' birth' |
| jpp top-10 | L20 (N rank 1656, S rank 1059): Country, Kingdom, British, Canada, Nation, countries, land, Yugoslavia, national, England | L20 (N rank 1618, S rank 2406): Country, Kingdom, British, Yugoslavia, countries, Nation, land, Canada, national, nationality |
| A top-10 | L24 (N rank 60, S rank 469): birth, George, United, Canada, Ireland, Poland, Australia, England, France, Russia | L20 (N rank 128, S rank 128): United, Canada, France, James, George, birth, Czech, Europe, Australia, England |

## tp2-0393 sodium (element; has the chemical symbol; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The element that comes right before sodium in the periodic table has the chemical symbol | The element that comes right after sodium in the periodic table has the chemical symbol |
| needed bridge / answer | neon / Ne | magnesium / Mg |
| continuation | ' Na. Question: What is the chemical symbol for the' | ' Na. Question: What is the chemical symbol for the' |
| model top-5 next | ' Na', ' **', " '", ' Mg', '�' | ' Na', ' **', " '", ' Mg', ' K' |
| jpp top-10 | L28 (N rank 30, S rank 3): sodium, 钠, _magnesium [S]_, lithium, potassium, Na, 镁, Lith, Mg, 锂 | L28 (N rank 3, S rank 37): sodium, 钠, **magnesium [N]**, potassium, lithium, 镁, Na, 钾, Mg, Calcium |
| A top-10 | L24 (N rank 12, S rank 30): sodium, Na, element, potassium, lithium, calcium, chemistry, Y, L, M | L28 (N rank 4, S rank 10): sodium, Na, potassium, **magnesium [N]**, lithium, calcium, element, chlorine, Ne, _neon [S]_ |

## tp2-0013 Mexico (neighbour; uses a currency called the; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The country directly north of Mexico uses a currency called the | The country directly south of Mexico uses a currency called the |
| needed bridge / answer | United States / dollar | Guatemala / quetzal |
| continuation | ' peso. Question: What is the country directly north of' | ' peso. Question: What is the name of the currency' |
| model top-5 next | ' peso', ' Peso', ' Mexican', ' US', ' **' | ' peso', ' Peso', ' **', ' Nuevo', ' Gu' |
| jpp top-10 | L16 (N rank 9, S rank 261): Mexican, Mexico, currency, Spanish, 墨西哥, national, Texas, country, **United [N]**, border | L28 (N rank 9, S rank 86): peso, Mexican, 墨西哥, Chile, Colombian, Argentine, Mexico, sol, **Guatemala [N]**, Brazilian |
| A top-10 | L28 (N rank 2, S rank 10): peso, **United [N]**, US, Mexican, Mexico, currency, C, U, Costa, _dollar [S]_ | L28 (N rank 5, S rank 2): peso, _United [S]_, currency, Costa, **Guatemala [N]**, C, Mexico, US, Mexican, Gu |

## tp2-0194 the attack on Pearl Harbor (event; has as its capital the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The country that carried out the attack on Pearl Harbor has as its capital the city of | The country that was the target of the attack on Pearl Harbor has as its capital the city of |
| needed bridge / answer | Japan / Tokyo | United States / Washington |
| continuation | ' Tokyo. Question: What is the capital of the country' | ' Honolulu. Question: What is the capital of the country' |
| model top-5 next | ' Tokyo', ' Honolulu', ' Washington', ' Manila', ' Canberra' | ' Honolulu', ' Washington', ' Hawaii', ' Tokyo', '\\n' |
| jpp top-10 | L28 (N rank 8, S rank 276): Tokyo, Honolulu, Manila, Hawaii, Canberra, Washington, Seoul, **Japan [N]**, Seattle, Jakarta | L20 (N rank 14, S rank 25): City, Hawaii, Pacific, Honolulu, cities, Tokyo, capital, naval, island, Hawaiian |
| A top-10 | L20 (N rank 1, S rank 2): **Japan [N]**, _United [S]_, New, Tokyo, capital, Washington, Hawaii, Korea, Honolulu, South | L20 (N rank 4, S rank 6): Hawaii, Honolulu, Washington, **United [N]**, New, _Japan [S]_, Tokyo, capital, Guam, Pearl |

## tp2-0410 copper (element; has the chemical symbol; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The element that comes right before copper in the periodic table has the chemical symbol | The element that comes right after copper in the periodic table has the chemical symbol |
| needed bridge / answer | nickel / Ni | zinc / Zn |
| continuation | ' Ag. Question: What is the chemical symbol for the' | ' Ag. Question: What is the chemical symbol for the' |
| model top-5 next | ' Ag', ' **', ' Au', ' Ni', " '" | ' Ag', ' **', ' Au', " '", ' Zn' |
| jpp top-10 | L24 (N rank 7, S rank 25): copper, 铜, SYMBOL, 銅, SY, atom, **nickel [N]**, bronze, 青铜, (Symbol | L28 (N rank 11, S rank 15): gold, silver, copper, bronze, brass, platinum, 银, 金的, 铜, 銀 |
| A top-10 | L24 (N rank 3, S rank 4): copper, iron, **nickel [N]**, _zinc [S]_, Period, element, mercury, C, gold, metal | L24 (N rank 5, S rank 3): copper, iron, _nickel [S]_, mercury, **zinc [N]**, element, gold, Period, platinum, lead |

## tp2-0405 chromium (element; has the chemical symbol; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The element that comes right before chromium in the periodic table has the chemical symbol | The element that comes right after chromium in the periodic table has the chemical symbol |
| needed bridge / answer | vanadium / V | manganese / Mn |
| continuation | ' **V**.  **Question:** What is the chemical symbol' | ' **Mn**.  **Question:** What is the chemical' |
| model top-5 next | ' **', ' Cr', ' Ti', ' V', " '" | ' **', ' Mo', ' Cr', ' Fe', ' V' |
| jpp top-10 | L12 (N rank 783, S rank 725): symbol, name, named, abbreviation, /name, alphabet, abbrev, initials, letter, abbreviated | L28 (N rank 10, S rank 768): Chromium, iron, 铬, titanium, chrome, nickel, gold, platinum, metal, **copper [N]** |
| A top-10 | L24 (N rank 243, S rank 21): chromium, Cr, element, iron, C, Period, periodic, Titanium, lan, M | L16 (N rank 1, S rank 2800): **manganese [N]**, iron, hydrogen, oxygen, sulfur, carbon, the, M, hydro, potassium |

## tp2-0391 fluorine (element; has the chemical symbol; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The element that comes right before fluorine in the periodic table has the chemical symbol | The element that comes right after fluorine in the periodic table has the chemical symbol |
| needed bridge / answer | oxygen / O | neon / Ne |
| continuation | ' F. Question: What is the chemical symbol for the' | ' F. Question: What is the chemical symbol for the' |
| model top-5 next | ' F', ' **', ' O', " '", '�' | ' F', ' **', ' Ne', ' Cl', " '" |
| jpp top-10 | L28 (N rank 5, S rank 20): fluor, Flu, 氟, chlorine, **oxygen [N]**, carbon, brom, fluoride, lithium, nitrogen | L28 (N rank 16, S rank 6): fluor, chlorine, Flu, 氟, brom, _oxygen [S]_, fluoride, 溴, Chlor, carbon |
| A top-10 | L16 (N rank 6, S rank 810): iron, manganese, hydrogen, sulfur, the, **oxygen [N]**, carbon, M, hydro, potassium | L28 (N rank 5, S rank 13): F, fluor, Flu, chlorine, **neon [N]**, fluoride, element, Fr, Cl, Fl |

## tp2-0365 New Mexico (state_neighbour; has as its capital the city of; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The state directly north of New Mexico has as its capital the city of | The state directly west of New Mexico has as its capital the city of |
| needed bridge / answer | Colorado / Denver | Arizona / Phoenix |
| continuation | ' Santa Fe. Question: What is the capital of the' | ' Santa Fe. Question: What is the name of the' |
| model top-5 next | ' Santa', ' Albuquerque', ' Denver', ' __', ' ______' | ' Santa', ' Albuquerque', ' El', ' Las', ' ______' |
| jpp top-10 | L28 (N rank 3, S rank 12): Albuquerque, Denver, **Colorado [N]**, Santa, Oklahoma, Texas, Wichita, Pueblo, Wyoming, Tucson | L24 (N rank 3, S rank 25): Albuquerque, Texas, **Arizona [N]**, Austin, Tucson, 德州, Oklahoma, City, Las, Wyoming |
| A top-10 | L8 (N rank 3, S rank 8): Texas, California, **Colorado [N]**, Washington, Kansas, San, Oklahoma, _Alaska [S]_, Arizona, Utah | L20 (N rank 1, S rank 3): **Arizona [N]**, Texas, _Colorado [S]_, Nevada, Oklahoma, Kansas, Utah, Albuquerque, Missouri, Wyoming |

## tp2-0404 vanadium (element; has the chemical symbol; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The element that comes right before vanadium in the periodic table has the chemical symbol | The element that comes right after vanadium in the periodic table has the chemical symbol |
| needed bridge / answer | titanium / Ti | chromium / Cr |
| continuation | ' V. Question: What is the chemical symbol for the' | ' V. Question: What is the chemical symbol for the' |
| model top-5 next | ' V', ' **', ' Ti', " '", ' Y' | ' V', ' **', ' Ti', " '", ' Nb' |
| jpp top-10 | L28 (N rank 2, S rank 1): _Chromium [S]_, **Titanium [N]**, iron, scand, 铬, element, 钛, manganese, Ti, chrome | L28 (N rank 1, S rank 3): **Chromium [N]**, iron, _titanium [S]_, element, scand, 铬, manganese, tung, chrome, 钛 |
| A top-10 | L28 (N rank 3, S rank 9): V, Van, **titanium [N]**, Y, scand, Ti, Sc, element, _chromium [S]_, T | L28 (N rank 13, S rank 5): V, Van, element, Y, _titanium [S]_, scand, iron, T, chemistry, ni |

## tp2-0376 California (state_neighbour; has as its capital the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The state directly north of California has as its capital the city of | The state directly east of California has as its capital the city of |
| needed bridge / answer | Oregon / Salem | Nevada / Carson City |
| continuation | ' Sacramento. Question: What is the name of the state' | ' Sacramento. Question: What is the name of the city' |
| model top-5 next | ' Sacramento', ' Salem', ' Reno', ' Sac', '\\n' | ' Sacramento', ' Reno', ' Salem', ' Phoenix', ' Santa' |
| jpp top-10 | L28 (N rank 3, S rank 5): Sacramento, Sac, **Oregon [N]**, Boise, _Nevada [S]_, Salem, Fresno, Reno, Idaho, Carson | L24 (N rank 2, S rank 6): Sacramento, **Nevada [N]**, California, Los, City, _Oregon [S]_, Arizona, 洛杉矶, Californ, Las |
| A top-10 | L20 (N rank 5, S rank 3): California, Arizona, _Nevada [S]_, capital, **Oregon [N]**, Colorado, Utah, Alaska, Texas, Sacramento | L24 (N rank 1, S rank 10): **Nevada [N]**, Sacramento, San, Arizona, California, Los, Las, state, Utah, _Oregon [S]_ |

## tp2-0437 Master and Commander: The Far Side of the World (film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Master and Commander: The Far Side of the World was born in the country of | The lead actor of the film Master and Commander: The Far Side of the World was born in the country of |
| needed bridge / answer | Weir / Australia | Crowe / New Zealand |
| continuation | " the United Kingdom. Question: What is the director's" | ' the United Kingdom. Question: What is the lead actor' |
| model top-5 next | ' the', ' Australia', ' birth', ' Ireland', ' his' | ' the', ' England', ' Australia', ' his', ' birth' |
| jpp top-10 | L20 (N rank 1325, S rank 5112): Country, Kingdom, British, Netherlands, countries, land, national, Nation, France, nationality | L28 (N rank 1880, S rank 4663): Australia, Canada, England, Ireland, Scotland, British, Britain, UK, Argentina, France |
| A top-10 | L20 (N rank 46, S rank 1464): Australia, France, United, Canada, England, Austria, Ireland, James, Ben, Sweden | L28 (N rank 1068, S rank 105): birth, United, actor, Australia, England, Canada, the, Ireland, France, cinema |

## tp2-0082 the Brahmaputra (geography; has as its capital the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The country at the source of the Brahmaputra has as its capital the city of | The country at the mouth of the Brahmaputra has as its capital the city of |
| needed bridge / answer | China / Beijing | Bangladesh / Dhaka |
| continuation | ' Shenyang. Question: What is the capital of' | ' Dhaka. Question: What is the capital of the' |
| model top-5 next | ' Sh', ' Dh', ' L', ' New', ' Gang' | ' Dh', ' D', ' New', ' ______', '\\n' |
| jpp top-10 | L20 (N rank 28, S rank 85): Tibetan, capital, Nepal, Tibet, city, Himal, river, Kh, Mong, Mongolia | L28 (N rank 1, S rank 189): **Bangladesh [N]**, Dh, India, Kolkata, Bengal, Islamabad, Delhi, Indian, Myanmar, Colombo |
| A top-10 | L4 (N rank 6, S rank 33): India, San, Sri, South, Nepal, **China [N]**, Cape, Africa, S, Bath | L20 (N rank 1, S rank 113): **Bangladesh [N]**, Sri, capital, South, Nam, Bh, Bang, India, Dh, New |

## tp2-0408 cobalt (element; has the chemical symbol; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The element that comes right before cobalt in the periodic table has the chemical symbol | The element that comes right after cobalt in the periodic table has the chemical symbol |
| needed bridge / answer | iron / Fe | nickel / Ni |
| continuation | ' Fe. Question: What is the chemical symbol for the' | ' Co. Question: What is the chemical symbol for the' |
| model top-5 next | ' Fe', ' Co', ' **', ' Ni', " '" | ' Co', ' Ni', ' **', ' Fe', " '" |
| jpp top-10 | L28 (N rank 1, S rank 6): **iron [N]**, 钴, cob, 的铁, 鐵, _nickel [S]_, 铁的, 铁, Co, Chromium | L28 (N rank 4, S rank 1): _iron [S]_, 钴, cob, **nickel [N]**, platinum, 的铁, 鐵, Chromium, Co, copper |
| A top-10 | L16 (N rank 2, S rank 64): manganese, **iron [N]**, hydrogen, M, sulfur, the, Si, carbon, Y, H | L24 (N rank 4, S rank 2): Cob, _iron [S]_, C, **nickel [N]**, ruth, Co, M, Sc, element, rh |

## tp2-0039 Tanzania (neighbour; has as its capital the city of; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The country directly north of Tanzania has as its capital the city of | The country directly south of Tanzania has as its capital the city of |
| needed bridge / answer | Kenya / Nairobi | Mozambique / Maputo |
| continuation | ' Dodoma. Question: What is the capital of the' | ' Dodoma. Question: What is the capital of the' |
| model top-5 next | ' Dod', ' Ar', ' Dar', ' K', ' Nairobi' | ' Dod', ' Dar', ' Map', ' ___', ' Har' |
| jpp top-10 | L28 (N rank 3, S rank 1287): Nairobi, Tanzania, **Kenya [N]**, Uganda, Rwanda, Dar, Zambia, Cairo, African, Kamp | L20 (N rank 340, S rank 12): Tanzania, Nigeria, Africa, Uganda, 非洲, Ghana, Sudan, African, Zambia, Zimbabwe |
| A top-10 | L20 (N rank 3, S rank 4205): Tanzania, capital, **Kenya [N]**, South, Moz, Uganda, Zambia, Equ, Zimbabwe, Africa | L28 (N rank 1039, S rank 14): Dar, Mal, Z, Africa, South, Zambia, Zimbabwe, Moz, Bot, Map |

## tp2-0363 Wyoming (state_neighbour; has as its capital the city of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The state directly north of Wyoming has as its capital the city of | The state directly south of Wyoming has as its capital the city of |
| needed bridge / answer | Montana / Helena | Colorado / Denver |
| continuation | ' Cheyenne. Question: What is the name of' | ' Cheyenne. Question: What is the name of' |
| model top-5 next | ' Che', ' Bill', ' Denver', ' Helena', ' Pierre' | ' Che', ' Denver', ' Santa', ' Helena', ' Bill' |
| jpp top-10 | L20 (N rank 2, S rank 6): Wyoming, **Montana [N]**, Idaho, Saskatchewan, Nebraska, _Colorado [S]_, Nevada, Oklahoma, Utah, City | L28 (N rank 2, S rank 22): Denver, **Colorado [N]**, Wyoming, Albuquerque, Oklahoma, Utah, Che, Omaha, Boise, Kansas |
| A top-10 | L28 (N rank 3, S rank 12): Denver, Wyoming, **Montana [N]**, Sioux, Idaho, Yellowstone, Omaha, Utah, Che, Buffalo | L20 (N rank 2, S rank 10): Wyoming, **Colorado [N]**, Kansas, Utah, Missouri, Nevada, Arizona, Oklahoma, Kentucky, _Montana [S]_ |

## tp2-0510 Strangers on a Train (book_film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The author of the novel Strangers on a Train was born in the country of | The director of the film Strangers on a Train was born in the country of |
| needed bridge / answer | Highsmith / United States | Hitchcock / England |
| continuation | ' Austria. Question: Who wrote the novel Strangers on' | ' Austria. Question: What is the director of the film' |
| model top-5 next | ' Austria', ' the', ' Germany', ' France', ' birth' | ' Austria', ' Germany', ' France', ' the', ' birth' |
| jpp top-10 | L4 (N rank 810, S rank 11014): countries, nations, country, America, land, millions, continent, United, of, national | L16 (N rank 1536, S rank 2301): Country, countries, Kingdom, Nations, 国的, 该国, France, nationality, national, -country |
| A top-10 | L20 (N rank 313, S rank 70): birth, United, America, France, George, England, Canada, nationality, USA, Germany | L8 (N rank 48, S rank 850): Australia, Oscar, B, New, America, The, Ben, David, John, Carl |

## tp2-0030 Afghanistan (neighbour; has as its capital the city of; medium)

| | prompt A | prompt B |
|---|---|---|
| prompt | The country directly west of Afghanistan has as its capital the city of | The country directly south of Afghanistan has as its capital the city of |
| needed bridge / answer | Iran / Tehran | Pakistan / Islamabad |
| continuation | ' Kabul. Question: What is the capital of the country' | ' Kabul. Question: What is the capital of the country' |
| model top-5 next | ' Kabul', ' Islamabad', ' T', ' Tehran', ' Her' | ' Kabul', ' Islamabad', ' Kand', ' Tehran', ' Her' |
| jpp top-10 | L28 (N rank 5, S rank 9): Kabul, Islamabad, Tehran, Afghan, **Iran [N]**, Afghanistan, Iranian, Uzbek, _Islamic [S]_, Pakistan | L28 (N rank 3, S rank 10): Kabul, Islamabad, **Pakistan [N]**, Afghan, Afghanistan, Tehran, Karachi, Islamic, Islam, _Iran [S]_ |
| A top-10 | L24 (N rank 4, S rank 3): Afghanistan, Kabul, _Pakistan [S]_, **Iran [N]**, Tehran, Taj, Islamabad, Gh, Uzbek, capital | L24 (N rank 3, S rank 16): Afghanistan, Kabul, **Pakistan [N]**, Islamabad, capital, Karachi, Taj, India, Taliban, Af |

## tp2-0446 Phantom Thread (film; was born in the country of; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The director of the film Phantom Thread was born in the country of | The lead actor of the film Phantom Thread was born in the country of |
| needed bridge / answer | Anderson / United States | Day-Lewis / England |
| continuation | ' the United States. Question: What is the director of' | ' the United Kingdom. Question: What is the lead actor' |
| model top-5 next | ' the', ' England', ' birth', ' United', ' Ireland' | ' the', ' England', ' United', ' Ireland', ' birth' |
| jpp top-10 | L20 (N rank 332, S rank 9642): Country, Kingdom, land, British, countries, national, nation, England, Canada, 国的 | L16 (N rank 2007, S rank 571): Country, Kingdom, countries, Nations, 国的, 该国, national, Province, Republic, State |
| A top-10 | L8 (N rank 77, S rank 602): Australia, Antarctica, Oscar, Madagascar, B, Ben, South, The, Austria, Estonia | L20 (N rank 161, S rank 104): Australia, Canada, England, United, France, Ben, London, Ireland, Austria, Europe |

## tp2-0193 the Statue of Liberty (event; uses a currency called the; high)

| | prompt A | prompt B |
|---|---|---|
| prompt | The country that received the Statue of Liberty uses a currency called the | The country that gifted the Statue of Liberty uses a currency called the |
| needed bridge / answer | United States / dollar | France / euro |
| continuation | ' dollar. Question: What is the name of the currency' | ' Euro. Question: What is the country that gifted the' |
| model top-5 next | ' dollar', ' Euro', ' euro', ' **', ' peso' | ' Euro', ' dollar', ' euro', ' **', ' Dollar' |
| jpp top-10 | L16 (N rank 2, S rank 136): American, **United [N]**, British, Dollar, national, currency, America, Canadian, gold, Australian | L28 (N rank 28, S rank 22): euro, franc, currency, dollar, Canadian, peso, yen, US, currencies, yuan |
| A top-10 | L8 (N rank 2, S rank 225): dollar, **United [N]**, currency, coin, penny, Liberty, cent, The, New, Washington | L24 (N rank 11, S rank 1): _United [S]_, dollar, euro, franc, US, currency, National, New, the, country |
