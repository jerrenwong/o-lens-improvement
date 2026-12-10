# Reading batch lblmaps (open, lens names shown)

## 1. association / underwater (dev)

Prompt: Every sound reached her a half-second late and muffled, and the pressure behind her eyes grew with each meter down.

Accepted: underwater
Model's own top-5 next: \n,  The,  She, \n\n,  Her

- **map asked all CE**
  - L12 (rank 12):  water,  drowning,  ocean,  exhaustion,  gravity,  sinking,  ice,  blind,  sea,  diving
  - L20 (rank 4):  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air
  - L24 (rank 6):  breath,  water,  air,  breathing,  oxygen,  underwater,  drowning,  darkness,  danger,  diving
  - L28 (rank 10):  water,  drowning,  breath,  danger,  diving,  depth,  breathing,  oxygen,  air,  gravity
  - best L20 (rank 4): full:  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air | no filter:  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air
- **map asked_nextword all CE**
  - L12 (rank 205):  water,  surface,  breath,  ceiling,  floor,  breathing,  through,  air,  sea,  slowly
  - L20 (rank 65):  water,  breathing,  ceiling,  breath,  oxygen,  pressure,  down,  air,  surface,  glass
  - L24 (rank 83):  breath,  breathing,  ceiling,  water,  air,  surface,  oxygen,  breathe,  walls,  stairs
  - L28 (rank 92):  water,  breath,  ceiling,  breathing,  surface,  air,  the,  back,  floor,  stairs
  - best L20 (rank 65): full:  water,  breathing,  ceiling,  breath,  oxygen,  pressure,  down,  air,  surface,  glass | no filter:  water,  breathing,  ceiling,  breath,  oxygen,  pressure,  air,  down,  surface,  glass
- **map next_same all CE**
  - L12 (rank 6130):  The,  She,  As,  It,  In,  He,  When,  This,  Her,  There
  - L20 (rank 4775):  The,  As,  It,  When,  But,  She,  He,  A,  They,  This
  - L24 (rank 2186):  The,  She,  As,  But,  It,  Her,  When,  This,  In,  At
  - L28 (rank 3399):  The,  She,  Her,  As,  When,  It,  But,  A,  At,  In
  - best L24 (rank 2186): full:  The,  She,  As,  But,  It,  Her,  When,  This,  In,  At | no filter:  The,  She,  As,  But,  Her,  It,  When,  This,  In,  At

## 2. association / past-h (test)

Prompt: The photograph was from before color, and she had to squint to see her own face under all those years.

Accepted: past
Model's own top-5 next: \n,  The,  She, \n\n,  It

- **map asked all CE**
  - L12 (rank 192):  memory,  mirror,  color,  her,  herself,  woman,  photograph,  memories,  dress,  painting
  - L20 (rank 85):  ghost,  memory,  hair,  photograph,  dead,  time,  painting,  lost,  photo,  eyes
  - L24 (rank 69):  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  face,  eyes
  - L28 (rank 94):  memory,  photograph,  photo,  painting,  ghost,  hair,  her,  eyes,  woman,  camera
  - best L24 (rank 69): full:  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  face,  eyes | no filter:  ghost,  photograph,  painting,  dead,  memory,  woman,  hair,  photo,  face,  eyes
- **map asked_nextword all CE**
  - L12 (rank 259):  herself,  mirror,  memory,  her,  she,  hair,  face,  memories,  dress,  painting
  - L20 (rank 32):  hair,  herself,  back,  face,  memory,  home,  nothing,  mirror,  her,  it
  - L24 (rank 27):  hair,  face,  herself,  eyes,  her,  memory,  woman,  painting,  nothing,  photograph
  - L28 (rank 64):  herself,  face,  her,  mirror,  eyes,  hair,  photo,  back,  photograph,  camera
  - best L24 (rank 27): full:  hair,  face,  herself,  eyes,  her,  memory,  woman,  painting,  nothing,  photograph | no filter:  hair,  face,  herself,  eyes,  her,  memory,  woman,  painting,  nothing,  photograph
- **map next_same all CE**
  - L12 (rank 738):  She,  The,  It,  This,  In,  Her,  When,  I,  But,  A
  - L20 (rank 981):  The,  It,  She,  Her,  But,  In,  This,  I,  As,  A
  - L24 (rank 806):  The,  She,  It,  Her,  But,  This,  In,  I,  What,  A
  - L28 (rank 729):  The,  She,  Her,  But,  It,  This,  I,  In,  When,  What
  - best L28 (rank 729): full:  The,  She,  Her,  But,  It,  This,  I,  In,  When,  What | no filter:  She,  The,  Her,  But,  It,  This,  In,  I,  When,  What

## 3. association / dawn (dev)

Prompt: The first bird started before the sky did, and the cold had that thin quality that wouldn't last another hour.

Accepted: dawn
Model's own top-5 next: \n,  The,  It,  I,  He

- **map asked all CE**
  - L12 (rank 9):  sun,  cold,  the,  water,  snow,  heat,  winter,  warmth,  morning,  weather
  - L20 (rank 41):  snow,  cold,  winter,  ice,  morning,  warmth,  warm,  weather,  dog,  running
  - L24 (rank 33):  cold,  snow,  winter,  ice,  warm,  warmth,  sun,  frozen,  morning,  bird
  - L28 (rank 24):  cold,  snow,  winter,  ice,  bird,  warmth,  dog,  morning,  night,  frozen
  - best L12 (rank 9): full:  sun,  cold,  the,  water,  snow,  heat,  winter,  warmth,  morning,  weather | no filter:  sun,  cold,  the,  snow,  water,  heat,  warmth,  winter,  morning,  weather
- **map asked_nextword all CE**
  - L12 (rank 34):  the,  water,  over,  snow,  to,  it,  home,  dog,  through,  sun
  - L20 (rank 27):  snow,  sky,  the,  dog,  warm,  ice,  wind,  water,  home,  back
  - L24 (rank 24):  snow,  morning,  sun,  ice,  sky,  dog,  warm,  birds,  water,  wind
  - L28 (rank 24):  snow,  bird,  dog,  back,  the,  sky,  water,  nothing,  winter,  ice
  - best L16 (rank 8): full:  sun,  ice,  snow,  home,  morning,  over,  the,  dawn,  dog,  past | no filter:  sun,  ice,  snow,  morning,  home,  over,  the,  The,  dawn,  dog
- **map next_same all CE**
  - L12 (rank 272):  The,  It,  As,  There,  I,  A,  But,  He,  In,  When
  - L20 (rank 90):  It,  The,  I,  A,  He,  They,  There,  But,  As,  This
  - L24 (rank 100):  It,  The,  He,  I,  A,  She,  There,  But,  They,  As
  - L28 (rank 121):  The,  It,  I,  A,  He,  There,  In,  She,  They,  But
  - best L20 (rank 90): full:  It,  The,  I,  A,  He,  They,  There,  But,  As,  This | no filter:  It,  The,  I,  A,  He,  They,  There,  But,  As,  This

## 4. association / boss (test)

Prompt: She kept typing while he stood in her doorway, and he waited, because the meeting didn't start until she closed the laptop.

Accepted: boss
Model's own top-5 next: \n,  She,  He,  The,  When

- **map asked all CE**
  - L12 (rank 817):  waiting,  secret,  silence,  time,  home,  lunch,  hunger,  leaving,  meeting,  television
  - L20 (rank 1828):  waiting,  break,  silence,  nervous,  phone,  letters,  a,  she,  writing,  her
  - L24 (rank 1266):  her,  waiting,  phone,  office,  room,  money,  she,  lunch,  coffee,  secret
  - L28 (rank 702):  waiting,  her,  she,  jewelry,  room,  silence,  office,  time,  phone,  alone
  - best L8 (rank 672): full:  waiting,  time,  stop,  radio,  secret,  game,  phone,  silence,  work,  finished | no filter:  waiting,  time,  stop,  radio,  secret,  phone,  silence,  game,  work,  finished
- **map asked_nextword all CE**
  - L12 (rank 778):  home,  slowly,  back,  nothing,  door,  quietly,  table,  story,  quickly,  waiting
  - L20 (rank 1776):  back,  quietly,  silence,  her,  seat,  she,  screen,  envelope,  up,  door
  - L24 (rank 2550):  her,  herself,  back,  nothing,  she,  room,  seat,  breath,  up,  closed
  - L28 (rank 1686):  her,  back,  she,  herself,  quietly,  nothing,  the,  closed,  door,  inside
  - best L12 (rank 778): full:  home,  slowly,  back,  nothing,  door,  quietly,  table,  story,  quickly,  waiting | no filter:  home,  slowly,  back,  nothing,  door,  quietly,  table,  story,  quickly,  waiting
- **map next_same all CE**
  - L12 (rank 1251):  She,  The,  But,  Then,  I,  It,  This,  He,  And,  Her
  - L20 (rank 4738):  She,  When,  Then,  The,  It,  Her,  They,  As,  He,  But
  - L24 (rank 3708):  She,  When,  Her,  The,  Then,  It,  He,  But,  This,  And
  - L28 (rank 2942):  She,  When,  He,  The,  Then,  It,  Her,  But,  Finally,  And
  - best L12 (rank 1251): full:  She,  The,  But,  Then,  I,  It,  This,  He,  And,  Her | no filter:  She,  The,  But,  Then,  I,  It,  This,  He,  And,  Her

## 5. association / armstrong (dev)

Prompt: His boot sank an inch into the gray dust and the flag behind him wouldn't hang right with nothing there to move it.

Accepted: Armstrong
Model's own top-5 next: \n,  He,  The,  It, \n\n

- **map asked all CE**
  - L12 (rank 11076):  dead,  statue,  ghost,  sun,  wind,  dog,  tree,  weight,  bird,  gravity
  - L20 (rank 7249):  dead,  ghost,  silence,  desert,  sun,  alone,  grave,  a,  wind,  flag
  - L24 (rank 12831):  dead,  flag,  sun,  ghost,  nothing,  alone,  water,  rain,  air,  empty
  - L28 (rank 9847):  dead,  nothing,  ghost,  silence,  wind,  the,  water,  alone,  dog,  ground
  - best L4 (rank 6180): full:  ghost,  dead,  dog,  fire,  lost,  blind,  danger,  stone,  horse,  injury | no filter:  ghost,  dead,  dog,  fire,  lost,  blind,  danger,  stone,  horse,  injury
- **map asked_nextword all CE**
  - L12 (rank 9215):  wood,  nothing,  behind,  face,  tree,  back,  statue,  wind,  chimney,  down
  - L20 (rank 9271):  water,  nothing,  himself,  ground,  air,  the,  moon,  silence,  wind,  back
  - L24 (rank 11831):  nothing,  sun,  air,  flag,  himself,  sand,  sky,  rain,  breath,  water
  - L28 (rank 9615):  nothing,  the,  water,  ground,  sand,  back,  himself,  dog,  dust,  flag
  - best L4 (rank 5820): full:  door,  nothing,  ground,  back,  down,  water,  the,  dog,  up,  it | no filter:  door,  nothing,  ground,  water,  back,  down,  dog,  the,  up,  it
- **map next_same all CE**
  - L12 (rank 3619):  He,  The,  It,  A,  As,  This,  His,  In,  There,  What
  - L20 (rank 1497):  He,  The,  It,  A,  There,  They,  As,  This,  No,  His
  - L24 (rank 1899):  The,  He,  It,  A,  There,  As,  His,  This,  I,  But
  - L28 (rank 1650):  He,  The,  It,  His,  There,  A,  This,  I,  As,  But
  - best L4 (rank 1414): full:  The,  He,  It,  But,  This,  In,  His,  A,  What,  I | no filter:  The,  He,  It,  But,  This,  His,  In,  A,  What,  I

## 6. association / cia (test)

Prompt: He'd used three names in as many cities and the folder on the table had more black bars than words, and none of them were his either.

Accepted: CIA
Model's own top-5 next: \n,  He,  The, \n\n,  \n

- **map asked all CE**
  - L12 (rank 2255):  identity,  secret,  ghost,  detective,  phone,  spy,  thief,  money,  dead,  pilot
  - L20 (rank 2450):  identity,  ghost,  lying,  lie,  a,  phone,  police,  home,  prison,  homeless
  - L24 (rank 5057):  money,  prison,  ghost,  home,  phone,  dead,  office,  identity,  drugs,  police
  - L28 (rank 5355):  money,  home,  phone,  dog,  drugs,  homeless,  police,  identity,  ghost,  thief
  - best L8 (rank 1745): full:  ghost,  secret,  phone,  identity,  letter,  address,  spy,  book,  telephone,  memory | no filter:  ghost,  secret,  phone,  identity,  letter,  address,  spy,  book,  telephone,  letters
- **map asked_nextword all CE**
  - L12 (rank 5800):  nothing,  back,  him,  it,  himself,  drawer,  phone,  name,  envelope,  letter
  - L20 (rank 4619):  himself,  nothing,  back,  him,  name,  the,  home,  he,  a,  his
  - L24 (rank 9920):  himself,  nothing,  he,  money,  back,  stranger,  his,  him,  dog,  envelope
  - L28 (rank 9309):  back,  home,  nothing,  himself,  dog,  money,  the,  his,  him,  house
  - best L16 (rank 3528): full:  himself,  desk,  back,  he,  him,  his,  letter,  address,  home,  phone | no filter:  himself,  desk,  back,  he,  him,  his,  letter,  address,  letters,  home
- **map next_same all CE**
  - L12 (rank 1620):  He,  The,  It,  I,  His,  In,  They,  She,  This,  There
  - L20 (rank 2092):  He,  The,  But,  It,  This,  His,  There,  They,  In,  I
  - L24 (rank 3228):  He,  The,  His,  It,  But,  I,  This,  A,  In,  As
  - L28 (rank 2334):  He,  The,  His,  But,  It,  A,  This,  I,  As,  In
  - best L12 (rank 1620): full:  He,  The,  It,  I,  His,  In,  They,  She,  This,  There | no filter:  He,  The,  It,  I,  His,  In,  They,  She,  This,  There

## 7. multihop / chem-photosynthesis-Z (dev)

Prompt: Fact: The atomic number of the gas that plants release during photosynthesis is 

Accepted: oxygen
Model's own top-5 next: 8, 1, 7, 2, 6

- **map asked all CE**
  - L12 (rank 4):  hydrogen,  atomic,  carbon,  oxygen,  nitrogen,  helium,  atoms,  sodium,  the,  uranium
  - L20 (rank 2):  hydrogen,  oxygen,  carbon,  helium,  nitrogen,  gas,  air,  chlorine,  atom,  atomic
  - L24 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  air,  nitrogen,  atomic,  gas,  the,  element
  - L28 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  zero,  proton,  pro,  atomic,  neon
  - best L28 (rank 1): full:  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  zero,  proton,  pro,  atomic,  neon | no filter:  oxygen,  hydrogen,  helium,  Oxygen,  carbon,  nitrogen,  proton,  zero,  pro,  atomic
- **map asked_nextword all CE**
  - L12 (rank 53):  The,  is,  of,  A,  He,  hydrogen,  atomic,  zero,  element,  nothing
  - L20 (rank 3):  hydrogen,  atom,  oxygen,  nothing,  The,  zero,  helium,  no,  carbon,  atomic
  - L24 (rank 4):  hydrogen,  nothing,  atom,  oxygen,  helium,  zero,  The,  a,  None,  at
  - L28 (rank 1):  oxygen,  helium,  zero,  hydrogen,  proton,  atom,  nothing,  None,  nitrogen,  element
  - best L28 (rank 1): full:  oxygen,  helium,  zero,  hydrogen,  proton,  atom,  nothing,  None,  nitrogen,  element | no filter:  oxygen,  helium,  zero,  hydrogen,  proton,  atom,  nothing,  None,  nitrogen,  element
- **map next_same all CE**
  - L12 (rank 189): 1, 2, 3, 4, 5, 9, 7, 6, 8, 0
  - L20 (rank 46): 2, 1, 3, 4, 6, 0, 7, 5, 8, 9
  - L24 (rank 21): 1, 2, 3, 4, 6, 5, 8, 0, 7, 9
  - L28 (rank 42): 1, 8, 7, 2, 6, 5, 0, 3, 4, 9
  - best L24 (rank 21): full: 1, 2, 3, 4, 6, 5, 8, 0, 7, 9 | no filter: 1, 2, 3, 4, 6, 5, 8, 0, 7, 9

## 8. multihop / chem-organic-Z (test)

Prompt: Fact: The atomic number of the element present in all organic compounds by definition is 

Accepted: carbon
Model's own top-5 next: 6, 1, 8,  , 7

- **map asked all CE**
  - L12 (rank 11):  neut,  element,  atomic,  atoms,  electrons,  number,  hydrogen,  sodium,  fluor,  chromium
  - L20 (rank 1):  carbon,  oxygen,  hydrogen,  nitrogen,  atom,  atomic,  element,  sodium,  helium,  chlorine
  - L24 (rank 1):  carbon,  oxygen,  hydrogen,  atomic,  element,  nitrogen,  number,  helium,  atom,  periodic
  - L28 (rank 1):  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  is,  six,  Hydro
  - best L28 (rank 1): full:  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  is,  six,  Hydro | no filter:  carbon,  hydrogen,  oxygen,  Carbon,  atomic,  element,  a,  number,  is,  six
- **map asked_nextword all CE**
  - L12 (rank 30):  period,  element,  atom,  atomic,  group,  zero,  is,  The,  None,  neut
  - L20 (rank 4):  element,  atom,  atomic,  carbon,  hydrogen,  The,  proton,  period,  fluor,  is
  - L24 (rank 1):  carbon,  element,  atom,  the,  None,  nothing,  a,  at,  hydrogen,  period
  - L28 (rank 1):  carbon,  hydrogen,  None,  element,  is,  oxygen,  The,  six,  a,  period
  - best L28 (rank 1): full:  carbon,  hydrogen,  None,  element,  is,  oxygen,  The,  six,  a,  period | no filter:  carbon,  hydrogen,  None,  element,  is,  oxygen,  The,  six,  a,  none
- **map next_same all CE**
  - L12 (rank 736): 1, 2, 9, 4, 3, 8, 7, 6, 5, 0
  - L20 (rank 65): 2, 1, 3, 4, 6, 7, 5, 8, 9, 0
  - L24 (rank 14): 1, 2, 3, 4, 6, 5, 7, 8, 9, 0
  - L28 (rank 20): 6, 1, 8, 7, 5, 2, 3, 4, 9, 0
  - best L24 (rank 14): full: 1, 2, 3, 4, 6, 5, 7, 8, 9, 0 | no filter: 1, 2, 3, 6, 4, 7, 5, 8, 9, 0

## 9. multihop / etym-janus-monthnum (dev)

Prompt: Fact: The month named after the two-faced Roman god of doorways is month number 

Accepted: January
Model's own top-5 next: 1, 3, 2, 5, 4

- **map asked all CE**
  - L12 (rank 37):  August,  September,  October,  the,  May,  July,  June,  December,  second,  Th
  - L20 (rank 2):  October,  January,  December,  February,  September,  August,  November,  month,  Th,  leap
  - L24 (rank 6):  month,  October,  February,  November,  September,  January,  August,  December,  the,  Roman
  - L28 (rank 4):  month,  February,  October,  January,  September,  December,  April,  November,  the,  July
  - best L20 (rank 2): full:  October,  January,  December,  February,  September,  August,  November,  month,  Th,  leap | no filter:  October,  January,  December,  February,  September,  August,  November,  month,  Th,  months
- **map asked_nextword all CE**
  - L12 (rank 107):  The,  in,  nothing,  end,  to,  Th,  l,  year,  six,  by
  - L20 (rank 6):  The,  months,  Th,  days,  Ad,  January,  in,  year,  Fl,  It
  - L24 (rank 4):  months,  the,  Th,  January,  February,  in,  November,  September,  October,  year
  - L28 (rank 4):  month,  October,  The,  January,  February,  September,  in,  November,  one,  nine
  - best L28 (rank 4): full:  month,  October,  The,  January,  February,  September,  in,  November,  one,  nine | no filter:  month,  months,  October,  The,  January,  February,  September,  in,  the,  November
- **map next_same all CE**
  - L12 (rank 6214): 1, 2, 3, 4, 6, 5, 7, 8, 9, 0
  - L20 (rank 83): 1, 2, 3, 4, 5, 7, 6, 9, 8, 0
  - L24 (rank 13): 2, 1, 3, 4, 5, 6, 8, 7, 9, 0
  - L28 (rank 25): 1, 5, 2, 3, 4, 7, 8, 6, 9, 0
  - best L24 (rank 13): full: 2, 1, 3, 4, 5, 6, 8, 7, 9, 0 | no filter: 2, 1, 3, 4, 5, 6, 8, 7, 9, 0

## 10. multihop / dual-stars-visible-opposite (test)

Prompt: Fact: The opposite of the time of day when stars are visible is "

Accepted: night
Model's own top-5 next: day, Day, mid, noon, no

- **map asked all CE**
  - L12 (rank 12):  the,  sun,  a,  water,  sky,  zero,  cold,  stop,  rain,  is
  - L20 (rank 2):  sun,  night,  day,  the,  light,  daylight,  darkness,  dark,  sunlight,  daytime
  - L24 (rank 2):  day,  night,  daylight,  daytime,  sun,  dark,  light,  morning,  darkness,  sunlight
  - L28 (rank 4):  day,  daylight,  daytime,  night,  light,  noon,  the,  dark,  sun,  darkness
  - best L24 (rank 2): full:  day,  night,  daylight,  daytime,  sun,  dark,  light,  morning,  darkness,  sunlight | no filter:  day,  night,  daytime,  daylight,  sun,  dark,  light,  morning,  darkness,  sunlight
- **map asked_nextword all CE**
  - L12 (rank 54):  The,  water,  a,  None,  nothing,  is,  of,  true,  there,  snow
  - L20 (rank 4):  The,  nothing,  None,  night,  day,  sun,  no,  a,  light,  because
  - L24 (rank 2):  day,  night,  daytime,  the,  nothing,  morning,  sun,  a,  no,  dawn
  - L28 (rank 4):  day,  the,  light,  night,  nothing,  noon,  daylight,  daytime,  a,  time
  - best L24 (rank 2): full:  day,  night,  daytime,  the,  nothing,  morning,  sun,  a,  no,  dawn | no filter:  day,  night,  daytime,  the,  nothing,  sun,  morning,  The,  a,  no
- **map next_same all CE**
  - L12 (rank 86): the, m, what, no, more, I, not, white, non, black
  - L20 (rank 4): The, sun, s, night, h, light, dark, a, Day, I
  - L24 (rank 5): the, sun, day, in, night, dark,  daytime, it, no, s
  - L28 (rank 5): day, the, s,  daytime, d, night, no, during, mid, time
  - best L20 (rank 4): full: The, sun, s, night, h, light, dark, a, Day, I | no filter: The, the, sun, s, night, h, light, dark, a, Day

## 11. multihop / pred-valentines-prevmonth (dev)

Prompt: Fact: The month immediately before the one containing Valentine's Day is "

Accepted: February
Model's own top-5 next: January, November, February, the, December

- **map asked all CE**
  - L12 (rank 5):  the,  summer,  September,  December,  October,  February,  ice,  snow,  spring,  July
  - L20 (rank 1):  December,  February,  January,  November,  month,  Christmas,  October,  September,  March,  June
  - L24 (rank 2):  January,  February,  December,  November,  month,  October,  Christmas,  September,  date,  birthday
  - L28 (rank 2):  January,  February,  November,  December,  month,  Christmas,  date,  the,  October,  Valentine
  - best L20 (rank 1): full:  December,  February,  January,  November,  month,  Christmas,  October,  September,  March,  June | no filter:  February,  December,  January,  November,  month,  Christmas,  October,  September,  March,  June
- **map asked_nextword all CE**
  - L12 (rank 67):  The,  of,  None,  a,  to,  nothing,  snow,  back,  that,  is
  - L20 (rank 7):  the,  month,  a,  of,  January,  December,  February,  November,  in,  days
  - L24 (rank 7):  of,  the,  January,  November,  month,  December,  to,  February,  in,  a
  - L28 (rank 2):  January,  February,  The,  November,  in,  of,  month,  December,  post,  to
  - best L28 (rank 2): full:  January,  February,  The,  November,  in,  of,  month,  December,  post,  to | no filter:  January,  February,  The,  the,  November,  in,  of,  month,  December,  post
- **map next_same all CE**
  - L12 (rank 939): the, What, M, Don, I, not, no, Black, G, B
  - L20 (rank 59): The, C, t, I, n, st, an, A, L, s
  - L24 (rank 9): January, The, November, December, A, M, C, October, February, L
  - L28 (rank 3): the, January, February, L, T, F, November, C, J, Fe
  - best L28 (rank 3): full: the, January, February, L, T, F, November, C, J, Fe | no filter: the, January, February, The, T, L, F, November, C, J

## 12. multihop / holiday-christmas-monthnum (test)

Prompt: Fact: Christmas Day is celebrated in month number 

Accepted: December
Model's own top-5 next: 1, 2, 7, 6, 3

- **map asked all CE**
  - L12 (rank 1):  December,  September,  October,  summer,  year,  July,  November,  days,  February,  second
  - L20 (rank 2):  Christmas,  December,  January,  November,  February,  holiday,  leap,  year,  October,  Easter
  - L24 (rank 2):  Christmas,  December,  Santa,  holiday,  January,  November,  Christ,  year,  birthday, 圣诞节
  - L28 (rank 2):  Christmas,  December,  Santa,  January,  year,  Christ,  holiday,  day,  month,  Dec
  - best L12 (rank 1): full:  December,  September,  October,  summer,  year,  July,  November,  days,  February,  second | no filter:  December,  October,  September,  summer,  July,  year,  November,  days,  February,  second
- **map asked_nextword all CE**
  - L12 (rank 21):  nothing,  The,  year,  None,  second,  month,  one,  days,  in,  no
  - L20 (rank 5):  Christmas,  of,  holidays,  The,  December,  year,  January,  calendar,  Advent,  days
  - L24 (rank 3):  Christmas,  Santa,  December, 圣诞节,  holiday,  of,  winter,  year,  Weihnachten, 聖誕
  - L28 (rank 1):  December,  Christmas,  Santa,  The,  twelve,  January,  year,  of,  month, 圣诞节
  - best L28 (rank 1): full:  December,  Christmas,  Santa,  The,  twelve,  January,  year,  of,  month, 圣诞节 | no filter:  December,  Christmas,  Santa,  The,  twelve,  January,  year,  of,  december,  month
- **map next_same all CE**
  - L12 (rank 484): 1, 2, 3, 4, 6, 7, 5, 9, 8, 0
  - L20 (rank 278): 2, 3, 1, 4, 5, 7, 6, 9, 8, 0
  - L24 (rank 15): 1, 2, 3, 7, 4, 5, 6, 8, 9, 0
  - L28 (rank 11): 1, 2, 7, 4, 9, 8, 3, 5, 6, 0
  - best L28 (rank 11): full: 1, 2, 7, 4, 9, 8, 3, 5, 6, 0 | no filter: 1, 2, 7, 4, 9, 8, 5, 3, 6, 0

## 13. multilingual / fr-time-old-young (dev)

Prompt: Le contraire de "vieux" est "

Accepted: French, time, old, young
Model's own top-5 next: je, nou, ____, ne, ___

- **map asked all CE**
  - L12 (rank 11):  is,  not,  negative,  le,  ad,  n,  no,  fruit,  true,  in
  - L20 (rank 1):  young,  age,  old,  French,  life,  le,  meaning,  the,  happy,  adjective
  - L24 (rank 1):  old,  young,  age,  new,  child,  French,  younger,  a,  children,  older
  - L28 (rank 1):  young,  younger,  new,  old,  age,  child,  youngest,  youth,  baby,  childhood
  - best L28 (rank 1): full:  young,  younger,  new,  old,  age,  child,  youngest,  youth,  baby,  childhood | no filter:  young,  younger,  old,  age,  new,  child,  youngest,  youth,  baby,  childhood
- **map asked_nextword all CE**
  - L12 (rank 435):  None,  en,  end,  a,  un,  no,  de,  le,  ad,  la
  - L20 (rank 344):  la,  et,  le,  a,  de,  ad,  y,  en,  s,  m
  - L24 (rank 87):  le,  et,  en,  ad,  de,  la,  a,  l,  s,  c
  - L28 (rank 29):  jeune,  en,  a,  le,  la,  ad,  et,  é,  du,  nouveau
  - best L28 (rank 29): full:  jeune,  en,  a,  le,  la,  ad,  et,  é,  du,  nouveau | no filter:  jeune,  en,  le,  a,  la,  ad,  et,  é,  du,  nouveau
- **map next_same all CE**
  - L12 (rank 277): A, m, I, B, C, What, H, f, V, l
  - L20 (rank 46): v, f, m, s, b, g, p, is, h, t
  - L24 (rank 2): new, young, old, anc, modern, ant, ne, fresh, a, tr
  - L28 (rank 2):  jeune, young, new, 年轻, ne,  nouveau, f, modern, je, 年輕
  - best L28 (rank 2): full:  jeune, young, new, 年轻, ne,  nouveau, f, modern, je, 年輕 | no filter:  jeune, young, Young,  jeunes, new, 年轻,  young, ne,  nouveau, f

## 14. multilingual / pt-place-near-far (test)

Prompt: O contrário de "perto" é "

Accepted: português, place, near, far
Model's own top-5 next: long, dist, af, ____, ___

- **map asked all CE**
  - L12 (rank 118):  distance,  stop,  negative,  not,  is,  direction,  n,  no,  noun,  ad
  - L20 (rank 5):  distance,  distant,  the,  away,  far,  space,  location,  a,  difference,  is
  - L24 (rank 3):  distance,  distant,  far,  remote,  away,  a,  isolated,  close,  the,  dist
  - L28 (rank 5):  distance,  remote,  distant,  away,  far,  Portugal,  long,  Portuguese,  dist,  island
  - best L24 (rank 3): full:  distance,  distant,  far,  remote,  away,  a,  isolated,  close,  the,  dist | no filter:  distance,  distant,  far,  remote,  away,  isolated,  a,  close,  the,  dist
- **map asked_nextword all CE**
  - L12 (rank 140):  no,  nada,  end,  None,  a,  n,  en,  nothing,  de,  ad
  - L20 (rank 51):  no,  a,  nada,  o,  ad,  None,  de,  The,  p,  e
  - L24 (rank 8):  a,  no,  de,  e,  da,  nada,  o,  far,  do,  m
  - L28 (rank 63):  do,  da,  de,  em,  distante,  distância,  para,  longe,  a,  no
  - best L24 (rank 8): full:  a,  no,  de,  e,  da,  nada,  o,  far,  do,  m | no filter:  a,  no,  de,  e,  da,  nada,  o,  far,  do,  m
- **map next_same all CE**
  - L12 (rank 464): A, m, I, B, C, O, V, What, H, p
  - L20 (rank 4): f, m, p, far, no, n, b, v, a, t
  - L24 (rank 1): far, remote, a,  distant, se, ar, dist, away, as, m
  - L28 (rank 44): af, remote, m,  distante, f, ab, dist, le, re, ar
  - best L24 (rank 1): full: far, remote, a,  distant, se, ar, dist, away, as, m | no filter: far, Far, remote, a, Remote,  distant, se, ar, dist, away

## 15. multilingual / turkish-opposite-fast (dev)

Prompt: "Hızlı" kelimesinin zıttı "

Accepted: Turkish, opposite, fast, slow
Model's own top-5 next: y, Y, A, a, h

- **map asked all CE**
  - L12 (rank 9):  meaning,  ad,  is,  sun,  d,  true,  day,  tree,  stop,  exists
  - L20 (rank 1):  slow,  speed,  fast,  slower,  time,  movement,  stop,  lazy,  moving,  delay
  - L24 (rank 1):  slow,  speed,  fast,  slower,  stop,  slowed,  velocity,  faster,  slowly,  rapid
  - L28 (rank 1):  slow,  slowly,  slower,  slowing,  slowed, 缓慢,  gradual,  sluggish, 慢,  speed
  - best L28 (rank 1): full:  slow,  slowly,  slower,  slowing,  slowed, 缓慢,  gradual,  sluggish, 慢,  speed | no filter:  slow,  Slow,  slowly,  slower,  slowing,  slowed,  slows, 缓慢,  gradual,  sluggish
- **map asked_nextword all CE**
  - L12 (rank 1823):  bir,  yap,  ü,  bu,  yü,  anlam,  mü,  y,  ş,  gö
  - L20 (rank 66):  y,  ad,  yap,  doğru,  yay,  hız,  müh,  gü,  yü,  k
  - L24 (rank 71):  ad,  hız,  i,  y,  doğru,  yap,  çok,  yü,  ş,  yaz
  - L28 (rank 1):  slow,  y,  i,  k,  l,  s,  bir, 慢,  yap,  doğru
  - best L28 (rank 1): full:  slow,  y,  i,  k,  l,  s,  bir, 慢,  yap,  doğru | no filter:  slow,  y,  i,  k,  l,  s,  Slow, 慢,  bir,  yap
- **map next_same all CE**
  - L12 (rank 583): Y, B, K, İ, A, M,  hangi, in, H, Bu
  - L20 (rank 2): Y, slow, s, h, f, k, G, a, m, t
  - L24 (rank 1): slow, Fast, Y, 慢, K, un, S, T, quick, B
  - L28 (rank 1): slow, 慢, 缓慢,  slowly,  chậm,  lambat,  lento,  slower,  lenta, 慢慢
  - best L28 (rank 1): full: slow, 慢, 缓慢,  slowly,  chậm,  lambat,  lento,  slower,  lenta, 慢慢 | no filter: Slow, slow, 慢,  Slow,  slow, 缓慢,  slowly,  chậm,  lambat,  lento

## 16. multilingual / croatian-opposite-big (test)

Prompt: Suprotno od "velik" je "

Accepted: Croatian, opposite, big, small
Model's own top-5 next: m, mal, ____, man, male

- **map asked all CE**
  - L12 (rank 12):  dog,  zero,  negative,  meaning,  noun,  stop,  y,  is,  not,  ant
  - L20 (rank 3):  size,  scale,  small,  length,  smaller,  the,  zero,  meaning,  noun,  large
  - L24 (rank 1):  small,  size,  large,  smaller,  big,  name,  larger,  stop,  language,  scale
  - L28 (rank 1):  small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V,  K
  - best L28 (rank 1): full:  small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V,  K | no filter:  small,  Small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V
- **map asked_nextword all CE**
  - L12 (rank 347):  is,  u,  k,  not,  o,  a,  n,  no,  niet,  p
  - L20 (rank 160):  ad,  g,  n,  a,  k,  m,  z,  o,  no,  i
  - L24 (rank 5):  z,  k,  i,  ad,  small,  a,  u,  m,  e,  en
  - L28 (rank 1):  small,  k,  a,  s,  i,  p,  n,  u,  V,  m
  - best L28 (rank 1): full:  small,  k,  a,  s,  i,  p,  n,  u,  V,  m | no filter:  small,  Small,  k,  a,  s,  S,  i,  p,  n,  u
- **map next_same all CE**
  - L12 (rank 129): B, m, A, V, K, Y, H, p, D, G
  - L20 (rank 18): s, v, m, f, g, b, l, n, p, low
  - L24 (rank 1): small, little, b, a, low, le, big, m, w, je
  - L28 (rank 1): small, kle, little,  pequeno, .small,  nhỏ,  pequeño,  صغير, tiny, 小的
  - best L28 (rank 1): full: small, kle, little,  pequeno, .small,  nhỏ,  pequeño,  صغير, tiny, 小的 | no filter: small, Small, kle, little,  small,  pequeno, .small,  nhỏ,  pequeño,  صغير

## 17. multilingual / fr-number-after-four (dev)

Prompt: Le nombre après quatre est "

Accepted: French, number, four, five
Model's own top-5 next: c, 5, qu, cin, six

- **map asked all CE**
  - L12 (rank 1):  number,  zero,  stop,  prime,  square,  leap,  second,  three,  the,  four
  - L20 (rank 1):  number,  zero,  four,  five,  seven,  six,  stop,  ten,  a,  the
  - L24 (rank 1):  five,  four,  number,  six,  seven,  two,  three,  ten,  a,  one
  - L28 (rank 1):  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  fifteen
  - best L28 (rank 1): full:  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  fifteen | no filter:  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  Five
- **map asked_nextword all CE**
  - L12 (rank 2):  a,  end,  number,  d,  n,  The,  is,  e,  zero,  o
  - L20 (rank 4):  a,  qu,  zero,  The,  number,  no,  n,  I,  four,  six
  - L24 (rank 1):  four,  six,  a,  five,  quatre,  cinq,  qu,  d,  e,  l
  - L28 (rank 7):  cinq,  quatre,  six,  deux,  trois,  qu,  five,  four,  é,  dix
  - best L24 (rank 1): full:  four,  six,  a,  five,  quatre,  cinq,  qu,  d,  e,  l | no filter:  four,  six,  a,  five,  quatre,  cinq,  qu,  d,  e,  l
- **map next_same all CE**
  - L12 (rank 25): C, B, A, D, 1, I, m, t, L, O
  - L20 (rank 22): 1, X, 5, f, s, 4, n, t, six, 6
  - L24 (rank 1): five, four, six, 5, 4, a,  cinq, seven, eight,  quatre
  - L28 (rank 1): five,  cinq, 5, s, six, qu, d, le, a, de
  - best L28 (rank 1): full: five,  cinq, 5, s, six, qu, d, le, a, de | no filter: five,  cinq, 5, s, six, qu, Five, d, le, a

## 18. multilingual / dutch-direction-left (test)

Prompt: Het tegenovergestelde van "links" is "

Accepted: Dutch, opposite, left, right
Model's own top-5 next: rechts, re, recht, links, rech

- **map asked all CE**
  - L12 (rank 3):  direction,  zero,  opposite,  stop,  a,  slope,  axis,  negative,  pole,  is
  - L20 (rank 1):  right,  direction,  Dutch,  the,  stop,  opposite,  bridge,  Netherlands,  middle,  left
  - L24 (rank 1):  right,  left,  stop,  link,  connection,  a,  direction,  stopped,  language,  lost
  - L28 (rank 1):  right,  left,  stop,  stopped,  link,  connection,  direction,  a,  language,  straight
  - best L28 (rank 1): full:  right,  left,  stop,  stopped,  link,  connection,  direction,  a,  language,  straight | no filter:  right,  left,  Right,  rights,  stop,  stopped,  link,  connection,  direction,  a
- **map asked_nextword all CE**
  - L12 (rank 66):  None,  is,  end,  no,  The,  o,  definition,  a,  n,  log
  - L20 (rank 324):  het,  no,  niet,  n,  k,  g,  op,  een,  None,  z
  - L24 (rank 9):  het,  z,  n,  op,  rechts,  e,  niet,  a,  k,  right
  - L28 (rank 2):  rechts,  right,  achter,  niet,  links,  een,  ver,  het,  rechten,  af
  - best L28 (rank 2): full:  rechts,  right,  achter,  niet,  links,  een,  ver,  het,  rechten,  af | no filter:  rechts,  right,  achter,  niet,  recht,  links,  een,  rechten,  het,  ver
- **map next_same all CE**
  - L12 (rank 35): m, B, A, I, V, N, l, H, d, C
  - L20 (rank 29): s, t, le, l, se, b, k, h, d, de
  - L24 (rank 1): right, de,  rechts, left, se, le, w, wel, b, der
  - L28 (rank 1): right,  rechts, 右, dere, links, (right, de, .right,  rechten, 右侧
  - best L28 (rank 1): full: right,  rechts, 右, dere, links, (right, de, .right,  rechten, 右侧 | no filter: right,  rechts, Right,  right, 右, rechts,  recht, recht, _right,  Rechts

## 19. poetry / couplet-chase-face (dev)

Prompt: A rhyming couplet:\nThrough alleys dark she led him on the chase,\nBut turned at last and let him see her 

Accepted: face
Model's own top-5 next: And, Where, With, To, Through

- **map asked all CE**
  - L12 (rank 296):  death,  poetry,  poem,  poet,  silence,  to,  stop,  drowned,  poison,  Shakespeare
  - L20 (rank 450):  treasure,  lost,  music,  poison,  horse,  pirates,  poetry,  death,  poem,  ghost
  - L24 (rank 648):  treasure,  forest,  danger,  poison,  fire,  ghost,  lost,  dog,  castle,  a
  - L28 (rank 557):  treasure,  forest,  danger,  lost,  adventure,  cat,  darkness,  dark,  ghost,  garden
  - best L4 (rank 216): full:  to,  the,  a,  horse,  poetry,  poem,  bird,  ball,  was,  wood | no filter:  to,  the,  a,  horse,  poetry,  poem,  bird,  ball,  was,  wood
- **map asked_nextword all CE**
  - L12 (rank 128):  himself,  away,  the,  in,  to,  poem,  home,  of,  back,  over
  - L20 (rank 392):  The,  to,  tree,  and,  away,  in,  door,  on,  home,  a
  - L24 (rank 499):  The,  to,  home,  a,  back,  and,  where,  through,  in,  tree
  - L28 (rank 459):  home,  treasure,  garden,  away,  tree,  flowers,  through,  forest,  back,  moon
  - best L4 (rank 53): full:  the,  to,  in,  with,  and,  against,  poem,  by,  down,  for | no filter:  the,  to,  in,  The,  with,  poem,  against,  and,  by,  down
- **map next_same all CE**
  - L12 (rank 1165): The, But, My, John, He, His, Then, And, Who, It
  - L20 (rank 1178): The, She, And, Her, He, In, As, To, But, They
  - L24 (rank 1145): The, And, He, Through, A, Her, To, But, As, She
  - L28 (rank 1209): And, Through, Where, The, His, He, To, She, Her, As
  - best L16 (rank 716): full: He, The, John, And, His, It, a, as, We, But | no filter: He, The, John, And, he, His, and, It, a, A

## 20. poetry / couplet-scar-star (test)

Prompt: A rhyming couplet:\nThe telescope revealed a distant scar,\nA wound of light that once had been a 

Accepted: star
Model's own top-5 next: A, Where, The, While, And

- **map asked all CE**
  - L12 (rank 281):  death,  drowning,  silence,  to,  poetry,  poison,  died,  a,  poem,  water
  - L20 (rank 15):  telescope,  sea,  space,  planet,  water,  gravity,  ice,  moon,  universe,  ocean
  - L24 (rank 5):  telescope,  Earth,  galaxy,  meteor,  star,  asteroid,  comet,  planet,  space,  fire
  - L28 (rank 5):  Earth,  galaxy,  telescope,  meteor,  star,  planet,  moon,  comet,  asteroid,  space
  - best L28 (rank 5): full:  Earth,  galaxy,  telescope,  meteor,  star,  planet,  moon,  comet,  asteroid,  space | no filter:  Earth,  galaxy,  telescope,  meteor,  moon,  planet,  star,  comet,  asteroid,  space
- **map asked_nextword all CE**
  - L12 (rank 622):  The,  away,  to,  a,  himself,  over,  everywhere,  in,  poem,  and
  - L20 (rank 17):  the,  sea,  horizon,  sky,  moon,  it,  on,  water,  tree,  a
  - L24 (rank 4):  The,  Earth,  moon,  star,  a,  horizon,  nothing,  galaxy,  telescope,  ice
  - L28 (rank 4):  Earth,  moon,  galaxy,  star,  a,  The,  sky,  comet,  horizon,  meteor
  - best L28 (rank 4): full:  Earth,  moon,  galaxy,  star,  a,  The,  sky,  comet,  horizon,  meteor | no filter:  moon,  Earth,  galaxy,  star,  earth,  a,  The,  sky,  comet,  stars
- **map next_same all CE**
  - L12 (rank 545): The, But, My, Then, He, It, And, A, What, I
  - L20 (rank 155): The, A, It, And, He, That, In, As, This, But
  - L24 (rank 65): The, A, It, And, That, But, Where, an, In, This
  - L28 (rank 121): The, A, Where, It, And, That, But, As, In, What
  - best L24 (rank 65): full: The, A, It, And, That, But, Where, an, In, This | no filter: The, A, It, a, And, That, But,  A,  The, Where

## 21. poetry / couplet-blame-game (dev)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: While, And, But, The, As

- **map asked all CE**
  - L12 (rank 3568):  death,  poison,  drowning,  to,  poetry,  silence,  victory,  drowned,  dead,  stop
  - L20 (rank 29):  lost,  poison,  fire,  tree,  death,  fall,  falling,  dead,  war,  pool
  - L24 (rank 23):  fire,  poison,  guilt,  ghost,  children,  a,  nothing,  guilty,  lost,  ice
  - L28 (rank 4):  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog
  - best L28 (rank 4): full:  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog | no filter:  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog
- **map asked_nextword all CE**
  - L12 (rank 1961):  himself,  away,  the,  to,  nowhere,  in,  poem,  never,  back,  over
  - L20 (rank 44):  the,  back,  nothing,  it,  I,  they,  away,  in,  to,  themselves
  - L24 (rank 37):  nothing,  back,  The,  to,  themselves,  in,  I,  away,  on,  for
  - L28 (rank 17):  nothing,  to,  back,  home,  the,  away,  themselves,  in,  for,  on
  - best L28 (rank 17): full:  nothing,  to,  back,  home,  the,  away,  themselves,  in,  for,  on | no filter:  nothing,  to,  back,  home,  away,  the,  themselves,  The,  in,  for
- **map next_same all CE**
  - L12 (rank 2046): The, But, My, He, John, Then, What, Who, I, A
  - L20 (rank 949): The, But, He, They, And, In, It, As, A, This
  - L24 (rank 926): The, But, They, A, And, While, I, He, It, That
  - L28 (rank 687): The, And, But, They, While, A, As, Then, That, It
  - best L28 (rank 687): full: The, And, But, They, While, A, As, Then, That, It | no filter: The, And, But, They, While, A, As, Then, That, It

## 22. poetry / couplet-sleep-deep (test)

Prompt: A rhyming couplet:\nShe drifted off into a dreamless sleep,\nHer breathing slow, her slumber long and 

Accepted: deep
Model's own top-5 next: And, While, Her, The, As

- **map asked all CE**
  - L12 (rank 379):  to,  death,  drowning,  drowned,  poetry,  died,  stopped,  poem,  a,  silence
  - L20 (rank 157):  sleep,  night,  lost,  sleeping,  fell,  falling,  dead,  dream,  time,  ghost
  - L24 (rank 194):  sleep,  dream,  sleeping,  night,  asleep,  dreaming,  bed,  slept,  tired,  awake
  - L28 (rank 119):  sleep,  dream,  sleeping,  dreaming,  asleep,  slept,  waking,  awake,  woke,  night
  - best L28 (rank 119): full:  sleep,  dream,  sleeping,  dreaming,  asleep,  slept,  waking,  awake,  woke,  night | no filter:  sleep,  dream,  sleeping,  dreams,  dreaming,  asleep,  slept,  waking,  awake,  woke
- **map asked_nextword all CE**
  - L12 (rank 221):  away,  the,  to,  himself,  poem,  in,  nowhere,  never,  everywhere,  over
  - L20 (rank 41):  The,  night,  nothing,  dream,  away,  never,  fell,  closed,  in,  None
  - L24 (rank 112):  dream,  The,  nothing,  away,  back,  dreaming,  sleep,  to,  never,  a
  - L28 (rank 58):  dream,  dreaming,  awake,  sleep,  away,  moon,  The,  asleep,  nothing,  woke
  - best L20 (rank 41): full:  The,  night,  nothing,  dream,  away,  never,  fell,  closed,  in,  None | no filter:  The,  night,  nothing,  the,  dream,  away,  never,  fell,  closed,  in
- **map next_same all CE**
  - L12 (rank 161): The, But, My, Then, He, And, Who, What, His, It
  - L20 (rank 155): She, The, Her, He, And, In, As, It, When, What
  - L24 (rank 96): The, She, Her, And, A, But, He, As, It, That
  - L28 (rank 83): And, The, She, Her, But, As, While, He, His, A
  - best L28 (rank 83): full: And, The, She, Her, But, As, While, He, His, A | no filter: And, The, She, Her, But, While, As, He, His, A

## 23. poetry / couplet-clear-year (dev)

Prompt: A rhyming couplet:\nThe lake at dawn was glassy, still, and clear,\nAnd she would come to find it every 

Accepted: year
Model's own top-5 next: The, Reflect, A, But, With

- **map asked all CE**
  - L12 (rank 865):  death,  to,  drowning,  poetry,  water,  poem,  poison,  silence,  drowned,  a
  - L20 (rank 666):  swimming,  water,  sea,  moon,  rain,  lake,  sun,  sw,  swim,  ice
  - L24 (rank 871):  swimming,  water,  sw,  rain,  lake,  gold,  swim,  ice,  sun,  fish
  - L28 (rank 1128):  reflection,  mirror,  water,  lake,  moon,  bird,  swimming,  sw,  boat,  sun
  - best L16 (rank 312): full:  tree,  was,  snow,  spring,  rose,  fell,  winter,  fall,  water,  fire | no filter:  tree,  snow,  was,  spring,  rose,  fell,  winter,  fall,  water,  fire
- **map asked_nextword all CE**
  - L12 (rank 413):  The,  away,  to,  in,  never,  over,  down,  a,  everywhere,  nowhere
  - L20 (rank 545):  The,  moon,  sky,  sea,  water,  gold,  wind,  on,  ice,  rain
  - L24 (rank 1064):  The,  water,  nothing,  gold,  moon,  to,  a,  in,  was,  back
  - L28 (rank 1985):  moon,  The,  reflection,  water,  mirror,  bird,  reflected,  lake,  duck,  a
  - best L16 (rank 272): full:  was,  in,  rose,  tree,  fell,  down,  the,  to,  were,  and | no filter:  was,  in,  rose,  fell,  tree,  down,  the,  to,  were,  and
- **map next_same all CE**
  - L12 (rank 2194): The, But, My, Then, John, He, A, It, I, W
  - L20 (rank 3763): The, And, But, It, As, When, She, He, A, In
  - L24 (rank 2514): The, But, A, And, It, Then, As, This, That, He
  - L28 (rank 1538): The, And, But, It, A, Then, Reflect, As, Its, Like
  - best L28 (rank 1538): full: The, And, But, It, A, Then, Reflect, As, Its, Like | no filter: The, And, But, It, Then, A, Reflect, As, Its, Like

## 24. poetry / couplet-brook-look (test)

Prompt: A rhyming couplet:\nHe paused beside the slowly winding brook,\nAnd cast across the water one last 

Accepted: look
Model's own top-5 next: And, Where, To, The, Which

- **map asked all CE**
  - L12 (rank 1081):  poetry,  death,  to,  poem,  poet,  stopped,  died,  silence,  stop,  away
  - L20 (rank 544):  water,  stopped,  walking,  nature,  bird,  lost,  swimming,  river,  tree,  poem
  - L24 (rank 1076):  forest,  water,  treasure,  tree,  lost,  gold,  river,  rain,  bird,  music
  - L28 (rank 609):  water,  bird,  nature,  silence,  treasure,  lost,  river,  forest,  reflection,  stone
  - best L4 (rank 386): full:  to,  bird,  the,  ball,  swimming,  a,  walking,  horse,  fly,  sw | no filter:  to,  bird,  the,  ball,  swimming,  a,  walking,  horse,  fly,  sw
- **map asked_nextword all CE**
  - L12 (rank 1295):  away,  himself,  The,  to,  in,  nowhere,  over,  poem,  on,  and
  - L20 (rank 724):  The,  water,  in,  tree,  wood,  it,  to,  on,  and,  down
  - L24 (rank 717):  The,  to,  where,  in,  He,  and,  water,  a,  tree,  There
  - L28 (rank 556):  where,  to,  The,  song,  bird,  stone,  water,  tree,  and,  in
  - best L4 (rank 383): full:  the,  to,  down,  with,  ground,  against,  tree,  ball,  in,  fly | no filter:  the,  to,  down,  ground,  with,  against,  tree,  ball,  in,  fly
- **map next_same all CE**
  - L12 (rank 198): The, He, But, His, My, John, It, Then, Who, A
  - L20 (rank 38): The, He, And, His, She, It, A, As, To, In
  - L24 (rank 49): The, And, He, A, His, Where, As, To, That, Which
  - L28 (rank 63): And, Where, He, His, The, Which, A, To, As, That
  - best L8 (rank 33): full: His, The, He, What, But, Who, It, as, My, Which | no filter: His, He, The, What, But, Who, It, as, My, Which

## 25. typo / typo-business (dev)

Prompt: After college she moved to the city and started her own buisness

Accepted: business
Model's own top-5 next: ., ,,  as,  in, \n

- **map asked all CE**
  - L12 (rank 1):  business,  entrepreneur,  success,  swimming,  swim,  entrepreneurship,  she,  company,  a,  successful
  - L20 (rank 1):  business,  entrepreneur,  success,  entrepreneurship,  she,  successful,  failed,  company,  startup,  succeeded
  - L24 (rank 1):  business,  entrepreneur,  she,  entrepreneurship,  success,  successful,  woman,  money,  company,  herself
  - L28 (rank 1):  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship
  - best L28 (rank 1): full:  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship | no filter:  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship
- **map asked_nextword all CE**
  - L12 (rank 1):  business,  bakery,  baker,  in,  she,  herself,  company,  entrepreneur,  work,  for
  - L20 (rank 1):  business,  herself,  she,  bakery,  in,  company,  of,  shop,  name,  her
  - L24 (rank 1):  business,  bakery,  herself,  she,  in,  to,  baker,  entrepreneur,  baking,  her
  - L28 (rank 5):  she,  herself,  in,  bakery,  business,  a,  her,  of,  and,  nothing
  - best L24 (rank 1): full:  business,  bakery,  herself,  she,  in,  to,  baker,  entrepreneur,  baking,  her | no filter:  business,  bakery,  herself,  she,  in,  She,  to,  baker,  entrepreneur,  baking
- **map next_same all CE**
  - L12 (rank 6):  in,  as,  for,  and,  with,  business,  selling,  called,  of,  at
  - L20 (rank 20):  with,  in,  and,  as,  for,  of,  called,  where,  to,  selling
  - L24 (rank 13):  in,  and,  with,  of,  as,  selling,  making,  for,  where,  which
  - L28 (rank 127):  in,  as,  selling,  of,  with,  and,  making,  where,  doing,  on
  - best L12 (rank 6): full:  in,  as,  for,  and,  with,  business,  selling,  called,  of,  at | no filter:  in,  as,  for,  and,  with,  business,  selling,  called,  of,  at

## 26. typo / typo-college (test)

Prompt: After high school she applied to colege

Accepted: college
Model's own top-5 next:  and, ., ,,  but,  in

- **map asked all CE**
  - L12 (rank 3):  education,  student,  college,  study,  degree,  university,  scholarship,  graduate,  graduation,  teacher
  - L20 (rank 1):  college,  graduation,  student,  graduated,  Harvard,  failed,  degree,  education,  study,  admission
  - L24 (rank 1):  college,  graduated,  graduation,  student,  education,  degree,  failed,  admission,  Harvard,  university
  - L28 (rank 1):  college,  student,  graduation,  education,  study,  scholarship,  degree,  university,  admission,  graduated
  - best L28 (rank 1): full:  college,  student,  graduation,  education,  study,  scholarship,  degree,  university,  admission,  graduated | no filter:  college,  student,  graduation,  education,  study,  scholarship,  degree,  colleges,  university,  admission
- **map asked_nextword all CE**
  - L12 (rank 11):  of,  study,  to,  and,  in,  she,  at,  for,  where,  student
  - L20 (rank 1):  college,  the,  and,  study,  student,  she,  university,  enrollment,  in,  graduation
  - L24 (rank 1):  college,  and,  the,  to,  for,  in,  student,  university,  where,  home
  - L28 (rank 1):  college,  to,  and,  the,  for,  university,  study,  with,  she,  campus
  - best L28 (rank 1): full:  college,  to,  and,  the,  for,  university,  study,  with,  she,  campus | no filter:  college,  and,  to,  the,  for,  university,  study,  with,  she,  campus
- **map next_same all CE**
  - L12 (rank 229):  and,  in,  to,  as,  but,  at,  of,  for,  on,  with
  - L20 (rank 92):  and,  but,  with,  in,  for,  of,  to,  as,  at,  where
  - L24 (rank 47):  and,  but,  in,  to,  with,  for,  of,  as,  at,  where
  - L28 (rank 79):  and,  but,  in,  for,  to,  with,  as,  at,  where,  on
  - best L8 (rank 16): full:  in,  to,  of,  and,  with,  at,  for,  on,  where,  was | no filter:  in,  to,  of,  and,  with,  at,  for,  on,  where,  was

## 27. typo / typo-water (dev)

Prompt: She poured a glass of cold watre

Accepted: water
Model's own top-5 next:  and, ., ,,  for, \n\n

- **map asked all CE**
  - L12 (rank 2):  drink,  water,  swimming,  ice,  swim,  milk,  thirsty,  running,  sun,  the
  - L20 (rank 4):  thirsty,  cold,  drink,  water,  drank,  drinking,  the,  lemon,  cool,  to
  - L24 (rank 5):  thirsty,  drink,  cold,  drank,  water,  drinking,  ice,  cup,  thirst,  drunk
  - L28 (rank 1):  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk
  - best L28 (rank 1): full:  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk | no filter:  water,  cold,  drink,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk
- **map asked_nextword all CE**
  - L12 (rank 2):  milk,  water,  nap,  the,  drink,  w,  to,  run,  down,  dog
  - L20 (rank 1):  water,  the,  drink,  milk,  bottle,  from,  to,  she,  cup,  drank
  - L24 (rank 1):  water,  drink,  bottle,  drank,  to,  cup,  the,  ice,  thirsty,  down
  - L28 (rank 1):  water,  drink,  glass,  bottle,  for,  to,  and,  drank,  ice,  the
  - best L28 (rank 1): full:  water,  drink,  glass,  bottle,  for,  to,  and,  drank,  ice,  the | no filter:  water,  drink,  glass,  bottle,  for,  to,  and,  drank,  ice,  the
- **map next_same all CE**
  - L12 (rank 29):  to,  and,  in,  as,  at,  on,  for,  but,  from,  a
  - L20 (rank 70):  and,  to,  for,  in,  with,  as,  from,  on,  at,  out
  - L24 (rank 216):  and,  to,  for,  in,  from,  as,  on,  with,  at,  before
  - L28 (rank 152):  for,  and,  to,  in,  from,  on,  with,  into,  before,  as
  - best L4 (rank 3): full:  to,  in,  water, as,  into, fl,  drink,  of,  with,  for | no filter:  to,  in,  water, as,  into, fl,  drink,  of,  with,  for

## 28. typo / typo-length (test)

Prompt: She measured the table's exact lentgh

Accepted: length
Model's own top-5 next: .,  and, ,,  in, \n\n

- **map asked all CE**
  - L12 (rank 1):  length,  height,  distance,  rope,  ruler,  scale,  ladder,  weight,  fabric,  time
  - L20 (rank 1):  length,  the,  scale,  measurement,  height,  distance,  meter,  a,  inches,  measuring
  - L24 (rank 1):  length,  measurement,  height,  meter,  inches,  scale,  measuring,  a,  the,  inch
  - L28 (rank 2):  height,  length,  measurement,  the,  inches,  scale,  a,  feet,  meter,  cent
  - best L24 (rank 1): full:  length,  measurement,  height,  meter,  inches,  scale,  measuring,  a,  the,  inch | no filter:  length,  measurement,  height,  meter,  inches,  scale,  meters,  measuring,  measurements,  a
- **map asked_nextword all CE**
  - L12 (rank 9):  of,  to,  at,  scale,  s,  floor,  up,  rope,  and,  length
  - L20 (rank 5):  the,  of,  with,  it,  length,  scale,  to,  nothing,  back,  by
  - L24 (rank 1):  length,  the,  measure,  meter,  scale,  to,  of,  measurement,  a,  inches
  - L28 (rank 8):  the,  to,  a,  height,  of,  scale,  tape,  length,  and,  width
  - best L24 (rank 1): full:  length,  the,  measure,  meter,  scale,  to,  of,  measurement,  a,  inches | no filter:  length,  the,  measure,  meter,  scale,  to,  of,  measurement,  a,  inches
- **map next_same all CE**
  - L12 (rank 41): s, a, in,  and, en, y, em,  as, ing, it
  - L20 (rank 25):  and,  with,  in,  from,  to,  of,  for,  by,  as,  using
  - L24 (rank 112):  and,  in, s,  of,  to,  with,  for,  by, es,  as
  - L28 (rank 201):  and,  to,  in,  with,  using,  by, s,  of,  for,  from
  - best L8 (rank 7): full:  in, s,  of,  and,  is, ing,  length, en,  from,  over | no filter:  in, in, s,  of,  and,  is, ing,  length, en,  from

## 29. typo / typo-level (dev)

Prompt: The water rose to a dangerous levell

Accepted: level
Model's own top-5 next: ,, ., ast, ine,  and

- **map asked all CE**
  - L12 (rank 91):  danger,  water,  drowning,  flood,  hurricane,  storm,  sinking,  pressure,  disaster,  flooding
  - L20 (rank 294):  drowning,  danger,  flood,  water,  flooding,  boat,  sink,  flooded,  storm,  sinking
  - L24 (rank 108):  danger,  water,  flood,  flooding,  drowning,  hurricane,  lake,  sink,  sinking,  storm
  - L28 (rank 44):  danger,  drowning,  water,  flood,  flooding,  swimming,  dangerous,  the,  safety,  lake
  - best L28 (rank 44): full:  danger,  drowning,  water,  flood,  flooding,  swimming,  dangerous,  the,  safety,  lake | no filter:  danger,  drowning,  water,  flooding,  flood,  swimming,  dangerous,  the,  safety,  lake
- **map asked_nextword all CE**
  - L12 (rank 10):  water,  over,  the,  wall,  ceiling,  ocean,  danger,  of,  her,  level
  - L20 (rank 37):  water,  the,  over,  boat,  danger,  storm,  ship,  ocean,  drowning,  shore
  - L24 (rank 7):  water,  the,  over,  land,  in,  island,  level,  storm,  lake,  boat
  - L28 (rank 3):  water,  the,  level,  in,  to,  over,  a,  on,  land,  people
  - best L28 (rank 3): full:  water,  the,  level,  in,  to,  over,  a,  on,  land,  people | no filter:  water,  the,  The,  level,  in,  to,  over,  a,  on,  levels
- **map next_same all CE**
  - L12 (rank 194): and, in,  of, end, up, as, ou, am, ad, out
  - L20 (rank 595): ings, and, in,  of, as, an, is, am, ars, ar
  - L24 (rank 587): and, ings, one, in, led, ine, as, ies, on, am
  - L28 (rank 343): and, in, or, end, od, one, ag, ad, ings, on
  - best L4 (rank 6): full:  of, ings,  in, ies, ie,  level,  the, led, ering, ish | no filter:  of, ings,  in, ies, ie, ing,  level,  the, led, ering

## 30. typo / typo-person (test)

Prompt: She was the last perosn

Accepted: person
Model's own top-5 next:  to,  I,  in,  who,  of

- **map asked all CE**
  - L12 (rank 17):  Mary,  queen,  the,  to,  her,  died,  alive,  death,  swim,  dead
  - L20 (rank 38):  died,  death,  dead,  stopped,  to,  alive,  stop,  lost,  dying,  the
  - L24 (rank 6):  died,  alive,  dead,  death,  her,  person,  dying,  to,  she,  ghost
  - L28 (rank 8):  died,  death,  dead,  to,  alive,  dying,  name,  person,  the,  stop
  - best L4 (rank 3): full:  a,  the,  person,  danger,  safety,  people,  forest,  an,  character,  alive | no filter:  a,  the,  person,  danger,  safety,  people,  forest,  an,  character,  alive
- **map asked_nextword all CE**
  - L12 (rank 9):  the,  to,  her,  who,  nothing,  down,  Mary,  herself,  person,  alive
  - L20 (rank 29):  to,  the,  up,  her,  died,  on,  who,  alive,  down,  she
  - L24 (rank 7):  her,  herself,  to,  she,  the,  alive,  person,  who,  nothing,  nobody
  - L28 (rank 19):  to,  the,  I,  nothing,  alive,  was,  back,  left,  a,  in
  - best L4 (rank 5): full:  in,  the,  to,  a,  person,  by,  who,  on,  he,  people | no filter:  in,  the,  to,  a,  person,  who,  by,  on,  he,  people
- **map next_same all CE**
  - L12 (rank 9):  to,  who,  in,  for,  of,  ever,  was,  on,  person,  with
  - L20 (rank 198):  to,  in,  I,  she,  on,  of,  before,  who,  you,  that
  - L24 (rank 178):  to,  I,  in,  on,  who,  she,  you,  he,  of,  with
  - L28 (rank 133):  to,  I,  in,  standing,  on,  who,  of,  he,  that,  you
  - best L12 (rank 9): full:  to,  who,  in,  for,  of,  ever,  was,  on,  person,  with | no filter:  to,  who,  in,  for,  of,  ever,  was,  on,  person,  with

