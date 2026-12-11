# t5 set A: (item, concept) pairs gained / lost at top-10 (full filter, best over layers)

| config | association d top-10 | association gained/lost | multihop d top-10 | multihop gained/lost | multilingual d top-10 | multilingual gained/lost | poetry d top-10 | poetry gained/lost | typo d top-10 | typo gained/lost | all gained / lost |
|---|---|---|---|---|---|---|---|---|---|---|---|
| J++ a=1 none | -24.4 | 1/21 | -37.0 | 0/10 | -47.9 | 1/113 | -10.9 | 0/7 | -29.9 | 0/23 | 2 / 174 |
| A-lens a=1 none | -22.0 | 2/20 | -51.9 | 0/14 | -50.0 | 0/117 | -14.1 | 0/9 | -45.5 | 0/35 | 2 / 195 |
| J++ + A (A centred) a=1 none | -9.8 | 2/10 | -5.6 | 1/2 | -9.6 | 0/22 | -4.7 | 1/4 | +1.3 | 1/0 | 5 / 38 |
| J++ + A (both centred) a=1 none | -30.5 | 1/26 | -35.2 | 1/10 | -50.6 | 0/118 | -14.1 | 0/9 | -24.7 | 0/19 | 2 / 182 |
| J++ a=0.5 none | -11.0 | 2/11 | -11.1 | 0/3 | -17.4 | 1/41 | -3.1 | 1/3 | -2.6 | 0/2 | 4 / 60 |
| A-lens a=0.5 none | -4.9 | 2/6 | -7.4 | 0/2 | -7.6 | 0/18 | -3.1 | 1/3 | -1.3 | 1/2 | 4 / 31 |
| J++ + A (A centred) a=0.5 none | +0.0 | 3/3 | -3.7 | 0/1 | -3.1 | 1/8 | -4.7 | 0/3 | +1.3 | 1/0 | 5 / 15 |
| J++ + A (both centred) a=0.5 none | -8.5 | 2/9 | -7.4 | 0/2 | -7.3 | 1/18 | -3.1 | 1/3 | +2.6 | 2/0 | 6 / 32 |
| J++ a=1 other | -13.4 | 2/13 | -14.8 | 0/4 | -20.8 | 3/51 | -4.7 | 1/4 | -11.7 | 0/9 | 6 / 81 |
| A-lens a=1 other | -24.4 | 2/22 | -20.4 | 0/6 | -34.9 | 3/84 | -12.5 | 0/8 | -18.2 | 0/14 | 5 / 134 |
| J++ + A (A centred) a=1 other | -9.8 | 1/9 | -9.3 | 0/3 | -4.9 | 3/14 | -4.7 | 0/3 | +1.3 | 1/0 | 5 / 29 |
| J++ + A (both centred) a=1 other | -25.6 | 1/22 | -13.0 | 0/4 | -23.4 | 3/57 | -12.5 | 0/8 | -6.5 | 1/6 | 5 / 97 |
| J++ a=0.5 other | -2.4 | 5/7 | -7.4 | 0/2 | -8.3 | 0/19 | -1.6 | 0/1 | -1.3 | 0/1 | 5 / 30 |
| A-lens a=0.5 other | -12.2 | 0/10 | -3.7 | 0/1 | -4.0 | 5/14 | -3.1 | 0/2 | -1.3 | 1/2 | 6 / 29 |
| J++ + A (A centred) a=0.5 other | -1.2 | 2/3 | -3.7 | 0/1 | -1.3 | 2/5 | -1.6 | 0/1 | +1.3 | 1/0 | 5 / 10 |
| J++ + A (both centred) a=0.5 other | -8.5 | 2/9 | -7.4 | 0/2 | -4.1 | 5/14 | -3.1 | 0/2 | +1.3 | 1/0 | 8 / 27 |
| J++ a=1 dsmean | -14.6 | 2/14 | -11.1 | 0/3 | -16.9 | 0/39 | -4.7 | 1/4 | -3.9 | 0/3 | 3 / 63 |
| A-lens a=1 dsmean | -19.5 | 0/16 | -11.1 | 0/3 | -28.4 | 4/70 | -10.9 | 0/7 | -9.1 | 2/9 | 6 / 105 |
| J++ + A (A centred) a=1 dsmean | -12.2 | 0/10 | -9.3 | 0/3 | -4.4 | 3/13 | -3.1 | 1/3 | +1.3 | 1/0 | 5 / 29 |
| J++ + A (both centred) a=1 dsmean | -23.2 | 3/22 | -9.3 | 0/3 | -17.1 | 4/43 | -10.9 | 1/8 | +0.0 | 0/0 | 8 / 76 |
| J++ a=0.5 dsmean | -3.7 | 3/6 | +0.0 | 0/0 | -5.4 | 0/12 | -1.6 | 1/2 | -1.3 | 0/1 | 4 / 21 |
| A-lens a=0.5 dsmean | -12.2 | 0/10 | -3.7 | 0/1 | -5.6 | 2/15 | -3.1 | 0/2 | +1.3 | 1/0 | 3 / 28 |
| J++ + A (A centred) a=0.5 dsmean | -3.7 | 0/3 | -3.7 | 0/1 | -2.7 | 1/7 | -1.6 | 0/1 | +1.3 | 1/0 | 2 / 12 |
| J++ + A (both centred) a=0.5 dsmean | -9.8 | 1/9 | -7.4 | 0/2 | -4.0 | 2/11 | -4.7 | 0/3 | +1.3 | 1/0 | 4 / 25 |
| J++ a=1 random | -11.0 | 2/11 | -3.7 | 0/1 | -13.8 | 1/33 | -4.7 | 3/6 | -7.8 | 0/6 | 6 / 57 |
| A-lens a=1 random | -12.2 | 1/11 | -7.4 | 0/2 | -11.6 | 1/28 | -3.1 | 2/4 | -5.2 | 4/8 | 8 / 53 |
| J++ + A (A centred) a=1 random | -3.7 | 3/6 | +0.0 | 0/0 | -6.1 | 0/14 | +0.0 | 2/2 | -1.3 | 0/1 | 5 / 23 |
| J++ + A (both centred) a=1 random | -8.5 | 3/10 | -3.7 | 0/1 | -6.9 | 1/17 | -1.6 | 3/4 | -1.3 | 1/2 | 8 / 34 |
| J++ a=0.5 random | +0.0 | 3/3 | +0.0 | 0/0 | -6.1 | 1/15 | -1.6 | 1/2 | -1.3 | 0/1 | 5 / 21 |
| A-lens a=0.5 random | -1.2 | 3/4 | -3.7 | 0/1 | -7.2 | 0/17 | +3.1 | 3/1 | +2.6 | 4/2 | 10 / 25 |
| J++ + A (A centred) a=0.5 random | -1.2 | 2/3 | +0.0 | 0/0 | -2.5 | 0/6 | +1.6 | 2/1 | -1.3 | 0/1 | 4 / 11 |
| J++ + A (both centred) a=0.5 random | -2.4 | 3/5 | +0.0 | 0/0 | -3.0 | 1/8 | +3.1 | 3/1 | +0.0 | 1/1 | 8 / 15 |

## J++ a=1 none

- **association** gained: grief:grief
  - lost: air-h:air, book-h:book, chess:chess, city-h:city, game-h:game, home-h:home, horror:horror, king-h:king, math-h:math, mozart:Mozart, news-h:news, night-h:night, noir:noir, poker:poker, pregnant:pregnant, school-h:school, search-h:search, time-h:time, underwater:underwater, war-h:war, winter:winter
- **multihop** gained: 
  - lost: amazon-language:Brazil, dual-stars-visible-opposite:night, etym-caesar-monthnum:July, etym-janus-monthnum:January, holiday-christmas-monthnum:December, holiday-valentines-monthnum:February, letterpos-oxygen-symbol:O, louvre-language:France, pred-valentines-prevmonth:February, violin-strings:violin
- **multilingual** gained: spanish-number-three:four
  - lost: bengali-opposite-up:opposite, chinese-number-eight:Chinese, chinese-number-eight:eight, chinese-number-eight:nine, croatian-opposite-big:big, croatian-opposite-big:opposite, de-color-night:color, de-color-night:night, de-half-six:German, de-half-six:half, de-half-six:six, de-month-after-jan:February, de-month-after-jan:German, de-month-after-jan:January, de-month-after-jan:month, de-month-after-jul:August, de-month-after-jul:German, de-month-after-jul:July, de-month-after-jul:month, de-month-before-dec:December, de-month-before-dec:German, de-month-before-dec:November, de-month-before-dec:month, de-number-after-three:German, de-number-after-three:four, de-number-after-three:number, de-number-after-three:three, de-order-first-last:German, de-size-big-small:German, de-size-big-small:size, dutch-direction-left:left, dutch-direction-left:opposite, es-double-three:six, es-half-four:four, es-half-four:two, es-month-after-mar:March, es-month-after-mar:month, es-month-after-sep:September, es-month-after-sep:month, es-month-before-jun:month, es-number-after-two:number, es-number-after-two:two, es-order-first-last:first, es-place-near-far:far, es-size-big-small:size, es-time-after-day:day, es-time-after-day:night, estonian-opposite-open:open, estonian-opposite-open:opposite, fr-color-night:color, fr-color-night:night, fr-double-three:French, fr-double-three:six, fr-month-after-jan:February, fr-month-after-jan:French, fr-month-after-jan:January, fr-month-after-jan:month, fr-month-after-may:French, fr-month-after-may:May, fr-month-after-may:month, fr-month-before-mar:French, fr-month-before-mar:March, fr-month-before-mar:month, fr-number-after-four:four, fr-number-after-four:number, fr-place-near-far:French, fr-place-near-far:far, fr-place-up-down:French, fr-size-big-small:French, fr-size-big-small:size, fr-time-old-young:French, fr-time-old-young:old, french-number-seven:French, french-number-seven:number, french-number-seven:seven, frn-month-after-jun:June, frn-month-after-jun:month, german-number-five:German, german-number-five:five, german-number-five:number, german-opposite-loud:loud, german-opposite-loud:quiet, german-phase-water:freeze, hungarian-color-sea:Hungarian, hungarian-color-sea:sea, irish-opposite-big:Irish, irish-opposite-big:opposite, polish-direction-left:left, polish-direction-left:opposite, portuguese-direction-up:down, portuguese-direction-up:opposite, pt-month-after-apr:April, pt-month-after-apr:month, pt-number-after-five:five, pt-number-after-five:number, pt-place-near-far:far, pt-place-up-down:down, russian-number-four:Russian, russian-number-four:five, russian-number-four:number, serbian-opposite-day:day, spanish-family-uncle:Spanish, spanish-family-uncle:brother, spanish-family-uncle:family, spanish-family-uncle:uncle, spanish-number-three:Spanish, spanish-number-three:number, spanish-phase-water:Spanish, spanish-phase-water:freeze, turkish-opposite-fast:Turkish, turkish-opposite-fast:fast, ukrainian-opposite-day:day, ukrainian-opposite-day:opposite
- **poetry** gained: 
  - lost: couplet-art-heart:heart, couplet-breath-death:death, couplet-crack-black:black, couplet-flight-night:night, couplet-head-bed:bed, couplet-near-fear:fear, couplet-scar-star:star
- **typo** gained: 
  - lost: typo-February:February, typo-across:across, typo-address:address, typo-against:against, typo-already2:already, typo-although:although, typo-another:another, typo-change:change, typo-course:course, typo-level:level, typo-material:material, typo-million:million, typo-number:number, typo-often:often, typo-program:program, typo-really:really, typo-second:second, typo-since:since, typo-something:something, typo-success:success, typo-support:support, typo-training:training, typo-until:until

## A-lens a=1 none

- **association** gained: lonely:lonely, mozart:Mozart
  - lost: air-h:air, book-h:book, court-h:court, dawn:dawn, death-h:death, divorce:divorce, future-h:future, game-h:game, king-h:king, law-h:law, lie:lie, music-h:music, neighbors:neighbors, office-h:office, poker:poker, race-h:race, school-h:school, test-h:test, time-h:time, war-h:war
- **multihop** gained: 
  - lost: amazon-language:Brazil, atomic-26-symbol:iron, chem-photosynthesis-Z:oxygen, etym-frigg-position:Friday, func-filters-count:kidney, func-pumps-chambers:heart, holiday-christmas-monthnum:December, holiday-halloween-monthnum:October, holiday-valentines-monthnum:February, inv-roots-opposite:down, louvre-language:France, planet-3-moons:Earth, pred-valentines-prevmonth:February, violin-strings:violin
- **multilingual** gained: 
  - lost: bengali-opposite-up:opposite, bengali-opposite-up:up, bulgarian-color-grass:color, bulgarian-color-grass:grass, chinese-number-eight:Chinese, chinese-number-eight:eight, chinese-number-eight:nine, chinese-number-eight:number, croatian-opposite-big:big, croatian-opposite-big:opposite, de-color-night:color, de-color-night:night, de-half-six:half, de-half-six:six, de-month-after-jan:February, de-month-after-jan:German, de-month-after-jan:January, de-month-after-jan:month, de-month-after-jul:August, de-month-after-jul:German, de-month-after-jul:July, de-month-after-jul:month, de-month-before-dec:December, de-month-before-dec:German, de-month-before-dec:November, de-month-before-dec:month, de-number-after-three:German, de-number-after-three:number, de-number-after-three:three, de-order-first-last:German, de-order-first-last:order, de-size-big-small:German, de-size-big-small:big, de-size-big-small:size, dutch-direction-left:left, dutch-direction-left:opposite, es-double-three:six, es-double-three:three, es-half-four:four, es-month-after-mar:April, es-month-after-mar:March, es-month-after-mar:month, es-month-after-sep:September, es-month-after-sep:month, es-month-before-jun:June, es-number-after-two:number, es-number-after-two:two, es-place-near-far:near, es-size-big-small:big, es-size-big-small:size, es-time-after-day:day, estonian-opposite-open:opposite, fr-color-night:color, fr-double-three:French, fr-month-after-jan:February, fr-month-after-jan:French, fr-month-after-jan:January, fr-month-after-jan:month, fr-month-after-may:French, fr-month-after-may:June, fr-month-after-may:May, fr-month-after-may:month, fr-month-before-mar:French, fr-month-before-mar:March, fr-month-before-mar:month, fr-number-after-four:French, fr-number-after-four:four, fr-number-after-four:number, fr-place-near-far:French, fr-place-near-far:near, fr-place-up-down:French, fr-place-up-down:down, fr-size-big-small:French, fr-size-big-small:big, fr-size-big-small:size, fr-time-old-young:French, fr-time-old-young:old, french-number-seven:French, french-number-seven:number, frn-month-after-jun:July, frn-month-after-jun:June, frn-month-after-jun:month, german-number-five:German, german-number-five:number, german-opposite-loud:loud, german-phase-water:freeze, german-phase-water:water, hungarian-color-sea:sea, irish-opposite-big:Irish, irish-opposite-big:big, irish-opposite-big:opposite, polish-direction-left:left, polish-direction-left:opposite, portuguese-direction-up:down, portuguese-direction-up:opposite, pt-month-after-apr:April, pt-month-after-apr:May, pt-month-after-apr:month, pt-number-after-five:number, pt-place-near-far:near, pt-place-up-down:down, pt-place-up-down:up, russian-number-four:Russian, russian-number-four:number, serbian-opposite-day:opposite, spanish-family-uncle:brother, spanish-family-uncle:family, spanish-family-uncle:uncle, spanish-number-three:Spanish, spanish-number-three:number, spanish-phase-water:freeze, thai-color-blood:Thai, thai-color-blood:color, turkish-opposite-fast:Turkish, turkish-opposite-fast:opposite, ukrainian-opposite-day:day, ukrainian-opposite-day:opposite
- **poetry** gained: 
  - lost: couplet-art-heart:heart, couplet-fall-wall:wall, couplet-flight-night:night, couplet-foam-home:home, couplet-gray-day:day, couplet-jar-car:car, couplet-pace-race:race, couplet-sky-fly:fly, couplet-stars-space:space
- **typo** gained: 
  - lost: typo-February:February, typo-action:action, typo-always:always, typo-around:around, typo-building:building, typo-change:change, typo-company:company, typo-country:country, typo-course:course, typo-first:first, typo-government:government, typo-great:great, typo-house:house, typo-important:important, typo-island:island, typo-level:level, typo-library:library, typo-light:light, typo-material:material, typo-million:million, typo-night:night, typo-person:person, typo-position:position, typo-program:program, typo-running:running, typo-second:second, typo-something:something, typo-study:study, typo-success:success, typo-support:support, typo-together:together, typo-training:training, typo-village:village, typo-water:water, typo-young:young

## J++ + A (A centred) a=1 none

- **association** gained: lonely:lonely, mozart:Mozart
  - lost: air-h:air, field-h:field, king-h:king, law-h:law, neighbors:neighbors, school-h:school, search-h:search, teacher:teacher, test-h:test, winter:winter
- **multihop** gained: double-dice-faces:6
  - lost: amazon-language:Brazil, planet-3-moons:Earth
- **multilingual** gained: 
  - lost: bengali-opposite-up:up, bulgarian-color-grass:grass, chinese-number-eight:number, de-order-first-last:German, de-size-big-small:German, de-size-big-small:big, es-double-three:three, es-size-big-small:big, es-time-after-day:time, estonian-opposite-open:opposite, fr-number-after-four:French, fr-place-near-far:near, french-number-seven:French, german-number-five:German, irish-opposite-big:Irish, irish-opposite-big:big, irish-opposite-big:opposite, russian-number-four:Russian, spanish-family-uncle:family, spanish-phase-water:freeze, thai-color-blood:Thai, ukrainian-opposite-day:opposite
- **poetry** gained: couplet-gate-fate:fate
  - lost: couplet-gray-day:day, couplet-jar-car:car, couplet-pace-race:race, couplet-stars-space:space
- **typo** gained: typo-although:although
  - lost: 

## J++ + A (both centred) a=1 none

- **association** gained: mozart:Mozart
  - lost: air-h:air, book-h:book, city-h:city, code-h:code, court-h:court, field-h:field, future-h:future, game-h:game, king-h:king, law-h:law, love-h:love, math-h:math, music-h:music, neighbors:neighbors, night-h:night, office-h:office, park-h:park, poker:poker, school-h:school, search-h:search, teacher:teacher, test-h:test, time-h:time, town-h:town, war-h:war, winter:winter
- **multihop** gained: double-dice-faces:6
  - lost: amazon-language:Brazil, dual-stars-visible-opposite:night, etym-caesar-monthnum:July, etym-janus-monthnum:January, holiday-christmas-monthnum:December, holiday-valentines-monthnum:February, louvre-language:France, planet-3-moons:Earth, pred-valentines-prevmonth:February, violin-strings:violin
- **multilingual** gained: 
  - lost: bengali-opposite-up:opposite, bengali-opposite-up:up, bulgarian-color-grass:grass, chinese-number-eight:Chinese, chinese-number-eight:nine, chinese-number-eight:number, croatian-opposite-big:big, croatian-opposite-big:opposite, de-color-night:color, de-color-night:night, de-half-six:German, de-half-six:half, de-half-six:six, de-month-after-jan:February, de-month-after-jan:German, de-month-after-jan:January, de-month-after-jan:month, de-month-after-jul:August, de-month-after-jul:German, de-month-after-jul:July, de-month-after-jul:month, de-month-before-dec:December, de-month-before-dec:German, de-month-before-dec:November, de-month-before-dec:month, de-number-after-three:German, de-number-after-three:number, de-number-after-three:three, de-order-first-last:German, de-size-big-small:German, de-size-big-small:big, de-size-big-small:size, dutch-direction-left:left, dutch-direction-left:opposite, es-double-three:six, es-double-three:three, es-half-four:four, es-half-four:two, es-month-after-mar:March, es-month-after-mar:month, es-month-after-sep:September, es-month-after-sep:month, es-month-before-jun:June, es-number-after-two:number, es-number-after-two:two, es-order-first-last:first, es-size-big-small:big, es-size-big-small:size, es-time-after-day:day, es-time-after-day:time, estonian-opposite-open:open, estonian-opposite-open:opposite, fr-color-night:color, fr-color-night:night, fr-double-three:French, fr-double-three:six, fr-double-three:three, fr-month-after-jan:February, fr-month-after-jan:French, fr-month-after-jan:January, fr-month-after-jan:month, fr-month-after-may:French, fr-month-after-may:June, fr-month-after-may:May, fr-month-after-may:month, fr-month-before-mar:French, fr-month-before-mar:March, fr-month-before-mar:month, fr-number-after-four:French, fr-number-after-four:four, fr-number-after-four:number, fr-place-near-far:French, fr-place-near-far:near, fr-place-up-down:French, fr-size-big-small:French, fr-size-big-small:size, fr-time-old-young:French, fr-time-old-young:old, french-number-seven:French, french-number-seven:number, french-number-seven:seven, frn-month-after-jun:June, frn-month-after-jun:month, german-number-five:German, german-number-five:five, german-number-five:number, german-opposite-loud:loud, german-phase-water:freeze, hungarian-color-sea:Hungarian, hungarian-color-sea:sea, irish-opposite-big:Irish, irish-opposite-big:big, irish-opposite-big:opposite, polish-direction-left:left, polish-direction-left:opposite, portuguese-direction-up:down, portuguese-direction-up:opposite, pt-month-after-apr:April, pt-month-after-apr:month, pt-number-after-five:five, pt-number-after-five:number, pt-place-up-down:down, russian-number-four:Russian, russian-number-four:number, spanish-family-uncle:Spanish, spanish-family-uncle:brother, spanish-family-uncle:family, spanish-number-three:Spanish, spanish-number-three:number, spanish-phase-water:Spanish, spanish-phase-water:freeze, thai-color-blood:Thai, thai-color-blood:color, turkish-opposite-fast:Turkish, turkish-opposite-fast:fast, turkish-opposite-fast:opposite, ukrainian-opposite-day:day, ukrainian-opposite-day:opposite
- **poetry** gained: 
  - lost: couplet-art-heart:heart, couplet-bed-dead:dead, couplet-flight-night:night, couplet-gray-day:day, couplet-jar-car:car, couplet-pace-race:race, couplet-scar-star:star, couplet-sound-found:found, couplet-stars-space:space
- **typo** gained: 
  - lost: typo-across:across, typo-address:address, typo-against:against, typo-already2:already, typo-change:change, typo-course:course, typo-level:level, typo-million:million, typo-number:number, typo-often:often, typo-program:program, typo-really:really, typo-since:since, typo-something:something, typo-study:study, typo-success:success, typo-support:support, typo-training:training, typo-until:until

## J++ a=0.5 none

- **association** gained: grief:grief, unesco:UNESCO
  - lost: air-h:air, chess:chess, city-h:city, game-h:game, king-h:king, noir:noir, school-h:school, search-h:search, time-h:time, underwater:underwater, war-h:war
- **multihop** gained: 
  - lost: amazon-language:Brazil, letterpos-oxygen-symbol:O, louvre-language:France
- **multilingual** gained: spanish-number-three:four
  - lost: bengali-opposite-up:opposite, chinese-number-eight:nine, croatian-opposite-big:big, croatian-opposite-big:opposite, de-color-night:night, de-month-after-jan:German, de-month-after-jan:month, de-month-after-jul:German, de-month-before-dec:German, de-order-first-last:German, de-size-big-small:German, dutch-direction-left:opposite, es-double-three:six, es-half-four:four, es-half-four:two, es-time-after-day:day, estonian-opposite-open:open, estonian-opposite-open:opposite, fr-color-night:night, fr-month-after-jan:month, fr-month-before-mar:French, fr-place-near-far:French, fr-size-big-small:French, fr-time-old-young:French, fr-time-old-young:old, german-number-five:German, german-number-five:number, german-opposite-loud:loud, german-phase-water:freeze, irish-opposite-big:Irish, irish-opposite-big:opposite, polish-direction-left:left, portuguese-direction-up:down, portuguese-direction-up:opposite, pt-place-up-down:down, russian-number-four:Russian, spanish-family-uncle:family, spanish-phase-water:freeze, turkish-opposite-fast:Turkish, turkish-opposite-fast:fast, ukrainian-opposite-day:opposite
- **poetry** gained: couplet-sea-see:see
  - lost: couplet-art-heart:heart, couplet-head-bed:bed, couplet-scar-star:star
- **typo** gained: 
  - lost: typo-although:although, typo-another:another

## A-lens a=0.5 none

- **association** gained: lonely:lonely, relief:relief
  - lost: air-h:air, book-h:book, dawn:dawn, divorce:divorce, king-h:king, music-h:music
- **multihop** gained: 
  - lost: amazon-language:Brazil, planet-3-moons:Earth
- **multilingual** gained: 
  - lost: chinese-number-eight:Chinese, chinese-number-eight:number, de-order-first-last:German, de-order-first-last:order, de-size-big-small:German, de-size-big-small:big, fr-size-big-small:big, french-number-seven:French, german-number-five:German, german-number-five:number, irish-opposite-big:Irish, irish-opposite-big:opposite, pt-place-up-down:up, russian-number-four:Russian, spanish-number-three:Spanish, spanish-phase-water:freeze, thai-color-blood:Thai, ukrainian-opposite-day:opposite
- **poetry** gained: couplet-dust-trust:trust
  - lost: couplet-fall-wall:wall, couplet-foam-home:home, couplet-gray-day:day
- **typo** gained: typo-single:single
  - lost: typo-level:level, typo-young:young

## J++ + A (A centred) a=0.5 none

- **association** gained: lonely:lonely, mozart:Mozart, store-h:store
  - lost: king-h:king, law-h:law, teacher:teacher
- **multihop** gained: 
  - lost: planet-3-moons:Earth
- **multilingual** gained: fr-place-up-down:down
  - lost: bengali-opposite-up:up, chinese-number-eight:number, de-order-first-last:German, de-size-big-small:German, es-size-big-small:big, es-time-after-day:time, fr-place-near-far:near, irish-opposite-big:Irish
- **poetry** gained: 
  - lost: couplet-gray-day:day, couplet-jar-car:car, couplet-pace-race:race
- **typo** gained: typo-although:although
  - lost: 

## J++ + A (both centred) a=0.5 none

- **association** gained: lonely:lonely, mozart:Mozart
  - lost: air-h:air, code-h:code, field-h:field, king-h:king, law-h:law, teacher:teacher, test-h:test, town-h:town, winter:winter
- **multihop** gained: 
  - lost: amazon-language:Brazil, planet-3-moons:Earth
- **multilingual** gained: fr-place-up-down:down
  - lost: bengali-opposite-up:up, bulgarian-color-grass:grass, chinese-number-eight:number, croatian-opposite-big:big, de-order-first-last:German, de-size-big-small:German, de-size-big-small:big, es-size-big-small:big, es-time-after-day:time, fr-number-after-four:French, fr-place-near-far:near, french-number-seven:French, german-number-five:German, german-number-five:number, irish-opposite-big:Irish, irish-opposite-big:opposite, thai-color-blood:Thai, ukrainian-opposite-day:opposite
- **poetry** gained: couplet-dust-trust:trust
  - lost: couplet-gray-day:day, couplet-jar-car:car, couplet-pace-race:race
- **typo** gained: typo-although:although, typo-running:running
  - lost: 
