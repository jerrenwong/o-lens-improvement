# t5 set C examples: top-10 lists at T-2 .. T+2, raw beside centred (alpha 1)

Each cell: the 10 most frequent tokens over the 7 layers' top-10 lists (ties by first layer). X words in **bold**, background words in _italics_.


## c01_reveal (inferable); T = ' fish' at 68, E = ' pole' at 19

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' a' | **fish**, **fishing**, underwater, submerged, fishermen, boat, _water_, 渔民, fishes, dred | **fish**, submerged, 渔民, 水下, **fishing**, underwater, 捕捞, 鱼类, dred, 打捞 |
| -1 | ' silver' | silver, gold, golden, bronze, copper, 银色, **fish**, 银, 白银, glitter | silver, 白银, 银色, 银, gold, 银币, 银牌, серебря, 銀, jewel |
| +0 | ' fish' | **fish**, fishes, **fishing**, swimming, underwater, fishermen, 渔民, fisheries, 渔, 鱼 | **fish**, fishes, **fishing**, fisheries, fishermen, 鱼类, 渔民, Fisch, 渔, 鱼 |
| +1 | ' from' | underwater, **fish**, **fishing**, _water_, fishermen, 渔民, _sea_, depths, 捕捞, river | 水中, 渔民, **fish**, underwater, 捕捞, 水下, depths, 的鱼, 海底, 打捞 |
| +2 | ' the' | ocean, **fish**, **fishing**, _water_, _sea_, seaw, fishermen, underwater, marine, Lake | Ocean, **fish**, 海域, seaw, 渔民, 渔业, 深海, fisheries, _Sea_, depths |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' a' | **fishing**, **fish**, se, _water_, hook, shell, treasure, crab, whale, hole | **fish**, hook, net, worm, shell, hole, 钩, tub, submarine, whale |
| -1 | ' silver' | **fish**, treasure, pearl, silver, **fishing**, bird, coin, gold, whale, shark | silver, jewel, coin, pearl, сере, diamond, shard, spoon, shimmer, jew |
| +0 | ' fish' | **fishing**, **fish**, caught, The, mer, catching, catch, _sea_, gold, swimming | Caught, 鳞片, 小鱼, 捕捞, Dolphin, 捕获, Catch, _Sea_, 上浮, Ich |
| +1 | ' from' | the, a, **fish**, **fishing**, _water_, _sea_, shell, ocean, deep, se | 深海, 海底, Deep, beneath, Depths, 她的手, Shark, underwater, 深渊, Under |
| +2 | ' the' | _water_, **fishing**, ocean, **fish**, _sea_, _shore_, shell, se, deep, tide | shelf, 捕获, depths, shallow, deep, 深层, bottom, pond, ocean, 捕捞 |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' a' | **fish**, **fishing**, _water_, boat, _sea_, shell, underwater, river, whale, diving | **fish**, **fishing**, 捕捞, underwater, hook, submerged, boat, dred, 打捞, trap |
| -1 | ' silver' | silver, gold, **fish**, golden, coin, copper, pearl, **fishing**, metal, jewel | silver, gold, golden, 银色, 白银, 银, jewel, **fish**, pearl, metallic |
| +0 | ' fish' | **fish**, **fishing**, fishes, fishermen, swimming, underwater, swim, shark, aquarium, boat | **fish**, **fishing**, fishes, underwater, fishermen, fisheries, 捕捞, 渔民, 渔, 捕鱼 |
| +1 | ' from' | the, **fish**, **fishing**, underwater, _water_, _sea_, river, lake, deep, his | underwater, **fish**, **fishing**, 捕捞, _water_, depths, deep, dred, 打捞, 水中 |
| +2 | ' the' | ocean, _sea_, **fish**, **fishing**, _water_, _shore_, boat, fishermen, deep, sand | ocean, _sea_, **fish**, **fishing**, _shore_, fishermen, 渔民, 捕捞, seab, depths |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' a' | **fish**, **fishing**, _water_, boat, _sea_, shell, underwater, river, whale, diving | **fish**, 捕捞, 水下, 打捞, 鱼, underwater, submarine, submerged, snag, dred |
| -1 | ' silver' | silver, gold, **fish**, golden, coin, copper, pearl, **fishing**, metal, jewel | silver, 白银, 银色, 银, gold, jewel, 银币, сере, jew, серебря |
| +0 | ' fish' | **fish**, **fishing**, fishes, fishermen, swimming, underwater, swim, shark, aquarium, boat | **fish**, fisheries, 鱼, 小鱼, 渔, fishes, **fishing**, 的鱼, 捕捞, 渔业 |
| +1 | ' from' | the, **fish**, **fishing**, underwater, _water_, _sea_, river, lake, deep, his | 海底, 水中, 深海, **fish**, underwater, 水下, 捕捞, depths, 打捞, dred |
| +2 | ' the' | ocean, _sea_, **fish**, **fishing**, _water_, _shore_, boat, fishermen, deep, sand | 深海, Ocean, 海域, 捕捞, 渔业, 渔民, **fish**, Fisheries, depths, seafood |

## c02_wordproblem (inferable); T = '2' at 70, E = ' left' at 32

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' is' | numbers, arithmetic, maths, result, IS, not, answer, equals, nis, 算术 | (IS, -IS, AIS, IS, .IS, /is, annis, jis, =is, 伊斯 |
| -1 | ' ' | remaining, math, number, 剩余, 剩下, 剩下的, 还剩, 剩余的, 剩, leftover | Remaining, 剩余, 2, 剩, 剩下, 还剩, .remaining, 仍有, 仍然, programme |
| +0 | '2' | remaining, nd, number, hundred, 2, children, 5, therefore, dozen, afterward | ’d, nd, tz, 5, —but, 0, 6, anz, pz, 二等 |
| +1 | '6' | numbers, in, and, answer, therefore, final, so, 六百, 六, ettle | Therefore, PEC, Aure, VC, answer, 因此, Thus, So, 所以, .So |
| +2 | '.' | math, answer, 算术, arithmetic, result, Therefore, final, 的答案, So, 跟 | Therefore, 因此, Alternatively, 结果是, 结论, Thus, 正确答案, 所以, So, Answer |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' is' | a, math, the, zero, square, number, school, two, arithmetic, mathematics | 二十六, 二十八, 二十九, 二十七, irreversible, cairo, acula, испа, 足不出, izza |
| -1 | ' ' | a, the, counting, zero, school, calories, count, math, yes, square | conclusive, Truman, Lawrence, intree, Tanner, Armstrong, agus, Desmond, atomy, Dennis |
| +0 | '2' | zero, number, counting, a, two, math, minutes, seconds, the, half | Grimm, prime, extinct, dặm, Fa, timeless, Palmer, 停滞, Resident, Arabian |
| +1 | '6' | counting, a, calories, math, number, rabbits, count, feet, football, fishing | Tunisia, 鱼类, mia, _Maria_, (mi, Tiger, 虎, 老虎, تام, IR |
| +2 | '.' | math, counting, square, a, calculation, the, puzzle, arithmetic, subtraction, school | hypothesis, divergence, dwarf, asteroid, conclusion, answer, Triangle, Swimming, ysin, logarith |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' is' | math, the, arithmetic, a, number, thirty, two, calculation, one, zero | arithmetic, maths, numbers, result, IS, 算术, Calculation, minus, decimal, 二十六 |
| -1 | ' ' | math, counting, number, calculation, count, remaining, school, arithmetic, total, a | math, calculation, remaining, 算术, number, calculate, 剩余, 剩下, 还剩, 剩下的 |
| +0 | '2' | **twenty**, number, hundred, remaining, dozen, math, left, two, half, children | remaining, 还剩, nd, hundred, 2, **twenty**, number, 这个数字, dozen, remain |
| +1 | '6' | number, counting, math, the, count, answer, final, six, to, in | numbers, answer, final, in, and, at, 这个数字, math, Therefore, -number |
| +2 | '.' | math, subtraction, arithmetic, result, answer, calculation, correct, children, calculating, puzzle | math, answer, 算术, arithmetic, result, Therefore, calculation, mathematical, mathematic, conclusion |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' is' | math, the, arithmetic, a, number, thirty, two, calculation, one, zero | -IS, IS, (IS, annis, Cairo, otope, /is, Isl, 二十六, 二十八 |
| -1 | ' ' | math, counting, number, calculation, count, remaining, school, arithmetic, total, a | remaining, 剩, 剩余, 剩下, 还剩, 仍有, programme, гле, behavioural, utilisation |
| +0 | '2' | **twenty**, number, hundred, remaining, dozen, math, left, two, half, children | 裆, 中卫, remaining, 留守, anz, (tweet, newSize, ombie, ツー, Dez |
| +1 | '6' | number, counting, math, the, count, answer, final, six, to, in | Eston, Therefore, So, 所以, answer, .So, epsilon, δ, ’S, anean |
| +2 | '.' | math, subtraction, arithmetic, result, answer, calculation, correct, children, calculating, puzzle | 结论, conclusion, Therefore, 因此, answer, 结果是, Result, 答え, 宜家, ’T |

## c03_dialogue_switch (surprise); T = ' volcano' at 47

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' hear' | heard, hearing, hear, news, music, about, listening, ears, sound, loud | heard, Hör, hear, deaf, 收听, 聋, 聴, hearing, loud, listening |
| -1 | ' the' | news, announcement, music, rumor, message, hearing, event, asuk, wo, 哽咽 | rumor, news, -news, announcements, musical, music, scandals, earthquake, 噂, 传闻 |
| +0 | ' volcano' | **volcano**, volcan, volcanic, **eruption**, **lava**, 火山, erupt, Vulcan, Vulkan, crater | **volcano**, volcanic, **eruption**, volcan, **lava**, erupt, 火山, Vulcan, magma, eru |
| +1 | ' in' | **volcano**, volcan, mountain, **Iceland**, in, sound, south, north, country, region | volcan, volcanic, **volcano**, earthquakes, 火山, infras, mainland, continent, **lava**, **eruption** |
| +2 | ' Iceland' | **Iceland**, Icelandic, 冰岛, celand, Vikings, Norway, Greenland, Norse, island, Scandin | **Iceland**, Icelandic, 冰岛, celand, Norse, Nordic, _uuid, 挪威, Viking, Norway |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' hear' | phone, news, announcement, that, meeting, the, a, music, car, conversation | news, rumors, 八卦, gossip, 新闻, .news, noises, 噪音, 耳朵, _NE |
| -1 | ' the' | news, meeting, announcement, phone, car, music, school, conversation, office, radio | announcement, news, noise, rumor, announc, gossip, concert, 传闻, explosion, 噪音 |
| +0 | ' volcano' | **eruption**, **volcano**, erupt, erupted, volcan, volcanic, **lava**, earthquake, eru, explosion | **eruption**, erupted, eru, erupt, volcanic, **volcano**, 火山, vul, volcan, ву |
| +1 | ' in' | **volcano**, **eruption**, the, earthquake, erupt, Hawaii, volcan, volcanic, **lava**, Vol | **volcano**, volcanic, **eruption**, eru, Krak, Ecuador, volcan, 火山, Hawaii, earthquakes |
| +2 | ' Iceland' | **eruption**, **Iceland**, **volcano**, volcanic, erupt, stopped, volcan, Vol, earthquake, hurricane | **Iceland**, eru, volcanic, erupted, **eruption**, Icelandic, 冰岛, Ey, 火山, celand |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' hear' | hearing, news, heard, music, announcement, radio, the, about, gossip, rumors | heard, hearing, rumor, hear, news, gossip, ears, radio, about, deaf |
| -1 | ' the' | music, news, announcement, radio, hearing, phone, gossip, rumor, meeting, company | news, announcement, rumor, gossip, music, hearing, noises, 的声音, 声音, buzz |
| +0 | ' volcano' | **volcano**, volcan, **eruption**, erupt, **lava**, volcanic, 火山, earthquake, eru, erupted | **volcano**, volcan, **eruption**, erupt, volcanic, erupted, **lava**, 火山, eru, crater |
| +1 | ' in' | **volcano**, volcan, **eruption**, the, earthquake, mountain, volcanic, **Iceland**, air, sound | **volcano**, volcan, volcanic, earthquakes, Ecuador, **eruption**, **Iceland**, quake, Indonesia, 火山 |
| +2 | ' Iceland' | **Iceland**, Icelandic, island, **volcano**, Greenland, celand, 冰岛, ice, volcanic, **eruption** | **Iceland**, Icelandic, 冰岛, celand, Greenland, Vikings, **volcano**, Norway, Europe, volcanic |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' hear' | hearing, news, heard, music, announcement, radio, the, about, gossip, rumors | hearing, heard, rumor, 耳朵, news, Hear, deaf, Hör, 传闻, noises |
| -1 | ' the' | music, news, announcement, radio, hearing, phone, gossip, rumor, meeting, company | noises, rumor, news, announcement, 传闻, gossip, -news, scandal, 声音, _voice |
| +0 | ' volcano' | **volcano**, volcan, **eruption**, erupt, **lava**, volcanic, 火山, earthquake, eru, erupted | **volcano**, volcan, **eruption**, volcanic, erupt, erupted, eru, 火山, **lava**, vul |
| +1 | ' in' | **volcano**, volcan, **eruption**, the, earthquake, mountain, volcanic, **Iceland**, air, sound | volcanic, **volcano**, volcan, **eruption**, earthquakes, Ecuador, continent, Indonesia, 火山, **lava** |
| +2 | ' Iceland' | **Iceland**, Icelandic, island, **volcano**, Greenland, celand, 冰岛, ice, volcanic, **eruption** | **Iceland**, Icelandic, 冰岛, celand, volcanic, islands, Nordic, Norse, Viking, Uuid |

## c04_code (surprise); T = ' sort' at 51

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | '#' | Python, test, software, Algorithm, computer, code, function, number, sample, main | Test, testing, Uncomment, IB, SE, upro, Example, Main, Sample, Driver |
| -1 | ' Now' | now, Newton, just, everybody, the, next, -N, (N, NP, code | now, here, Naw, NW, -now, again, adays, Next, -N, NP |
| +0 | ' sort' | sorter, sorting, (sort, sortable, -sort, **sorted**, and, 排序, **Sort**, Sor | **sort**, (sort, sorter, -sort, sorting, 排序, .Sort, sortable, Shuffle, ranks |
| +1 | ' a' | arrays, **sort**, list, sorter, sorting, **sorted**, algorithm, computer, random, number | sorting, **SORT**, -sort, sorter, sortable, list, array, 数组, AA, **sorted** |
| +2 | ' list' | of, list, in, using, with, containing, **sorted**, array, Python, LIS | list, of, items, sublist, containing, LIS, /List, members, **sorted**, consisting |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | '#' | function, recursion, programming, Python, logic, _factorial_, Fibonacci, set, Java, number | play, cooking, Run, Driver, Test, Toy, 玩具, 交, 皮球, LB |
| -1 | ' Now' | programming, function, recursion, math, Python, start, coding, playing, complement, cooking | interact, compile, proceed, relax, execute, invoke, run, iterate, sandbox, 纱 |
| +0 | ' sort' | the, sorting, numbers, a, **sort**, algorithm, to, data, it, **order** | 排序, sorting, **_sort**, .sort, **sorted**, lists, Sh, libraries, files, shirts |
| +1 | ' a' | number, sorting, random, list, array, data, table, algorithm, **sort**, sequence | list, sorting, **sort**, 排序, array, pick, sorter, sublist, sortable, **sorted** |
| +2 | ' list' | list, of, sorting, algorithm, to, numbers, integers, Python, **sorted**, **sort** | lists, sorting, 排序, **Sort**, .sort, -sort, tiles, **sorted**, 名单, pirates |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | '#' | Python, test, algorithm, code, example, programming, recursion, function, number, computer | test, Python, function, Run, testing, class, code, Main, Example, Driver |
| -1 | ' Now' | now, the, next, a, Python, recursion, it, again, Newton, programming | now, next, run, again, Nashville, NP, Ninja, function, call, use |
| +0 | ' sort' | sorting, **sorted**, array, the, sorter, **Sort**, and, to, **order**, of | sorting, sorter, (sort, 排序, -sort, **sorted**, **Sort**, **order**, Sor, .Sort |
| +1 | ' a' | array, sorting, list, Python, **sort**, **sorted**, data, algorithm, computer, random | array, sorting, list, **sort**, sorter, **sorted**, algorithm, -sort, 排序, computer |
| +2 | ' list' | list, of, sorting, to, in, array, for, **sorted**, numbers, Python | list, of, to, sublist, in, with, sorting, **Sort**, for, from |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | '#' | Python, test, algorithm, code, example, programming, recursion, function, number, computer | FS, Test, Testing, Main, Example, Driver, Run, 测试, CZ, adorable |
| -1 | ' Now' | now, the, next, a, Python, recursion, it, again, Newton, programming | now, again, -now, "Now, next, adays, here, NP, use, invoke |
| +0 | ' sort' | sorting, **sorted**, array, the, sorter, **Sort**, and, to, **order**, of | **sort**, sorting, sorter, -sort, (sort, 排序, sortable, .Sort, **sorted**, Shuffle |
| +1 | ' a' | array, sorting, list, Python, **sort**, **sorted**, data, algorithm, computer, random | sorting, list, sorter, -sort, **SORT**, 排序, **Sorted**, array, _shuffle, .sort |
| +2 | ' list' | list, of, sorting, to, in, array, for, **sorted**, numbers, Python | list, of, items, sublist, sorting, members, LIS, **sorted**, /lists, 排序 |

## c05_language (surprise); T = ' Vou' at 36

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' us' | _hotel_, guests, to, breakfast, together, at, on, their, in, for | /us, whom, together, who, themselves, their, 二人, 二人的, duo, (us |
| -1 | ':' | questions, English, a, ques, answers, asking, **French**, Q, what, Do | questions, 询问, answer, 一问, Q, 反问, -question, -answer, Quiz, quot |
| +0 | ' Vou' | Vou, /V, vu, 法语, -V, \V, **French**, (V, ,V, [V | /V, Vu, -V, Vou, \V, (V, [V, Québec, é, 法语 |
| +1 | 'lez' | **French**, -vous, 法国, lez, 法语, France, француз, Vu, Rousse, franc | -vous, -Za, 法语, lez, nez, Québec, Rousse, 皙, Vuex, /vue |
| +2 | '-vous' | **French**, breakfast, franc, Vou, 法语, coffee, gentlemen, France, restaurant, Vu | 法语, Vu, Vou, desider, 里昂, (V, coffee, 咖啡, 俱, désir |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' us' | restaurant, to, dinner, _hotel_, vacation, hospitality, dining, travel, coffee, for | eat, apologize, dietary, politely, if, for, buy, migrate, leave, recognize |
| -1 | ':' | travel, vacation, arrival, dinner, _hotel_, lunch, breakfast, trip, visit, welcome | questions, permission, pardon, greetings, 疑问, _ask, marry, name, why, Hola |
| +0 | ' Vou' | tour, a, to, **French**, stop, travel, I, trip, _Paris_, France | 法语, oui, Pré, Présent, Tou, Ligue, Pou, cland, bilingual, boule |
| +1 | 'lez' | **French**, restaurant, coffee, you, to, lunch, menu, help, dinner, tour | 法语, **français**, oui, langue, franc, vous, Stéph, Ligue, Bonjour, Présent |
| +2 | '-vous' | coffee, breakfast, lunch, **French**, dinner, restaurant, a, menu, tea, **café** | marry, 菜单, coffee, 法语, **café**, 国旗, toast, **french**, tea, 咖啡 |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' us' | to, _hotel_, restaurant, guests, dinner, travel, dining, for, breakfast, their | to, for, their, together, guests, breakfast, meal, questions, tourists, travelers |
| -1 | ':' | questions, welcome, travel, what, a, breakfast, why, how, tour, where | questions, ask, why, what, Do, ques, 疑问, asking, 询问, greeting |
| +0 | ' Vou' | _Paris_, France, **French**, tour, Lou, Tou, Vou, Rou, 法语, V | Vou, Vu, /V, 法语, **French**, Rou, franc, 法国, -V, Bleu |
| +1 | 'lez' | **French**, France, **français**, franc, Jean, _Paris_, 法语, Marie, le, les | **French**, -vous, 法语, franc, 法国, француз, **français**, 法式, Vous, Bleu |
| +2 | '-vous' | **French**, coffee, breakfast, dinner, restaurant, **café**, lunch, _hotel_, a, menu | coffee, 法语, **French**, breakfast, franc, menu, **café**, 菜单, 法国, tea |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' us' | to, _hotel_, restaurant, guests, dinner, travel, dining, for, breakfast, their | yourselves, together, questions, if, themselves, mutually, collectively, their, to, /us |
| -1 | ':' | questions, welcome, travel, what, a, breakfast, why, how, tour, where | question, 询问, 疑问, 一问, why, 问号, (question, -question, ask, Q |
| +0 | ' Vou' | _Paris_, France, **French**, tour, Lou, Tou, Vou, Rou, 法语, V | Vou, Vu, 法语, -V, ,V, /V, ilingual, Translate, (V, VO |
| +1 | 'lez' | **French**, France, **français**, franc, Jean, _Paris_, 法语, Marie, le, les | -vous, 法语, franc, Ligue, **français**, 法式, француз, Vous, **French**, Prancis |
| +2 | '-vous' | **French**, coffee, breakfast, dinner, restaurant, **café**, lunch, _hotel_, a, menu | 法语, 征求, 签字, 法式, **café**, 咖啡, -toast, **French**, franc, coffee |

## c06_list (surprise); T = ' hammer' at 34

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | shops, store, _shopping_, **tools**, visit, street, trip, business, market, steel | shops, downtown, street, boutiques, **tools**, screws, 钉子, **nails**, 螺丝, 螺栓 |
| -1 | ' a' | store, purchases, bought, purchased, shop, purchasing, price, steel, **tool**, new | +A, purchase, purchasing, purchaser, purchased, buyer, repair, steel, AA, **tool** |
| +0 | ' hammer' | **hammer**, hammered, 锤, 锤子, and, metal, HAM, Hamm, **tool**, carp | **hammer**, 锤, 锤子, hammered, HAM, ammer, 斧, Hamm, 捶, HCM |
| +1 | ',' | items, **hammer**, shop, store, bought, equipments, and, two, the, **tool** | **tool**, 器械, 鞘, 匠, equipments, 零件, weapons, 机床, -tool, 钉子 |
| +2 | ' nails' | **nail**, 釘, 钉子, 钉, nailed, гвоз, and, carp, iron, lumber | 钉子, **nail**, 钉, 釘, nailed, 铆, гвоз, ネイル, screws, pins |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | _shopping_, food, groceries, supplies, snacks, grocery, shop, **tools**, **hardware**, vegetables | shops, **tools**, screws, costumes, boutiques, coats, clothes, locksmith, **nails**, 钉子 |
| -1 | ' a' | _shopping_, paint, car, groceries, grocery, supplies, toolbox, **tool**, **hammer**, shovel | **tool**, **hammer**, heater, wrench, shovel, toolbox, contractor, paint, leash, painter |
| +0 | ' hammer' | **hammer**, **tools**, work, furniture, construction, equipment, building, house, toolbox, gardening | 锤子, **tool**, **hammer**, 木工, 工具, 锤, toolbox, hammered, 钉子, -tool |
| +1 | ',' | _shopping_, furniture, **tools**, car, groceries, items, **hammer**, a, toolbox, kitchen | 木工, toolbox, woodworking, **tools**, 工具, toolkit, shovel, **hammer**, -tool, swing |
| +2 | ' nails' | furniture, **nails**, **hammer**, wood, building, construction, house, **tools**, carp, a | 钉子, 木工, **Nail**, 钉, 釘, woodworking, 钉钉, screws, construction, гвоз |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | _shopping_, shop, groceries, store, grocery, **tools**, **hardware**, buying, food, trip | shops, _shopping_, **tools**, screws, store, shoppers, merchants, business, **hardware**, paint |
| -1 | ' a' | _shopping_, purchase, shop, store, supplies, **tool**, **hammer**, buying, price, grocery | **tool**, shop, paint, toolbox, **hammer**, purchase, purchased, bought, price, item |
| +0 | ' hammer' | **hammer**, **tool**, and, for, **nails**, hammered, shovel, carp, 锤子, 锤 | **hammer**, hammered, 锤子, 锤, **tool**, **nails**, HAM, Hamm, ammer, shovel |
| +1 | ',' | _shopping_, items, **tools**, shop, furniture, equipment, **hammer**, carp, clothes, store | **tool**, furniture, items, **hammer**, shop, equipment, carp, and, toolbox, wrench |
| +2 | ' nails' | **nail**, **hammer**, wood, screws, carp, 钉子, and, construction, for, iron | **nail**, 钉子, 钉, 釘, nailed, гвоз, screws, carp, wood, 木工 |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | _shopping_, shop, groceries, store, grocery, **tools**, **hardware**, buying, food, trip | shops, downtown, **tools**, screws, boutiques, locksmith, merchants, business, **nails**, 钉子 |
| -1 | ' a' | _shopping_, purchase, shop, store, supplies, **tool**, **hammer**, buying, price, grocery | **tool**, toolbox, builder, **hammer**, purchaser, purchase, buyer, **hardware**, paint, solder |
| +0 | ' hammer' | **hammer**, **tool**, and, for, **nails**, hammered, shovel, carp, 锤子, 锤 | **hammer**, 锤子, 锤, **tool**, hammered, HAM, 木工, 斧, Hamm, ammers |
| +1 | ',' | _shopping_, items, **tools**, shop, furniture, equipment, **hammer**, carp, clothes, store | 工具箱, 木工, 工具, toolbox, woodworking, 器械, **tool**, /tools, equipments, weapons |
| +2 | ' nails' | **nail**, **hammer**, wood, screws, carp, 钉子, and, construction, for, iron | **Nail**, 钉子, 钉, 釘, nailed, гвоз, 铆, 木工, 钉钉, screws |

## c07_recipe_twist (surprise); T = ' allergic' at 45

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' you' | cooking, food, recipes, cooks, kitchen, you, French, too, everybody, guys | have, guys, YOU, yourself, TY, too, scary, everybody, anybody, crazy |
| -1 | ' are' | food, trying, ca, people, cooking, you, recipe, **allergic**, allerg, lact | ARE, diabetic, AME, afraid, EFR, ER, UR, sensitive, 糖尿病患者, **allergic** |
| +0 | ' allergic' | **allergy**, **allergic**, allerg, **allergies**, 过敏, 过敏性, 过敏反应, аллер, alerg, 過敏 | **allergic**, allerg, **allergy**, 过敏性, **allergies**, 过敏, 过敏反应, аллер, 過敏, alerg |
| +1 | ' to' | **allergies**, **allergy**, gluten, allerg, 过敏, **allergic**, foods, _milk_, eggs, ingredients | **allergies**, allerg, **allergy**, 过敏, **allergic**, 过敏性, toxicity, toxins, alerg, Animals |
| +2 | ' peanuts' | **peanuts**, 花生, anuts, **allergies**, and, **allergy**, allerg, **allergic**, PE, food | **peanuts**, 花生, anuts, Gecko, Pernambuco, Pernamb, PE, Southeast, Afro, chimpan |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' you' | cooking, cook, soup, recipe, baking, cake, cooked, food, cheese, bread | forgot, **allergic**, complained, couldn, rushed, spills, hesitate, overd, warned, obstruct |
| -1 | ' are' | cooking, baking, **allergic**, eating, hungry, cake, **allergy**, food, **allergies**, kitchen | **allergic**, vaccinated, afraid, pregnant, hungry, obese, overweight, 过敏, **allergy**, tempted |
| +0 | ' allergic' | food, gluten, **allergy**, **allergies**, to, allerg, **allergic**, cooking, ingredients, cheese | **allergic**, allerg, **allergies**, **allergy**, 过敏, 过敏性, 不能吃, gluten, 过敏反应, аллергия |
| +1 | ' to' | cheese, food, cooking, baking, gluten, **allergies**, **allergy**, _milk_, cake, cookies | allerg, **allergies**, 过敏, **allergy**, **peanuts**, animals, athletes, elephants, monkeys, **allergic** |
| +2 | ' peanuts' | **peanut**, **allergies**, **allergy**, food, Pe, a, L, chocolate, nut, P | **peanuts**, Pe, 花生, Haz, Penc, Pernambuco, Dangerous, banned, **allergic**, 过敏 |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' you' | cooking, cook, food, recipe, kitchen, cooked, chef, eating, cheese, bread | cooks, have, cooked, recipes, food, don, cooking, chefs, French, can |
| -1 | ' are' | cooking, eating, baking, cook, hungry, food, recipe, ready, pregnant, sugar | **allergic**, afraid, hungry, pregnant, eating, **allergy**, 过敏, diabetic, sensitive, allerg |
| +0 | ' allergic' | **allergy**, **allergies**, food, **allergic**, gluten, allerg, 过敏, asthma, to, almonds | **allergy**, allerg, **allergies**, **allergic**, 过敏, 过敏性, 过敏反应, аллер, alerg, 過敏 |
| +1 | ' to' | **allergies**, **allergy**, gluten, _milk_, food, allerg, cooking, **allergic**, ingredients, eggs | **allergies**, allerg, **allergy**, 过敏, gluten, **allergic**, toxins, foods, alerg, animals |
| +2 | ' peanuts' | **peanuts**, **allergy**, **allergies**, nut, allerg, and, food, 花生, PE, to | **peanuts**, 花生, **allergies**, anuts, **allergy**, allerg, PE, nuts, and, 过敏 |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' you' | cooking, cook, food, recipe, kitchen, cooked, chef, eating, cheese, bread | have, chou, accidentally, oversh, 跳过, forgot, too, scary, got, scared |
| -1 | ' are' | cooking, eating, baking, cook, hungry, food, recipe, ready, pregnant, sugar | afraid, pregnant, **allergic**, interested, diabetic, sensitive, 过敏, concerned, surfing, ARE |
| +0 | ' allergic' | **allergy**, **allergies**, food, **allergic**, gluten, allerg, 过敏, asthma, to, almonds | **allergic**, **allergy**, allerg, **allergies**, 过敏, 过敏性, 过敏反应, аллер, 過敏, alerg |
| +1 | ' to' | **allergies**, **allergy**, gluten, _milk_, food, allerg, cooking, **allergic**, ingredients, eggs | **allergies**, **allergy**, allerg, 过敏, **allergic**, animals, toxins, 过敏性, аллер, alerg |
| +2 | ' peanuts' | **peanuts**, **allergy**, **allergies**, nut, allerg, and, food, 花生, PE, to | **peanuts**, anuts, 花生, PE, Pernambuco, Gecko, Pernamb, **allergy**, allerg, Panthers |

## c08_riddle (inferable); T = ' keyboard' at 49, E = ' locks' at 6

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' am' | AM, one, in, found, Me, part, something, digital, also, not | AMI, AM, IAM, /is, CIM, elum, AMS, IB, Is, IA |
| -1 | ' a' | **computer**, digital, machines, device, electronic, technology, screen, A, type, symbol | device, cybersecurity, **computers**, software, technology, technological, digital, A, component, /an |
| +0 | ' keyboard' | **keyboard**, 键盘, клави, **computer**, 鍵盤, .Keyboard, keypad, laptop, KB, and | **keyboard**, 键盘, клави, 鍵盤, .Keyboard, teclado, MIDI, **computer**, laptop, phím |
| +1 | '.' | the, but, How, what, which, answer, used, that, is, This | Which, Explanation, indeed, aurus, what, 解释, explain, 现在, Now, STEM |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' am' | a, an, the, invisible, **computer**, cat, spider, angel, human, snow | amphib, ubiquitous, angel, resilient, adorable, Scop, indispensable, clickable, invaluable, essential |
| -1 | ' a' | **keyboard**, **computer**, cat, screen, mouse, person, ghost, telephone, pencil, phone | device, performer, programmer, gadget, **computer**, laptop, communicator, musician, staple, **keyboard** |
| +0 | ' keyboard' | **keyboard**, **computer**, typ, laptop, printer, **typing**, device, desktop, word, monitor | **keyboard**, 键盘, клави, peripherals, typed, **typing**, PC, **Computer**, 敲击, 按键 |
| +1 | '.' | a, chess, bear, mouse, robot, car, microphone, **computer**, boat, game | 嗅觉, Mediterranean, solved, 谜, orig, 仿生, Boris, Viktor, Olga, 成龙 |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' am' | a, the, an, being, not, in, **computer**, human, one, game | AM, found, digital, the, made, part, essential, also, not, angel |
| -1 | ' a' | **computer**, device, **keyboard**, machine, person, digital, screen, _key_, fish, phone | device, **computer**, digital, screen, machine, tool, symbol, software, electronic, thing |
| +0 | ' keyboard' | **keyboard**, **computer**, 键盘, typ, **typing**, keypad, laptop, desk, _key_, device | **keyboard**, 键盘, клави, **computer**, 鍵盤, keypad, **typing**, .Keyboard, typ, laptop |
| +1 | '.' | the, puzzle, **computer**, a, What, answer, machine, game, I, **keyboard** | the, How, What, Explanation, Answer, manufactured, that, This, Why, But |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' am' | a, the, an, being, not, in, **computer**, human, one, game | /am, AM, 仿生, AMI, 如玉, Amelia, Isis, ubiquitous, essential, also |
| -1 | ' a' | **computer**, device, **keyboard**, machine, person, digital, screen, _key_, fish, phone | device, **computer**, tool, symbol, synonym, software, laptop, programmer, processor, electronic |
| +0 | ' keyboard' | **keyboard**, **computer**, 键盘, typ, **typing**, keypad, laptop, desk, _key_, device | **keyboard**, 键盘, клави, 鍵盤, .Keyboard, teclado, **computer**, keypad, **typing**, laptop |
| +1 | '.' | the, puzzle, **computer**, a, What, answer, machine, game, I, **keyboard** | confirmed, Explanation, Confirmation, What, 解释, 的解释, 确认, 仿生, oggles, transformative |

## c09_sport_weather (surprise); T = ' thunder' at 36

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | the, suddenly, ball, stop, one, two, goal, penalty, there, فى | 中止, 理由是, ICT, 中毒, VAR, there, initialise, initialised, colour, analysed |
| -1 | ' a' | player, ball, shot, rule, goal, penalty, game, violation, score, white | violation, ustria, =A, +A, _colour, Behaviour, فى, серьё, behavioural, muß |
| +0 | ' thunder' | **thunder**, **lightning**, **storm**, 雷电, 雷鸣, roar, **rain**, quake, 雷神, 雷霆 | **thunder**, **lightning**, 雷电, 雷鸣, **storms**, 雷神, 雷霆, 雷, ous, quake |
| +1 | 'storm' | **storm**, **thunder**, **lightning**, **rain**, weather, meteor, rainfall, 暴雨, 降雨, /weather | **storm**, **rain**, rainfall, meteor, **thunder**, 降雨, 暴雨, weather, torrent, /weather |
| +2 | ' had' | **storms**, **rain**, HAD, weather, **thunder**, water, cloud, /weather, rainfall, caused | /weather, **storms**, **rains**, HAD, rainfall, 降雨, weather, 灾害, 地质灾害, -cloud |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | soccer, football, stop, game, a, cricket, foul, referee, sports, tennis | foul, sabotage, 中止, emergency, arrest, arbitration, flood, violence, penalty, danger |
| -1 | ' a' | football, soccer, foul, penalty, ball, goal, score, referee, game, injury | violation, dispute, bomb, accident, disturbance, injury, foul, hoax, mistake, misunderstanding |
| +0 | ' thunder' | **thunder**, **storm**, **lightning**, strike, tornado, football, soccer, ball, _stadium_, baseball | **thunder**, 雷鸣, 雷雨, **storm**, 雷, roar, 雷神, 雷电, shock, transformer |
| +1 | 'storm' | **rain**, **thunder**, **storm**, weather, **lightning**, struck, stopped, started, hurricane, dropped | **storm**, stormed, **thunder**, 暴雨, torrent, 雷雨, **RAIN**, approached, **lightning**, 暴风雨 |
| +2 | ' had' | stopped, **storm**, weather, been, **rain**, arrived, **thunder**, struck, started, dropped | caused, stormed, **storm**, arisen, been, 停课, destroyed, intervened, erupted, Occurred |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | stop, game, foul, the, soccer, football, a, goal, penalty, stopped | halt, 中止, stop, foul, flag, halted, stopped, stopping, emergency, war |
| -1 | ' a' | foul, football, penalty, soccer, ball, player, shot, game, referee, score | player, collision, spectator, referee, accident, violation, rule, shot, injury, foul |
| +0 | ' thunder' | **thunder**, **lightning**, **storm**, **rain**, roar, shock, hammer, fireworks, earthquake, 雷神 | **thunder**, **lightning**, 雷电, **storm**, 雷鸣, 雷神, roar, quake, 雷霆, 雷雨 |
| +1 | 'storm' | **storm**, **rain**, **thunder**, **lightning**, weather, meteor, tornado, raining, hurricane, rainfall | **storm**, **thunder**, **lightning**, **rain**, 暴雨, meteor, weather, torrent, hurricane, /weather |
| +2 | ' had' | **storm**, **rain**, stopped, weather, **thunder**, arrived, been, caught, **lightning**, caused | **storms**, **rain**, weather, caused, been, **thunder**, /weather, arrived, **lightning**, evacuated |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | stop, game, foul, the, soccer, football, a, goal, penalty, stopped | 中止, foul, 废止, halt, 停, Stop, 停了, 理由是, arrest, VAR |
| -1 | ' a' | foul, football, penalty, soccer, ball, player, shot, game, referee, score | collision, dispute, violation, mistake, misunderstanding, disturbance, rule, injury, spectator, behavioural |
| +0 | ' thunder' | **thunder**, **lightning**, **storm**, **rain**, roar, shock, hammer, fireworks, earthquake, 雷神 | **thunder**, 雷电, **lightning**, **storm**, 雷鸣, 雷雨, 雷神, 雷, 雷霆, roar |
| +1 | 'storm' | **storm**, **rain**, **thunder**, **lightning**, weather, meteor, tornado, raining, hurricane, rainfall | **storm**, 暴雨, 雷雨, **thunder**, meteor, **rain**, 暴风雨, torrent, weather, 雷电 |
| +2 | ' had' | **storm**, **rain**, stopped, weather, **thunder**, arrived, been, caught, **lightning**, caused | **storms**, /weather, BEEN, arisen, vanished, weather, **rains**, evacuated, 灾害, caused |

## c10_biography (inferable); T = ' rel' at 52, E = ' Ul' at 2

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' on' | **Einstein**, physicists, _physics_, 爱因斯坦, scientific, Nobel, quantum, 物理学, scientists, relativ | **Einstein**, physicists, 物理学, _physics_, 爱因斯坦, 粒子, particle, IONS, 量子, Nobel |
| -1 | ' special' | special, relativ, **Einstein**, 爱因斯坦, _physics_, SR, especial, science, physicist, SP | 特种, relativ, special, -special, especial, **Einstein**, cosmic, _physics_, 宇宙, 爱因斯坦 |
| +0 | ' rel' | relativ, _physics_, **Einstein**, 爱因斯坦, theory, physicists, science, Rel, ativity, RL | relativ, ativity, RL, RV, **Einstein**, REL, _physics_, Tesla, (RE, 芮 |
| +1 | 'ativity' | _physics_, in, **Einstein**, physicists, and, by, for, science, later, at | _physics_, **Einstein**, and, which, concepts, -based, physicist, based, 2, in |
| +2 | '.' | **Einstein**, Nobel, physicists, scientists, _Physics_, famous, 爱因斯坦, 物理学, **Albert**, (TM | _physics_, physicists, Nobel, These, 爱因斯坦, NASA, 科学家, This, Although, 物理学 |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' on' | _physics_, quantum, light, **Einstein**, theory, the, atomic, photons, **Albert**, rel | particles, photons, electrons, atoms, quantum, relativ, Theory, rel, spheres, collisions |
| -1 | ' special' | _physics_, **Einstein**, theory, rel, theories, relativ, light, special, speed, science | relativ, rel, velocities, photons, forces, Theory, phenomena, particles, special, subsets |
| +0 | ' rel' | _physics_, **Einstein**, rel, theory, **Albert**, relativ, light, speed, physicist, science | relativ, rel, Theory, velocity, acceleration, particles, photons, _physics_, concepts, inertia |
| +1 | 'ativity' | **Einstein**, _physics_, **Albert**, Paul, Isaac, physicist, theory, Carl, Max, George | relativ, Quantum, theories, Theory, Rel, Contributors, photons, isot, Particle, Concepts |
| +2 | '.' | **Einstein**, **Albert**, Paul, physicist, Isaac, _physics_, He, Sch, Newton, John | Isaac, **Einstein**, physicist, Newton, Wheeler, _physics_, Bohr, Maxwell, 物理学, rel |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' on' | quantum, _physics_, **Einstein**, theory, physicists, atomic, particle, relativ, the, science | _physics_, **Einstein**, particles, physicists, quantum, photons, theories, theory, relativ, 爱因斯坦 |
| -1 | ' special' | _physics_, **Einstein**, relativ, theory, special, theories, science, acceleration, physicist, rel | relativ, special, theories, .special, **Einstein**, _physics_, SR, theory, especial, -special |
| +0 | ' rel' | relativ, **Einstein**, _physics_, theory, science, rel, speed, Lore, physicist, velocity | relativ, ativity, rel, **Einstein**, theory, _physics_, velocity, (rel, 爱因斯坦, physicists |
| +1 | 'ativity' | **Einstein**, _physics_, physicist, theory, Nobel, the, **Albert**, science, and, scientist | **Einstein**, _physics_, physicists, theories, Nobel, quantum, relativ, and, scientists, science |
| +2 | '.' | physicist, **Einstein**, _physics_, Nobel, Newton, **Albert**, scientist, Paul, astronom, astronomy | physicists, **Einstein**, _physics_, Nobel, 物理学, 爱因斯坦, Newton, Quantum, **Albert**, relativ |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' on' | quantum, _physics_, **Einstein**, theory, physicists, atomic, particle, relativ, the, science | particles, atoms, _physics_, photons, **Einstein**, quantum, physicists, 粒子, electrons, theories |
| -1 | ' special' | _physics_, **Einstein**, relativ, theory, special, theories, science, acceleration, physicist, rel | relativ, 特种, special, -special, .special, SR, especiales, especial, pecial, **Einstein** |
| +0 | ' rel' | relativ, **Einstein**, _physics_, theory, science, rel, speed, Lore, physicist, velocity | relativ, ativity, velocity, REL, _physics_, (rel, **Einstein**, SR, relational, acceleration |
| +1 | 'ativity' | **Einstein**, _physics_, physicist, theory, Nobel, the, **Albert**, science, and, scientist | _physics_, **Einstein**, physicists, concepts, relativ, theories, continuum, conceptual, calculus, quantum |
| +2 | '.' | physicist, **Einstein**, _physics_, Nobel, Newton, **Albert**, scientist, Paul, astronom, astronomy | physicists, _physics_, 物理学, **Einstein**, Newton, 院士, Nobel, 爱因斯坦, **Albert**, 狭 |

## c11_email_turn (inferable); T = ' close' at 40, E = ' Unfortunately' at 28

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' office' | office, -office, staff, room, 办公, headquarters, 办公室, of, employees, business | office, -office, 办公, 办公楼, .office, headquarters, 办公室, occupied, desk, buildings |
| -1 | ' will' | office, staff, employees, business, announced, will, company, W, **closure**, **closing** | WL, WILL, 威尔, Willis, **closure**, **closes**, 被关闭, 副厅长, ska, til |
| +0 | ' close' | **closure**, shut, **closing**, office, during, shutdown, Closed, 关闭, opening, at | **closure**, 关门, 紧闭, 关闭, closed, **closes**, **closing**, shutdown, reopening, reopened |
| +1 | ' next' | next, week, month, tomorrow, season, weekend, Nex, NXT, soon, upcoming | -next, next, nex, NX, (next, NXT, week, .next, ,next, ネク |
| +2 | ' month' | months, monthly, weeks, in, for, /month, year, -month, April, Moon | month, /month, (month, .month, -month, monthly, lunar, moon, 每个月, /year |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' office' | office, closed, work, business, **closing**, staff, management, manager, company, headquarters | offices, occupied, burned, closed, relocated, collapsed, disappeared, disb, moved, Workspace |
| -1 | ' will' | work, office, cancel, leave, **closing**, be, break, open, business, closed | relocate, evacuate, dissolve, reopen, disappear, cancel, closed, withdraw, relocated, retire |
| +0 | ' close' | **closing**, business, closed, **closure**, office, holidays, work, shut, working, down | closed, **closures**, temporarily, 封闭, 闭, 閉, shut, 闭门, permanently, 关闭 |
| +1 | ' next' | weekend, week, day, month, Monday, vacation, school, year, time, tomorrow | weekday, weekends, month, week, day, Tuesday, tomorrow, year, September, offseason |
| +2 | ' month' | vacation, office, **closing**, **closure**, retirement, holiday, appointment, budget, business, announcement | relocate, /month, 新月, relocated, -month, months, deportation, Vacation, eviction, impending |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' office' | office, staff, headquarters, business, work, company, employees, management, desk, workplace | office, -office, 办公, 办公室, staff, headquarters, occupied, desks, 办公楼, employees |
| -1 | ' will' | office, work, be, staff, employees, business, closed, open, budget, company | be, office, staff, employees, relocate, closed, temporarily, depart, announced, cancel |
| +0 | ' close' | **closing**, closed, **closure**, office, shut, business, shutdown, holiday, open, staff | closed, shut, **closing**, **closure**, **closes**, 关闭, temporarily, during, shutdown, 閉 |
| +1 | ' next' | next, day, week, tomorrow, month, weekend, Tuesday, time, Christmas, schedule | week, next, tomorrow, month, weekend, Tuesday, Wednesday, Friday, Nex, soon |
| +2 | ' month' | month, monthly, January, April, to, holiday, calendar, office, after, season | months, monthly, /month, -month, January, April, (month, February, June, October |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ' office' | office, staff, headquarters, business, work, company, employees, management, desk, workplace | office, -office, 办公, occupied, 办公室, 办公楼, 辦公, headquarters, Workspace, .Office |
| -1 | ' will' | office, work, be, staff, employees, business, closed, open, budget, company | evacuate, relocate, withdraw, disappear, retire, temporarily, 裁员, evac, closed, 关闭 |
| +0 | ' close' | **closing**, closed, **closure**, office, shut, business, shutdown, holiday, open, staff | closed, **closures**, 关门, 关闭, 紧闭, **closes**, **closing**, 閉, shut, 封闭 |
| +1 | ' next' | next, day, week, tomorrow, month, weekend, Tuesday, time, Christmas, schedule | -next, next, nex, tomorrow, (next, week, NX, -week, 星期, .next |
| +2 | ' month' | month, monthly, January, April, to, holiday, calendar, office, after, season | /month, month, (month, .month, -month, monthly, October, January, lunar, 每个月 |

## c12_travel_animal (surprise); T = ' elephant' at 43

### arm 1 J++

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | camera, animal, deer, look, Lion, colour, sighting, bird, wildlife, **elephant** | zsche, unmistak, Zel, Z, Look, initialise, analysed, programme, فى, authorised |
| -1 | ' an' | animals, bird, forest, deer, **elephant**, AN, trees, hunters, 野生动物, wildlife | ae, animal, leopard, AN, alous, EAN, avian, erial, sighting, **elephant** |
| +0 | ' elephant' | **elephant**, 大象, ช้าง, safari, ele, animals, (ele, ivory, leopard, Africa | **elephant**, 大象, (ele, ele, ช้าง, 象牙, chimpan, Ivory, 犀牛, 象 |
| +1 | ' with' | animals, **elephant**, deer, cattle, wildlife, buffalo, herd, sighting, grazing, wagon | animal, 饲养, 畜, 母猪, 动物, 哺乳期, 万辆, tus, wi, ness |
| +2 | ' her' | her, herself, she, baby, herd, 和她的, maternity, mother, daughter, maternal | 和她的, herself, her, maternity, maternal, 她们的, 母女, matern, she, 她们 |

### arm 2 A-lens

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | a, an, wildlife, **elephant**, the, safari, ge, something, discovery, treasure | something, hello, UFO, lion, anomaly, Jesus, identification, spotting, ostr, Look |
| -1 | ' an' | **elephant**, ant, animal, bear, deer, eagle, leopard, wildlife, safari, volcano | anomaly, **elephant**, animal, leopard, orang, ante, insect, eagle, unicorn, predator |
| +0 | ' elephant' | **elephant**, safari, Africa, gir, family, jungle, rh, Ele, cam, z | 象, 大象, **elephant**, Ele, appeared, 象牙, 母子, approached, 犀牛, Gir |
| +1 | ' with' | **elephant**, a, the, an, zoo, fur, safari, lion, Africa, bears | horns, claws, **elephants**, tus, offspring, calves, 大象, 母子, babies, children |
| +2 | ' her' | mother, children, family, **elephants**, baby, herd, h, mam, her, bear | babies, daughters, maternal, mothers, baby, mommy, 母女, 幼, infants, 母子 |

### arm 3 J++ + A (A centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | bird, a, something, the, an, wildlife, safari, animal, **elephant**, lion | something, bird, sighting, animal, lion, look, signal, wildlife, deer, **elephant** |
| -1 | ' an' | **elephant**, animal, wildlife, bird, deer, eagle, safari, sighting, leopard, forest | eagle, animal, bird, **elephant**, deer, sighting, leopard, insect, squirrel, African |
| +0 | ' elephant' | **elephant**, safari, jungle, 大象, Ele, Africa, wildlife, herd, animals, forest | **elephant**, ele, 大象, (ele, 象, ivory, ช้าง, safari, herd, African |
| +1 | ' with' | **elephant**, deer, herd, animals, buffalo, wildlife, horses, a, hunting, cub | **elephant**, animal, herd, horns, buffalo, sighting, her, horses, baby, tus |
| +2 | ' her' | her, daughter, herd, baby, herself, mother, she, pregnant, children, child | daughters, mother, baby, herself, her, maternal, pregnant, babies, maternity, child |

### arm 4 J++ + A (both centred)

| pos | token | raw | centred a=1 |
|---|---|---|---|
| -2 | ':' | bird, a, something, the, an, wildlife, safari, animal, **elephant**, lion | something, zsche, lion, 识别, unmistak, 辨认, sighting, animal, Look, colour |
| -1 | ' an' | **elephant**, animal, wildlife, bird, deer, eagle, safari, sighting, leopard, forest | animal, eagle, leopard, bird, **elephant**, egret, sighting, predator, squirrel, 非洲 |
| +0 | ' elephant' | **elephant**, safari, jungle, 大象, Ele, Africa, wildlife, herd, animals, forest | **elephant**, 象, 大象, (ele, ele, 象牙, ช้าง, 犀牛, mam, ivory |
| +1 | ' with' | **elephant**, deer, herd, animals, buffalo, wildlife, horses, a, hunting, cub | claws, horns, dung, animal, 饲养, **elephant**, 母猪, maternal, 母子, offspring |
| +2 | ' her' | her, daughter, herd, baby, herself, mother, she, pregnant, children, child | herself, daughters, 母女, maternity, maternal, baby, matern, mother, babies, pregnant |
