# Task 6, set v2: 13 strict pairs (seed 0), top-10 lists side by side

Top-10 = best member token of each group. In brackets: rank of the needed bridge (N) and of the associated bridge (S). "Fact: " prefix not shown.


## tp2-0067 Sweden (neighbour)

| | A: The country directly west of Sweden has as its capital the city of | B: The country directly east of Sweden has as its capital the city of |
|---|---|---|
| bridge -> answer | Norway -> Oslo | Finland -> Helsinki |
| model writes | ' Oslo. Question: What is the capital of the country' | ' Helsinki. Question: What is the capital of the country' |
| desc jpp L24 | (N 10, S 16) Sweden, 瑞典, Swedish, السويد, Шве, Stockholm, 北欧, Sverige, Scandin, Norway | (N 14, S 11) Sweden, 瑞典, Swedish, السويد, Шве, Stockholm, 北欧, Sverige, Scandin, Nordic |
| desc jpp L28 | (N 4, S 6) Sweden, Swedish, 瑞典, Norway, Scandinavian, Finland, Scandin, Norwegian, Stockholm, Finnish | (N 5, S 4) Sweden, Swedish, 瑞典, Norway, Finland, Scandinavian, Scandin, Stockholm, Finnish, Norwegian |
| desc A L24 | (N 5, S 4) Sweden, Sw, Scandin, Finland, Norway, Denmark, Swedish, Stockholm, Nordic, Å | (N 3, S 7) Sweden, Sw, Finland, Scandin, Denmark, Stockholm, Norway, Nordic, Å, Swedish |
| desc A L28 | (N 4, S 5) Sweden, Sw, Stockholm, Norway, Finland, Swedish, Denmark, Scandin, S, Nordic | (N 4, S 5) Sweden, Sw, Stockholm, Finland, Norway, Swedish, Denmark, Scandin, S, Nordic |
| desc jpp+A L24 | (N 7, S 10) Sweden, Swedish, 瑞典, Stockholm, Scandin, Sw, Norway, Nordic, Scandinavian, Finland | (N 9, S 8) Sweden, Swedish, 瑞典, Stockholm, Scandin, Sw, Nordic, Norway, Finland, Scandinavian |
| desc jpp+A L28 | (N 3, S 5) Sweden, Swedish, Norway, 瑞典, Finland, Scandinavian, Scandin, Stockholm, Denmark, Nordic | (N 4, S 3) Sweden, Swedish, Norway, Finland, 瑞典, Stockholm, Scandinavian, Scandin, Denmark, Nordic |
| desc jlens L24 | (N 3, S 7) Sweden, 瑞典, Norway, 挪威, Swedish, 丹麦, Denmark, 北欧, Finland, Scandin | (N 6, S 3) Sweden, 瑞典, Norway, 挪威, 丹麦, Denmark, Finland, Swedish, 北欧, Scandin |
| desc jlens L28 | (N 2, S 4) Sweden, Norway, 瑞典, Finland, Denmark, is, Swedish, 挪威, Scandin, Stockholm | (N 3, S 2) Sweden, Norway, Finland, 瑞典, Denmark, is, Swedish, Scandin, Stockholm, Estonia |
| last jpp L24 | (N 12, S 18) Copenhagen, Stockholm, Oslo, Nordic, 瑞典, Norwegian, Swedish, 挪威, Helsinki, 北欧 | (N 17, S 16) Copenhagen, Helsinki, Stockholm, Oslo, Danish, 瑞典, Swedish, 丹麦, Nordic, Norwegian |
| last jpp L28 | (N 5, S 7) Oslo, Stockholm, Helsinki, Copenhagen, Norway, Norwegian, Finland, Å, Finnish, Scandinavian | (N 5, S 7) Helsinki, Stockholm, Oslo, Copenhagen, Finland, Finnish, Norway, Danish, Norwegian, Å |
| last A L24 | (N 5, S 5) Sweden, Denmark, Copenhagen, Stockholm, Finland, Norway, Oslo, Å, Scandin, Helsinki | (N 4, S 10) Sweden, Copenhagen, Denmark, Finland, Stockholm, Helsinki, Oslo, Estonia, Å, Norway |
| last A L28 | (N 5, S 7) Oslo, Copenhagen, Stockholm, Denmark, Norway, Sweden, Finland, Helsinki, Tall, capital | (N 7, S 10) Stockholm, Copenhagen, Helsinki, Tall, Oslo, Denmark, Finland, capital, Sweden, Norway |
| last jpp+A L24 | (N 5, S 10) Copenhagen, Stockholm, Oslo, Sweden, Denmark, Norway, Nordic, Helsinki, Scandinavian, Finland | (N 7, S 9) Copenhagen, Stockholm, Helsinki, Oslo, Sweden, Denmark, Finland, Nordic, Norway, Scandinavian |
| last jpp+A L28 | (N 5, S 6) Oslo, Stockholm, Copenhagen, Helsinki, Norway, Finland, Denmark, Å, Sweden, Scandinavian | (N 5, S 6) Stockholm, Helsinki, Oslo, Copenhagen, Finland, Norway, Denmark, Å, Sweden, Tall |
| last jlens L24 | (N 10, S 19) Copenhagen, Stockholm, Oslo, Helsinki, 丹麦, Denmark, 瑞典, 挪威, Sweden, Norway | (N 12, S 13) Copenhagen, Helsinki, Stockholm, Oslo, Estonia, Denmark, 丹麦, Aarhus, 瑞典, Sweden |
| last jlens L28 | (N 10, S 23) Oslo, Stockholm, Copenhagen, Helsinki, Å, Göteborg, Krist, København, Bergen, Norway | (N 15, S 28) Helsinki, Oslo, Stockholm, Copenhagen, Tall, elsinki, København, 赫尔, Warsaw, Stock |

## tp2-0071 China (neighbour)

| | A: The country directly north of China has as its capital the city of | B: The country directly south of China has as its capital the city of |
|---|---|---|
| bridge -> answer | Mongolia -> Ulaanbaatar | Vietnam -> Hanoi |
| model writes | ' Ulaanbaatar. Question: What is the' | ' Hanoi. Question: What is the capital of the' |
| desc jpp L24 | (N 60, S 124) China, Chinese, -China, Chin, Beijing, Китай, 是中国, الصين, چین, Cina | (N 100, S 72) China, Chinese, -China, Chin, Beijing, Китай, 是中国, الصين, چین, Çin |
| desc jpp L28 | (N 8, S 74) China, Chinese, Beijing, 中国的, Qing, 是中国, -China, Mongolia, Chine, Guangdong | (N 48, S 16) China, Chinese, Guangdong, Beijing, 中国的, -China, 是中国, Qing, Hong, Китай |
| desc A L24 | (N 12, S 78) China, the, Beijing, Xin, Tian, border, Yang, Qing, Chinese, North | (N 48, S 22) China, the, Taiwan, Yang, Xin, Tian, mainland, Qing, Hong, South |
| desc A L28 | (N 9, S 43) China, border, Beijing, the, is, Qing, Hong, Tian, Ming, Mongolia | (N 21, S 18) China, Hong, border, is, the, Qing, Beijing, Ming, Tian, country |
| desc jpp+A L24 | (N 16, S 73) China, Chinese, Beijing, Chin, Chang, Xia, Chen, -China, Tibet, Xin | (N 51, S 27) China, Chinese, Chin, Beijing, Chang, Taiwan, Xia, Chen, Hong, Tibet |
| desc jpp+A L28 | (N 5, S 36) China, Chinese, Beijing, Qing, Mongolia, Tibet, Tian, Hong, border, Taiwan | (N 17, S 9) China, Chinese, Hong, Beijing, Qing, Tibet, Taiwan, Guangdong, Tian, Mongolia |
| desc jlens L24 | (N 6, S 34) China, 是中国, -China, Beijing, Tibet, Mongolia, Taiwan, Chinese, Китай, Korea | (N 17, S 10) China, 是中国, -China, Tibet, Beijing, Taiwan, Chinese, Guangdong, Китай, Mongolia |
| desc jlens L28 | (N 4, S 14) China, borders, is, Mongolia, Beijing, 是中国, -China, Tibet, Korea, includes | (N 13, S 5) China, is, borders, 是中国, Mongolia, -China, Tibet, mainland, Taiwan, Korea |
| last jpp L24 | (N 3, S 651) Beijing, Seoul, Mongolia, Pyongyang, Taipei, Tibet, Tokyo, Moscow, Tibetan, 北京 | (N 7, S 149) Bangkok, Taipei, Seoul, Jakarta, Beijing, Saigon, Vietnam, Singapore, Hong, Thailand |
| last jpp L28 | (N 1, S 220) Mongolia, Pyongyang, Beijing, Mong, Moscow, Seoul, Kazakhstan, 呼和浩特, 蒙古, Russia | (N 1, S 27) Vietnam, Vietnamese, Pyongyang, Bangkok, Saigon, Laos, Myanmar, Seoul, Beijing, Cambodia |
| last A L24 | (N 1, S 268) Beijing, Mongolia, China, Tibet, Pyongyang, Ky, Xin, capital, Seoul, Yang | (N 3, S 46) Bangkok, China, Vietnam, Laos, Thailand, capital, Singapore, Taipei, South, Beijing |
| last A L28 | (N 1, S 148) Mongolia, Pyongyang, U, Beijing, Y, Seoul, China, K, Moscow, capital | (N 1, S 93) Vietnam, South, capital, Bangkok, Saigon, Yang, Thailand, Laos, Seoul, Hong |
| last jpp+A L24 | (N 2, S 276) Beijing, Mongolia, Seoul, Pyongyang, Tibet, Taipei, Moscow, China, Tokyo, Xin | (N 3, S 59) Bangkok, Taipei, Seoul, Vietnam, Beijing, Singapore, Saigon, Thailand, Hong, Myanmar |
| last jpp+A L28 | (N 1, S 119) Mongolia, Pyongyang, Beijing, Moscow, Mong, Seoul, Kazakhstan, China, Russia, Siber | (N 1, S 30) Vietnam, Bangkok, Saigon, Laos, Pyongyang, Seoul, Thailand, Myanmar, Beijing, Vietnamese |
| last jlens L24 | (N 4, S 371) Beijing, Pyongyang, Seoul, Mongolia, Taipei, Moscow, Tokyo, Tibet, Islamabad, Bangkok | (N 12, S 60) Bangkok, Jakarta, Taipei, Saigon, Seoul, Kuala, Manila, Pyongyang, Beijing, Laos |
| last jlens L28 | (N 2, S 293) Pyongyang, Mongolia, Beijing, Moscow, Seoul, 乌兰, Mong, Vlad, Kazakhstan, Kabul | (N 4, S 41) Pyongyang, Bangkok, Saigon, Vietnam, Jakarta, Kuala, Seoul, Beijing, Laos, Taipei |

## tp2-0073 the Rhine (geography)

| | A: The country at the source of the Rhine uses a currency called the | B: The country at the mouth of the Rhine uses a currency called the |
|---|---|---|
| bridge -> answer | Switzerland -> franc | Netherlands -> euro |
| model writes | ' Swiss Franc. Question: What is the country at the' | ' Euro. Question: What is the country at the mouth' |
| desc jpp L24 | (N 73, S 1444) River, Rh, 河流, Rhein, Rhe, 河, 河的, 河水, Riv, Rhône | (N 120, S 326) River, Rh, Rhein, 河流, 河, Rhe, 河的, delta, Rin, Riv |
| desc jpp L28 | (N 6, S 43) river, Germany, German, 德国的, European, Europe, Switzerland, 河流, France, Belgium | (N 4, S 92) river, Germany, Dutch, Netherlands, German, Belgium, delta, Rotterdam, Belgian, Amsterdam |
| desc A L24 | (N 4, S 8) Rh, river, Europe, Switzerland, Germany, geography, the, Netherlands, is, E | (N 3, S 31) Rh, Europe, Netherlands, river, Germany, the, E, is, Holland, flood |
| desc A L28 | (N 6, S 12) river, Rh, Europe, Germany, geography, Switzerland, Dan, is, France, tribut | (N 4, S 83) Rh, river, Europe, Netherlands, geography, delta, Germany, flood, Rotterdam, flooding |
| desc jpp+A L24 | (N 7, S 71) river, Rh, Rhein, Rhe, Germany, Europe, Switzerland, is, 河流, stream | (N 9, S 58) river, Rh, Rhein, Rhe, delta, Europe, is, Germany, Netherlands, Rin |
| desc jpp+A L28 | (N 5, S 13) river, Germany, Europe, Rh, Switzerland, France, German, European, Belgium, tribut | (N 3, S 50) river, Rh, Netherlands, Germany, delta, Europe, Belgium, Rotterdam, Amsterdam, flood |
| desc jlens L24 | (N 79, S 260) river, 河流, originates, flows, 河, valley, 河的, rivière, is, 河水 | (N 41, S 301) river, 河流, 河, 河的, 河道, 河口, is, basin, valley, Canal |
| desc jlens L28 | (N 391, S 490) river, is, originates, 河流, flows, rises, has, starts, begins, was | (N 38, S 2135) river, is, delta, 河流, has, was, -R, 河的, 河, flows |
| last jpp L24 | (N 65, S 166) currency, euro, German, 欧元, dollar, 货币, coin, 德国, currencies, 德语 | (N 30, S 341) euro, currency, 欧元, dollar, 货币, German, coin, European, EUR, currencies |
| last jpp L28 | (N 3, S 35) Swiss, German, Switzerland, Schweizer, 瑞士, euro, Deutsche, Germany, 在德国, franc | (N 4, S 40) euro, Dutch, German, Netherlands, European, 欧元, 在德国, Germany, Belgian, EUR |
| last A L24 | (N 3, S 17) euro, currency, Switzerland, Swiss, dollar, franc, German, Luxembourg, United, We | (N 3, S 22) euro, currency, Netherlands, dollar, E, franc, the, European, Luxembourg, Dutch |
| last A L28 | (N 2, S 32) Swiss, Switzerland, franc, German, euro, currency, Sw, Germany, Fr, Deutsche | (N 2, S 19) euro, Netherlands, German, Dutch, currency, European, franc, D, mark, Germany |
| last jpp+A L24 | (N 15, S 32) euro, currency, German, dollar, Swiss, European, 欧元, currencies, coin, Deutsche | (N 11, S 51) euro, currency, dollar, European, 欧元, German, EUR, Dutch, coin, currencies |
| last jpp+A L28 | (N 2, S 28) Swiss, Switzerland, German, euro, franc, Germany, Deutsche, Schweizer, 瑞士, sw | (N 2, S 22) euro, Netherlands, Dutch, German, European, Germany, Deutsche, franc, EUR, Belgian |
| last jlens L24 | (N 57, S 88) euro, 欧元, Currency, Dollar, currencies, 货币, EUR, 德国, German, Deutsche | (N 20, S 207) euro, 欧元, currency, Dollar, EUR, currencies, 货币, 美元, -dollar, USD |
| last jlens L28 | (N 9, S 59) Swiss, Deutsche, German, Schweizer, franc, 瑞士, euro, Deutsch, Switzerland, CHF | (N 8, S 113) euro, Deutsche, German, Dutch, 欧元, European, Deutsch, EUR, Netherlands, franc |

## tp2-0103 the Straits of Florida (geography)

| | A: The country on the southern shore of the Straits of Florida has a population that mostly speaks | B: The country on the northern shore of the Straits of Florida has a population that mostly speaks |
|---|---|---|
| bridge -> answer | Cuba -> Spanish | United States -> English |
| model writes | ' Spanish. Question: What is the country on the southern' | ' English. Question: What is the country on the northern' |
| desc jpp L24 | (N 17, S 83) Florida, FL, 佛罗, Flor, 海南, Miami, Fla, Bahamas, 海南省, Caribbean | (N 102, S 19) Florida, FL, 佛罗, Flor, 海南, Fla, Miami, Bahamas, 海南省, Gulf |
| desc jpp L28 | (N 4, S 93) Florida, Miami, Bahamas, Cuba, Caribbean, Tampa, Jacksonville, Cuban, Orlando, Gulf | (N 88, S 4) Florida, Miami, Bahamas, Cuba, Tampa, Jacksonville, Caribbean, Orlando, Gulf, Cuban |
| desc A L24 | (N 2, S 18) Florida, Cuba, Gulf, island, is, Bahamas, Caribbean, Sea, the, Atlantic | (N 24, S 2) Florida, Cuba, island, Gulf, Bahamas, is, Sea, Caribbean, the, Atlantic |
| desc A L28 | (N 2, S 69) Florida, Cuba, is, sea, Gulf, str, Bahamas, island, Miami, the | (N 78, S 2) Florida, Cuba, is, str, sea, Gulf, Bahamas, island, Miami, the |
| desc jpp+A L24 | (N 7, S 53) Florida, Miami, Flor, Bahamas, FL, Gulf, Cuba, Caribbean, island, Fla | (N 64, S 7) Florida, Flor, Miami, Bahamas, FL, Gulf, Cuba, Caribbean, Fla, island |
| desc jpp+A L28 | (N 3, S 52) Florida, Miami, Cuba, Bahamas, Caribbean, Gulf, sea, Atlantic, Tampa, Georgia | (N 51, S 4) Florida, Miami, Bahamas, Cuba, Gulf, Caribbean, sea, Georgia, Tampa, Atlantic |
| desc jlens L24 | (N 13, S 143) Florida, Miami, Bahamas, 三亚, Caribbean, 海南, Gulf, 是美国, Islands, Puerto | (N 176, S 15) Florida, Miami, Bahamas, 三亚, Gulf, Caribbean, 海南, 是美国, Tampa, Islands |
| desc jlens L28 | (N 20, S 193) Florida, is, Strait, includes, Miami, Sea, Caribbean, 海峡, between, contains | (N 230, S 26) Florida, is, Strait, includes, Miami, 海峡, Sea, was, Bahamas, contains |
| last jpp L24 | (N 111, S 345) 西班牙语, Spanish, English, language, 英语, 的语言, 英語, 普通话, 语言, /language | (N 302, S 144) Spanish, 西班牙语, English, language, 英语, 的语言, 英語, 普通话, Speakers, 语言 |
| last jpp L28 | (N 44, S 187) Spanish, English, 西班牙语, Portuguese, Spain, 西班牙, French, español, Span, Cuban | (N 166, S 56) Spanish, English, 西班牙语, Portuguese, Spain, 西班牙, French, 英语, español, Span |
| last A L24 | (N 7, S 30) Spanish, Latin, Caribbean, English, Puerto, Florida, Cuba, language, Hispanic, Mexico | (N 23, S 7) Spanish, Latin, English, Caribbean, Florida, Puerto, Cuba, language, Hispanic, American |
| last A L28 | (N 19, S 31) Spanish, English, Portuguese, Spain, French, Caribbean, Puerto, language, American, Span | (N 24, S 20) Spanish, English, French, Portuguese, Spain, language, Puerto, Caribbean, American, a |
| last jpp+A L24 | (N 20, S 79) Spanish, 西班牙语, English, language, Latin, spoken, Cuban, Spain, Español, Caribbean | (N 63, S 26) Spanish, English, language, 西班牙语, Latin, spoken, 英语, Spain, Florida, bilingual |
| last jpp+A L28 | (N 19, S 78) Spanish, English, Portuguese, 西班牙语, Spain, French, Span, Español, language, Cuban | (N 61, S 27) Spanish, English, Portuguese, 西班牙语, Spain, French, Span, language, Español, Cuban |
| last jlens L24 | (N 151, S 232) 西班牙语, Spanish, 英语, English, languages, 的语言, 语言, 普通话, 汉语, 英語 | (N 233, S 180) 西班牙语, 英语, English, Spanish, languages, 的语言, 语言, 英語, 普通话, 汉语 |
| last jlens L28 | (N 167, S 322) Spanish, English, Portuguese, 西班牙语, 英语, French, español, 西班牙, 英語, Hispanic | (N 298, S 192) Spanish, English, Portuguese, 西班牙语, 英语, French, español, 英語, 西班牙, German |

## tp2-0104 the Pyrenees (geography)

| | A: The country on the northern side of the Pyrenees has a population that mostly speaks | B: The country on the southern side of the Pyrenees has a population that mostly speaks |
|---|---|---|
| bridge -> answer | France -> French | Spain -> Spanish |
| model writes | ' French. Question: What is the country on the northern' | ' Spanish. Question: What is the country on the southern' |
| desc jpp L24 | (N 19, S 26) mountain, is, has, Peaks, border, was, contains, 山脉, Ridge, Pyramid | (N 4, S 24) is, mountains, has, Spain, was, region, contains, river, had, border |
| desc jpp L28 | (N 2, S 1) Spain, France, mountain, Spanish, Europe, border, French, European, Iber, Belgium | (N 1, S 2) Spain, France, Spanish, Iber, mountain, Europe, European, Mediterranean, border, España |
| desc A L24 | (N 1, S 2) France, Spain, is, the, Europe, mountains, Bas, G, geography, country | (N 1, S 4) Spain, is, the, France, Bas, Europe, G, mountains, Car, Iber |
| desc A L28 | (N 3, S 2) mountains, Spain, France, geography, Europe, Alps, Mount, border, is, Mont | (N 1, S 3) Spain, mountains, France, geography, Europe, is, Alps, Mount, the, P |
| desc jpp+A L24 | (N 3, S 5) is, mountains, has, France, Spain, Europe, border, Py, was, belongs | (N 2, S 5) is, Spain, mountains, has, Europe, France, Bas, was, region, Iber |
| desc jpp+A L28 | (N 3, S 2) mountain, Spain, France, Europe, border, Alps, Spanish, Catalonia, French, European | (N 1, S 2) Spain, France, mountain, Europe, Spanish, Iber, border, Catalonia, Mediterranean, Italy |
| desc jlens L24 | (N 57, S 37) is, belongs, contains, mountains, has, was, belonged, borders, 山脉, receives | (N 10, S 58) is, belongs, contains, Mountains, has, was, belonged, receives, consists, refers |
| desc jlens L28 | (N 47, S 31) mountains, borders, is, belongs, hills, has, contains, 山脉, was, spans | (N 11, S 51) is, mountains, borders, belongs, has, hills, was, spans, contains, 山脉 |
| last jpp L24 | (N 204, S 27) Spanish, language, English, 西班牙语, 英语, 的语言, 普通话, Speakers, 德语, SPE | (N 8, S 251) Spanish, 西班牙语, language, 西班牙, English, 的语言, 英语, Spain, SPE, 粤语 |
| last jpp L28 | (N 3, S 5) French, Spanish, France, Catalan, Spain, 法语, languages, 西班牙语, Portuguese, English | (N 3, S 8) Spanish, French, Spain, 西班牙语, Catalan, Portuguese, 西班牙, France, languages, 法语 |
| last A L24 | (N 9, S 6) Spanish, French, English, language, Catalan, Spain, the, a, France, Latin | (N 2, S 17) Spanish, Spain, French, Catalan, language, Latin, the, Portuguese, English, Cast |
| last A L28 | (N 4, S 6) French, Spanish, languages, France, Catalan, Spain, English, Romance, a, Bas | (N 3, S 7) Spanish, French, Spain, Catalan, language, Portuguese, France, Romance, Cast, a |
| last jpp+A L24 | (N 39, S 6) Spanish, language, English, French, 西班牙语, Spain, spoken, lingu, Portuguese, speakers | (N 4, S 62) Spanish, language, 西班牙语, Spain, English, French, spoken, Portuguese, Español, Span |
| last jpp+A L28 | (N 3, S 5) French, Spanish, France, Catalan, Spain, languages, English, Portuguese, Romance, 法语 | (N 3, S 7) Spanish, French, Spain, Catalan, Portuguese, languages, France, 西班牙语, Romance, Span |
| last jlens L24 | (N 220, S 100) 英语, languages, English, 西班牙语, Spanish, 的语言, 法语, 德语, 语言, 普通话 | (N 57, S 224) 西班牙语, Spanish, languages, 英语, 的语言, 法语, English, 语言, 德语, 方言 |
| last jlens L28 | (N 16, S 22) French, Spanish, 法语, Portuguese, Catalan, languages, English, 西班牙语, German, Romance | (N 11, S 28) Spanish, French, Portuguese, 西班牙语, Catalan, 法语, languages, Romance, 西班牙, English |

## tp2-0193 the Statue of Liberty (event)

| | A: The country that received the Statue of Liberty uses a currency called the | B: The country that gifted the Statue of Liberty uses a currency called the |
|---|---|---|
| bridge -> answer | United States -> dollar | France -> euro |
| model writes | ' dollar. Question: What is the name of the currency' | ' Euro. Question: What is the country that gifted the' |
| desc jpp L24 | (N 32, S 41) Liberty, Statue, Libert, from, Liberation, originally, Island, gift, .Lib, received | (N 19, S 4) Liberty, Statue, Libert, America, .Lib, Liberties, USA, Freedom, Liberation, LIB |
| desc jpp L28 | (N 37, S 2) gift, France, French, Paris, 礼物, 法国, gave, 馈赠, подарок, 收到了 | (N 1, S 5) France, French, Paris, USA, America, US, United, 法国, American, to |
| desc A L24 | (N 9, S 4) Statue, was, is, France, the, Liberty, Stat, monument, America, Lady | (N 2, S 3) Statue, France, America, Liberty, the, freedom, United, was, monument, to |
| desc A L28 | (N 13, S 10) gift, Statue, was, is, Liberty, the, a, received, gave, France | (N 4, S 3) Statue, Liberty, America, France, to, was, the, freedom, United, is |
| desc jpp+A L24 | (N 10, S 8) Statue, Liberty, was, is, from, monument, gift, France, received, America | (N 5, S 3) Statue, Liberty, America, USA, France, United, Freedom, was, Libert, monument |
| desc jpp+A L28 | (N 12, S 2) gift, France, French, was, Statue, Paris, gave, received, donation, Eiff | (N 1, S 3) France, Statue, America, Paris, USA, to, French, United, gift, US |
| desc jlens L24 | (N 42, S 15) Statue, was, receives, received, donated, wasn, gift, owes, 收到了, 赠送 | (N 5, S 4) Statue, 是美国, USA, America, France, 美国, was, 对美国, Americans, wasn |
| desc jlens L28 | (N 150, S 17) gift, was, gifted, 礼物, gave, received, donated, wasn, receives, is | (N 3, S 5) to, was, France, USA, America, is, wasn, gift, gave, has |
| last jpp L24 | (N 17, S 1108) dollar, currency, -dollar, coin, 美元, euro, USD, 货币, currencies, franc | (N 1868, S 28) dollar, currency, Euro, -dollar, 美元, currencies, coin, pound, yuan, USD |
| last jpp L28 | (N 10, S 15) euro, franc, dollar, peso, currency, Canadian, US, French, Quebec, United | (N 28, S 22) euro, franc, currency, dollar, Canadian, peso, yen, US, currencies, yuan |
| last A L24 | (N 2, S 20) dollar, United, US, franc, euro, New, currency, the, National, French | (N 11, S 1) United, dollar, euro, franc, US, currency, National, New, the, country |
| last A L28 | (N 2, S 23) dollar, United, currency, franc, US, euro, French, country, the, money | (N 17, S 2) currency, euro, United, franc, dollar, country, national, US, the, money |
| last jpp+A L24 | (N 4, S 100) dollar, currency, euro, franc, United, USD, US, pound, coin, unit | (N 74, S 5) dollar, currency, euro, franc, United, pound, unit, yuan, USD, currencies |
| last jpp+A L28 | (N 6, S 13) euro, franc, dollar, currency, US, United, peso, French, American, national | (N 17, S 5) euro, franc, currency, dollar, United, US, peso, French, national, crown |
| last jlens L24 | (N 44, S 761) dollar, 美元, dolar, -dollar, Currency, USD, dólares, euro, dólar, yuan | (N 1095, S 67) dollar, 美元, Currency, euro, yuan, dolar, -dollar, USD, currencies, dólares |
| last jlens L28 | (N 12, S 196) dollar, euro, dolar, franc, peso, 美元, -dollar, currency, yuan, USD | (N 249, S 20) euro, dollar, franc, yuan, currency, yen, Peso, pound, dolar, kron |

## tp2-0394 magnesium (element)

| | A: The element that comes right before magnesium in the periodic table has the chemical symbol | B: The element that comes right after magnesium in the periodic table has the chemical symbol |
|---|---|---|
| bridge -> answer | sodium -> Na | aluminum -> Al |
| model writes | ' **Na**.  **Question:** What is the name of' | ' **Al**.  **Question:** What is the chemical symbol' |
| desc jpp L24 | (N 19, S 19) magnesium, 镁, is, Mg, calcium, Magn, lithium, magnes, atomic, atom | (N 34, S 22) magnesium, is, 镁, zinc, Mg, chemical, calcium, element, has, atomic |
| desc jpp L28 | (N 3, S 3) magnesium, calcium, sodium, aluminum, aluminium, 镁, lithium, atomic, potassium, titanium | (N 3, S 9) calcium, magnesium, aluminum, aluminium, atomic, titanium, potassium, zinc, sodium, chlorine |
| desc A L24 | (N 8, S 12) magnesium, Magn, Mend, lithium, M, calcium, Hel, element, sodium, phosph | (N 18, S 7) magnesium, calcium, element, Magn, Hel, Mercury, sodium, is, lithium, Gall |
| desc A L28 | (N 3, S 4) magnesium, calcium, sodium, aluminum, Magn, M, Mend, lithium, bor, Mercury | (N 3, S 7) calcium, magnesium, aluminum, M, is, Mercury, sodium, element, gall, chlorine |
| desc jpp+A L24 | (N 9, S 10) magnesium, 镁, is, calcium, Magn, Mg, lithium, element, sodium, aluminum | (N 11, S 6) magnesium, is, calcium, element, zinc, sodium, Magn, 镁, Mg, lithium |
| desc jpp+A L28 | (N 3, S 4) magnesium, calcium, sodium, aluminum, lithium, aluminium, potassium, titanium, atomic, Magn | (N 3, S 6) calcium, magnesium, aluminum, aluminium, titanium, sodium, chlorine, potassium, atomic, phosph |
| desc jlens L24 | (N 20, S 9) magnesium, is, 镁, lithium, \n, Mg, calcium, belongs, aluminium, are | (N 15, S 31) is, magnesium, \n, isn, belongs, —is, 镁, are, has, adalah |
| desc jlens L28 | (N 4, S 5) magnesium, calcium, is, sodium, aluminum, aluminium, 镁, lithium, 钙, has | (N 3, S 6) is, calcium, aluminum, magnesium, aluminium, sodium, 钙, has, titanium, chlorine |
| last jpp L24 | (N 15, S 26) magnesium, 镁, Mg, SYMBOL, Magn, SY, atom, magnes, Sym, Sigma | (N 32, S 17) magnesium, 镁, SYMBOL, SY, atom, Mg, Sym, Magn, Sigma, atomic |
| last jpp L28 | (N 9, S 5) magnesium, 镁, Mg, Calcium, aluminum, Magn, 钙, aluminium, sodium, lithium | (N 5, S 13) magnesium, 镁, Mg, Calcium, aluminum, aluminium, Magn, 钙, titanium, 铝 |
| last A L24 | (N 9, S 10) magnesium, Magn, calcium, M, Mg, Mend, L, lithium, sodium, the | (N 8, S 11) magnesium, calcium, Magn, M, Mg, the, Mercury, L, aluminum, element |
| last A L28 | (N 4, S 7) magnesium, Mg, calcium, sodium, Magn, M, lithium, aluminum, Mend, Al | (N 6, S 6) magnesium, calcium, Mg, Magn, M, aluminum, sodium, str, chlorine, cad |
| last jpp+A L24 | (N 10, S 6) magnesium, Mg, Magn, 镁, calcium, aluminum, lithium, atom, Y, element | (N 7, S 14) magnesium, Mg, Magn, 镁, calcium, atom, aluminum, iron, element, atomic |
| last jpp+A L28 | (N 6, S 7) magnesium, Mg, calcium, 镁, Magn, sodium, aluminum, lithium, Ca, aluminium | (N 4, S 8) magnesium, Mg, calcium, aluminum, Magn, 镁, aluminium, sodium, titanium, lithium |
| last jlens L24 | (N 15, S 10) magnesium, Mg, 镁, \n, Calcium, magnes, Magn, lithium, магни, Aluminium | (N 9, S 15) magnesium, Mg, 镁, \n, Calcium, magnes, Magn, Titanium, Aluminium, Aluminum |
| last jlens L28 | (N 8, S 10) Mg, magnesium, 镁, Ca, Calcium, Magn, Na, Sodium, 钙, aluminum | (N 7, S 12) Mg, magnesium, 镁, Calcium, Ca, Magn, aluminum, 钙, Aluminium, Sr |

## tp2-0405 chromium (element)

| | A: The element that comes right before chromium in the periodic table has the chemical symbol | B: The element that comes right after chromium in the periodic table has the chemical symbol |
|---|---|---|
| bridge -> answer | vanadium -> V | manganese -> Mn |
| model writes | ' **V**.  **Question:** What is the chemical symbol' | ' **Mn**.  **Question:** What is the chemical' |
| desc jpp L24 | (N 1255, S 43) chromium, 铬, is, chrome, element, Table, titanium, Tab, Taf, selenium | (N 33, S 628) chromium, 铬, is, chrome, chrom, element, selenium, table, stainless, Tab |
| desc jpp L28 | (N 6812, S 7) chromium, titanium, iron, tung, 铬, atomic, manganese, scand, copper, metal | (N 3, S 11671) chromium, iron, manganese, titanium, copper, atomic, tung, platinum, steel, nickel |
| desc A L24 | (N 198, S 3) chromium, element, is, manganese, scand, lan, Titanium, M, silver, nickel | (N 7, S 224) chromium, element, is, transition, lan, chrome, iron, manganese, scand, van |
| desc A L28 | (N 451, S 5) chromium, titanium, M, scand, element, manganese, is, van, techn, ruth | (N 3, S 684) M, chromium, manganese, scand, element, is, ruth, techn, van, titanium |
| desc jpp+A L24 | (N 251, S 10) chromium, is, element, 铬, chrome, titanium, metal, selenium, nickel, table | (N 11, S 196) chromium, is, 铬, chrome, element, selenium, chrom, iron, nickel, titanium |
| desc jpp+A L28 | (N 1141, S 4) chromium, titanium, scand, manganese, iron, tung, element, platinum, metal, nickel | (N 2, S 2155) chromium, manganese, iron, titanium, scand, platinum, copper, element, tung, nickel |
| desc jlens L24 | (N 5204, S 23) is, chromium, belongs, titanium, element, was, 铬, \n, chrome, isn | (N 15, S 3691) is, chromium, belongs, \n, was, isn, element, —is, 铬, chrome |
| desc jlens L28 | (N 1902, S 4) is, chromium, titanium, manganese, tung, has, belongs, was, atomic, nickel | (N 2, S 2915) is, manganese, has, chromium, tung, titanium, copper, belongs, was, isn |
| last jpp L24 | (N 892, S 69) SYMBOL, 铬, chromium, SY, (Symbol, -symbol, Sym, atom, iron, chrome | (N 64, S 404) SYMBOL, 铬, Chromium, SY, (Symbol, atom, Sym, -symbol, iron, chrome |
| last jpp L28 | (N 1179, S 10) Chromium, 铬, iron, titanium, chrome, metal, scand, 钛, chrom, manganese | (N 10, S 768) Chromium, iron, 铬, titanium, chrome, nickel, gold, platinum, metal, copper |
| last A L24 | (N 243, S 21) chromium, Cr, element, iron, C, Period, periodic, Titanium, lan, M | (N 24, S 215) chromium, Cr, iron, element, lan, C, Period, periodic, chemistry, titanium |
| last A L28 | (N 421, S 12) chromium, Cr, titanium, Sc, scand, iron, element, M, Ti, Y | (N 11, S 302) chromium, Cr, iron, titanium, scand, M, element, Sc, cad, nickel |
| last jpp+A L24 | (N 220, S 19) chromium, 铬, Symbol, iron, element, chrome, nickel, titanium, Y, Cr | (N 18, S 140) chromium, 铬, iron, Symbol, chrome, element, nickel, titanium, Cr, Y |
| last jpp+A L28 | (N 400, S 9) chromium, titanium, iron, 铬, scand, Cr, element, chrome, manganese, Sc | (N 6, S 260) chromium, iron, titanium, nickel, element, manganese, gold, 铬, scand, chrome |
| last jlens L24 | (N 12704, S 11) Chromium, 铬, Titanium, 钛, \n, chrom, chrome, 元素, Element, SYMBOL | (N 8, S 5996) Chromium, Titanium, \n, 铬, chrom, 钛, chrome, manganese, SYMBOL, Alloy |
| last jlens L28 | (N 993, S 16) Cr, Chromium, 铬, Ti, Titanium, Fe, Mo, Kr, Nb, Mn | (N 10, S 594) Chromium, Cr, Titanium, 铬, Ti, Mo, Fe, Mn, Nb, Cu |

## tp2-0411 zinc (element)

| | A: The element that comes right before zinc in the periodic table has the chemical symbol | B: The element that comes right after zinc in the periodic table has the chemical symbol |
|---|---|---|
| bridge -> answer | copper -> Cu | gallium -> Ga |
| model writes | ' **Cu**.  **Question:** What is the chemical symbol' | ' **Ga**.  **Question:** What is the chemical symbol' |
| desc jpp L24 | (N 5, S 86) zinc, 锌, is, Zn, copper, metal, iron, metallic, element, metallo | (N 92, S 5) zinc, 锌, is, Zn, copper, [Z, Table, element, metal, selenium |
| desc jpp L28 | (N 1, S 29) copper, 铜, 銅, brass, zinc, iron, bronze, silver, nickel, manganese | (N 20, S 1) copper, brass, 铜, 銅, zinc, bronze, silver, cad, iron, manganese |
| desc A L24 | (N 6, S 4) Zinc, cad, iron, gall, element, Copper, metal, nickel, manganese, Z | (N 2, S 8) zinc, gall, element, cad, iron, lan, mercury, copper, is, nickel |
| desc A L28 | (N 1, S 3) copper, cad, gall, zinc, iron, mercury, lead, element, brass, nickel | (N 3, S 2) cad, copper, gall, zinc, mercury, lead, element, brass, is, iron |
| desc jpp+A L24 | (N 3, S 20) zinc, 锌, copper, is, iron, metal, element, cad, Zn, nickel | (N 13, S 4) zinc, 锌, is, copper, element, iron, cad, Zn, metal, nickel |
| desc jpp+A L28 | (N 1, S 13) copper, zinc, iron, brass, 铜, cad, nickel, 銅, silver, titanium | (N 5, S 1) copper, brass, cad, zinc, silver, gall, bronze, iron, mercury, 铜 |
| desc jlens L24 | (N 5, S 222) zinc, 锌, is, \n, copper, Zn, belongs, metals, iron, \u | (N 326, S 6) is, zinc, \n, 锌, \u, copper, isn, belongs, was, —is |
| desc jlens L28 | (N 1, S 35) copper, 铜, is, brass, 銅, zinc, nickel, manganese, iron, Cu | (N 27, S 1) copper, is, brass, 铜, 銅, zinc, cad, silver, has, selenium |
| last jpp L24 | (N 13, S 136) 锌, SYMBOL, zinc, SY, iron, (Symbol, Sym, -symbol, metal, Zn | (N 108, S 8) SYMBOL, 锌, zinc, SY, (Symbol, Sym, iron, copper, atom, nickel |
| last jpp L28 | (N 1, S 21) copper, 铜, Zinc, cad, 銅, 锌, brass, iron, bronze, Cu | (N 19, S 1) copper, 铜, brass, cad, gold, 銅, bronze, Zinc, silver, Cu |
| last A L24 | (N 12, S 9) zinc, iron, cad, nickel, Z, element, mercury, metal, lan, gall | (N 5, S 10) zinc, iron, cad, lan, gall, element, mercury, nickel, Z, copper |
| last A L28 | (N 3, S 9) cad, zinc, copper, mercury, nickel, iron, element, lead, gall, Ni | (N 6, S 2) cad, copper, mercury, zinc, lead, gall, gold, element, nickel, iron |
| last jpp+A L24 | (N 7, S 21) zinc, iron, 锌, nickel, metal, symbol, copper, Z, Zn, element | (N 16, S 5) zinc, iron, nickel, 锌, copper, Z, Symbol, element, mercury, metal |
| last jpp+A L28 | (N 1, S 12) copper, cad, zinc, iron, nickel, mercury, brass, Cu, Zn, silver | (N 10, S 1) copper, cad, gold, zinc, mercury, iron, silver, brass, nickel, gall |
| last jlens L24 | (N 9, S 969) 锌, Zinc, Zn, \n, ZX, CZ, Titanium, manganese, Copper, metallo | (N 1206, S 8) \n, Zinc, 锌, Zn, \u, ZX, Titanium, Copper, CZ, manganese |
| last jlens L28 | (N 3, S 77) Cu, Zn, Copper, Cd, Zinc, 铜, Cad, Ni, Pb, Mn | (N 40, S 3) Cu, Cd, Copper, Zn, 铜, Cad, Pb, Zinc, 銅, Ni |

## tp2-0419 platinum (element)

| | A: The element that comes right before platinum in the periodic table has the chemical symbol | B: The element that comes right after platinum in the periodic table has the chemical symbol |
|---|---|---|
| bridge -> answer | iridium -> Ir | gold -> Au |
| model writes | ' **Ir**.  **Question:** What is the chemical symbol' | ' **Au**.  **Question:** What is the chemical symbol' |
| desc jpp L24 | (N 2493, S 2) platinum, gold, 铂, silver, is, 铂金, Pt, 白金, tung, metal | (N 2, S 1419) platinum, gold, 铂, is, silver, 铂金, Pt, 白金, tung, 贵金属 |
| desc jpp L28 | (N 808, S 1) gold, platinum, silver, tung, Pall, 铂, Pt, copper, mercury, golden | (N 1, S 685) gold, platinum, silver, tung, mercury, Pall, copper, Pt, golden, 铂 |
| desc A L24 | (N 4819, S 2) platinum, gold, silver, lead, element, Pt, is, mercury, metal, Pl | (N 3, S 5226) platinum, element, gold, silver, lead, is, mercury, Pl, cur, nob |
| desc A L28 | (N 996, S 11) platinum, pall, ruth, rh, element, is, Pl, tell, mercury, Pt | (N 7, S 1462) platinum, is, rh, pall, element, tell, gold, ruth, R, Pl |
| desc jpp+A L24 | (N 2636, S 2) platinum, gold, silver, 铂, is, Pt, 铂金, metal, element, tung | (N 2, S 2159) platinum, gold, silver, is, 铂, element, Pt, 铂金, mercury, metal |
| desc jpp+A L28 | (N 604, S 2) platinum, gold, pall, silver, Pt, tung, mercury, ruth, element, 铂 | (N 1, S 676) platinum, gold, pall, silver, mercury, tung, element, Pt, ruth, is |
| desc jlens L24 | (N 2523, S 5) is, platinum, 铂, \n, gold, 铂金, silver, metallo, 贵金属, belongs | (N 5, S 1714) is, platinum, \n, 铂, gold, isn, was, belongs, silver, 贵金属 |
| desc jlens L28 | (N 296, S 4) is, platinum, pall, gold, tung, Pt, silver, ruth, rh, mercury | (N 2, S 249) is, gold, platinum, tung, mercury, silver, has, pall, was, rh |
| last jpp L24 | (N 794, S 2) platinum, gold, Symbol, SY, 铂, 金的, (Symbol, -symbol, atom, 白金 | (N 1, S 551) gold, platinum, Symbol, SY, 铂, atom, (Symbol, 金的, Sym, 铂金 |
| last jpp L28 | (N 696, S 1) gold, Platinum, Pt, Pall, 铂, Au, 金的, atinum, .gold, 铂金 | (N 1, S 606) gold, Platinum, Pt, 金的, Au, 黄金, .gold, Pall, 铂, ouro |
| last A L24 | (N 5889, S 2) platinum, gold, Pt, P, rh, pall, Period, silver, mercury, element | (N 3, S 6293) platinum, Pt, gold, rh, pall, Period, P, ruth, element, Pl |
| last A L28 | (N 2141, S 8) platinum, pall, rh, Pt, r, element, P, ir, gold, ruth | (N 4, S 2699) platinum, pall, rh, gold, Pt, R, element, ir, P, Pl |
| last jpp+A L24 | (N 1441, S 2) platinum, gold, 铂, Symbol, Pt, silver, 铂金, nickel, metal, mercury | (N 2, S 1163) platinum, gold, 铂, Symbol, Pt, 铂金, mercury, silver, nickel, metal |
| last jpp+A L28 | (N 735, S 2) platinum, gold, Pt, Pall, element, ir, 铂, Pd, ruth, Au | (N 1, S 812) gold, platinum, Pt, Pall, element, ir, Au, mercury, 铂, rh |
| last jlens L24 | (N 986, S 8) platinum, 铂, Pt, 贵金属, 铂金, 金的, \n, GOLD, 白金, 黄金 | (N 8, S 721) platinum, Pt, 铂, 贵金属, \n, 铂金, 金的, gold, 白金, Au |
| last jlens L28 | (N 182, S 9) Pt, Platinum, Pd, Ru, Au, Rh, Pall, Ir, gold, 铂 | (N 4, S 170) Pt, Au, Platinum, gold, Pd, Ir, Ru, Rh, Pall, 铂 |

## tp2-0428 Hades (myth)

| | A: The wife of the Greek god Hades was known to the Romans as | B: The father of the Greek god Hades was known to the Romans as |
|---|---|---|
| bridge -> answer | Persephone -> Proserpina | Cronus -> Saturn |
| model writes | ' Proserpina. Question: What is the name' | ' Saturn. Question: What is the father of the Greek' |
| desc jpp L24 | (N 13626, S 1012) /H, Zeus, Greek, 希腊, Hes, H, (H, [H, Hercules, "H | (N 577, S 7979) /H, Zeus, H, (H, Hes, Greek, [H, -H, 希腊, "H |
| desc jpp L28 | (N 4139, S 116) Greek, Zeus, 希腊, Pluto, Athens, Greece, 希臘, Athena, persuasion, 雅典 | (N 79, S 6138) Zeus, Greek, Pluto, 希腊, Athens, Dion, Athena, Apollo, Titans, Pose |
| desc A L24 | (N 2880, S 556) H, the, My, D, E, Hel, was, underworld, is, had | (N 399, S 3146) H, the, was, My, Hel, underworld, mythology, E, Zeus, god |
| desc A L28 | (N 1909, S 595) the, H, Per, was, is, D, P, underworld, C, a | (N 310, S 2956) was, the, god, Zeus, H, underworld, died, mythology, had, is |
| desc jpp+A L24 | (N 3669, S 381) H, Zeus, Greek, Hes, is, underworld, Olympus, had, Hercules, Pluto | (N 328, S 3867) H, Zeus, Greek, Hes, Hercules, Hep, is, underworld, Olympus, was |
| desc jpp+A L28 | (N 1476, S 194) Greek, Zeus, Pluto, underworld, Pose, Per, Pandora, had, was, god | (N 95, S 2482) Zeus, Greek, Pluto, god, underworld, Pose, was, died, Dion, mythology |
| desc jlens L24 | (N 12296, S 388) Zeus, was, is, 希腊, Greek, 叫什么, Pluto, called, 冥, goddess | (N 264, S 8833) Zeus, was, is, Greek, 希腊, Pluto, wasn, himself, 冥, 宙 |
| desc jlens L28 | (N 8442, S 524) is, was, became, has, had, Pluto, Zeus, stole, resides, Per | (N 224, S 6952) was, is, Zeus, Pluto, had, died, became, stole, wasn, gave |
| last jpp L24 | (N 3532, S 147) Pluto, Zeus, Venus, 希腊, Roman, 罗马, Greek, Olympus, Jupiter, Saturn | (N 20, S 8888) Zeus, Jupiter, Titan, Olympus, Saturn, 罗马, Roman, Neptune, Pluto, Rome |
| last jpp L28 | (N 404, S 865) Per, Pluto, Greek, Perm, permutation, permission, Perth, Persian, terra, 珀 | (N 13, S 4672) Saturn, Pluto, Jupiter, Zeus, Mars, Titan, Alban, Uran, planet, Roman |
| last A L24 | (N 6072, S 579) Pluto, wife, Diana, A, goddess, D, the, underworld, Venus, Min | (N 68, S 9253) Pluto, Titan, god, the, Uran, Rome, Saturn, a, Olympus, Zeus |
| last A L28 | (N 867, S 656) Per, Pluto, Pl, the, a, Cer, C, Diana, goddess, Dem | (N 18, S 10832) Saturn, Jupiter, Pluto, the, father, Neptune, a, Uran, Roman, C |
| last jpp+A L24 | (N 3364, S 157) Pluto, Venus, goddess, Zeus, Roman, wife, underworld, Neptune, Saturn, Jupiter | (N 20, S 7137) Zeus, Titan, Jupiter, Olympus, Saturn, Pluto, Neptune, Roman, Rome, Hercules |
| last jpp+A L28 | (N 365, S 438) Per, Pluto, Cer, Pl, Greek, Roman, goddess, a, Pro, Perm | (N 10, S 6030) Saturn, Jupiter, Pluto, Zeus, Titan, Uran, Neptune, Roman, Mars, Cron |
| last jlens L24 | (N 5092, S 145) Pluto, Zeus, Venus, goddess, Pompe, Neptune, Dion, Saturn, Jupiter, Athena | (N 15, S 4516) Zeus, Titan, Jupiter, Saturn, Neptune, Olympus, Pluto, Uran, Hercules, uranus |
| last jlens L28 | (N 2757, S 289) Per, Perm, Pluto, Cer, Pro, 珀, Peri, Pl, Permit, .per | (N 5, S 9439) Saturn, Jupiter, Pluto, Zeus, Cron, Neptune, Uran, Titan, Coc, Kron |

## tp2-0429 Zeus (myth)

| | A: The wife of the Greek god Zeus was known to the Romans as | B: The father of the Greek god Zeus was known to the Romans as |
|---|---|---|
| bridge -> answer | Hera -> Juno | Cronus -> Saturn |
| model writes | ' Juno. Question: What is the name of the' | ' Saturn. Question: What is the name of the father' |
| desc jpp L24 | (N 78, S 306) Zeus, Ze, 宙, (Z, -Z, Ζ, _Z, 希腊, Olympus, Greek | (N 162, S 83) Zeus, Ze, 宙, Olympus, (Z, 希腊, Greek, Ζ, -Z, Zat |
| desc jpp L28 | (N 8, S 30) Zeus, Greek, 希腊, 雅典, Athena, Athens, Greece, Hera, 希臘, Olympus | (N 16, S 18) Zeus, Greek, 希腊, 雅典, Athens, Greece, Athena, Apollo, 希臘, 古希腊 |
| desc A L24 | (N 6, S 284) Zeus, mythology, Olympus, god, myth, Hera, I, Athena, My, was | (N 104, S 9) Zeus, mythology, Olympus, myth, god, Prometheus, was, the, I, My |
| desc A L28 | (N 4, S 65) Zeus, Prometheus, mythology, Hera, Olympus, god, myth, Pose, was, Greek | (N 10, S 15) Zeus, Prometheus, mythology, god, myth, Pose, was, Greek, Olympus, Cron |
| desc jpp+A L24 | (N 15, S 117) Zeus, Ze, Olympus, 宙, Greek, Athena, Jupiter, Apollo, god, Z | (N 68, S 16) Zeus, Olympus, Ze, 宙, Greek, Athena, Apollo, Jupiter, myth, Greece |
| desc jpp+A L28 | (N 3, S 25) Zeus, Greek, Athena, Hera, Olympus, god, Pose, Jupiter, Greece, Prometheus | (N 11, S 11) Zeus, Greek, Prometheus, god, Olympus, Apollo, Greece, Jupiter, Athena, Pose |
| desc jlens L24 | (N 17, S 314) Zeus, 宙, goddess, Greek, 希腊, Olympus, Ze, Athena, Olymp, was | (N 85, S 21) Zeus, 宙, 希腊, Greek, Ze, Olympus, was, Olymp, 神话, Jupiter |
| desc jlens L28 | (N 4, S 38) Zeus, was, is, Hera, goddess, gave, married, became, Pose, Ze | (N 3, S 14) Zeus, was, Cron, is, Ze, Kron, Prometheus, Jupiter, father, 宙 |
| last jpp L24 | (N 32, S 364) Zeus, Jupiter, Olympus, Venus, 宙, goddess, 希腊, 罗马, Athena, Roman | (N 29, S 104) Zeus, Jupiter, Olympus, Saturn, Titan, 宙, Neptune, Hercules, 希腊, 木星 |
| last jpp L28 | (N 3, S 215) Jupiter, Saturn, Hera, Zeus, goddess, Venus, Greek, Mars, Jun, Cy | (N 12, S 135) Saturn, Jupiter, sky, Zeus, Mars, 木星, Titan, Pluto, Uran, planet |
| last A L24 | (N 24, S 460) wife, Diana, Zeus, goddess, Jupiter, Venus, A, Rome, the, Olympus | (N 39, S 80) Zeus, Jupiter, Titan, god, Saturn, Prometheus, the, a, Olympus, mythology |
| last A L28 | (N 5, S 366) Jupiter, Jun, Diana, goddess, Hera, wife, Zeus, the, Venus, a | (N 7, S 116) Saturn, Jupiter, Uran, Titan, father, Zeus, Cron, Prometheus, the, Neptune |
| last jpp+A L24 | (N 19, S 247) Zeus, Jupiter, goddess, Venus, wife, Olympus, Athena, Roman, Saturn, Rome | (N 25, S 53) Zeus, Jupiter, Olympus, Saturn, Titan, Hercules, Neptune, myth, Apollo, god |
| last jpp+A L28 | (N 3, S 183) Jupiter, Jun, Hera, goddess, Saturn, Zeus, Venus, Diana, Mars, Roman | (N 8, S 85) Saturn, Jupiter, Zeus, sky, Titan, Uran, Mars, Cron, Pluto, Neptune |
| last jlens L24 | (N 9, S 246) Zeus, goddess, Jupiter, 宙, Venus, Olympus, Athena, wife, Hera, Diana | (N 19, S 24) Zeus, Jupiter, Saturn, Olympus, Titan, 宙, Neptune, Hercules, Uran, uranus |
| last jlens L28 | (N 2, S 189) Jupiter, Hera, Jun, Venus, goddess, Saturn, Cy, Diana, Zeus, Regina | (N 4, S 60) Saturn, Jupiter, Sky, Cron, Uran, Titan, Zeus, Kron, Neptune, 木星 |

## tp2-0446 Phantom Thread (film)

| | A: The director of the film Phantom Thread was born in the country of | B: The lead actor of the film Phantom Thread was born in the country of |
|---|---|---|
| bridge -> answer | Anderson -> United States | Day-Lewis -> England |
| model writes | ' the United States. Question: What is the director of' | ' the United Kingdom. Question: What is the lead actor' |
| desc jpp L24 | (N 309, S 6778) Thread, (Thread, /thread, 螺纹, -thread, threading, .thread, 绣, threaded, 丝绸 | (N 5057, S 269) Thread, (Thread, /thread, 螺纹, -thread, threading, .thread, threaded, 绣, 丝绸 |
| desc jpp L28 | (N 189, S 540) film, movie, Raleigh, British, Leeds, cinema, director, Halifax, Reynolds, Granada | (N 348, S 200) film, Raleigh, movie, Reynolds, Leeds, cinema, director, British, Halifax, Reeves |
| desc A L24 | (N 110, S 150) film, movie, a, Scarlett, clothing, costume, cinema, fashion, director, dress | (N 131, S 116) film, movie, Scarlett, a, cinema, costume, clothing, fashion, Anthony, director |
| desc A L28 | (N 7, S 110) film, movie, cinema, filmm, director, opera, Paul, cinemat, The, costume | (N 95, S 7) film, movie, cinema, filmm, director, opera, Paul, Michael, Emma, The |
| desc jpp+A L24 | (N 105, S 475) Thread, film, threading, movie, silk, /thread, Scarlett, (Thread, Thor, sewing | (N 376, S 93) Thread, threading, film, /thread, silk, movie, (Thread, threaded, Thor, Scarlett |
| desc jpp+A L28 | (N 11, S 101) film, movie, cinema, director, filmm, costume, cinemat, fashion, screenplay, Kim | (N 74, S 10) film, movie, cinema, director, filmm, costume, Kim, cinemat, food, Paul |
| desc jlens L24 | (N 280, S 214) Film, /thread, screenplay, thread, filmmaker, Scarlett, cinema, 丝绸, 影片, movie | (N 181, S 270) /thread, thread, Film, screenplay, Scarlett, filmmaker, Actor, (Thread, 丝绸, 糸 |
| desc jlens L28 | (N 17, S 106) is, Ridley, was, starring, Ralph, Reynolds, film, director, screenplay, has | (N 80, S 20) is, was, Ridley, starring, Reynolds, Ralph, film, director, Raleigh, has |
| last jpp L24 | (N 2244, S 13563) birth, England, Germany, origin, Canada, United, France, Scotland, UK, Japan | (N 11002, S 1670) birth, England, UK, United, Canada, Germany, Scotland, origin, British, born |
| last jpp L28 | (N 4042, S 6356) Canada, Scotland, England, Australia, Germany, Ireland, Sweden, Switzerland, France, Austria | (N 5061, S 3333) England, Canada, Scotland, Ireland, Australia, Britain, UK, British, Germany, Wales |
| last A L24 | (N 202, S 358) birth, United, France, England, Canada, Italy, Australia, Switzerland, Germany, the | (N 296, S 172) birth, United, England, Canada, France, Australia, Italy, Germany, the, Ireland |
| last A L28 | (N 183, S 897) United, birth, Canada, the, origin, England, cinema, Germany, country, Australia | (N 652, S 136) United, birth, England, Canada, the, origin, Australia, country, London, actor |
| last jpp+A L24 | (N 381, S 1403) birth, England, United, Germany, Canada, France, Australia, Switzerland, origin, Italy | (N 1108, S 295) birth, England, United, Canada, Germany, Australia, France, Scotland, UK, Ireland |
| last jpp+A L28 | (N 855, S 1794) Canada, England, Australia, Germany, Ireland, Scotland, France, birth, origin, Switzerland | (N 1306, S 688) England, Canada, Australia, Scotland, Ireland, Germany, birth, Britain, UK, origin |
| last jlens L24 | (N 5101, S 9380) Germany, birth, England, Austria, France, Australia, Romania, Denmark, Ireland, Italy | (N 7018, S 3922) England, birth, Germany, Australia, Britain, Scotland, Ireland, Romania, France, Denmark |
| last jlens L28 | (N 2673, S 8238) Germany, Australia, Ireland, Austria, France, England, Canada, Italy, Denmark, Scotland | (N 5575, S 2298) Ireland, England, Australia, Scotland, Germany, Canada, Denmark, France, Austria, Italy |
