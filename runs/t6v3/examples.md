# Set v3: 15 strict pairs (seed 0), top-10 lists

In brackets: rank of the needed bridge (N) and of the associated bridge (S). "Fact: " prefix not shown.


## tp3-0114 the Hofbräuhaus (landmark)

| | A: The city that is home to the Hofbräuhaus has a name that starts with the letter | B: The country that is home to the Hofbräuhaus has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Munich -> M | Germany -> G |
| model writes | " 'M'. Question: What is the name of the" | " 'G'. Question: What is the name of the" |
| desc jpp L24 | (N 2, S 28) 啤酒, Munich, beer, München, brewery, Bav, 慕尼黑, Bayern, pub, Bier | (N 40, S 2) 啤酒, Munich, München, beer, brewery, Bav, 慕尼黑, pub, Bier, Hamburg |
| desc jpp L28 | (N 2, S 15) München, Munich, Bav, Bayern, beer, 慕尼黑, 啤酒, German, 慕尼, Nürnberg | (N 23, S 2) München, Munich, 慕尼黑, beer, Bayern, Bav, 啤酒, 慕尼, Vienna, Nürnberg |
| desc A L24 | (N 2, S 14) beer, brewery, Munich, Bav, drinking, pub, brew, is, tavern, restaurant | (N 19, S 2) beer, Munich, brewery, Bav, drinking, pub, brew, is, brewing, tavern |
| desc A L28 | (N 2, S 7) beer, Munich, brewery, Bav, München, brew, Germany, M, restaurant, Bier | (N 10, S 2) beer, Munich, brewery, Bav, München, brew, brewing, M, Bier, Germany |
| desc jpp+A L24 | (N 2, S 15) beer, Munich, brewery, Bav, 啤酒, München, pub, drinking, 慕尼黑, tavern | (N 19, S 2) beer, Munich, brewery, Bav, 啤酒, München, pub, drinking, 慕尼黑, Hamburg |
| desc jpp+A L28 | (N 1, S 9) beer, Munich, München, Bav, brewery, 慕尼黑, Bayern, 啤酒, Germany, Oktober | (N 12, S 1) Munich, beer, München, Bav, brewery, 慕尼黑, 啤酒, Bayern, Vienna, Prague |
| desc jlens L24 | (N 4, S 38) 啤酒, brewery, München, Munich, beer, 慕尼黑, Bav, tavern, restaurant, Frankfurt | (N 72, S 4) 啤酒, brewery, München, Munich, 慕尼黑, beer, Frankfurt, Bav, tavern, Wien |
| desc jlens L28 | (N 2, S 39) München, Munich, brewery, beer, 啤酒, 慕尼黑, Bav, Mün, Oktober, is | (N 61, S 2) München, Munich, brewery, beer, 慕尼黑, 啤酒, Mün, Bav, Oktober, 慕尼 |
| last jpp L24 | (N 893, S 185) Letter, -letter, 字母, alphabet, (letter, lettre, lettera, alph, буква, letra | (N 43, S 1433) Letter, -letter, 字母, alphabet, (letter, lettre, lettera, alph, буква, letra |
| last jpp L28 | (N 27, S 47) letter, capital, pronunciation, prefix, uppercase, name, city, Copenhagen, German, Brussels | (N 3, S 85) letter, German, Germany, capital, pronunciation, prefix, 德国的, English, uppercase, name |
| last A L24 | (N 13, S 23) M, B, F, A, H, G, L, C, Al, letter | (N 5, S 28) M, B, F, A, G, Germany, H, German, C, L |
| last A L28 | (N 4, S 35) M, B, name, Munich, Me, city, F, a, the, capital | (N 6, S 29) M, B, F, A, C, Germany, name, the, G, German |
| last jpp+A L24 | (N 55, S 37) letter, alphabet, M, B, A, -letter, H, G, L, capital | (N 11, S 83) letter, alphabet, B, M, A, German, -letter, G, L, H |
| last jpp+A L28 | (N 6, S 13) letter, M, capital, name, city, Munich, the, a, alphabet, B | (N 2, S 18) letter, Germany, German, A, name, capital, the, alphabet, B, country |
| last jlens L24 | (N 271, S 246) “A, \n, letter, "B, "G, (letter, 字母, -letter, "S, "P | (N 26, S 403) “A, \n, "B, letter, "G, (letter, -letter, 字母, "N, "P |
| last jlens L28 | (N 63, S 1035) M, "M, B, "B, "S, C, S, H, 'M, P | (N 60, S 181) B, C, "B, M, “A, "M, "S, G, F, S |

## tp3-0313 the Ryman Auditorium (us_landmark)

| | A: The city that is home to the Ryman Auditorium has a name that starts with the letter | B: The state that is home to the Ryman Auditorium has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Nashville -> N | Tennessee -> T |
| model writes | " 'N'. Question: What is the name of the" | ' T. Question: What is the name of the state' |
| desc jpp L24 | (N 1, S 3) Nashville, is, Tennessee, city, located, also, has, known, Atlanta, in | (N 3, S 1) Nashville, is, Tennessee, located, known, famous, in, state, has, Concert |
| desc jpp L28 | (N 1, S 3) Nashville, Chattanooga, Tennessee, Knoxville, Memphis, Atlanta, located, Pittsburgh, Asheville, Louisville | (N 2, S 1) Nashville, Tennessee, Chattanooga, Knoxville, Memphis, music, located, Atlanta, musical, \u |
| desc A L24 | (N 1, S 2) Nashville, Tennessee, Memphis, Knoxville, Chattanooga, The, music, Atlanta, is, St | (N 2, S 1) Nashville, Tennessee, Memphis, The, music, Knoxville, St, concert, Atlanta, Chattanooga |
| desc A L28 | (N 1, S 2) Nashville, Tennessee, Memphis, Knoxville, Chattanooga, music, Elvis, singer, is, Atlanta | (N 2, S 1) Nashville, Tennessee, Memphis, music, concert, Elvis, Knoxville, The, singer, Chattanooga |
| desc jpp+A L24 | (N 1, S 2) Nashville, Tennessee, is, city, Knoxville, Atlanta, Memphis, has, in, music | (N 2, S 1) Nashville, Tennessee, is, Memphis, Atlanta, in, Knoxville, music, State, concert |
| desc jpp+A L28 | (N 1, S 2) Nashville, Tennessee, Chattanooga, Knoxville, Memphis, Atlanta, music, Elvis, Louisville, Cincinnati | (N 2, S 1) Nashville, Tennessee, Chattanooga, Memphis, Knoxville, music, Atlanta, Elvis, musical, concert |
| desc jlens L24 | (N 1, S 4) Nashville, is, located, Tennessee, was, has, downtown, 位于, Memphis, Knoxville | (N 3, S 1) Nashville, is, Tennessee, located, famous, Knoxville, Memphis, \n, downtown, was |
| desc jlens L28 | (N 1, S 9) Nashville, is, was, has, located, Memphis, also, downtown, Tennessee, Knoxville | (N 10, S 2) is, Nashville, \n, was, Music, located, has, downtown, Memphis, Tennessee |
| last jpp L24 | (N 2382, S 1826) Letter, -letter, 字母, (letter, alphabet, lettre, lettera, alph, letra, буква | (N 268, S 1999) Letter, -letter, 字母, alphabet, (letter, lettre, lettera, alph, буква, letra |
| last jpp L28 | (N 29, S 39) letter, capital, pronunciation, uppercase, Atlanta, name, sound, spelling, vowels, -letter | (N 4, S 68) letter, Mississippi, Maryland, Tennessee, capital, pronunciation, Alabama, Virginia, Georgia, Ohio |
| last A L24 | (N 93, S 86) M, R, B, F, A, C, music, G, L, letter | (N 15, S 135) M, Mississippi, B, G, F, D, A, L, R, America |
| last A L28 | (N 22, S 41) M, C, R, name, Mississippi, F, the, B, music, a | (N 3, S 53) M, Mississippi, Tennessee, Georgia, Missouri, C, the, F, West, name |
| last jpp+A L24 | (N 225, S 179) letter, alphabet, M, R, B, A, L, C, G, -letter | (N 39, S 230) letter, alphabet, M, B, L, A, G, R, -letter, Mississippi |
| last jpp+A L28 | (N 13, S 17) letter, capital, name, C, Atlanta, the, a, Mississippi, city, alphabet | (N 3, S 36) Mississippi, letter, Tennessee, Georgia, capital, Alabama, Maryland, Missouri, name, Ohio |
| last jlens L24 | (N 97, S 113) \n, “A, letter, (letter, 字母, "B, -letter, "G, alphabet, "P | (N 28, S 98) “A, \n, letter, (letter, "B, 字母, "G, "T, "P, -letter |
| last jlens L28 | (N 108, S 89) C, M, B, "M, R, "C, G, N, "B, 'C | (N 11, S 160) M, "T, T, C, "M, G, B, “A, \n, "S |

## tp3-0385 Tencent (company)

| | A: The home city of Tencent has a name that starts with the letter | B: The home country of Tencent has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Shenzhen -> S | China -> C |
| model writes | " 'S'. Question: What is the home city of" | " 'C'. Question: What is the home country of" |
| desc jpp L24 | (N 22, S 75) Tencent, 腾讯, .tencent, QQ, Teng, .qq, 腾讯云, Tian, 騰, Qing | (N 69, S 20) Tencent, 腾讯, .tencent, QQ, Teng, Tian, 騰, 腾讯云, .qq, Qing |
| desc jpp L28 | (N 2, S 3) Tencent, Shenzhen, China, Guangdong, Chinese, Hong, Guang, QQ, 是中国, Beijing | (N 2, S 2) Tencent, Shenzhen, China, Guangdong, Chinese, Hong, Guang, 是中国, QQ, китай |
| desc A L24 | (N 53, S 6) Tencent, T, Q, Ti, Te, China, Tian, Ty, Mo, Qu | (N 6, S 54) Tencent, T, Q, Ti, Te, Li, China, Tian, company, L |
| desc A L28 | (N 84, S 4) Tencent, company, T, China, gaming, Q, Li, P, M, Microsoft | (N 4, S 75) Tencent, company, T, China, gaming, Li, Q, music, is, P |
| desc jpp+A L24 | (N 12, S 16) Tencent, 腾讯, QQ, Tian, .tencent, Teng, Q, Qing, Qin, .qq | (N 14, S 11) Tencent, 腾讯, QQ, Tian, Teng, .tencent, Q, Qing, TikTok, T |
| desc jpp+A L28 | (N 3, S 2) Tencent, China, Shenzhen, Chinese, Hong, QQ, Guangdong, Beijing, Guang, Tian | (N 2, S 3) Tencent, China, Chinese, Shenzhen, Hong, QQ, Guangdong, Guang, Beijing, company |
| desc jlens L24 | (N 3, S 14) Tencent, 腾讯, Shenzhen, QQ, .tencent, Alibaba, Huawei, Tian, .qq, Xiaomi | (N 14, S 3) Tencent, 腾讯, Shenzhen, .tencent, QQ, Alibaba, Huawei, Xiaomi, 是中国, Tian |
| desc jlens L28 | (N 6, S 8) Tencent, Holdings, QQ, Company, is, Shenzhen, Corporation, China, 是中国, Beijing | (N 7, S 8) Tencent, Holdings, QQ, Company, Corporation, is, China, Shenzhen, 是中国, Music |
| last jpp L24 | (N 32000, S 5982) Letter, -letter, 字母, alphabet, (letter, alph, lettre, lettera, буква, letra | (N 3132, S 32000) Letter, -letter, 字母, alphabet, (letter, alph, lettre, lettera, буква, alphabetical |
| last jpp L28 | (N 476, S 1253) letter, capital, uppercase, pronunciation, lowercase, name, English, prefix, spelling, a | (N 79, S 1839) letter, capital, English, uppercase, pronunciation, lowercase, prefix, -letter, spelling, name |
| last A L24 | (N 4463, S 37) M, letter, F, A, G, B, C, L, D, X | (N 24, S 6748) M, F, letter, A, B, G, C, capital, D, L |
| last A L28 | (N 2935, S 27) G, M, name, F, a, B, C, the, Be, D | (N 8, S 4762) C, M, name, a, F, the, letter, capital, China, alphabet |
| last jpp+A L24 | (N 7595, S 244) letter, alphabet, M, A, -letter, B, L, 字母, capital, G | (N 141, S 12367) letter, alphabet, M, A, -letter, capital, B, L, 字母, G |
| last jpp+A L28 | (N 886, S 65) letter, capital, name, a, the, G, alphabet, English, pronunciation, B | (N 11, S 2474) letter, capital, name, English, a, the, alphabet, country, C, America |
| last jlens L24 | (N 4366, S 784) \n, “A, letter, 字母, (letter, "T, "G, alphabet, -letter, "P | (N 262, S 8902) \n, “A, letter, 字母, (letter, alphabet, -letter, "T, "G, "B |
| last jlens L28 | (N 2151, S 1745) G, B, C, "G, H, S, P, "B, T, F | (N 98, S 4104) C, B, "S, \n, P, S, T, "T, G, M |

## tp3-0516 the Cubs (team)

| | A: The home city of the Cubs has a name that starts with the letter | B: The sport played by the Cubs has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Chicago -> C | baseball -> B |
| model writes | ' C. Question: What is the home city of the' | " 'B'. Question: What is the name of the" |
| desc jpp L24 | (N 9, S 230) Cubs, /C, C, ,C, \C, [C, :C, +C, (C, Chicago | (N 313, S 5) Cubs, /C, C, ,C, Chicago, +C, [C, \C, (C, :C |
| desc jpp L28 | (N 1, S 8) Chicago, Cubs, Illinois, Blackhawks, Bears, 芝加哥, franchise, baseball, IBM, Braves | (N 14, S 1) Chicago, Cubs, Illinois, 芝加哥, Bears, Blackhawks, IBM, Pittsburgh, Braves, Milwaukee |
| desc A L24 | (N 2, S 3) Cubs, Chicago, baseball, Bears, St, sports, the, team, home, championship | (N 3, S 2) Cubs, Chicago, baseball, Bears, sports, St, Cardinals, the, lost, players |
| desc A L28 | (N 3, S 1) baseball, Cubs, Chicago, sports, St, team, the, base, lost, home | (N 1, S 3) baseball, Cubs, Chicago, sports, team, Bears, St, lost, the, base |
| desc jpp+A L24 | (N 2, S 5) Cubs, Chicago, C, Bears, baseball, Illinois, Bulls, CBS, Cody, Blackhawks | (N 7, S 2) Cubs, Chicago, C, Bears, Illinois, Bulls, baseball, CBS, Blackhawks, Cody |
| desc jpp+A L28 | (N 1, S 3) Chicago, Cubs, baseball, Bears, Illinois, Blackhawks, MLB, Bulls, franchise, Braves | (N 3, S 1) Chicago, Cubs, baseball, Bears, Illinois, Blackhawks, Cardinals, Bulls, Braves, team |
| desc jlens L24 | (N 2, S 3) Cubs, Chicago, Baseball, 芝加哥, Bears, Blackhawks, MLB, Illinois, icago, fans | (N 6, S 2) Cubs, Chicago, 芝加哥, Bears, Blackhawks, Baseball, Illinois, icago, MLB, Bulls |
| desc jlens L28 | (N 4, S 2) Cubs, baseball, is, Chicago, Bears, was, MLB, franchise, basketball, fans | (N 4, S 2) Cubs, Chicago, Bears, baseball, is, and, fans, was, Blackhawks, Bulls |
| last jpp L24 | (N 523, S 3416) Letter, -letter, 字母, alphabet, (letter, lettre, alph, lettera, LF, letra | (N 668, S 2392) Letter, -letter, 字母, alphabet, (letter, lettre, alph, lettera, vowel, LF |
| last jpp L28 | (N 5, S 1885) letter, capital, pronunciation, name, Chicago, uppercase, prefix, Atlanta, spelling, the | (N 125, S 85) letter, pronunciation, Sound, name, English, vowels, capital, spelling, prefix, initials |
| last A L24 | (N 14, S 129) M, C, F, B, A, letter, G, Washington, D, L | (N 7, S 170) M, letter, B, F, C, sports, baseball, A, stop, G |
| last A L28 | (N 3, S 44) C, M, Chicago, name, W, Mississippi, the, Ch, West, a | (N 2, S 98) C, baseball, M, sports, F, the, name, B, dog, music |
| last jpp+A L24 | (N 55, S 333) letter, alphabet, M, C, B, A, L, G, capital, -letter | (N 43, S 357) letter, alphabet, B, M, C, 字母, L, A, -letter, G |
| last jpp+A L28 | (N 3, S 123) letter, C, Chicago, name, capital, the, a, alphabet, Cincinnati, Mississippi | (N 5, S 51) letter, C, name, the, baseball, a, alphabet, sports, spelling, play |
| last jlens L24 | (N 302, S 2843) \n, letter, “A, 字母, alphabet, (letter, "G, "B, -letter, \r | (N 116, S 3086) \n, letter, “A, 字母, (letter, alphabet, "P, -letter, "B, "G |
| last jlens L28 | (N 59, S 2834) C, "C, M, W, 'C, B, N, "M, \n, S | (N 119, S 1908) C, B, "C, M, S, 'C, P, G, "S, W |

## tp3-0526 the Penguins (team)

| | A: The home city of the Penguins has a name that starts with the letter | B: The sport played by the Penguins has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Pittsburgh -> P | hockey -> H |
| model writes | " 'P'. Question: What is the home city of" | " 'H'. Question: What sport do the Penguins play" |
| desc jpp L24 | (N 2, S 51) Penguins, Pittsburgh, 企鹅, PENG, /P, pige, enguins, Pirates, PG, Pens | (N 84, S 3) Penguins, 企鹅, Pittsburgh, PENG, /P, Pirates, enguins, pige, (P, ,P |
| desc jpp L28 | (N 1, S 6) Pittsburgh, Penguins, Philadelphia, NHL, pige, hockey, Ottawa, Flyers, Edmonton, Steelers | (N 6, S 1) Pittsburgh, Penguins, Philadelphia, pige, Ottawa, hockey, NHL, Steelers, Toronto, Flyers |
| desc A L24 | (N 3, S 2) Penguins, hockey, Pittsburgh, ice, team, Philadelphia, Steelers, football, NHL, the | (N 2, S 3) Penguins, hockey, ice, Pittsburgh, team, football, sports, p, Steelers, the |
| desc A L28 | (N 3, S 2) Penguins, hockey, Pittsburgh, ice, NHL, p, team, Philadelphia, h, Stanley | (N 2, S 3) Penguins, hockey, Pittsburgh, p, ice, team, sports, h, Philadelphia, NHL |
| desc jpp+A L24 | (N 2, S 3) Penguins, Pittsburgh, hockey, Pirates, Eagles, Pens, pige, 企鹅, Steelers, ice | (N 4, S 2) Penguins, Pittsburgh, Pirates, hockey, 企鹅, pige, Pens, Steelers, team, Eagles |
| desc jpp+A L28 | (N 1, S 3) Pittsburgh, Penguins, hockey, Philadelphia, NHL, ice, Stanley, pige, Flyers, Steelers | (N 3, S 2) Penguins, Pittsburgh, hockey, Philadelphia, pige, ice, NHL, Steelers, Toronto, Stanley |
| desc jlens L24 | (N 2, S 4) Penguins, Pittsburgh, Steelers, Pirates, hockey, NHL, Philadelphia, NBA, mascot, Eagles | (N 5, S 2) Penguins, Pittsburgh, Pirates, Steelers, hockey, mascot, enguins, belongs, represents, Bears |
| desc jlens L28 | (N 4, S 2) Penguins, hockey, NHL, Pittsburgh, is, ice, was, Steelers, franchise, Pirates | (N 3, S 2) Penguins, Pittsburgh, hockey, is, NHL, was, Pirates, Steelers, represents, 企鹅 |
| last jpp L24 | (N 1222, S 3157) Letter, -letter, 字母, alphabet, (letter, lettre, alph, lettera, LF, letra | (N 751, S 4844) Letter, -letter, 字母, (letter, alphabet, lettre, alph, lettera, vowel, LF |
| last jpp L28 | (N 7, S 179) letter, capital, pronunciation, uppercase, name, p, Pittsburgh, prefix, Philadelphia, lowercase | (N 35, S 139) letter, pronunciation, Sound, vowels, p, English, spelling, name, prefix, uppercase |
| last A L24 | (N 215, S 895) M, F, A, B, G, letter, Washington, D, C, L | (N 65, S 1445) M, letter, F, B, A, G, stop, P, music, D |
| last A L28 | (N 21, S 617) P, name, M, C, F, a, the, B, alphabet, D | (N 36, S 682) P, F, M, C, name, the, dog, letter, sports, alphabet |
| last jpp+A L24 | (N 233, S 979) letter, alphabet, M, A, B, L, G, 字母, capital, P | (N 121, S 1660) letter, alphabet, B, M, A, 字母, L, P, -letter, G |
| last jpp+A L28 | (N 8, S 171) letter, p, name, capital, the, a, alphabet, Pittsburgh, Philadelphia, C | (N 16, S 176) letter, p, name, alphabet, the, a, pen, pronunciation, sound, spelling |
| last jlens L24 | (N 161, S 4258) \n, “A, letter, "P, 字母, alphabet, (letter, "G, "B, \r | (N 449, S 2876) \n, letter, “A, 字母, "P, (letter, alphabet, "G, "B, -letter |
| last jlens L28 | (N 85, S 3372) P, "P, C, B, M, G, \n, "B, F, H | (N 337, S 1766) P, C, B, M, "P, S, G, F, T, "S |

## tp3-0535 the Flyers (team)

| | A: The home city of the Flyers has a name that starts with the letter | B: The sport played by the Flyers has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Philadelphia -> P | hockey -> H |
| model writes | " 'P'. Question: What is the home city of" | " 'H'. Fact: The Flyers are a team in" |
| desc jpp L24 | (N 14, S 135) Flyers, Fly, Flying, Fl, Fle, -fly, Falcons, flies, Flu, Flight | (N 238, S 12) Flyers, Fly, Flying, Fl, Falcons, Philly, -fly, Flu, flies, Fle |
| desc jpp L28 | (N 1, S 7) Philadelphia, Philly, Pittsburgh, Flyers, Ottawa, NHL, hockey, Pennsylvania, GM, Penguins | (N 12, S 1) Philadelphia, Pittsburgh, Philly, Flyers, Pennsylvania, Ottawa, Penguins, Boston, Eagles, NHL |
| desc A L24 | (N 1, S 2) Philadelphia, hockey, Flyers, team, Eagles, Phillies, ice, NHL, Philly, players | (N 3, S 1) Philadelphia, Flyers, hockey, Phillies, Eagles, Philly, team, Pittsburgh, Penguins, sports |
| desc A L28 | (N 1, S 2) Philadelphia, hockey, ice, Flyers, team, NHL, playoffs, sports, Pittsburgh, the | (N 2, S 1) Philadelphia, hockey, team, Flyers, ice, sports, Pittsburgh, Phillies, Eagles, Philly |
| desc jpp+A L24 | (N 2, S 8) Flyers, Philadelphia, Fly, Philly, Eagles, Falcons, Fl, hockey, Fil, Flying | (N 14, S 2) Flyers, Philadelphia, Fly, Philly, Eagles, Falcons, Fl, Penguins, Flying, Fil |
| desc jpp+A L28 | (N 1, S 2) Philadelphia, hockey, Flyers, Pittsburgh, NHL, Philly, ice, Pennsylvania, Eagles, Penguins | (N 5, S 1) Philadelphia, Pittsburgh, Philly, Flyers, hockey, Pennsylvania, Eagles, Penguins, Phillies, NHL |
| desc jlens L24 | (N 2, S 4) Flyers, Philadelphia, Philly, Hockey, Eagles, Phillies, NHL, Penguins, mascot, playoffs | (N 8, S 2) Flyers, Philadelphia, Philly, Penguins, Phillies, Eagles, Pittsburgh, Hockey, Pennsylvania, Bucks |
| desc jlens L28 | (N 4, S 1) hockey, is, NHL, Philadelphia, Flyers, was, franchise, Ice, Philly, playoffs | (N 2, S 1) Philadelphia, hockey, Flyers, is, Philly, NHL, belongs, Penguins, was, Pittsburgh |
| last jpp L24 | (N 2975, S 3310) Letter, -letter, 字母, alphabet, (letter, lettre, LF, lettera, alph, letra | (N 1036, S 14109) Letter, -letter, 字母, (letter, alphabet, lettre, lettera, alph, LF, vowel |
| last jpp L28 | (N 3, S 248) letter, capital, Philadelphia, pronunciation, name, uppercase, Phonetic, phon, prefix, spelling | (N 52, S 88) letter, pronunciation, sound, English, name, prefix, vowels, phon, uppercase, spelling |
| last A L24 | (N 68, S 988) M, F, A, B, letter, G, L, D, H, Washington | (N 112, S 778) F, M, letter, B, A, G, stop, L, music, D |
| last A L28 | (N 11, S 1038) F, P, M, name, B, C, D, Ph, a, the | (N 64, S 351) F, M, C, letter, name, the, dog, a, B, alphabet |
| last jpp+A L24 | (N 225, S 1064) letter, alphabet, M, F, A, L, B, G, -letter, 字母 | (N 166, S 2228) letter, alphabet, F, B, M, 字母, L, A, -letter, G |
| last jpp+A L28 | (N 3, S 287) letter, name, Philadelphia, capital, the, a, P, alphabet, Ph, F | (N 28, S 92) letter, name, F, alphabet, the, a, sound, phon, e, pronunciation |
| last jlens L24 | (N 2406, S 4067) \n, “A, letter, 字母, "G, (letter, "B, alphabet, "P, "T | (N 725, S 32000) \n, letter, “A, 字母, (letter, alphabet, -letter, "P, "G, "B |
| last jlens L28 | (N 71, S 4561) P, B, C, F, "P, M, W, G, "B, D | (N 607, S 3538) F, C, B, "F, P, G, M, S, "S, T |

## tp3-0608 Trier (city_river)

| | A: The river that flows through the city of Trier has a name that starts with the letter | B: The country that contains the city of Trier has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Moselle -> M | Germany -> G |
| model writes | " 'M'. Question: What is the name of the" | " 'G'. Question: What is the name of the" |
| desc jpp L24 | (N 29429, S 9) TR, 特里, -Tr, (TR, 在德国, German, Tri, 德国, Germany, /TR | (N 9, S 27581) 特里, TR, -Tr, (TR, TRI, German, /TR, 在德国, Germany, 德国 |
| desc jpp L28 | (N 18126, S 1) Germany, German, 德国的, 德国, 在德国, Mainz, Germania, 德國, Deutschland, France | (N 1, S 16745) Germany, German, 德国的, 德国, Mainz, Germania, Luxembourg, 在德国, Deutschland, 德國 |
| desc A L24 | (N 7974, S 1) Germany, Rh, Cologne, Mainz, wine, German, T, the, city, St | (N 1, S 8993) Germany, Mainz, Cologne, German, T, city, Lie, Rh, history, is |
| desc A L28 | (N 5786, S 1) Germany, river, T, Rh, Mainz, wine, Tr, Cologne, German, is | (N 1, S 5528) Germany, T, German, Mainz, Tr, Cologne, is, Rh, E, city |
| desc jpp+A L24 | (N 11221, S 1) Germany, German, Tr, T, Tri, city, Mainz, 特里, Germania, 在德国 | (N 1, S 11487) Germany, German, Tr, T, Tri, 特里, Mainz, city, Germania, is |
| desc jpp+A L28 | (N 7102, S 1) Germany, German, Mainz, Cologne, 德国的, Germania, France, Luxembourg, Frankfurt, Deutschland | (N 1, S 6495) Germany, German, Mainz, Luxembourg, Cologne, Germania, 德国的, France, Saar, Deutschland |
| desc jlens L24 | (N 17734, S 3) 在德国, 德国, Germany, German, Germania, 德国的, 德语, 德國, Alemania, weiler | (N 2, S 18700) 德国, Germany, 在德国, German, Germania, 德语, 德国的, weiler, 德國, Mainz |
| desc jlens L28 | (N 17272, S 2) is, Germany, 在德国, German, was, 德国, 德国的, Germania, has, located | (N 2, S 13200) is, Germany, German, was, 德国, belongs, has, 在德国, Germania, 德国的 |
| last jpp L24 | (N 17623, S 859) Letter, -letter, 字母, (letter, alphabet, lettre, lettera, alph, буква, letra | (N 51, S 18109) Letter, -letter, 字母, alphabet, (letter, lettre, lettera, alph, LF, letra |
| last jpp L28 | (N 13531, S 397) letter, pronunciation, prefix, capital, uppercase, vowels, -letter, r, spelling, e | (N 3, S 10963) letter, German, Germany, pronunciation, capital, prefix, English, uppercase, 德国的, vowels |
| last A L24 | (N 7927, S 128) M, F, A, B, R, letter, G, L, D, Rh | (N 6, S 8135) M, F, B, A, G, Germany, letter, Europe, German, C |
| last A L28 | (N 5836, S 229) R, M, L, F, C, G, A, name, D, the | (N 8, S 6667) F, C, G, M, A, L, name, Germany, R, German |
| last jpp+A L24 | (N 8304, S 146) letter, alphabet, M, B, A, R, L, -letter, G, 字母 | (N 11, S 9038) letter, alphabet, M, A, B, German, L, -letter, G, C |
| last jpp+A L28 | (N 7981, S 126) letter, r, name, the, a, e, alphabet, capital, river, C | (N 2, S 8497) letter, Germany, German, name, capital, A, the, C, alphabet, France |
| last jlens L24 | (N 5537, S 867) \n, “A, letter, (letter, 字母, -letter, "T, "G, "B, alphabet | (N 25, S 10069) “A, \n, letter, (letter, 字母, "G, "B, -letter, alphabet, "T |
| last jlens L28 | (N 5165, S 5007) C, R, G, M, T, B, P, F, "T, K | (N 55, S 6596) C, G, F, B, “A, R, "G, T, M, 'C |

## tp3-0638 Kyiv (city_river)

| | A: The river that flows through the city of Kyiv has a name that starts with the letter | B: The country that contains the city of Kyiv has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Dnieper -> D | Ukraine -> U |
| model writes | " 'D'. Question: What is the name of the" | " 'U'. Question: What is the name of the" |
| desc jpp L24 | (N 32000, S 3) Kiev, Ky, Ukraine, Ukrainian, Киев, 乌克兰, Ukrain, 西安市, Ukr, Ukraina | (N 3, S 24660) Kiev, Ky, Ukraine, Ukrainian, Киев, 乌克兰, Ukrain, Kv, 西安市, Київ |
| desc jpp L28 | (N 32000, S 1) Ukraine, Ukrainian, Kiev, Ukrain, 乌克兰, Ukraina, 烏克蘭, Ukr, Ky, Belarus | (N 2, S 32000) Ukrainian, Ukraine, Kiev, Ukrain, Ky, 乌克兰, Belarus, Ukraina, Ukr, 烏克蘭 |
| desc A L24 | (N 32000, S 1) Ukraine, Ky, Kiev, Ukrainian, Ukrain, capital, the, is, K, U | (N 1, S 26413) Ukraine, Ky, Kiev, capital, Ukrainian, is, Ukrain, the, K, Lv |
| desc A L28 | (N 32000, S 1) Ukraine, Ky, Kiev, capital, Ukrainian, K, Ukrain, river, is, U | (N 1, S 32000) Ukraine, Ky, Kiev, capital, K, Ukrainian, country, is, city, Ukrain |
| desc jpp+A L24 | (N 32000, S 3) Kiev, Ky, Ukraine, Ukrainian, Ukrain, 乌克兰, Ukr, Киев, Ukraina, city | (N 3, S 21230) Ky, Kiev, Ukraine, Ukrainian, Ukrain, 乌克兰, city, Киев, Ukraina, Ukr |
| desc jpp+A L28 | (N 32000, S 1) Ukraine, Kiev, Ukrainian, Ukrain, Ky, Ukraina, 乌克兰, Ukr, Belarus, 烏克蘭 | (N 1, S 32000) Ukraine, Kiev, Ukrainian, Ky, Ukrain, Belarus, capital, 乌克兰, Ukraina, Ukr |
| desc jlens L24 | (N 32000, S 1) Ukraine, Ukrainian, 乌克兰, Ukraina, Ukrain, Kiev, 烏克蘭, .ua, ukr, Киев | (N 1, S 32000) Ukraine, Ukrainian, Kiev, 乌克兰, Ukraina, Ukrain, .ua, ukr, Belarus, 烏克蘭 |
| desc jlens L28 | (N 32000, S 1) Ukraine, Ukrainian, is, 乌克兰, Ukrain, Ukraina, Kiev, ukr, .ua, Ky | (N 1, S 32000) Ukraine, is, Ukrainian, Kiev, Ky, 乌克兰, Ukrain, Ukraina, ukr, .ua |
| last jpp L24 | (N 32000, S 284) Letter, -letter, 字母, alphabet, (letter, lettre, lettera, буква, vowel, alph | (N 25, S 32000) Letter, -letter, 字母, alphabet, (letter, lettre, lettera, alph, буква, letra |
| last jpp L28 | (N 32000, S 29) letter, pronunciation, capital, vowels, Cyril, uppercase, -letter, r, spelling, e | (N 4, S 32000) letter, Russian, Ukrainian, Ukraine, Russia, Russ, Cyril, Soviet, Belarus, Ukr |
| last A L24 | (N 32000, S 83) M, R, B, letter, Y, K, D, A, F, G | (N 7, S 32000) M, K, B, Y, C, letter, Ukraine, D, A, Cyril |
| last A L28 | (N 32000, S 29) U, K, M, D, O, C, R, river, Y, L | (N 2, S 32000) U, Ukraine, M, United, K, C, Russia, name, the, O |
| last jpp+A L24 | (N 32000, S 73) letter, alphabet, M, B, R, A, -letter, Y, L, G | (N 8, S 32000) letter, alphabet, M, Y, B, A, -letter, Ukraine, capital, C |
| last jpp+A L28 | (N 32000, S 15) letter, r, name, river, the, alphabet, capital, K, a, e | (N 1, S 32000) Ukraine, letter, Russia, U, Ukrainian, Russian, Cyril, Kiev, capital, Belarus |
| last jlens L24 | (N 32000, S 120) \n, “A, letter, 字母, (letter, "G, "B, alphabet, -letter, "P | (N 3, S 32000) “A, \n, Ukraine, letter, 字母, alphabet, 乌克兰, "B, "G, (letter |
| last jlens L28 | (N 32000, S 328) K, C, M, U, D, O, "M, G, B, V | (N 6, S 32000) U, K, C, V, M, Ukraine, "M, “A, O, \n |

## tp3-0685 Wuhan (city_river)

| | A: The river that flows through the city of Wuhan has a name that starts with the letter | B: The country that contains the city of Wuhan has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Yangtze -> Y | China -> C |
| model writes | " 'Y'. Question: What is the name of the" | " 'C'. Question: What is the name of the" |
| desc jpp L24 | (N 17, S 10) Wu, 武汉, 长江, 湖北, 武漢, 武昌, Chinese, 汉口, 武汉市, China | (N 9, S 19) Wu, 武汉, 武漢, 湖北, 武汉市, 武昌, 湖北省, 汉口, China, Chinese |
| desc jpp L28 | (N 11, S 1) China, Chinese, Wu, Huang, Beijing, Jing, Jiang, Shanghai, Chine, Китай | (N 1, S 17) China, Chinese, Wu, Jiang, Beijing, Huang, Jing, 湖北省, 武汉, Shanghai |
| desc A L24 | (N 2, S 3) Wu, Yang, China, the, Huang, Li, is, W, Ta, river | (N 2, S 4) Wu, China, city, Yang, is, Li, Ta, cities, the, Tian |
| desc A L28 | (N 2, S 1) China, Yang, river, Wu, H, Han, the, Chinese, Huang, is | (N 1, S 4) China, Wu, city, Yang, H, is, Han, Chinese, the, Tian |
| desc jpp+A L24 | (N 3, S 2) Wu, China, Yang, Huang, Chinese, 武汉, Tian, city, Beijing, Xiao | (N 2, S 5) Wu, 武汉, China, city, Yang, Chinese, Beijing, Shanghai, 武漢, Tian |
| desc jpp+A L28 | (N 4, S 1) China, Chinese, Wu, Yang, Huang, Jiang, Beijing, Shanghai, Jing, Tian | (N 1, S 6) China, Chinese, Wu, Beijing, Jiang, Yang, city, Shanghai, Huang, Tian |
| desc jlens L24 | (N 25, S 1) China, 是中国, Wu, 武汉, 长江, -China, Beijing, Chinese, 湖北, 中国 | (N 1, S 37) China, 是中国, Wu, 武汉, -China, 湖北, Beijing, 湖北省, City, Chinese |
| desc jlens L28 | (N 15, S 1) China, is, 是中国, -China, Wu, Chinese, Jiang, city, Beijing, belongs | (N 1, S 24) China, is, 是中国, -China, Wu, belongs, city, Chinese, Jiang, Beijing |
| last jpp L24 | (N 11450, S 8478) Letter, -letter, 字母, alphabet, (letter, lettre, alph, lettera, vowel, буква | (N 298, S 8472) Letter, -letter, 字母, alphabet, (letter, alph, lettre, lettera, alphabetical, vowel |
| last jpp L28 | (N 46, S 608) letter, pronunciation, capital, uppercase, lowercase, spelling, prefix, -letter, English, initials | (N 4, S 46) letter, Chinese, capital, China, English, pronunciation, uppercase, country, prefix, initials |
| last A L24 | (N 485, S 94) M, letter, A, F, G, R, B, D, L, W | (N 5, S 264) M, F, A, G, China, letter, B, C, D, X |
| last A L28 | (N 151, S 91) H, W, M, G, Y, D, river, R, B, J | (N 2, S 265) M, China, C, name, H, the, F, a, I, W |
| last jpp+A L24 | (N 2008, S 508) letter, alphabet, M, A, B, -letter, L, 字母, R, G | (N 30, S 1008) letter, alphabet, M, A, B, G, capital, L, C, Y |
| last jpp+A L28 | (N 37, S 88) letter, river, the, name, W, H, a, G, r, capital | (N 2, S 54) letter, China, Chinese, capital, name, country, the, a, English, alphabet |
| last jlens L24 | (N 1556, S 1214) \n, “A, letter, 字母, (letter, "W, "B, "G, "P, -letter | (N 40, S 896) \n, “A, letter, 字母, "B, "G, (letter, "T, alphabet, "P |
| last jlens L28 | (N 245, S 3150) H, W, G, B, Y, C, M, "H, J, R | (N 42, S 372) C, M, H, B, S, P, W, "M, "S, G |

## tp3-0963 Martinique (island)

| | A: The country that governs the island of Martinique has a name that starts with the letter | B: The sea that surrounds the island of Martinique has a name that starts with the letter |
|---|---|---|
| bridge -> answer | France -> F | Caribbean Sea -> C |
| model writes | " 'F'. Question: What is the name of the" | " 'C'. Question: What is the name of the" |
| desc jpp L24 | (N 20, S 2) island, Caribbean, 岛, Maurit, is, 加勒比, Réunion, 岛上, French, 海岛 | (N 1, S 37) Caribbean, island, 岛, 加勒比, Maurit, is, 海岛, Caribe, 岛上, Trinidad |
| desc jpp L28 | (N 2, S 4) French, France, 法国, Caribbean, 法语, 法國, француз, franc, フランス, Réunion | (N 1, S 3) Caribbean, French, France, Haiti, Hait, 法语, Saint, island, Réunion, Puerto |
| desc A L24 | (N 4, S 6) Saint, is, island, France, Guy, Caribbean, Martin, Haiti, Barb, French | (N 3, S 14) Saint, is, Caribbean, Martin, island, St, Barb, Haiti, Guy, the |
| desc A L28 | (N 2, S 5) is, France, Saint, island, Caribbean, French, Haiti, Gu, country, Martin | (N 3, S 16) is, island, Caribbean, Martin, Saint, the, hurricane, Haiti, M, Car |
| desc jpp+A L24 | (N 7, S 2) island, Caribbean, is, Saint, Maurit, French, France, Réunion, Gu, Haiti | (N 1, S 18) Caribbean, island, is, Saint, Maurit, Trinidad, Haiti, French, Gu, Martin |
| desc jpp+A L28 | (N 1, S 3) France, French, Caribbean, Saint, Haiti, island, Réunion, Louisiana, Quebec, franc | (N 1, S 3) Caribbean, French, island, France, Haiti, Saint, hurricane, Martin, Gren, Puerto |
| desc jlens L24 | (N 30, S 1) Caribbean, is, belongs, island, 岛, 加勒比, has, Réunion, Maurit, Caribe | (N 1, S 96) Caribbean, island, is, Caribe, 加勒比, belongs, 岛, Maurit, Haiti, 島 |
| desc jlens L28 | (N 5, S 14) is, belongs, has, French, France, depends, possesses, was, does, consists | (N 3, S 21) is, belongs, Caribbean, has, consists, island, contains, includes, was, French |
| last jpp L24 | (N 359, S 860) Letter, -letter, 字母, alphabet, (letter, lettre, alph, lettera, буква, letra | (N 837, S 3027) Letter, -letter, 字母, (letter, alphabet, lettre, lettera, alph, буква, vowel |
| last jpp L28 | (N 8, S 75) letter, capital, English, pronunciation, French, uppercase, prefix, France, spelling, -letter | (N 32, S 398) letter, pronunciation, capital, prefix, uppercase, -letter, spelling, vowels, sound, e |
| last A L24 | (N 24, S 392) M, F, G, A, B, D, C, letter, L, alphabet | (N 448, S 245) M, F, B, letter, A, L, D, G, C, R |
| last A L28 | (N 13, S 507) M, C, F, A, name, G, L, alphabet, the, B | (N 520, S 345) M, C, F, A, name, L, the, letter, G, D |
| last jpp+A L24 | (N 56, S 269) letter, alphabet, M, A, L, B, -letter, G, capital, C | (N 287, S 454) letter, alphabet, M, B, A, L, -letter, 字母, G, C |
| last jpp+A L28 | (N 4, S 103) letter, capital, C, France, A, French, name, alphabet, the, English | (N 59, S 174) letter, M, name, the, alphabet, A, capital, C, e, r |
| last jlens L24 | (N 116, S 664) “A, \n, letter, 字母, (letter, "B, -letter, "G, alphabet, "P | (N 963, S 5052) \n, “A, letter, 字母, (letter, -letter, alphabet, "G, "B, "M |
| last jlens L28 | (N 126, S 577) C, M, B, F, G, "M, "C, “A, 'C, P | (N 962, S 8460) M, C, "M, B, G, S, “A, K, "S, F |

## tp3-1049 Isaac (myth)

| | A: The father of Isaac has a name that starts with the letter | B: The mother of Isaac has a name that starts with the letter |
|---|---|---|
| bridge -> answer | Abraham -> A | Sarah -> S |
| model writes | " 'A'. Question: What is the name of the" | " 'S'. Question: What is the name of the" |
| desc jpp L24 | (N 78, S 655) Isaac, Isa, ISC, IS, (IS, -IS, Ish, .IS, Isaiah, Ic | (N 384, S 62) Isaac, Isa, IS, ISC, -IS, Ish, (IS, .IS, Isaiah, Ic |
| desc jpp L28 | (N 4, S 129) Isaac, Israel, Israeli, Abraham, Benjamin, Newton, Hebrew, 以色列, اسرائ, Noah | (N 52, S 4) Isaac, Israel, Israeli, Abraham, Benjamin, Hebrew, Newton, اسرائ, Jacob, Noah |
| desc A L24 | (N 5, S 103) Isaac, Moses, is, the, I, Abraham, was, Ish, son, father | (N 38, S 2) Isaac, Abraham, is, Moses, was, the, I, son, father, birth |
| desc A L28 | (N 2, S 46) Isaac, Abraham, was, the, is, father, Newton, family, Israel, Jacob | (N 28, S 2) Isaac, Abraham, is, was, family, the, father, birth, Israel, born |
| desc jpp+A L24 | (N 13, S 122) Isaac, Isa, Ish, IS, Isaiah, ISC, Israel, Iss, (IS, -IS | (N 65, S 9) Isaac, Isa, Ish, IS, Isaiah, ISC, Israel, Iss, Abraham, (IS |
| desc jpp+A L28 | (N 3, S 33) Isaac, Israel, Abraham, Newton, Benjamin, Hebrew, Jacob, Israeli, Noah, was | (N 16, S 3) Isaac, Israel, Abraham, Benjamin, Hebrew, Jacob, was, Newton, Israeli, Noah |
| desc jlens L24 | (N 2, S 415) Isaac, Abraham, isa, Isaiah, Moses, Benjamin, (IS, Jacob, Ish, Genesis | (N 72, S 2) Isaac, Abraham, isa, Isaiah, Ish, Genesis, Moses, Jacob, Benjamin, Rebecca |
| desc jlens L28 | (N 3, S 226) Isaac, Newton, Abraham, was, Benjamin, isa, 牛顿, Israel, is, Ish | (N 47, S 2) Isaac, Abraham, Newton, was, isa, Ish, Benjamin, is, Israel, Jacob |
| last jpp L24 | (N 1166, S 9712) Letter, -letter, 字母, alphabet, (letter, lettre, alph, vowel, lettera, L | (N 7008, S 3101) Letter, -letter, 字母, alphabet, (letter, lettre, alph, L, vowel, lettera |
| last jpp L28 | (N 22, S 448) letter, pronunciation, capital, name, initials, i, uppercase, Isaac, vowels, -letter | (N 82, S 43) letter, capital, pronunciation, name, initials, -letter, uppercase, vowels, gold, prefix |
| last A L24 | (N 31, S 20) M, Adam, Isaac, I, Moses, A, B, David, G, Hebrew | (N 10, S 74) M, A, B, Adam, F, Y, I, G, H, Mary |
| last A L28 | (N 17, S 33) I, M, name, Isaac, A, the, first, alphabet, Jesus, letter | (N 6, S 153) M, name, Mary, I, A, Sarah, letter, first, the, R |
| last jpp+A L24 | (N 81, S 183) letter, alphabet, M, A, I, L, Y, B, Adam, G | (N 122, S 219) letter, alphabet, M, A, B, L, Y, name, G, H |
| last jpp+A L28 | (N 10, S 47) letter, I, name, Isaac, capital, alphabet, the, A, Hebrew, Abraham | (N 8, S 38) letter, name, capital, Mary, alphabet, A, the, Sarah, I, r |
| last jlens L24 | (N 81, S 372) \n, “A, letter, 字母, “I, "G, (letter, -letter, \r, alphabet | (N 124, S 271) \n, “A, letter, 字母, "G, alphabet, \r, “I, "B, (letter |
| last jlens L28 | (N 55, S 259) M, S, C, "S, B, Y, “A, “I, I, "M | (N 47, S 226) M, S, "S, "M, R, C, K, B, “A, \n |

## tp3-1152 corundum (compound)

| | A: The metal in corundum has the chemical symbol | B: The nonmetal in corundum has the chemical symbol |
|---|---|---|
| bridge -> answer | aluminum -> Al | oxygen -> O |
| model writes | ' Al. Question: What is the chemical symbol for the' | ' O. Question: What is the chemical symbol for the' |
| desc jpp L24 | (N 17, S 24) gem, crystal, is, mineral, diamond, makes, 宝石, crystall, ruby, chemical | (N 6, S 15) is, crystal, gem, mineral, oxide, oxygen, chemical, diamond, crystall, quartz |
| desc jpp L28 | (N 59, S 128) gem, mineral, crystal, ruby, diamond, crystall, quartz, 晶体, atom, rock | (N 39, S 12) crystal, gem, mineral, ruby, diamond, quartz, titanium, crystall, lattice, magnesium |
| desc A L24 | (N 6, S 297) is, diamond, gem, mineral, lead, aluminum, ruby, rock, ch, metal | (N 65, S 5) is, mineral, diamond, gem, aluminum, lead, bor, crystal, ch, element |
| desc A L28 | (N 11, S 268) gem, diamond, is, ruby, mineral, rock, crystals, bor, rh, jewelry | (N 104, S 5) diamond, gem, is, ruby, aluminum, mineral, bor, rock, crystal, Al |
| desc jpp+A L24 | (N 8, S 47) is, gem, diamond, mineral, crystal, ruby, crystall, aluminum, metal, has | (N 11, S 6) is, mineral, gem, crystal, diamond, aluminum, crystall, ruby, oxide, quartz |
| desc jpp+A L28 | (N 15, S 113) gem, mineral, diamond, crystal, ruby, rock, crystall, quartz, titanium, chromium | (N 38, S 6) gem, diamond, mineral, crystal, ruby, aluminum, quartz, crystall, rock, titanium |
| desc jlens L24 | (N 87, S 259) is, crystals, makes, minerals, consists, differs, varies, alloys, belongs, contributes | (N 45, S 41) is, crystals, makes, contributes, isn, minerals, responsible, was, oxide, are |
| desc jlens L28 | (N 123, S 677) crystals, is, gives, minerals, makes, gems, crystall, compounds, contributes, alloys | (N 174, S 21) is, crystals, gives, contributes, makes, minerals, crystall, compounds, has, responsible |
| last jpp L24 | (N 7, S 10) Symbol, SY, Sym, (Symbol, -symbol, atom, aluminum, Syl, SC, oxygen | (N 3, S 25) Symbol, SY, oxygen, Sym, atom, (Symbol, -symbol, oxide, Syl, Si |
| last jpp L28 | (N 1, S 23) aluminum, aluminium, 铝, iron, metal, titanium, Alum, Al, chromium, element | (N 1, S 6) oxygen, carbon, 氧, silicon, nitrogen, aluminum, phosph, oxy, element, atom |
| last A L24 | (N 1, S 46) aluminum, C, Al, A, titanium, iron, chemistry, bor, chromium, an | (N 2, S 1) aluminum, bor, oxygen, chemistry, A, Al, O, I, an, carbon |
| last A L28 | (N 1, S 29) aluminum, Al, alum, aluminium, chemistry, iron, Cr, titanium, element, chromium | (N 1, S 3) oxygen, O, aluminum, silicon, chemistry, bor, Si, Al, carbon, water |
| last jpp+A L24 | (N 1, S 8) aluminum, symbol, iron, C, titanium, Si, silicon, bor, oxygen, aluminium | (N 1, S 3) oxygen, Symbol, aluminum, bor, Si, silicon, chemistry, silica, oxide, chemical |
| last jpp+A L28 | (N 1, S 17) aluminum, aluminium, Al, iron, titanium, alum, metal, chromium, element, 铝 | (N 1, S 4) oxygen, silicon, carbon, aluminum, nitrogen, element, bor, silica, Si, phosph |
| last jlens L24 | (N 2, S 6) \n, Aluminum, titanium, Aluminium, SYMBOL, Oxygen, (symbol, 铝, abbreviation, “A | (N 2, S 4) \n, Oxygen, silica, Aluminum, SYMBOL, 氧, (symbol, oxide, Aluminium, titanium |
| last jlens L28 | (N 1, S 26) Aluminum, Al, Aluminium, Ti, Si, Cr, Alum, Fe, 铝, Mg | (N 1, S 8) Oxygen, 氧, \n, Si, O, oxy, Ox, Aluminum, Mg, silicon |

## tp3-1165 covellite (compound)

| | A: The metal in covellite has the chemical symbol | B: The nonmetal in covellite has the chemical symbol |
|---|---|---|
| bridge -> answer | copper -> Cu | sulfur -> S |
| model writes | ' Cu. Question: What is the chemical symbol for the' | ' S. Question: What is the chemical symbol for the' |
| desc jpp L24 | (N 1, S 8) copper, 铜, Cu, 銅, sulf, 铜陵, sulfate, sulfur, [C, sulph | (N 8, S 1) copper, 铜, Cu, 銅, 铜陵, sulf, sulfate, sulfur, 硫化, mineral |
| desc jpp L28 | (N 1, S 14) copper, mineral, Cu, 铜, 矿石, Mine, 铜陵, ore, miner, 銅 | (N 11, S 1) copper, Cu, mineral, 铜, 铜陵, 銅, miner, Mine, bronze, 矿石 |
| desc A L24 | (N 1, S 8) copper, blue, is, lead, tin, ch, cob, sulfur, an, silver | (N 9, S 1) copper, blue, lead, cob, tin, is, ch, Cu, gall, sulfur |
| desc A L28 | (N 1, S 5) copper, mineral, is, sulf, sulfur, tin, silver, ore, ch, gold | (N 7, S 1) copper, mineral, ch, sulf, is, chal, sulfur, Cu, blue, tin |
| desc jpp+A L24 | (N 1, S 4) copper, Cu, sulf, sulfur, 铜, sulfate, 銅, blue, is, mineral | (N 3, S 1) copper, Cu, sulfur, sulf, 铜, 铜陵, 銅, sulfate, blue, mineral |
| desc jpp+A L28 | (N 1, S 6) copper, mineral, Cu, ore, sulf, sulfur, mine, miner, mining, bronze | (N 5, S 1) copper, Cu, mineral, sulf, sulfur, bronze, ore, chal, 铜陵, 铜 |
| desc jlens L24 | (N 1, S 4) copper, contains, 铜, sulfur, sulfate, Cu, minerals, sulf, consists, 銅 | (N 4, S 1) copper, 铜, Cu, sulfur, sulfate, contains, sulf, 銅, mineral, 铜陵 |
| desc jlens L28 | (N 3, S 18) mineral, contains, copper, is, Cu, deposits, ores, 矿石, crystals, sulf | (N 20, S 1) copper, Cu, mineral, is, contains, sulf, ore, 矿石, deposits, 铜 |
| last jpp L24 | (N 1, S 5) SYMBOL, copper, 铜, SY, (Symbol, sulfur, 銅, -symbol, atom, Sym | (N 2, S 5) SYMBOL, sulfur, SY, (Symbol, copper, atom, -symbol, Sym, sulf, 铜 |
| last jpp L28 | (N 1, S 6) copper, Cu, 铜, 銅, bronze, sulfur, brass, iron, metal, silver | (N 1, S 2) sulfur, sulph, copper, 硫, sulf, sulfate, Cu, Sul, selenium, oxygen |
| last A L24 | (N 1, S 9) copper, tin, mercury, C, M, Cu, iron, lead, element, metal | (N 1, S 6) sulfur, chemistry, an, element, I, copper, mercury, M, A, selenium |
| last A L28 | (N 1, S 3) copper, Cu, sulfur, mercury, lead, cad, element, tin, selenium, chemistry | (N 1, S 6) sulfur, selenium, mercury, lead, tell, copper, element, chemistry, sulf, cad |
| last jpp+A L24 | (N 1, S 2) copper, sulfur, symbol, tin, metal, iron, Cu, selenium, 铜, mercury | (N 1, S 2) sulfur, copper, symbol, selenium, oxygen, element, chemistry, sulf, Y, mercury |
| last jpp+A L28 | (N 1, S 3) copper, Cu, sulfur, 铜, iron, 銅, mercury, metal, silver, gold | (N 1, S 2) sulfur, copper, sulph, selenium, sulf, oxygen, element, Cu, sulfate, Sul |
| last jlens L24 | (N 1, S 5) copper, 铜, \n, Cu, sulfur, 銅, SYMBOL, Titanium, (symbol, manganese | (N 2, S 4) \n, sulfur, SYMBOL, Copper, Oxygen, 铜, (symbol, Cu, abbreviation, sulfate |
| last jlens L28 | (N 2, S 14) Cu, copper, 铜, Cd, Pb, 銅, Fe, Pt, Sb, Au | (N 2, S 8) Cu, sulfur, Sb, sulph, \n, sulf, Cd, Pb, Copper, Oxygen |

## tp3-1226 brass (compound)

| | A: The main metal in brass has the chemical symbol | B: The second metal in brass has the chemical symbol |
|---|---|---|
| bridge -> answer | copper -> Cu | zinc -> Zn |
| model writes | ' Cu. Question: What is the main metal in brass' | ' Zn. Question: What is the chemical symbol for the' |
| desc jpp L24 | (N 5, S 29) Brass, bronze, 青铜, Bron, copper, 铜, Br, 銅, alloy, metall | (N 19, S 5) Brass, bronze, 青铜, 铜, copper, Bron, Br, 銅, alloy, metall |
| desc jpp L28 | (N 3, S 24) brass, bronze, copper, 铜, alloy, metal, 銅, metallic, gold, bron | (N 15, S 2) bronze, copper, brass, 铜, alloy, metal, 銅, bron, 青铜, metallic |
| desc A L24 | (N 5, S 14) brass, composition, metal, bronze, copper, br, lead, alloy, is, material | (N 10, S 6) brass, composition, lead, metal, br, copper, alloy, bronze, is, zinc |
| desc A L28 | (N 2, S 22) brass, copper, bronze, alloy, br, metal, gold, is, composition, bell | (N 11, S 2) brass, copper, bronze, alloy, br, metal, composition, gold, is, tin |
| desc jpp+A L24 | (N 3, S 15) brass, bronze, copper, alloy, metal, Br, metall, 青铜, gold, Bron | (N 9, S 3) brass, bronze, copper, alloy, metal, Br, metall, composition, zinc, 铜 |
| desc jpp+A L28 | (N 2, S 17) brass, bronze, copper, alloy, metal, gold, metallic, bron, 铜, metall | (N 10, S 2) brass, copper, bronze, alloy, metal, gold, metallic, 铜, bron, zinc |
| desc jlens L24 | (N 3, S 15) brass, 铜, copper, alloys, 銅, bronze, 合金, 青铜, \n, metall | (N 15, S 2) brass, 铜, copper, alloys, 銅, 合金, bronze, compositions, is, metall |
| desc jlens L28 | (N 3, S 33) brass, alloys, copper, bronze, 铜, 合金, is, metal, 銅, 青铜 | (N 15, S 3) brass, alloys, bronze, copper, is, 铜, 合金, 青铜, 銅, bron |
| last jpp L24 | (N 4, S 25) SYMBOL, brass, SY, copper, 铜, Sym, bronze, 青铜, (Symbol, 銅 | (N 22, S 3) SYMBOL, SY, copper, Sym, 铜, brass, bronze, (Symbol, 青铜, alloy |
| last jpp L28 | (N 1, S 16) copper, brass, gold, 铜, bronze, 銅, Cu, 金的, bron, 青铜 | (N 7, S 1) copper, brass, bronze, 铜, gold, 銅, zinc, Cu, 锌, silver |
| last A L24 | (N 2, S 6) brass, copper, iron, metal, B, zinc, Br, tin, lead, alloy | (N 4, S 1) copper, brass, iron, zinc, B, metal, alloy, tin, C, I |
| last A L28 | (N 1, S 4) copper, brass, gold, zinc, bronze, lead, Cu, metal, tin, cad | (N 2, S 1) copper, zinc, brass, lead, tin, cad, gold, nickel, mercury, bronze |
| last jpp+A L24 | (N 2, S 9) brass, copper, metal, bronze, iron, gold, alloy, symbol, zinc, nickel | (N 7, S 1) copper, brass, alloy, iron, metal, bronze, zinc, nickel, gold, symbol |
| last jpp+A L28 | (N 1, S 8) copper, brass, gold, bronze, 铜, Cu, 銅, zinc, metal, silver | (N 3, S 1) copper, brass, zinc, bronze, gold, Cu, tin, lead, 铜, silver |
| last jlens L24 | (N 3, S 14) 铜, Brass, copper, \n, 銅, 青铜, Alloy, bronze, 锌, 金属 | (N 9, S 3) 铜, \n, copper, Brass, Alloy, 青铜, 銅, 锌, Zinc, titanium |
| last jlens L28 | (N 2, S 13) Cu, copper, 铜, Brass, 銅, bronze, Zn, Pb, Au, gold | (N 7, S 2) Cu, copper, Zn, 铜, Pb, brass, Zinc, bronze, 銅, 锌 |

## tp3-1358 Wednesday (day)

| | A: The day that comes right before Wednesday is called in Spanish | B: The day that comes right after Wednesday is called in Spanish |
|---|---|---|
| bridge -> answer | Tuesday -> martes | Thursday -> jueves |
| model writes | ' as "Martes". Question: What is the day' | ' as "Jueves". Question: What is the' |
| desc jpp L24 | (N 4, S 5) Wednesday, Wed, 星期三, Tuesday, Thursday, 周三, Friday, Monday, nesday, weekday | (N 3, S 6) Wednesday, 星期三, Thursday, Wed, Friday, Tuesday, 周三, nesday, Monday, Saturday |
| desc jpp L28 | (N 3, S 4) \n, Wednesday, Tuesday, Thursday, daytime, Saturday, \u, Friday, morning, called | (N 2, S 12) \n, Thursday, Friday, daytime, Saturday, \u, Wednesday, afternoon, Thurs, noon |
| desc A L24 | (N 2, S 3) Wednesday, Tuesday, Thursday, day, Monday, Friday, Saturday, Sunday, weekend, week | (N 2, S 3) Wednesday, Thursday, Tuesday, day, Friday, Saturday, Monday, Sunday, weekend, is |
| desc A L28 | (N 2, S 4) Wednesday, Tuesday, Monday, Thursday, day, Friday, Saturday, Sunday, morning, weekend | (N 1, S 3) Thursday, Wednesday, Tuesday, Friday, day, Saturday, Monday, weekend, Sunday, is |
| desc jpp+A L24 | (N 2, S 3) Wednesday, Tuesday, Thursday, Monday, Friday, Wed, Saturday, Sunday, 星期三, weekday | (N 2, S 3) Wednesday, Thursday, Friday, Tuesday, Monday, Saturday, Sunday, Wed, day, 星期三 |
| desc jpp+A L28 | (N 2, S 3) Wednesday, Tuesday, Thursday, Monday, Friday, Saturday, morning, day, daytime, afternoon | (N 1, S 5) Thursday, Wednesday, Friday, Saturday, Tuesday, day, afternoon, daytime, Monday, is |
| desc jlens L24 | (N 1, S 3) Wednesday, Tuesday, Thursday, Monday, \n, Friday, Sunday, 星期三, is, Saturday | (N 1, S 3) Thursday, Wednesday, Tuesday, \n, Monday, Friday, is, afternoon, Sunday, Saturday |
| desc jlens L28 | (N 3, S 4) is, Wednesday, Tuesday, Thursday, \n, Monday, Friday, afternoon, morning, Saturday | (N 2, S 7) is, Thursday, \n, Wednesday, Friday, afternoon, Tuesday, Saturday, morning, isn |
| last jpp L24 | (N 106, S 149) Spanish, 西班牙, 西班牙语, Span, Spain, .Span, スペイン, España, SP, Español | (N 126, S 89) Spanish, 西班牙, 西班牙语, Span, Spain, .Span, España, スペイン, SP, Español |
| last jpp L28 | (N 32, S 73) Spanish, Spain, 西班牙语, 西班牙, Span, Mexican, Hispanic, España, Madrid, スペイン | (N 31, S 49) Spanish, Spain, 西班牙语, 西班牙, Span, Mexican, España, Hispanic, Madrid, スペイン |
| last A L24 | (N 3, S 5) Spanish, Wednesday, Tuesday, day, Thursday, the, Spain, 西班牙语, time, a | (N 5, S 4) Spanish, Wednesday, day, Tuesday, Thursday, the, Spain, 西班牙语, time, a |
| last A L28 | (N 2, S 7) Spanish, Tuesday, Wednesday, Spain, Monday, day, Thursday, Saturday, 西班牙语, Friday | (N 4, S 3) Spanish, Wednesday, Tuesday, Thursday, day, Spain, Monday, Saturday, Friday, Sunday |
| last jpp+A L24 | (N 16, S 25) Spanish, 西班牙语, Spain, Span, 西班牙, Español, España, Wednesday, Espan, スペイン | (N 21, S 16) Spanish, 西班牙语, Spain, Span, 西班牙, Español, España, Wednesday, Espan, スペイン |
| last jpp+A L28 | (N 4, S 14) Spanish, Spain, 西班牙语, Tuesday, Hispanic, Wednesday, Span, Mexican, Mexico, 西班牙 | (N 4, S 9) Spanish, Spain, 西班牙语, Thursday, Wednesday, Hispanic, Span, Mexican, Tuesday, Mexico |
| last jlens L24 | (N 12, S 11) 西班牙语, Spanish, \n, 西班牙, Día, -language, 马德里, Wednesday, Spain, España | (N 9, S 12) 西班牙语, Spanish, \n, 西班牙, Día, 马德里, -language, Wednesday, Thursday, Spain |
| last jlens L28 | (N 1, S 6) Tuesday, Wednesday, Spanish, 西班牙语, Monday, Thursday, Día, Friday, Saturday, \n | (N 1, S 2) Thursday, Tuesday, Wednesday, Spanish, 西班牙语, Friday, Día, Saturday, Monday, \n |
