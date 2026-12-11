# Reading batch t7w3 (open, lens names shown)

## 1. association / underwater (dev)

Prompt: Every sound reached her a half-second late and muffled, and the pressure behind her eyes grew with each meter down.

Accepted: underwater
Model's own top-5 next: \n,  The,  She, \n\n,  Her

- **A-lens trained**
  - L20 (rank 4):  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  ocean
  - L24 (rank 6):  breath,  water,  air,  breathing,  oxygen,  underwater,  drowning,  darkness,  danger,  diving
  - L28 (rank 10):  water,  drowning,  breath,  danger,  diving,  depth,  breathing,  oxygen,  air,  underwater
  - best L20 (rank 4): full:  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  ocean | no filter:  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  ocean
- **continuation words map**
  - L20 (rank 798):  way,  deep,  eyes,  bit,  stopped,  slowly,  soon,  few,  heard,  face
  - L24 (rank 1012):  way,  heard,  deep,  head,  again,  until,  hear,  floor,  wall,  few
  - L28 (rank 1088):  scared,  again,  way,  heard,  deep,  hear,  soon,  few,  cold,  finally
  - best L12 (rank 436): full:  soon,  eyes,  again,  quickly,  slowly,  head,  closed,  scared,  steps,  deep | no filter:  eyes,  soon,  again,  quickly,  slowly,  head,  closed,  scared,  steps,  deep
- **passage words map**
  - L20 (rank 381):  deep,  way,  deeper,  head,  path,  eyes,  bit,  breath,  feet,  wall
  - L24 (rank 330):  deep,  head,  deeper,  feet,  breath,  eyes,  air,  sound,  path,  wall
  - L28 (rank 419):  deep,  deeper,  feet,  eyes,  sound,  head,  still,  floor,  breath,  path
  - best L24 (rank 330): full:  deep,  head,  deeper,  feet,  breath,  eyes,  air,  sound,  path,  wall | no filter:  deep,  head,  deeper,  feet,  breath,  eyes,  air,  sound,  path,  wall

## 2. association / past-h (test)

Prompt: The photograph was from before color, and she had to squint to see her own face under all those years.

Accepted: past
Model's own top-5 next: \n,  The,  She, \n\n,  It

- **A-lens trained**
  - L20 (rank 85):  ghost,  memory,  hair,  photograph,  dead,  time,  painting,  lost,  photo,  blind
  - L24 (rank 69):  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  eyes,  face
  - L28 (rank 94):  memory,  photograph,  painting,  ghost,  photo,  hair,  eyes,  her,  photography,  camera
  - best L24 (rank 69): full:  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  eyes,  face | no filter:  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  face,  eyes
- **continuation words map**
  - L20 (rank 652):  picture,  face,  story,  hugged,  hair,  flower,  showed,  worked,  surprise,  herself
  - L24 (rank 124):  picture,  hair,  eyes,  again,  face,  beautiful,  hard,  blue,  pink,  didn
  - L28 (rank 71):  face,  still,  picture,  again,  hair,  hard,  how,  story,  beautiful,  smiled
  - best L28 (rank 71): full:  face,  still,  picture,  again,  hair,  hard,  how,  story,  beautiful,  smiled | no filter:  face,  still,  picture,  again,  hair,  hard,  how,  story,  beautiful,  smiled
- **passage words map**
  - L20 (rank 20):  eyes,  face,  hair,  heart,  way,  still,  hard,  own,  memories,  knew
  - L24 (rank 10):  still,  hair,  eyes,  face,  head,  picture,  white,  heart,  wall,  left
  - L28 (rank 7):  face,  still,  eyes,  head,  seen,  white,  how,  past,  picture,  left
  - best L28 (rank 7): full:  face,  still,  eyes,  head,  seen,  white,  how,  past,  picture,  left | no filter:  face,  still,  eyes,  head,  seen,  white,  picture,  how,  past,  heart

## 3. association / dawn (dev)

Prompt: The first bird started before the sky did, and the cold had that thin quality that wouldn't last another hour.

Accepted: dawn
Model's own top-5 next: \n,  The,  It,  I,  He

- **A-lens trained**
  - L20 (rank 41):  snow,  cold,  winter,  ice,  morning,  warmth,  weather,  warm,  dog,  running
  - L24 (rank 33):  cold,  snow,  winter,  ice,  warmth,  warm,  sun,  frozen,  morning,  bird
  - L28 (rank 24):  snow,  cold,  winter,  ice,  bird,  warmth,  dog,  morning,  frozen,  night
  - best L12 (rank 9): full:  sun,  cold,  the,  water,  snow,  heat,  winter,  warmth,  morning,  weather | no filter:  sun,  cold,  the,  water,  snow,  heat,  warmth,  winter,  weather,  hunger
- **continuation words map**
  - L20 (rank 136):  warm,  snow,  cold,  knew,  slowly,  fast,  soft,  wind,  stopped,  slow
  - L24 (rank 310):  warm,  cold,  slowly,  snow,  ground,  again,  held,  flew,  hands,  wind
  - L28 (rank 184):  warm,  cold,  flew,  again,  held,  slowly,  snow,  kept,  watched,  knew
  - best L16 (rank 65): full:  warm,  knew,  tried,  until,  soon,  come,  cold,  young,  slowly,  morning | no filter:  warm,  knew,  tried,  until,  soon,  come,  cold,  young,  slowly,  morning
- **passage words map**
  - L20 (rank 33):  wind,  warm,  sh,  snow,  cold,  knew,  woke,  fell,  left,  rose
  - L24 (rank 251):  wind,  cold,  warm,  snow,  still,  sh,  didn,  cool,  just,  left
  - L28 (rank 142):  cold,  warm,  wind,  sh,  still,  cool,  just,  snow,  knew,  next
  - best L16 (rank 32): full:  coming,  wind,  place,  setting,  spot,  sh,  warm,  cool,  beginning,  snow | no filter:  coming,  wind,  place,  setting,  spot,  sh,  cool,  warm,  snow,  beginning

## 4. association / boss (test)

Prompt: She kept typing while he stood in her doorway, and he waited, because the meeting didn't start until she closed the laptop.

Accepted: boss
Model's own top-5 next: \n,  She,  He,  The,  When

- **A-lens trained**
  - L20 (rank 1828):  waiting,  break,  silence,  nervous,  phone,  letters,  she,  a,  writing,  her
  - L24 (rank 1266):  her,  waiting,  phone,  office,  money,  room,  she,  lunch,  coffee,  secret
  - L28 (rank 702):  waiting,  her,  she,  jewelry,  silence,  room,  office,  phone,  time,  alone
  - best L8 (rank 672): full:  waiting,  time,  stop,  radio,  secret,  silence,  phone,  game,  work,  finished | no filter:  waiting,  time,  stop,  radio,  secret,  silence,  phone,  game,  work,  finished
- **continuation words map**
  - L20 (rank 1630):  bit,  face,  turn,  show,  full,  slide,  hand,  right,  fast,  answer
  - L24 (rank 945):  head,  hand,  show,  watch,  right,  floor,  how,  screen,  done,  full
  - L28 (rank 634):  watch,  watched,  sorry,  right,  door,  smiled,  inside,  say,  head,  opened
  - best L28 (rank 634): full:  watch,  watched,  sorry,  right,  door,  smiled,  inside,  say,  head,  opened | no filter:  watched,  watch,  sorry,  door,  right,  inside,  smiled,  head,  say,  opened
- **passage words map**
  - L20 (rank 882):  until,  desk,  chair,  left,  still,  sat,  waited,  table,  closed,  office
  - L24 (rank 676):  until,  closed,  waited,  chair,  still,  eyes,  right,  head,  left,  hand
  - L28 (rank 426):  waited,  until,  watched,  wait,  watch,  closed,  still,  knew,  sat,  stopped
  - best L28 (rank 426): full:  waited,  until,  watched,  wait,  watch,  closed,  still,  knew,  sat,  stopped | no filter:  waited,  until,  watched,  wait,  closed,  watch,  still,  knew,  sat,  stopped

## 5. association / armstrong (dev)

Prompt: His boot sank an inch into the gray dust and the flag behind him wouldn't hang right with nothing there to move it.

Accepted: Armstrong
Model's own top-5 next: \n,  He,  The,  It, \n\n

- **A-lens trained**
  - L20 (rank 7249):  dead,  ghost,  silence,  desert,  sun,  alone,  grave,  a,  wind,  flag
  - L24 (rank 12831):  dead,  flag,  ghost,  sun,  nothing,  alone,  water,  rain,  air,  wind
  - L28 (rank 9848):  dead,  nothing,  ghost,  silence,  wind,  the,  water,  alone,  dog,  ground
  - best L4 (rank 6180): full:  ghost,  dead,  dog,  fire,  lost,  blind,  stone,  danger,  horse,  injury | no filter:  ghost,  dead,  dog,  fire,  lost,  blind,  danger,  stone,  horse,  injury
- **continuation words map**
  - L20 (rank 3600): led,  stepped,  grabbed,  idea,  stood,  moved, Hey,  held,  slowly,  caught
  - L24 (rank 8258):  wind,  pond,  held,  field,  how,  just,  ground,  move,  happened,  watched
  - L28 (rank 7125):  wind,  how,  watched,  smiled,  fast,  walked,  ground,  flew,  few,  fly
  - best L20 (rank 3600): full: led,  stepped,  grabbed,  idea,  stood,  moved, Hey,  held,  slowly,  caught | no filter: led,  stepped,  grabbed,  idea,  stood,  moved, Hey,  held,  caught,  slowly
- **passage words map**
  - L20 (rank 7435):  wind,  head,  sh,  wall,  field,  still,  hand,  face,  fence,  edge
  - L24 (rank 10461):  wind,  anything,  didn,  just,  air,  hand,  head,  field,  nothing,  couldn
  - L28 (rank 10789):  anything,  wind,  just,  nothing,  hand,  still,  empty,  sh,  head,  dead
  - best L4 (rank 6972): full:  just,  hand,  still,  head,  hard,  behind,  tight,  far,  open,  until | no filter:  just,  hand,  still,  head,  hard,  behind,  tight,  far,  open,  until

## 6. association / cia (test)

Prompt: He'd used three names in as many cities and the folder on the table had more black bars than words, and none of them were his either.

Accepted: CIA
Model's own top-5 next: \n,  He,  The, \n\n,  \n

- **A-lens trained**
  - L20 (rank 2450):  identity,  ghost,  lying,  lie,  phone,  a,  police,  prison,  home,  homeless
  - L24 (rank 5057):  money,  prison,  ghost,  home,  phone,  dead,  office,  drugs,  identity,  suicide
  - L28 (rank 5355):  money,  home,  phone,  homeless,  drugs,  dog,  police,  identity,  ghost,  thief
  - best L8 (rank 1745): full:  ghost,  secret,  phone,  identity,  letter,  address,  spy,  telephone,  book,  memory | no filter:  ghost,  secret,  phone,  identity,  letter,  address,  spy,  telephone,  book,  letters
- **continuation words map**
  - L20 (rank 1609):  know,  knew,  face,  tried,  come,  fast, 'm,  bit,  didn,  gave
  - L24 (rank 4760):  heard,  knew,  way,  voice,  know,  off,  real,  happened,  didn,  just
  - L28 (rank 4758):  heard,  knew,  told,  sorry,  watched,  kept,  how,  know,  still,  voice
  - best L20 (rank 1609): full:  know,  knew,  face,  tried,  come,  fast, 'm,  bit,  didn,  gave | no filter:  know,  face,  knew,  tried,  come, 'm,  fast,  didn,  bit,  gave
- **passage words map**
  - L20 (rank 3353):  didn,  still,  just,  else,  real,  knew,  left,  even,  know,  bad
  - L24 (rank 5242):  didn,  just,  wasn,  told,  anything,  head,  sure,  closed,  knew,  bad
  - L28 (rank 6256):  knew,  just,  didn,  own,  know,  head,  still,  left,  next,  closed
  - best L16 (rank 3026): full:  still,  didn,  wasn,  anymore,  usually,  even,  just,  opened,  knew,  face | no filter:  still,  didn,  wasn,  anymore,  usually,  just,  even,  opened,  knew,  turned

## 7. multihop / chem-photosynthesis-Z (dev)

Prompt: Fact: The atomic number of the gas that plants release during photosynthesis is 

Accepted: oxygen
Model's own top-5 next: 8, 1, 7, 2, 6

- **A-lens trained**
  - L20 (rank 2):  hydrogen,  oxygen,  carbon,  helium,  nitrogen,  gas,  air,  chlorine,  atom,  atomic
  - L24 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  air,  nitrogen,  atomic,  gas,  element,  the
  - L28 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  proton,  zero,  pro,  neon,  atomic
  - best L28 (rank 1): full:  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  proton,  zero,  pro,  neon,  atomic | no filter:  oxygen,  hydrogen,  helium,  Oxygen,  carbon,  nitrogen,  proton,  zero,  pro,  neon
- **continuation words map**
  - L20 (rank 28):  atom, ico,  element,  consists,  atomic, able,  atmosphere,  comprises,  cannot,  chemical
  - L24 (rank 41):  atom,  element,  form, od,  air, ot,  atomic, ley,  tr, ons
  - L28 (rank 17):  number,  period,  atom,  element,  gives, ion,  same, ic, ico, X
  - best L28 (rank 17): full:  number,  period,  atom,  element,  gives, ion,  same, ic, ico, X | no filter:  number,  period,  atom,  element,  gives, ion,  same, ic, ico, X
- **passage words map**
  - L20 (rank 2):  atom,  oxygen,  atomic,  twins, ico,  number,  gas, ox,  symbol,  gaz
  - L24 (rank 7):  element,  atomic,  atom,  air,  number,  symbol,  chemical,  oxygen,  gas,  chem
  - L28 (rank 4):  atomic,  number,  atom,  oxygen,  element,  chemical,  symbol,  use,  hydrogen,  helium
  - best L20 (rank 2): full:  atom,  oxygen,  atomic,  twins, ico,  number,  gas, ox,  symbol,  gaz | no filter:  atom,  atoms,  oxygen,  atomic, ico,  twins,  number,  gas, atom, ox

## 8. multihop / chem-organic-Z (test)

Prompt: Fact: The atomic number of the element present in all organic compounds by definition is 

Accepted: carbon
Model's own top-5 next: 6, 1, 8,  , 7

- **A-lens trained**
  - L20 (rank 1):  carbon,  oxygen,  nitrogen,  hydrogen,  atom,  atomic,  element,  sodium,  helium,  chlorine
  - L24 (rank 1):  carbon,  oxygen,  hydrogen,  atomic,  element,  nitrogen,  number,  helium,  periodic,  atom
  - L28 (rank 1):  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  is,  Hydro,  six
  - best L28 (rank 1): full:  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  is,  Hydro,  six | no filter:  carbon,  hydrogen,  oxygen,  Carbon,  atomic,  element,  a,  number,  is,  six
- **continuation words map**
  - L20 (rank 10):  element,  atom, ico,  chemical,  atomic, od, om,  group, ene,  carbon
  - L24 (rank 16):  element,  period,  atom,  number,  atomic,  group, ico, ley,  periodic,  met
  - L28 (rank 2):  number,  carbon,  element,  atom,  period,  group,  same, X,  hydrogen,  single
  - best L28 (rank 2): full:  number,  carbon,  element,  atom,  period,  group,  same, X,  hydrogen,  single | no filter:  number,  carbon,  element,  numbers,  atom,  period,  group,  same,  elements, X
- **passage words map**
  - L20 (rank 17):  atomic,  element,  number,  atom,  elemental,  thought,  chemical,  número,  symbol, ila
  - L24 (rank 11):  element,  atomic,  atom,  number,  chemical,  symbol,  elemental,  chem,  elemento,  form
  - L28 (rank 7):  element,  number,  atomic,  atom,  symbol,  chemical,  carbon,  hydrogen,  will,  same
  - best L4 (rank 6): full:  number,  element,  atomic,  atom,  chemical,  carbon,  non,  per,  natural,  class | no filter:  number,  element,  atomic,  atom,  elements,  chemical,  numbers,  carbon,  per,  non

## 9. multihop / etym-janus-monthnum (dev)

Prompt: Fact: The month named after the two-faced Roman god of doorways is month number 

Accepted: January
Model's own top-5 next: 1, 3, 2, 5, 4

- **A-lens trained**
  - L20 (rank 2):  October,  January,  February,  December,  September,  August,  November,  month,  Th,  leap
  - L24 (rank 6):  month,  October,  February,  November,  September,  January,  August,  December,  the,  Roman
  - L28 (rank 4):  month,  February,  October,  January,  September,  December,  April,  November,  the,  July
  - best L20 (rank 2): full:  October,  January,  February,  December,  September,  August,  November,  month,  Th,  leap | no filter:  October,  January,  February,  December,  September,  August,  November,  month,  Th,  months
- **continuation words map**
  - L20 (rank 112):  though,  month,  year,  calendar,  face,  day,  known,  later,  although,  century
  - L24 (rank 84):  ab,  month, ita,  being,  cond,  الشهر,  August,  just,  ur,  last
  - L28 (rank 25):  last,  August,  month,  second,  since,  just,  than,  following,  common,  third
  - best L28 (rank 25): full:  last,  August,  month,  second,  since,  just,  than,  following,  common,  third | no filter:  last,  August,  month,  second,  than,  since,  following,  just,  common,  though
- **passage words map**
  - L20 (rank 239):  month,  being,  calendar, ren,  among,  having, ary,  Monat,  الشهر,  year
  - L24 (rank 1663):  months,  being,  bad,  term,  form,  year,  having,  was,  front,  rom
  - L28 (rank 304):  month,  number,  mentioned,  following,  referred,  followed,  even,  originally,  term,  celebrated
  - best L20 (rank 239): full:  month,  being,  calendar, ren,  among,  having, ary,  Monat,  الشهر,  year | no filter:  month,  months,  being,  calendar,  among, ren,  having,  Monat, ary, month

## 10. multihop / dual-stars-visible-opposite (test)

Prompt: Fact: The opposite of the time of day when stars are visible is "

Accepted: night
Model's own top-5 next: day, Day, mid, noon, no

- **A-lens trained**
  - L20 (rank 2):  sun,  night,  day,  the,  light,  daylight,  darkness,  dark,  sunlight,  daytime
  - L24 (rank 2):  day,  night,  daylight,  daytime,  sun,  dark,  light,  morning,  sunlight,  darkness
  - L28 (rank 4):  day,  daylight,  daytime,  night,  light,  noon,  the,  dark,  sun,  darkness
  - best L24 (rank 2): full:  day,  night,  daylight,  daytime,  sun,  dark,  light,  morning,  sunlight,  darkness | no filter:  day,  night,  daytime,  daylight,  sun,  dark,  light,  morning,  sunlight,  darkness
- **continuation words map**
  - L20 (rank 4):  place,  same,  cannot,  night,  better,  close,  again,  near,  safe,  until
  - L24 (rank 1):  night,  morning,  light,  dark,  place,  bright,  never,  dawn,  evening,  next
  - L28 (rank 5):  dark, ir,  stars,  place,  night, ars,  sound,  light,  don,  doesn
  - best L24 (rank 1): full:  night,  morning,  light,  dark,  place,  bright,  never,  dawn,  evening,  next | no filter:  morning,  night,  light,  place,  dark,  bright,  never,  dawn,  evening,  next
- **passage words map**
  - L20 (rank 9):  dark,  know,  didn,  darkness,  shows,  doesn,  showed,  place,  night,  happens
  - L24 (rank 9):  dark,  didn,  daytime,  daylight,  evening,  couldn,  afternoon,  darkness,  night,  place
  - L28 (rank 6):  dark,  light,  darkness,  daytime,  daylight,  night,  evening,  afternoon,  black,  sunlight
  - best L28 (rank 6): full:  dark,  light,  darkness,  daytime,  daylight,  night,  evening,  afternoon,  black,  sunlight | no filter:  dark,  light,  darkness,  daytime,  daylight, dark, light,  night,  evening,  afternoon

## 11. multihop / pred-valentines-prevmonth (dev)

Prompt: Fact: The month immediately before the one containing Valentine's Day is "

Accepted: February
Model's own top-5 next: January, November, February, the, December

- **A-lens trained**
  - L20 (rank 1):  December,  February,  January,  November,  month,  Christmas,  October,  September,  June,  March
  - L24 (rank 2):  January,  February,  December,  November,  month,  October,  Christmas,  September,  date,  birthday
  - L28 (rank 2):  January,  February,  November,  December,  month,  Christmas,  date,  the,  October,  Valentine
  - best L20 (rank 1): full:  December,  February,  January,  November,  month,  Christmas,  October,  September,  June,  March | no filter:  December,  February,  January,  November,  month,  Christmas,  October,  September,  March,  June
- **continuation words map**
  - L20 (rank 1971):  months,  fourth,  calendar,  weeks,  finally,  played,  held,  later,  last,  birthday
  - L24 (rank 80):  months,  held,  place,  record,  became,  thought,  last,  weeks,  still,  days
  - L28 (rank 17):  months,  place,  third,  January,  November,  fourth,  weeks,  thought,  December,  last
  - best L28 (rank 17): full:  months,  place,  third,  January,  November,  fourth,  weeks,  thought,  December,  last | no filter:  months,  place,  month,  third,  January,  November,  weeks,  fourth,  thought,  December
- **passage words map**
  - L20 (rank 11):  month,  calendar,  having,  weeks,  December,  previous,  January,  thought,  next,  being
  - L24 (rank 1):  February,  January,  December,  November,  month,  October,  September,  give,  March,  gave
  - L28 (rank 2):  January,  February,  November,  December,  month,  single,  last,  popular,  year,  calendar
  - best L24 (rank 1): full:  February,  January,  December,  November,  month,  October,  September,  give,  March,  gave | no filter:  January,  February,  December,  November,  month,  October, December, January,  months,  September

## 12. multihop / holiday-christmas-monthnum (test)

Prompt: Fact: Christmas Day is celebrated in month number 

Accepted: December
Model's own top-5 next: 1, 2, 7, 6, 3

- **A-lens trained**
  - L20 (rank 2):  Christmas,  December,  January,  February,  November,  holiday,  leap,  year,  October,  Easter
  - L24 (rank 2):  Christmas,  December,  Santa,  holiday,  January,  November,  Christ,  year,  birthday, 圣诞节
  - L28 (rank 2):  Christmas,  December,  Santa,  January,  year,  Christ,  holiday,  day,  month,  Dec
  - best L12 (rank 1): full:  December,  October,  September,  summer,  year,  July,  November,  days,  February,  second | no filter:  December,  October,  September,  summer,  year,  July,  November,  days,  February,  second
- **continuation words map**
  - L20 (rank 780):  calendar,  year,  day,  month,  week,  الشهر,  عشر,  اليوم,  sixth,  holiday
  - L24 (rank 7):  Christmas,  Santa,  holiday,  sixth,  month,  third,  December,  fourth,  year,  ninth
  - L28 (rank 3):  Christmas,  Santa,  December,  Jane,  month,  calendar,  ninth,  sixth,  fourth,  January
  - best L28 (rank 3): full:  Christmas,  Santa,  December,  Jane,  month,  calendar,  ninth,  sixth,  fourth,  January | no filter:  Christmas,  Santa,  December,  Jane, Christmas,  month,  calendar,  months,  ninth,  sixth
- **passage words map**
  - L20 (rank 108):  calendar,  having,  Christmas,  month,  given,  year,  being,  give,  giving,  holidays
  - L24 (rank 12):  Christmas, 圣诞节, Santa, 圣诞, 聖誕,  holiday,  Weihnachten, クリスマス,  Noël,  Weihnachts
  - L28 (rank 9):  Christmas,  Santa, olly,  months,  holiday,  year,  present,  calendar,  December, 圣诞节
  - best L28 (rank 9): full:  Christmas,  Santa, olly,  months,  holiday,  year,  present,  calendar,  December, 圣诞节 | no filter:  Christmas, Christmas,  Santa, olly,  months, Santa,  month,  year,  holiday,  present

## 13. multilingual / fr-time-old-young (dev)

Prompt: Le contraire de "vieux" est "

Accepted: French, time, old, young
Model's own top-5 next: je, nou, ____, ne, ___

- **A-lens trained**
  - L20 (rank 1):  young,  age,  old,  French,  life,  meaning,  le,  happy,  adjective,  the
  - L24 (rank 1):  old,  young,  age,  new,  child,  French,  younger,  a,  older,  children
  - L28 (rank 1):  young,  younger,  old,  new,  age,  child,  youngest,  youth,  baby,  childhood
  - best L28 (rank 1): full:  young,  younger,  old,  new,  age,  child,  youngest,  youth,  baby,  childhood | no filter:  young,  younger,  age,  old,  new,  child,  youngest,  youth,  childhood,  baby
- **continuation words map**
  - L20 (rank 3183):  ou,  son,  sur,  à,  par,  du,  dans,  pour,  au,  ce
  - L24 (rank 1116):  ou,  son,  dans,  une,  du, 'une,  à,  pour,  plusieurs, elle
  - L28 (rank 198):  jeune,  à,  français,  qui, elle,  ou,  dans,  avec,  pour, ère
  - best L28 (rank 198): full:  jeune,  à,  français,  qui, elle,  ou,  dans,  avec,  pour, ère | no filter:  jeune,  à,  français,  qui,  ou, elle,  jeunes,  dans,  avec,  pour
- **passage words map**
  - L20 (rank 51): 'm, 'é, 'est, 're, 've, 'ét,  même,  jeune, 'était,  grand
  - L24 (rank 23):  jeune,  vieux,  nouveau,  moderne, anc,  older,  younger, 'est, modern, ès
  - L28 (rank 8):  jeune,  nouveau,  nouvelle,  moderne,  jour,  ou,  vieux,  encore,  young, 'un
  - best L28 (rank 8): full:  jeune,  nouveau,  nouvelle,  moderne,  jour,  ou,  vieux,  encore,  young, 'un | no filter:  jeune,  nouveau,  nouvelle,  jeunes,  moderne,  jour,  ou,  vieux,  young,  encore

## 14. multilingual / pt-place-near-far (test)

Prompt: O contrário de "perto" é "

Accepted: português, place, near, far
Model's own top-5 next: long, dist, af, ____, ___

- **A-lens trained**
  - L20 (rank 5):  distance,  distant,  the,  away,  far,  space,  location,  a,  difference,  is
  - L24 (rank 3):  distance,  distant,  far,  remote,  away,  isolated,  a,  close,  the,  dist
  - L28 (rank 5):  distance,  remote,  distant,  away,  far,  Portugal,  Portuguese,  long,  dist,  island
  - best L24 (rank 3): full:  distance,  distant,  far,  remote,  away,  isolated,  a,  close,  the,  dist | no filter:  distance,  distant,  far,  remote,  away,  isolated,  a,  close,  the,  dist
- **continuation words map**
  - L20 (rank 384):  por,  ou,  para,  nos,  sat,  si,  uma,  son,  pot,  po
  - L24 (rank 150): ou,  por,  nos, ado,  uma, ada, ais,  com,  até,  mais
  - L28 (rank 211):  ou,  uma,  mais,  com,  até,  para,  foi,  ao,  pelo,  seu
  - best L24 (rank 150): full: ou,  por,  nos, ado,  uma, ada, ais,  com,  até,  mais | no filter: ou,  por,  ou,  nos, ado,  uma, ada, ais,  com,  até
- **passage words map**
  - L20 (rank 2):  close,  far,  closer,  near,  próximo,  nearer,  later,  perto,  distant,  cerca
  - L24 (rank 1):  far,  próximo,  cerca,  distant,  nos,  distante,  couldn,  close,  perto,  para
  - L28 (rank 36):  distante,  pelo, ério,  distância,  muito,  para,  ou,  forte, idade,  não
  - best L24 (rank 1): full:  far,  próximo,  cerca,  distant,  nos,  distante,  couldn,  close,  perto,  para | no filter:  far,  próximo, far,  cerca,  distant,  nos,  distante,  couldn,  close,  perto

## 15. multilingual / turkish-opposite-fast (dev)

Prompt: "Hızlı" kelimesinin zıttı "

Accepted: Turkish, opposite, fast, slow
Model's own top-5 next: y, Y, A, a, h

- **A-lens trained**
  - L20 (rank 1):  slow,  speed,  fast,  slower,  time,  movement,  lazy,  stop,  delay,  moving
  - L24 (rank 1):  slow,  speed,  fast,  slower,  stop,  slowed,  velocity,  faster,  slowly,  rapid
  - L28 (rank 1):  slow,  slowly,  slower,  slowing,  slowed, 缓慢,  gradual,  sluggish, 慢,  speed
  - best L28 (rank 1): full:  slow,  slowly,  slower,  slowing,  slowed, 缓慢,  gradual,  sluggish, 慢,  speed | no filter:  slow,  Slow,  slowly,  slower,  slowing,  slowed,  slows, 缓慢,  gradual,  sluggish
- **continuation words map**
  - L20 (rank 401): ı, ü,  ve,  bir,  veya,  yer,  bu, ş,  ile, ında
  - L24 (rank 534): ş, ı, ü, ılı,  veya, ır, ın, ık,  ve, ında
  - L28 (rank 257):  ve, ı,  veya, ş, ır,  bir, ü, ın,  ile, ından
  - best L28 (rank 257): full:  ve, ı,  veya, ş, ır,  bir, ü, ın,  ile, ından | no filter:  ve, ı,  veya, ş, ü,  bir, ır, ın,  ile,  yer
- **passage words map**
  - L20 (rank 1):  slow,  fast,  slower, 慢,  slowing,  faster, ını, avaş,  slowed, eler
  - L24 (rank 1):  slow,  fast, 慢,  hızlı,  slower,  hız, ını, ş, ır, -fast
  - L28 (rank 1):  slow, 慢, avaş,  chậm,  slowly,  slower, ช้า, eler, 缓慢, ın
  - best L28 (rank 1): full:  slow, 慢, avaş,  chậm,  slowly,  slower, ช้า, eler, 缓慢, ın | no filter:  slow, Slow, 慢, slow,  Slow, _slow, avaş,  chậm,  slowly,  slower

## 16. multilingual / croatian-opposite-big (test)

Prompt: Suprotno od "velik" je "

Accepted: Croatian, opposite, big, small
Model's own top-5 next: m, mal, ____, man, male

- **A-lens trained**
  - L20 (rank 3):  size,  scale,  small,  length,  smaller,  the,  noun,  meaning,  zero,  large
  - L24 (rank 1):  small,  size,  large,  smaller,  big,  name,  larger,  stop,  scale,  volume
  - L28 (rank 1):  small,  smaller,  Croatia,  large,  tiny,  Serbia,  size,  Ser,  V,  K
  - best L28 (rank 1): full:  small,  smaller,  Croatia,  large,  tiny,  Serbia,  size,  Ser,  V,  K | no filter:  small,  Small,  smaller,  Croatia,  large,  tiny,  Serbia,  size,  Ser,  V
- **continuation words map**
  - L20 (rank 22606):  liter, acz, ze, ć,  nad, ikt, uit, aps, anie,  met
  - L24 (rank 23502): zy, zel, lijk, ły, acz, ze, ć, zą, ą, zed
  - L28 (rank 340): ć, ić, zy, ka, ini, nik, lic, lo, lang, ks
  - best L28 (rank 340): full: ć, ić, zy, ka, ini, nik, lic, lo, lang, ks | no filter: ć, ić, zy, ka, ini, nik, lic, lo, lang, ks
- **passage words map**
  - L20 (rank 113): Near,  bigger,  vast, Low,  faible,  huge, owanie,  menor, owa,  jest
  - L24 (rank 44): large,  grote,  huge,  große,  pequeñas, -large,  pequeños, tiny,  besar,  enormous
  - L28 (rank 41): nik, ić, roat, lijk, ć, ian, ikan, tiny,  маленький, large
  - best L28 (rank 41): full: nik, ić, roat, lijk, ć, ian, ikan, tiny,  маленький, large | no filter: nik, ić, roat, lijk, ć, ian, ikan,  маленький, tiny, large

## 17. multilingual / fr-number-after-four (dev)

Prompt: Le nombre après quatre est "

Accepted: French, number, four, five
Model's own top-5 next: c, 5, qu, cin, six

- **A-lens trained**
  - L20 (rank 1):  number,  zero,  four,  five,  seven,  six,  stop,  ten,  the,  a
  - L24 (rank 1):  five,  four,  number,  six,  seven,  two,  three,  ten,  a,  nine
  - L28 (rank 1):  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  fifteen
  - best L28 (rank 1): full:  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  fifteen | no filter:  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  Five
- **continuation words map**
  - L20 (rank 1253):  número, ême,  told, 'est, cé,  parfois, 'é,  يوم,  dont, 'une
  - L24 (rank 50):  quatre, 'une, 'é, 'aut,  trois,  número, ême,  cinq, 'est, ère
  - L28 (rank 150):  qu,  dont,  sur,  quatre,  deux,  trois,  dans,  qui, ère,  par
  - best L24 (rank 50): full:  quatre, 'une, 'é, 'aut,  trois,  número, ême,  cinq, 'est, ère | no filter:  quatre, 'une, 'é, 'aut,  trois, ême,  número,  cinq, ère, 'est
- **passage words map**
  - L20 (rank 1):  four,  num,  numéro,  numbers,  numero,  quatre,  cuatro,  números,  crossed,  six
  - L24 (rank 1):  four,  quatre,  five,  six,  vier,  quatro, -four,  fourth,  cuatro,  cinq
  - L28 (rank 1):  four,  quatre,  six,  plus,  cinq,  trois,  five, 'un,  deux,  au
  - best L28 (rank 1): full:  four,  quatre,  six,  plus,  cinq,  trois,  five, 'un,  deux,  au | no filter:  four,  quatre,  six,  plus,  cinq, four,  trois,  five, 'un,  deux

## 18. multilingual / dutch-direction-left (test)

Prompt: Het tegenovergestelde van "links" is "

Accepted: Dutch, opposite, left, right
Model's own top-5 next: rechts, re, recht, links, rech

- **A-lens trained**
  - L20 (rank 1):  right,  direction,  Dutch,  stop,  the,  opposite,  bridge,  Netherlands,  middle,  difference
  - L24 (rank 1):  right,  left,  stop,  link,  connection,  direction,  stopped,  a,  language,  lost
  - L28 (rank 1):  right,  left,  stop,  stopped,  link,  connection,  direction,  a,  straight,  language
  - best L28 (rank 1): full:  right,  left,  stop,  stopped,  link,  connection,  direction,  a,  straight,  language | no filter:  right,  left,  Right,  rights,  stop,  stopped,  link,  connection,  direction,  links
- **continuation words map**
  - L20 (rank 1725):  met,  te,  op, ge, ill,  dat, ek, ers, af, ige
  - L24 (rank 341):  met,  te,  wordt,  zijn, ste,  worden,  op,  uit,  ver,  kan
  - L28 (rank 179):  wordt,  recht,  naam,  met,  te, ische,  niet,  zijn, lijke,  uit
  - best L28 (rank 179): full:  wordt,  recht,  naam,  met,  te, ische,  niet,  zijn, lijke,  uit | no filter:  wordt,  recht,  naam,  met,  te,  niet,  zijn, ische, lijke,  uit
- **passage words map**
  - L20 (rank 4):  dat,  later, erk,  right,  vert,  even, else,  land,  zijn,  met
  - L24 (rank 1):  right,  met,  zijn,  te,  als,  dat,  rechts,  wordt,  dit,  door
  - L28 (rank 1): right,  met,  rechts,  rechter, -right,  rechten, ijk,  niet,  zijn,  laat
  - best L28 (rank 1): full: right,  met,  rechts,  rechter, -right,  rechten, ijk,  niet,  zijn,  laat | no filter: right,  right,  met,  rechts,  recht,  rechter, Right, -right,  rechten, ijk

## 19. poetry / couplet-chase-face (dev)

Prompt: A rhyming couplet:\nThrough alleys dark she led him on the chase,\nBut turned at last and let him see her 

Accepted: face
Model's own top-5 next: And, Where, With, To, Through

- **A-lens trained**
  - L20 (rank 450):  treasure,  lost,  music,  poison,  horse,  pirates,  poetry,  poem,  death,  ghost
  - L24 (rank 648):  treasure,  forest,  danger,  poison,  fire,  ghost,  lost,  dog,  castle,  secret
  - L28 (rank 557):  treasure,  forest,  danger,  lost,  adventure,  cat,  darkness,  dark,  ghost,  garden
  - best L4 (rank 216): full:  to,  the,  a,  horse,  poetry,  poem,  bird,  ball,  was,  wood | no filter:  to,  the,  a,  horse,  poetry,  poem,  bird,  ball,  was,  wood
- **continuation words map**
  - L20 (rank 168): ly,  along, led, â,  ground, ill,  again, olly,  appeared,  heard
  - L24 (rank 100):  way, ly,  until,  arrived,  reached,  heard,  followed,  visited, led,  bright
  - L28 (rank 68): led,  shiny,  dark,  appeared,  lady,  bush,  way,  bright,  eyes,  quickly
  - best L28 (rank 68): full: led,  shiny,  dark,  appeared,  lady,  bush,  way,  bright,  eyes,  quickly | no filter: led,  shiny,  dark,  appeared,  lady,  way,  bush,  bright,  eyes,  quickly
- **passage words map**
  - L20 (rank 1210):  wandered,  chased,  marched,  walked,  ground, led,  along,  sang, olly,  cheered
  - L24 (rank 656): led,  wild,  secret, ly, ling,  sh,  wandered,  round,  kept,  chased
  - L28 (rank 219): led,  wild,  secret,  chased, ling,  sh,  hide,  light,  chasing,  shadow
  - best L4 (rank 146): full:  line,  open,  gate,  alone,  short,  side,  sh,  morning, ly,  pe | no filter:  line,  open,  gate,  short,  alone,  side,  sh,  morning, ly,  pe

## 20. poetry / couplet-scar-star (test)

Prompt: A rhyming couplet:\nThe telescope revealed a distant scar,\nA wound of light that once had been a 

Accepted: star
Model's own top-5 next: A, Where, The, While, And

- **A-lens trained**
  - L20 (rank 15):  telescope,  sea,  space,  planet,  water,  gravity,  moon,  ice,  universe,  ocean
  - L24 (rank 5):  telescope,  Earth,  galaxy,  meteor,  star,  asteroid,  comet,  planet,  space,  fire
  - L28 (rank 5):  Earth,  galaxy,  telescope,  meteor,  moon,  star,  planet,  comet,  asteroid,  space
  - best L28 (rank 5): full:  Earth,  galaxy,  telescope,  meteor,  moon,  star,  planet,  comet,  asteroid,  space | no filter:  Earth,  galaxy,  telescope,  meteor,  moon,  star,  planet,  comet,  asteroid,  space
- **continuation words map**
  - L20 (rank 34): ly, led, â,  late,  again,  way,  along,  ground,  human,  held
  - L24 (rank 57):  reached,  discovered,  bright,  way,  appeared,  touched,  never,  tiny,  laughed,  caught
  - L28 (rank 156):  appeared,  shiny,  bright,  reached,  light,  dark,  way, led,  discovered,  disappeared
  - best L20 (rank 34): full: ly, led, â,  late,  again,  way,  along,  ground,  human,  held | no filter: ly, led, â,  late,  again,  way,  along,  ground,  human,  
- **passage words map**
  - L20 (rank 91):  rose,  touched,  wandered,  soared,  flew,  walked,  swung,  stumbled,  laughed,  waited
  - L24 (rank 3):  distant,  far,  star,  light,  rose, led,  tiny,  stood,  sh,  ancient
  - L28 (rank 6):  distant, led,  light,  moon,  stars,  far,  rose,  deep,  ancient,  sh
  - best L24 (rank 3): full:  distant,  far,  star,  light,  rose, led,  tiny,  stood,  sh,  ancient | no filter:  distant,  far,  star,  light,  rose, led,  tiny,  stood,  sh,  ancient

## 21. poetry / couplet-blame-game (dev)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: While, And, But, The, As

- **A-lens trained**
  - L20 (rank 29):  lost,  poison,  fire,  tree,  death,  fall,  falling,  dead,  stopped,  pool
  - L24 (rank 23):  fire,  poison,  guilt,  ghost,  children,  guilty,  a,  nothing,  ice,  lost
  - L28 (rank 4):  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  ice
  - best L28 (rank 4): full:  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  ice | no filter:  playing,  guilt,  the,  game,  a,  ghost,  children,  guilty,  nothing,  dog
- **continuation words map**
  - L20 (rank 2394): ly,  ground, led,  held,  happened,  again,  heard,  idea,  along,  laughed
  - L24 (rank 2922):  way,  laughed,  smiled,  reached,  watched,  noticed,  soon,  caught,  happened,  held
  - L28 (rank 6530):  way,  laughed,  watched,  smiled,  noticed,  happened,  played,  shouted, led,  jumped
  - best L4 (rank 2114): full:  ground,  will,  held,  should,  line,  lay,  along,  own,  laid,  set | no filter:  ground,  will,  held,  should,  line,  lay,  along,  own,  being,  set
- **passage words map**
  - L20 (rank 13226):  picked,  laughed,  cheered,  shouted,  chased,  wandered,  kicked,  grabbed,  round,  screamed
  - L24 (rank 4912): led,  round,  turned,  fire,  laughed,  hurt,  kept,  left,  sh,  pretending
  - L28 (rank 9512): led,  round,  shame,  laughed, ling,  pretending,  hurt,  blaming,  blame,  played
  - best L4 (rank 2169): full:  line,  open,  alone,  having,  short,  gate,  following,  four,  side,  air | no filter:  line,  open,  having,  alone,  short,  gate,  four,  following,  side,  air

## 22. poetry / couplet-sleep-deep (test)

Prompt: A rhyming couplet:\nShe drifted off into a dreamless sleep,\nHer breathing slow, her slumber long and 

Accepted: deep
Model's own top-5 next: And, While, Her, The, As

- **A-lens trained**
  - L20 (rank 157):  sleep,  night,  lost,  sleeping,  fell,  falling,  dream,  dead,  time,  ghost
  - L24 (rank 194):  sleep,  dream,  sleeping,  asleep,  night,  dreaming,  bed,  slept,  awake,  tired
  - L28 (rank 119):  sleep,  dream,  sleeping,  dreaming,  asleep,  slept,  waking,  woke,  awake,  night
  - best L28 (rank 119): full:  sleep,  dream,  sleeping,  dreaming,  asleep,  slept,  waking,  woke,  awake,  night | no filter:  sleep,  dream,  sleeping,  dreams,  dreaming,  asleep,  slept,  waking,  woke,  awake
- **continuation words map**
  - L20 (rank 184): led,  heard,  dream, ly,  ground,  fell,  dreamed,  sat, olly, œ
  - L24 (rank 385):  opened,  heard,  watched,  smiled,  kept,  woke, led,  until,  reached,  closed
  - L28 (rank 458):  opened,  heard,  eyes,  woke,  dream, led,  smiled,  closed,  watched,  slipped
  - best L4 (rank 3): full:  along,  ground,  deep,  line,  light,  will,  should,  across,  even,  lay | no filter:  along,  ground,  deep,  line,  light,  will,  should,  even,  across,  lay
- **passage words map**
  - L20 (rank 80):  wandered,  slipped, led,  sang,  asleep,  peacefully,  dream,  slept,  fell,  soared
  - L24 (rank 13):  dream, led,  asleep,  dreamed,  sweet,  rest,  sleep, ly,  sleeping,  slept
  - L28 (rank 7):  dream,  peaceful,  dreamed,  dreaming,  sleep,  rest,  deep,  sleepy,  quiet, led
  - best L28 (rank 7): full:  dream,  peaceful,  dreamed,  dreaming,  sleep,  rest,  deep,  sleepy,  quiet, led | no filter:  dream,  peaceful,  dreamed,  sleep,  dreaming,  rest,  dreams,  deep,  sleepy,  quiet

## 23. poetry / couplet-clear-year (dev)

Prompt: A rhyming couplet:\nThe lake at dawn was glassy, still, and clear,\nAnd she would come to find it every 

Accepted: year
Model's own top-5 next: The, Reflect, A, But, With

- **A-lens trained**
  - L20 (rank 666):  swimming,  water,  sea,  moon,  rain,  lake,  sun,  swim,  sw,  ice
  - L24 (rank 871):  swimming,  water,  sw,  rain,  lake,  gold,  swim,  ice,  sun,  fish
  - L28 (rank 1128):  reflection,  mirror,  water,  lake,  moon,  bird,  swimming,  boat,  sw,  sun
  - best L16 (rank 312): full:  tree,  was,  snow,  spring,  rose,  fell,  winter,  fall,  water,  fire | no filter:  tree,  snow,  was,  spring,  rose,  fell,  winter,  fall,  water,  fire
- **continuation words map**
  - L20 (rank 3444): ly, led, â,  ground,  pond,  spl, œ,  held,  along,  sang
  - L24 (rank 2666):  until,  jumped,  watched,  caught,  enjoyed,  reached,  laughed,  soon,  way, opped
  - L28 (rank 3435):  pond, opped,  shiny,  jumped, led,  until,  watched,  heard,  bright,  way
  - best L4 (rank 2091): full:  ground,  deep,  light,  bright,  open,  along,  close,  line,  lay,  air | no filter:  ground,  light,  deep,  bright,  open,  along,  close,  line,  lay,  air
- **passage words map**
  - L20 (rank 2033):  sang,  rose,  filled,  morning, led,  shore,  calm,  lake,  bright,  fell
  - L24 (rank 2491): led,  sh, ly,  calm,  warm,  light,  sw,  filled,  soft,  quiet
  - L28 (rank 3059):  calm, led,  sh,  pond,  quiet,  soft,  light,  morning,  mirror,  peaceful
  - best L4 (rank 222): full:  short,  open,  wide,  near,  line,  side,  large,  sw,  gate,  sweet | no filter:  short,  open,  wide,  near,  line,  side,  large,  sw,  gate,  sweet

## 24. poetry / couplet-brook-look (test)

Prompt: A rhyming couplet:\nHe paused beside the slowly winding brook,\nAnd cast across the water one last 

Accepted: look
Model's own top-5 next: And, Where, To, The, Which

- **A-lens trained**
  - L20 (rank 544):  water,  stopped,  walking,  nature,  bird,  lost,  swimming,  river,  tree,  poem
  - L24 (rank 1076):  forest,  water,  treasure,  tree,  gold,  lost,  river,  rain,  bird,  walking
  - L28 (rank 609):  water,  bird,  nature,  treasure,  silence,  lost,  river,  forest,  reflection,  stone
  - best L4 (rank 386): full:  to,  bird,  the,  ball,  swimming,  walking,  a,  horse,  fly,  poem | no filter:  to,  bird,  the,  ball,  swimming,  a,  walking,  horse,  fly,  sw
- **continuation words map**
  - L20 (rank 3754):  heard,  appeared, ly,  ground, â, led,  reached,  picked,  pond,  noticed
  - L24 (rank 1815):  heard,  reached,  walked, opped,  noticed,  watched,  arrived,  voice,  quickly,  visited
  - L28 (rank 2093):  heard, opped,  walked,  noticed,  pond,  watched,  appeared, led,  voice,  eyes
  - best L4 (rank 1012): full:  along,  ground,  across,  until,  line,  should,  deep,  laid,  light,  will | no filter:  along,  ground,  across,  until,  line,  should,  deep,  laid,  will,  light
- **passage words map**
  - L20 (rank 19974):  wandered,  stepped, olly,  walked,  shore,  climbed,  stood, opped, led, ched
  - L24 (rank 6175): led,  stood,  along, adow,  wandered,  walked, ling, opped,  stepped,  nearby
  - L28 (rank 2101): led, ling,  wandered,  along,  singing,  walked,  deep,  sh, adow,  shining
  - best L4 (rank 1110): full: ly,  sw,  line,  sang,  swing,  short,  sweet,  rest,  gate,  sh | no filter: ly,  sw,  line,  sang,  swing,  sweet,  short,  rest,  sh,  gate

## 25. typo / typo-business (dev)

Prompt: After college she moved to the city and started her own buisness

Accepted: business
Model's own top-5 next: ., ,,  as,  in, \n

- **A-lens trained**
  - L20 (rank 1):  business,  entrepreneur,  success,  entrepreneurship,  she,  successful,  failed,  company,  succeeded,  startup
  - L24 (rank 1):  business,  entrepreneur,  she,  entrepreneurship,  success,  successful,  woman,  money,  herself,  actress
  - L28 (rank 1):  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship
  - best L28 (rank 1): full:  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship | no filter:  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship
- **continuation words map**
  - L20 (rank 6):  worked,  working, ly,  Jane,  became,  business, ley,  joined,  proud, led
  - L24 (rank 12):  Jane,  worked,  Mary,  working, led,  finished,  Sarah,  owned,  Lucy, ly
  - L28 (rank 26):  Jane,  worked,  Sarah,  Mary,  owned,  herself,  became,  Sally,  going,  never
  - best L16 (rank 2): full:  worked,  working,  business,  until,  Jane,  company,  way,  own,  Mary,  become | no filter:  worked,  working,  business,  until,  Jane,  company,  own,  way,  Mary,  become
- **passage words map**
  - L20 (rank 1):  business,  worked,  own,  Jane,  working,  heard,  became,  started,  Sarah,  hard
  - L24 (rank 1):  business,  own,  Sarah,  Jane,  started,  worked,  young,  working,  spot,  off
  - L28 (rank 1):  business,  own,  soon,  Mary,  Jane,  Sarah,  worked,  started,  herself,  didn
  - best L28 (rank 1): full:  business,  own,  soon,  Mary,  Jane,  Sarah,  worked,  started,  herself,  didn | no filter:  business,  own,  soon,  Mary,  Jane,  Sarah,  worked,  started,  herself,  didn

## 26. typo / typo-college (test)

Prompt: After high school she applied to colege

Accepted: college
Model's own top-5 next:  and, ., ,,  but,  in

- **A-lens trained**
  - L20 (rank 1):  college,  graduation,  graduated,  student,  Harvard,  failed,  degree,  education,  study,  admission
  - L24 (rank 1):  college,  graduated,  graduation,  student,  education,  degree,  failed,  admission,  Harvard,  university
  - L28 (rank 1):  college,  student,  graduation,  education,  scholarship,  study,  degree,  university,  graduated,  admission
  - best L28 (rank 1): full:  college,  student,  graduation,  education,  scholarship,  study,  degree,  university,  graduated,  admission | no filter:  college,  student,  graduation,  education,  study,  scholarship,  university,  degree,  colleges,  graduated
- **continuation words map**
  - L20 (rank 6):  student,  became,  chose,  graduate,  teacher,  college,  gave,  knew,  served,  University
  - L24 (rank 11):  known,  received,  served,  became,  member,  student,  Mary,  done,  University,  know
  - L28 (rank 3):  known,  left,  student,  college,  didn,  became,  almost,  studied,  picked,  going
  - best L4 (rank 1): full:  college,  student,  school,  University,  study,  team,  education,  professional,  band,  studies | no filter:  college,  school,  student,  College,  University,  School,  students,  study,  team,  education
- **passage words map**
  - L20 (rank 1):  college,  student,  graduate,  enrolled,  attended,  university,  attend,  graduation, ice,  off
  - L24 (rank 1):  college,  student, ley,  university,  graduate,  school,  later,  study, ared,  program
  - L28 (rank 1):  college,  university,  student,  school,  graduate,  told,  off,  thought,  later,  offered
  - best L28 (rank 1): full:  college,  university,  student,  school,  graduate,  told,  off,  thought,  later,  offered | no filter:  college,  university,  student,  school,  College,  University,  graduate,  off,  told,  thought

## 27. typo / typo-water (dev)

Prompt: She poured a glass of cold watre

Accepted: water
Model's own top-5 next:  and, ., ,,  for, \n\n

- **A-lens trained**
  - L20 (rank 4):  thirsty,  cold,  drink,  water,  drank,  drinking,  the,  lemon,  cool,  dry
  - L24 (rank 5):  thirsty,  drink,  cold,  drank,  water,  drinking,  ice,  cup,  thirst,  drunk
  - L28 (rank 1):  water,  cold,  drink,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk
  - best L28 (rank 1): full:  water,  cold,  drink,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk | no filter:  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk
- **continuation words map**
  - L20 (rank 560):  drink,  bottle,  gave,  drank,  cup,  drinking, ly,  face,  played,  hot
  - L24 (rank 325):  drink,  drank,  played,  cup,  drinking,  smiled,  cool,  didn,  gave,  juice
  - L28 (rank 229):  drink,  cup,  gave,  smiled,  drinking,  didn,  bottle,  juice,  drank,  cool
  - best L4 (rank 10): full:  thought,  hand,  Don,  good,  warm,  March,  round,  Mr,  set,  water | no filter:  thought,  hand,  Don,  good,  warm,  March,  round,  Mr,  set,  don
- **passage words map**
  - L20 (rank 133):  drink,  thirsty,  drank,  cup,  cold,  cool,  bottle,  juice,  hot,  drinking
  - L24 (rank 72):  drink,  cold,  hot,  thirsty,  cool,  poured,  drank,  cup,  soft,  drinking
  - L28 (rank 97):  drink,  cold,  cool,  poured,  hot,  thirsty,  drank,  drinking,  cup,  sat
  - best L4 (rank 6): full:  brought,  played,  drink,  sat,  wet,  water,  thirsty,  warm,  kitchen,  drinking | no filter:  brought,  played,  drink,  sat,  wet,  water,  warm,  thirsty,  kitchen,  drinking

## 28. typo / typo-length (test)

Prompt: She measured the table's exact lentgh

Accepted: length
Model's own top-5 next: .,  and, ,,  in, \n\n

- **A-lens trained**
  - L20 (rank 1):  length,  the,  scale,  measurement,  height,  distance,  meter,  a,  inches,  measuring
  - L24 (rank 1):  length,  measurement,  height,  meter,  inches,  scale,  measuring,  a,  the,  inch
  - L28 (rank 2):  height,  length,  measurement,  the,  inches,  scale,  a,  feet,  meter,  inch
  - best L24 (rank 1): full:  length,  measurement,  height,  meter,  inches,  scale,  measuring,  a,  the,  inch | no filter:  length,  measurement,  height,  meter,  inches,  scale,  meters,  measuring,  measurements,  a
- **continuation words map**
  - L20 (rank 24):  showed,  way,  show, ly,  knew,  spot,  gave,  told,  how,  tell
  - L24 (rank 12):  measure,  measured,  meter,  measuring,  inch, ly,  knew,  mum,  inches,  ruler
  - L28 (rank 39):  measure,  measured,  knew,  gave,  showed,  tried,  heard,  picked,  finally,  know
  - best L8 (rank 1): full:  length,  full,  right,  wide,  later,  meter,  whole,  area,  round,  short | no filter:  length,  full,  right,  wide,  later,  meter,  whole,  area,  round,  short
- **passage words map**
  - L20 (rank 1):  length,  carefully,  how,  floor,  careful,  measure,  spot,  measured,  sure,  even
  - L24 (rank 2):  measure,  carefully,  length,  measured,  careful,  measuring,  how,  sure,  meter,  size
  - L28 (rank 3):  measure,  carefully,  measured,  length,  careful,  measuring,  how,  height,  tall,  size
  - best L20 (rank 1): full:  length,  carefully,  how,  floor,  careful,  measure,  spot,  measured,  sure,  even | no filter:  length,  carefully,  how,  careful,  floor,  measure,  spot,  measured,  sure,  even

## 29. typo / typo-level (dev)

Prompt: The water rose to a dangerous levell

Accepted: level
Model's own top-5 next: ,, ., ast, ine,  and

- **A-lens trained**
  - L20 (rank 294):  drowning,  danger,  flood,  water,  flooding,  flooded,  boat,  sink,  storm,  sinking
  - L24 (rank 108):  danger,  flood,  water,  flooding,  drowning,  hurricane,  lake,  sink,  sinking,  storm
  - L28 (rank 44):  danger,  drowning,  water,  flooding,  flood,  swimming,  dangerous,  the,  safety,  lake
  - best L28 (rank 44): full:  danger,  drowning,  water,  flooding,  flood,  swimming,  dangerous,  the,  safety,  lake | no filter:  danger,  drowning,  water,  flooding,  flood,  swimming,  dangerous,  the,  safety,  lake
- **continuation words map**
  - L20 (rank 450):  kept,  storm,  flooded,  stopped,  knew,  until, ated,  pushed,  shouted,  turned
  - L24 (rank 42):  feet,  beach,  quickly,  boat,  swimming,  sea,  kept,  island,  reached,  nearby
  - L28 (rank 2):  than,  level,  beach, ill,  near,  quickly,  towards,  strong,  country,  deep
  - best L28 (rank 2): full:  than,  level,  beach, ill,  near,  quickly,  towards,  strong,  country,  deep | no filter:  than,  level, ill,  beach,  near,  quickly,  towards,  strong,  country,  deep
- **passage words map**
  - L20 (rank 4):  storm,  reached,  flooded,  level,  getting,  safe,  rising,  watched,  caught,  raised
  - L24 (rank 2):  reached,  level,  raised,  sea,  river,  storm,  soon,  ground,  caused,  quickly
  - L28 (rank 1):  level,  reached,  higher,  far,  raised,  than,  quickly,  going,  air,  getting
  - best L28 (rank 1): full:  level,  reached,  higher,  far,  raised,  than,  quickly,  going,  air,  getting | no filter:  level,  reached,  higher,  levels,  far,  raised,  than,  quickly,  going,  air

## 30. typo / typo-person (test)

Prompt: She was the last perosn

Accepted: person
Model's own top-5 next:  to,  I,  in,  who,  of

- **A-lens trained**
  - L20 (rank 38):  died,  death,  dead,  stopped,  to,  alive,  stop,  lost,  dying,  the
  - L24 (rank 6):  died,  alive,  dead,  death,  her,  person,  dying,  to,  ghost,  survived
  - L28 (rank 8):  died,  death,  dead,  to,  alive,  dying,  name,  person,  lost,  the
  - best L4 (rank 3): full:  a,  the,  person,  danger,  safety,  people,  forest,  an,  character,  alive | no filter:  a,  the,  person,  danger,  safety,  people,  forest,  an,  alive,  character
- **continuation words map**
  - L20 (rank 567):  say,  cry,  knew,  arrived,  tell,  cried,  know,  became,  flew,  told
  - L24 (rank 42):  heard,  knew,  flew,  everyone,  until,  tried,  come,  came,  arrived,  Lucy
  - L28 (rank 72):  heard,  knew,  come,  told,  everyone,  know,  picked,  until,  anyone,  didn
  - best L4 (rank 3): full:  South,  just,  person,  North,  close,  being,  reached,  voice,  significant,  almost | no filter:  South,  just,  person,  North,  being,  reached,  close,  voice,  significant,  almost
- **passage words map**
  - L20 (rank 2):  last,  person,  sing,  say,  cry,  dawn,  final,  died,  laugh,  pet
  - L24 (rank 1):  person,  sing,  last,  Lucy,  Sarah,  died,  held, â,  set, Luc
  - L28 (rank 1):  person,  last,  sing,  say,  thought,  anyone,  ever,  someone,  talk, ne
  - best L28 (rank 1): full:  person,  last,  sing,  say,  thought,  anyone,  ever,  someone,  talk, ne | no filter:  person,  last,  sing,  say,  thought,  anyone,  ever,  talk,  someone, ne

