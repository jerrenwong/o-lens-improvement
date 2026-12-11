# Reading batch t4 (open, lens names shown)

## 1. association / underwater (dev)

Prompt: Every sound reached her a half-second late and muffled, and the pressure behind her eyes grew with each meter down.

Accepted: underwater
Model's own top-5 next: \n,  The,  She, \n\n,  Her

- **A-side CE full dist (none, T1)**
  - L20 (rank 4):  drowning,  water,  breathing,  underwater,  oxygen,  air,  swimming,  diving,  pressure,  breath
  - L24 (rank 3):  drowning,  water,  underwater,  breath,  breathing,  air,  oxygen,  danger,  blind,  ocean
  - L28 (rank 9):  drowning,  water,  danger,  breath,  air,  depth,  oxygen,  breathing,  underwater,  trapped
  - best L24 (rank 3): full:  drowning,  water,  underwater,  breath,  breathing,  air,  oxygen,  danger,  blind,  ocean | no filter:  **,  drowning,  water,  underwater,  breath,  breathing,  air,  oxygen,  danger,  blind
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 4):  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  pressure,  air,  breath
  - L24 (rank 3):  water,  drowning,  breath,  breathing,  underwater,  air,  oxygen,  blind,  diving,  ocean
  - L28 (rank 9):  drowning,  water,  danger,  breath,  diving,  depth,  breathing,  oxygen,  underwater,  air
  - best L24 (rank 3): full:  water,  drowning,  breath,  breathing,  underwater,  air,  oxygen,  blind,  diving,  ocean | no filter:  water,  drowning,  breath,  underwater,  breathing,  air,  oxygen,  blind,  diving,  ocean
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 4):  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air
  - L24 (rank 6):  breath,  water,  air,  breathing,  oxygen,  underwater,  drowning,  darkness,  danger,  diving
  - L28 (rank 10):  water,  drowning,  breath,  danger,  diving,  depth,  breathing,  oxygen,  air,  gravity
  - best L20 (rank 4): full:  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air | no filter:  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air
- **J-side next_same J++ free**
  - L20 (rank 1318):  The,  As,  When,  It,  At,  But,  She,  A,  There,  He
  - L24 (rank 766):  She,  The,  As,  Her,  At,  But,  It,  When,  A,  There
  - L28 (rank 2952):  The,  She,  At,  It,  But,  Her,  As,  A,  When,  In
  - best L12 (rank 519): full:  She,  The,  It,  As,  I,  In,  They,  When,  After,  This | no filter: \n\n, \n,  She,  The,  It,  As,  In,  I,  They,  When
- **J-side next_same J++ prox100**
  - L20 (rank 645):  The,  At,  He,  She,  A,  It,  When,  As,  But,  No
  - L24 (rank 1934):  She,  The,  He,  A,  At,  There,  It,  Her,  As,  In
  - L28 (rank 1987):  She,  The,  At,  A,  But,  In,  When,  As,  Her,  It
  - best L8 (rank 379): full:  The,  A,  He,  In,  It,  She,  I,  This,  They,  As | no filter: \n, \n\n,  The,  ,  ", .,  A,  He,  In,  It
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 697):  The,  At,  He,  A,  She,  As,  When,  It,  But,  No
  - L24 (rank 2238):  She,  The,  He,  A,  At,  It,  As,  There,  Her,  In
  - L28 (rank 2269):  She,  The,  At,  But,  A,  As,  In,  When,  It,  Her
  - best L8 (rank 384): full:  The,  A,  He,  It,  I,  In,  She,  This,  They,  As | no filter:  The,  A,  He,  It,  In,  I,  She,  This,  They,  the
- **J-side next_same ridge start**
  - L20 (rank 4612):  The,  As,  When,  At,  It,  But,  A,  In,  She,  There
  - L24 (rank 3321):  The,  She,  As,  At,  But,  When,  Her,  It,  In,  There
  - L28 (rank 4612):  The,  She,  Her,  At,  As,  But,  It,  When,  A,  In
  - best L24 (rank 3321): full:  The,  She,  As,  At,  But,  When,  Her,  It,  In,  There | no filter: \n,  The,  She, \n\n,  As,  At,  But,  Her,  When,  It
- **released J++**
  - L20 (rank 31):  Sea,  pressure,  tunnel,  Val,  air,  No,  black,  V,  c,  water
  - L24 (rank 4924):  Atlas,  Valk,  Little,  Val,  AT, atk,  Gunn,  Ark,  Atl,  Gag
  - L28 (rank 823):  her,  AT,  pressure,  she,  Flames,  Silence,  herself, -at,  Yuri,  Raptors
  - best L8 (rank 4): full:  pressure,  halluc,  PTSD,  tunnel,  underwater,  oxygen,  headache,  depths,  deep,  darkness | no filter:  pressure,  halluc,  PTSD,  underwater,  tunnel,  oxygen,  headache,  depths,  deep,  darkness

## 2. association / past-h (test)

Prompt: The photograph was from before color, and she had to squint to see her own face under all those years.

Accepted: past
Model's own top-5 next: \n,  The,  She, \n\n,  It

- **A-side CE full dist (none, T1)**
  - L20 (rank 67):  ghost,  memory,  a,  hair,  dead,  blind,  time,  painting,  lost,  eyes
  - L24 (rank 95):  painting,  hair,  woman,  blind,  ghost,  photograph,  memory,  eyes,  her,  dead
  - L28 (rank 123):  her,  ghost,  photograph,  woman,  memory,  hair,  eyes,  photo,  painting,  a
  - best L20 (rank 67): full:  ghost,  memory,  a,  hair,  dead,  blind,  time,  painting,  lost,  eyes | no filter:  **,  ghost,  memory,  a,  hair,  dead,  blind,  time,  painting,  lost
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 72):  ghost,  memory,  hair,  photograph,  dead,  time,  a,  lost,  birth,  photo
  - L24 (rank 72):  blind,  hair,  memory,  painting,  photograph,  woman,  ghost,  eyes,  face,  dead
  - L28 (rank 95):  photograph,  memory,  photo,  her,  ghost,  painting,  hair,  woman,  eyes,  camera
  - best L24 (rank 72): full:  blind,  hair,  memory,  painting,  photograph,  woman,  ghost,  eyes,  face,  dead | no filter:  blind,  hair,  memory,  painting,  photograph,  woman,  ghost,  eyes,  face,  dead
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 85):  ghost,  memory,  hair,  photograph,  dead,  time,  painting,  lost,  photo,  eyes
  - L24 (rank 69):  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  face,  eyes
  - L28 (rank 94):  memory,  photograph,  photo,  painting,  ghost,  hair,  her,  eyes,  woman,  camera
  - best L24 (rank 69): full:  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  face,  eyes | no filter:  ghost,  photograph,  painting,  dead,  memory,  woman,  hair,  photo,  face,  eyes
- **J-side next_same J++ free**
  - L20 (rank 367):  The,  She,  It,  But,  Her,  In,  This,  I,  A,  When
  - L24 (rank 446):  The,  She,  It,  But,  Now,  Her,  This,  What,  I,  When
  - L28 (rank 600):  She,  The,  Now,  Her,  But,  It,  In,  This,  I,  When
  - best L20 (rank 367): full:  The,  She,  It,  But,  Her,  In,  This,  I,  A,  When | no filter: \n,  The,  She, \n\n,  It,  ",  But,  Her,  In,  This
- **J-side next_same J++ prox100**
  - L20 (rank 527):  She,  The,  It,  But,  He,  Her,  This,  In,  There,  When
  - L24 (rank 1032):  She,  The,  It,  He,  Her,  This,  But,  Now,  When,  What
  - L28 (rank 483):  She,  The,  Now,  Her,  But,  It,  In,  When,  This,  What
  - best L12 (rank 401): full:  She,  The,  Her,  It,  He,  They,  When,  This,  What,  In | no filter:  She, \n,  The,  Her,  It,  He,  They,  she,  When,  her
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 477):  She,  The,  It,  But,  Her,  He,  This,  In,  There,  When
  - L24 (rank 755):  She,  The,  It,  Her,  Now,  This,  But,  He,  When,  What
  - L28 (rank 351):  She,  The,  Now,  Her,  But,  It,  In,  When,  This,  What
  - best L28 (rank 351): full:  She,  The,  Now,  Her,  But,  It,  In,  When,  This,  What | no filter:  She,  The,  Now,  Her,  But,  It,  In,  When,  This,  What
- **J-side next_same ridge start**
  - L20 (rank 656):  The,  It,  In,  But,  She,  Her,  This,  Now,  I,  As
  - L24 (rank 573):  The,  She,  It,  Now,  But,  Her,  I,  In,  This,  A
  - L28 (rank 567):  The,  She,  Now,  Her,  It,  But,  In,  I,  This,  When
  - best L16 (rank 483): full:  She,  Her,  The,  It,  In,  But,  When,  I,  This,  There | no filter: \n,  She, \n\n,  Her,  The,  It,  But,  In,  When,  \n
- **released J++**
  - L20 (rank 430):  old,  The,  history,  black,  photo,  Val,  woman,  This,  memory,  was
  - L24 (rank 1884):  now,  she,  photo,  Little,  AT,  when,  The,  today,  her,  Val
  - L28 (rank 2802):  her,  Photograph,  Photographer,  she,  Memories,  Photo,  now,  Translation,  Photography,  herself
  - best L12 (rank 50): full:  her,  herself,  she,  old,  memories,  memory,  forgotten,  someone,  it,  years | no filter:  herself,  her,  she,  @,  #,  old,  ~,  She,  memories,  memory

## 3. association / dawn (dev)

Prompt: The first bird started before the sky did, and the cold had that thin quality that wouldn't last another hour.

Accepted: dawn
Model's own top-5 next: \n,  The,  It,  I,  He

- **A-side CE full dist (none, T1)**
  - L20 (rank 33):  snow,  cold,  winter,  ice,  morning,  weather,  warm,  warmth,  dog,  sun
  - L24 (rank 38):  cold,  snow,  winter,  ice,  warmth,  warm,  morning,  sun,  frozen,  freezing
  - L28 (rank 23):  cold,  snow,  winter,  ice,  bird,  dog,  h,  morning,  sun,  warmth
  - best L12 (rank 16): full:  sun,  the,  cold,  snow,  water,  rain,  winter,  dog,  heat,  weather | no filter:  **,  sun,  the,  cold,  snow,  water,  rain,  winter,  dog,  heat
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 40):  snow,  cold,  winter,  ice,  warmth,  morning,  warm,  weather,  dog,  sun
  - L24 (rank 41):  cold,  snow,  winter,  ice,  morning,  warm,  warmth,  frozen,  sun,  freezing
  - L28 (rank 26):  cold,  snow,  winter,  ice,  bird,  dog,  warmth,  night,  morning,  frozen
  - best L12 (rank 10): full:  sun,  cold,  the,  water,  snow,  heat,  warmth,  winter,  morning,  dawn | no filter:  sun,  cold,  the,  water,  snow,  heat,  warmth,  winter,  morning,  dawn
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 41):  snow,  cold,  winter,  ice,  morning,  warmth,  warm,  weather,  dog,  running
  - L24 (rank 33):  cold,  snow,  winter,  ice,  warm,  warmth,  sun,  frozen,  morning,  bird
  - L28 (rank 24):  cold,  snow,  winter,  ice,  bird,  warmth,  dog,  morning,  night,  frozen
  - best L12 (rank 9): full:  sun,  cold,  the,  water,  snow,  heat,  winter,  warmth,  morning,  weather | no filter:  sun,  cold,  the,  snow,  water,  heat,  warmth,  winter,  morning,  weather
- **J-side next_same J++ free**
  - L20 (rank 205):  The,  It,  I,  A,  He,  There,  As,  But,  When,  This
  - L24 (rank 129):  It,  The,  I,  He,  A,  There,  She,  But,  As,  They
  - L28 (rank 115):  The,  It,  A,  I,  He,  She,  There,  But,  They,  In
  - best L16 (rank 96): full:  The,  It,  As,  A,  He,  There,  I,  When,  Winter,  They | no filter:  The, \n\n, \n,  It,  As,  A,  He,  There,  I,  When
- **J-side next_same J++ prox100**
  - L20 (rank 471):  He,  The,  It,  She,  A,  There,  I,  But,  In,  As
  - L24 (rank 686):  He,  The,  It,  She,  A,  I,  There,  They,  In,  This
  - L28 (rank 153):  The,  It,  A,  He,  But,  In,  There,  They,  As,  She
  - best L28 (rank 153): full:  The,  It,  A,  He,  But,  In,  There,  They,  As,  She | no filter:  The, \n,  It,  A,  He,  But, \n\n,  In,  There,  They
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 549):  The,  He,  It,  She,  A,  I,  But,  There,  As,  In
  - L24 (rank 724):  The,  It,  He,  She,  I,  A,  There,  They,  In,  But
  - L28 (rank 142):  The,  It,  A,  He,  But,  In,  There,  She,  They,  As
  - best L28 (rank 142): full:  The,  It,  A,  He,  But,  In,  There,  She,  They,  As | no filter:  The,  It,  A,  He,  But,  In,  There,  She,  They,  As
- **J-side next_same ridge start**
  - L20 (rank 86):  It,  The,  I,  A,  He,  But,  They,  There,  In,  As
  - L24 (rank 69):  The,  It,  I,  He,  A,  She,  But,  There,  They,  In
  - L28 (rank 99):  The,  It,  I,  A,  He,  They,  There,  She,  But,  In
  - best L24 (rank 69): full:  The,  It,  I,  He,  A,  She,  But,  There,  They,  In | no filter:  The,  It, \n,  I,  He,  A,  She,  There,  But,  They
- **released J++**
  - L20 (rank 577):  snow,  winter,  ice,  cold,  Arctic,  Frost,  wind,  Norse,  Northern,  warm
  - L24 (rank 48):  Little,  bird,  feathers,  Val,  snow, atk,  Valk,  AT,  Tweet,  Gunn
  - L28 (rank 161):  Birds,  Raptors,  snow,  wind,  clouds,  Winnipeg,  Spokane,  winter,  feathers,  Leafs
  - best L12 (rank 29): full:  winter,  snow,  cold,  warm,  morning,  warmth,  frost,  weather,  warming,  temperature | no filter:  winter,  snow,  cold,  Winter,  warm,  Snow,  morning,  warmth,  frost,  weather

## 4. association / boss (test)

Prompt: She kept typing while he stood in her doorway, and he waited, because the meeting didn't start until she closed the laptop.

Accepted: boss
Model's own top-5 next: \n,  She,  He,  The,  When

- **A-side CE full dist (none, T1)**
  - L20 (rank 1631):  waiting,  she,  her,  silence,  a,  phone,  secret,  break,  letters,  nervous
  - L24 (rank 883):  her,  waiting,  she,  office,  stop,  room,  herself,  phone,  hiding,  tired
  - L28 (rank 830):  her,  she,  waiting,  stop,  silence,  stopped,  a,  the,  alone,  quiet
  - best L8 (rank 721): full:  stop,  waiting,  time,  radio,  finished,  stopped,  secret,  home,  phone,  silence | no filter:  **,  stop,  waiting,  time,  radio,  finished,  stopped,  secret,  home,  phone
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1813):  waiting,  break,  silence,  she,  nervous,  a,  her,  phone,  letters,  writing
  - L24 (rank 968):  her,  waiting,  she,  office,  room,  patience,  phone,  secrets,  stop,  silence
  - L28 (rank 656):  her,  waiting,  she,  jewelry,  room,  silence,  the,  time,  office,  phone
  - best L8 (rank 645): full:  stop,  waiting,  time,  radio,  secret,  phone,  game,  finished,  silence,  a | no filter:  stop,  waiting,  time,  radio,  secret,  phone,  game,  silence,  finished,  a
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1828):  waiting,  break,  silence,  nervous,  phone,  letters,  a,  she,  writing,  her
  - L24 (rank 1266):  her,  waiting,  phone,  office,  room,  money,  she,  lunch,  coffee,  secret
  - L28 (rank 702):  waiting,  her,  she,  jewelry,  room,  silence,  office,  time,  phone,  alone
  - best L8 (rank 672): full:  waiting,  time,  stop,  radio,  secret,  game,  phone,  silence,  work,  finished | no filter:  waiting,  time,  stop,  radio,  secret,  phone,  silence,  game,  work,  finished
- **J-side next_same J++ free**
  - L20 (rank 4068):  She,  When,  Then,  The,  It,  Once,  Before,  After,  Her,  And
  - L24 (rank 2402):  She,  When,  The,  Her,  Then,  It,  Finally,  He,  But,  As
  - L28 (rank 1424):  She,  He,  When,  The,  Then,  It,  Her,  Finally,  But,  And
  - best L28 (rank 1424): full:  She,  He,  When,  The,  Then,  It,  Her,  Finally,  But,  And | no filter: \n,  She,  He,  When,  The,  Then,  It, \n\n,  “,  "
- **J-side next_same J++ prox100**
  - L20 (rank 6967):  She,  He,  When,  Then,  Her,  After,  It,  At,  S,  One
  - L24 (rank 5529):  She,  He,  When,  The,  There,  It,  Her,  They,  This,  A
  - L28 (rank 1141):  She,  He,  When,  The,  Then,  Her,  It,  At,  But,  Finally
  - best L28 (rank 1141): full:  She,  He,  When,  The,  Then,  Her,  It,  At,  But,  Finally | no filter: \n,  She,  He,  When,  The,  Then,  Her, \n\n,  ",  It
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 6463):  She,  Then,  He,  When,  Her,  After,  It,  Once,  At,  The
  - L24 (rank 4913):  She,  He,  When,  Her,  The,  It,  There,  Then,  They,  This
  - L28 (rank 1111):  She,  He,  When,  Then,  The,  Her,  It,  Finally,  But,  At
  - best L28 (rank 1111): full:  She,  He,  When,  Then,  The,  Her,  It,  Finally,  But,  At | no filter:  She,  He,  When,  Then,  The,  Her,  It,  Finally,  But,  At
- **J-side next_same ridge start**
  - L20 (rank 4855):  She,  When,  Then,  The,  It,  They,  Her,  But,  And,  As
  - L24 (rank 3690):  She,  When,  The,  Then,  Her,  Finally,  It,  He,  But,  That
  - L28 (rank 2270):  She,  When,  He,  The,  Then,  It,  Finally,  Her,  But,  And
  - best L12 (rank 1288): full:  She,  The,  Then,  I,  It,  But,  And,  In,  This,  As | no filter: \n, \n\n,  She,  The,  Then,  I,  It,  But,  And,  In
- **released J++**
  - L20 (rank 3729):  door,  s,  seconds,  minutes,  face,  woman,  black,  Golden,  call,  sat
  - L24 (rank 5216):  Little,  Atlas,  Valk, atk,  Val,  AT,  Tweet,  Gag,  Gunn,  Ark
  - L28 (rank 5026):  finally,  her,  She,  Eventually,  When,  final,  Flames,  then,  Silence,  GM
  - best L8 (rank 700): full: room,  someone, 窗,  office,  phone, 办公室,  inbox, indow,  window, 办公 | no filter:  @, @, @@, .@, :@, room,  room,  someone, 窗,  office

## 5. association / armstrong (dev)

Prompt: His boot sank an inch into the gray dust and the flag behind him wouldn't hang right with nothing there to move it.

Accepted: Armstrong
Model's own top-5 next: \n,  He,  The,  It, \n\n

- **A-side CE full dist (none, T1)**
  - L20 (rank 5779):  dead,  silence,  ghost,  desert,  a,  sun,  alone,  empty,  nothing,  wind
  - L24 (rank 10785):  dead,  nothing,  alone,  water,  sun,  ghost,  rain,  empty,  silence,  home
  - L28 (rank 8666):  dead,  the,  nothing,  ghost,  silence,  a,  water,  dog,  wind,  ground
  - best L4 (rank 5752): full:  dog,  fire,  danger,  lost,  ghost,  dead,  a,  broken,  injury,  blind | no filter:  **,  dog,  fire,  danger,  lost,  ghost,  dead,  a,  broken,  injury
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 6946):  dead,  ghost,  silence,  desert,  sun,  a,  alone,  grave,  empty,  moon
  - L24 (rank 12388):  dead,  nothing,  water,  sun,  alone,  no,  ghost,  silence,  air,  empty
  - L28 (rank 9326):  dead,  nothing,  ghost,  wind,  the,  silence,  water,  dog,  empty,  alone
  - best L4 (rank 5879): full:  dog,  ghost,  dead,  fire,  lost,  danger,  a,  blind,  snake,  stone | no filter:  ghost,  dog,  dead,  fire,  lost,  danger,  a,  blind,  snake,  stone
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 7249):  dead,  ghost,  silence,  desert,  sun,  alone,  grave,  a,  wind,  flag
  - L24 (rank 12831):  dead,  flag,  sun,  ghost,  nothing,  alone,  water,  rain,  air,  empty
  - L28 (rank 9847):  dead,  nothing,  ghost,  silence,  wind,  the,  water,  alone,  dog,  ground
  - best L4 (rank 6180): full:  ghost,  dead,  dog,  fire,  lost,  blind,  danger,  stone,  horse,  injury | no filter:  ghost,  dead,  dog,  fire,  lost,  blind,  danger,  stone,  horse,  injury
- **J-side next_same J++ free**
  - L20 (rank 2310):  He,  The,  It,  No,  There,  I,  His,  This,  A,  As
  - L24 (rank 1653):  He,  The,  It,  His,  There,  A,  I,  As,  No,  But
  - L28 (rank 2748):  The,  He,  It,  There,  His,  But,  I,  This,  A,  In
  - best L24 (rank 1653): full:  He,  The,  It,  His,  There,  A,  I,  As,  No,  But | no filter: \n,  He,  The,  It, \n\n,  \n,  His,  ,  There,  A
- **J-side next_same J++ prox100**
  - L20 (rank 2187):  He,  The,  It,  No,  His,  She,  I,  There,  This,  A
  - L24 (rank 2434):  He,  The,  There,  It,  His,  She,  A,  I,  They,  This
  - L28 (rank 2256):  He,  The,  There,  It,  His,  At,  In,  This,  A,  But
  - best L20 (rank 2187): full:  He,  The,  It,  No,  His,  She,  I,  There,  This,  A | no filter: \n, \n\n,  He,  The,  ",  It,  No,  His,  She,  
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 2545):  He,  The,  No,  It,  I,  His,  She,  There,  A,  This
  - L24 (rank 2559):  He,  The,  There,  It,  His,  She,  I,  A,  They,  This
  - L28 (rank 2595):  He,  The,  It,  There,  His,  This,  But,  In,  A,  At
  - best L20 (rank 2545): full:  He,  The,  No,  It,  I,  His,  She,  There,  A,  This | no filter:  He,  No,  The,  It,  I,  His,  She,  There,  A,  This
- **J-side next_same ridge start**
  - L20 (rank 2078):  The,  He,  It,  There,  A,  No,  They,  This,  As,  In
  - L24 (rank 2231):  The,  He,  It,  A,  There,  As,  His,  No,  But,  I
  - L28 (rank 2780):  The,  He,  It,  There,  His,  A,  This,  But,  I,  As
  - best L4 (rank 1922): full:  The,  He,  It,  This,  But,  In,  His,  A,  She,  What | no filter: \n, \n\n,  The,  He,  It,  This,  But,  His,  In,  "
- **released J++**
  - L20 (rank 3374):  empty,  silent,  No,  desert,  silence,  Val,  dust,  black,  Iron,  call
  - L24 (rank 6179):  Atlas,  Little,  Valk, atk,  Val,  AT,  Gunn,  Tweet,  Gag,  Ark
  - L28 (rank 760):  AT,  Flames,  wind,  GM,  Raptors, .au, 风中, \u,  Tucson,  silence
  - best L28 (rank 760): full:  AT,  Flames,  wind,  GM,  Raptors, .au, 风中, \u,  Tucson,  silence | no filter: @, \, \n,  AT, {{, /-, at,  Flames,  wind, \"

## 6. association / cia (test)

Prompt: He'd used three names in as many cities and the folder on the table had more black bars than words, and none of them were his either.

Accepted: CIA
Model's own top-5 next: \n,  He,  The, \n\n,  \n

- **A-side CE full dist (none, T1)**
  - L20 (rank 2476):  ghost,  a,  identity,  money,  homeless,  home,  police,  he,  lying,  secret
  - L24 (rank 4291):  home,  money,  hiding,  drowning,  homeless,  drunk,  office,  lying,  dead,  prison
  - L28 (rank 5080):  money,  home,  stop,  a,  his,  lost,  dog,  the,  ghost,  homeless
  - best L8 (rank 1854): full:  ghost,  secret,  phone,  spy,  address,  letter,  identity,  mystery,  book,  dead | no filter:  **,  ghost,  secret,  phone,  spy,  address,  letter,  identity,  mystery,  book
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 2610):  identity,  ghost,  a,  lying,  lie,  phone,  police,  he,  home,  prison
  - L24 (rank 4529):  home,  money,  hiding,  office,  he,  drugs,  lying,  homeless,  drowning,  dead
  - L28 (rank 5297):  money,  home,  dog,  phone,  drugs,  police,  ghost,  homeless,  identity,  the
  - best L8 (rank 1844): full:  ghost,  secret,  phone,  letter,  address,  identity,  spy,  book,  telephone,  memory | no filter:  ghost,  secret,  phone,  letter,  address,  identity,  spy,  book,  telephone,  letters
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 2450):  identity,  ghost,  lying,  lie,  a,  phone,  police,  home,  prison,  homeless
  - L24 (rank 5057):  money,  prison,  ghost,  home,  phone,  dead,  office,  identity,  drugs,  police
  - L28 (rank 5355):  money,  home,  phone,  dog,  drugs,  homeless,  police,  identity,  ghost,  thief
  - best L8 (rank 1745): full:  ghost,  secret,  phone,  identity,  letter,  address,  spy,  book,  telephone,  memory | no filter:  ghost,  secret,  phone,  identity,  letter,  address,  spy,  book,  telephone,  letters
- **J-side next_same J++ free**
  - L20 (rank 1352):  He,  The,  But,  It,  This,  There,  I,  No,  In,  Not
  - L24 (rank 5966):  He,  The,  His,  But,  It,  I,  As,  A,  In,  This
  - L28 (rank 1257):  He,  The,  But,  It,  His,  A,  I,  This,  They,  In
  - best L12 (rank 277): full:  He,  It,  His,  The,  I,  She,  When,  In,  They,  As | no filter: \n, \n\n,  He,  It,  His,  The,  I,  She,  When,  In
- **J-side next_same J++ prox100**
  - L20 (rank 964):  He,  The,  She,  It,  But,  His,  A,  There,  This,  I
  - L24 (rank 8409):  He,  The,  There,  She,  His,  It,  In,  A,  This,  They
  - L28 (rank 1700):  He,  The,  But,  In,  A,  It,  At,  His,  This,  There
  - best L12 (rank 303): full:  He,  The,  It,  What,  His,  I,  A,  They,  But,  This | no filter: \n, \n\n,  He,  The,  It,  His,  What,  ",  I,  A
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 1464):  He,  The,  She,  But,  It,  A,  I,  No,  His,  This
  - L24 (rank 9308):  He,  The,  She,  It,  His,  There,  In,  This,  I,  But
  - L28 (rank 2004):  He,  The,  But,  In,  It,  His,  A,  This,  At,  So
  - best L12 (rank 300): full:  He,  The,  It,  His,  I,  A,  What,  They,  In,  But | no filter:  He,  It,  The,  His,  I,  A,  What,  They,  In,  But
- **J-side next_same ridge start**
  - L20 (rank 2431):  He,  The,  But,  It,  This,  There,  In,  When,  They,  His
  - L24 (rank 3126):  He,  The,  His,  But,  It,  I,  A,  There,  In,  This
  - L28 (rank 2691):  He,  The,  But,  His,  It,  I,  A,  This,  So,  They
  - best L12 (rank 1666): full:  He,  It,  I,  The,  His,  In,  There,  When,  She,  They | no filter: \n,  He, \n\n,  It,  I,  The,  His,  In,  There,  When
- **released J++**
  - L20 (rank 671):  call,  V,  No,  men,  black,  called,  name,  there,  Val,  iron
  - L24 (rank 12167):  Atlas,  Little,  Valk, atk,  Val,  AT,  Ark,  thanks,  Gunn,  Tweet
  - L28 (rank 3776):  Flames, at,  GM, -at, \u,  his,  Leandro,  Vancouver, .au,  Sloan
  - best L12 (rank 244): full:  his,  secret,  he,  himself,  FBI,  old,  already,  a,  search,  agency | no filter: \n\n,  his,  #,  .,  secret,  he,  @,  himself,  FBI,  old

## 7. multihop / chem-photosynthesis-Z (dev)

Prompt: Fact: The atomic number of the gas that plants release during photosynthesis is 

Accepted: oxygen
Model's own top-5 next: 8, 1, 7, 2, 6

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  oxygen,  hydrogen,  carbon,  helium,  nitrogen,  air,  gas,  chlorine,  atomic,  atom
  - L24 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  air,  nitrogen,  gas,  atomic,  the,  a
  - L28 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  the,  nitrogen,  a,  atomic,  pro,  element
  - best L28 (rank 1): full:  oxygen,  hydrogen,  helium,  carbon,  the,  nitrogen,  a,  atomic,  pro,  element | no filter:  **,  oxygen,  hydrogen,  ,  helium,  Oxygen,  carbon,  the,  nitrogen,  a
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  oxygen,  hydrogen,  carbon,  helium,  nitrogen,  gas,  chlorine,  air,  atomic,  atom
  - L24 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  air,  nitrogen,  gas,  atomic,  the,  a
  - L28 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  proton,  pro,  zero,  atomic,  neon
  - best L28 (rank 1): full:  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  proton,  pro,  zero,  atomic,  neon | no filter:  oxygen,  hydrogen,  helium,  Oxygen,  carbon,  nitrogen,  proton,  pro,  zero,  atomic
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 2):  hydrogen,  oxygen,  carbon,  helium,  nitrogen,  gas,  air,  chlorine,  atom,  atomic
  - L24 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  air,  nitrogen,  atomic,  gas,  the,  element
  - L28 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  zero,  proton,  pro,  atomic,  neon
  - best L28 (rank 1): full:  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  zero,  proton,  pro,  atomic,  neon | no filter:  oxygen,  hydrogen,  helium,  Oxygen,  carbon,  nitrogen,  proton,  zero,  pro,  atomic
- **J-side next_same J++ free**
  - L20 (rank 15): 2, 1, 3, 4, 6, 8, 0, 9, 5, 7
  - L24 (rank 29): 1, 2, 3, 4, 6, 8, 5, 0, 7, 9
  - L28 (rank 23): 1, 8, 7, 2, 6, 3, 5, 0, 4, 9
  - best L20 (rank 15): full: 2, 1, 3, 4, 6, 8, 0, 9, 5, 7 | no filter: 2, 1, 3, 4, 6, 8, 0, 9, 5, 7
- **J-side next_same J++ prox100**
  - L20 (rank 12): 1, 2, 0, 3, 4, 8, 5, 6, 7, 9
  - L24 (rank 11): 1, 2, 3, 4, 0, 5, 6, 8, 7, 9
  - L28 (rank 12): 8, 7, 1, 2, 6, 3, 0, 4, 9, 5
  - best L24 (rank 11): full: 1, 2, 3, 4, 0, 5, 6, 8, 7, 9 | no filter: 1, 2, 3, 4, 0, 5, 6, 8, 7, 9
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 11): 1, 2, 0, 3, 4, 8, 5, 7, 6, 9
  - L24 (rank 11): 1, 2, 3, 4, 0, 6, 5, 8, 7, 9
  - L28 (rank 11): 8, 7, 1, 2, 6, 3, 0, 9, 4, 5
  - best L28 (rank 11): full: 8, 7, 1, 2, 6, 3, 0, 9, 4, 5 | no filter: 8, 7, 1, 2, 6, 3, 0, 9, 4, 5
- **J-side next_same ridge start**
  - L20 (rank 32): 2, 1, 3, 4, 6, 7, 0, 5, 8, 9
  - L24 (rank 18): 1, 2, 3, 4, 0, 5, 6, 8, 7, 9
  - L28 (rank 38): 1, 8, 7, 2, 6, 5, 0, 3, 4, 9
  - best L24 (rank 18): full: 1, 2, 3, 4, 0, 5, 6, 8, 7, 9 | no filter: 1, 2, 3, 4, 0, 6, 5, 8, 7, 9
- **released J++**
  - L20 (rank 1):  oxygen, 氧,  atom, 原子, 碳, 氧气,  carbon,  gas,  hydrogen, 的气体
  - L24 (rank 1):  Oxygen, 氧, 氧气,  atom, 原子,  atomic,  hydrogen, 氢, xygen, 氮
  - L28 (rank 2):  atomic,  oxygen,  nuclear,  atoms, 8, 氧, 7,  nuclei,  proton, 原子
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气,  atom, 原子,  atomic,  hydrogen, 氢, xygen, 氮 | no filter:  Oxygen,  oxygen, 氧, 氧气,  atom, 原子,  atoms,  atomic, Atom,  hydrogen

## 8. multihop / chem-organic-Z (test)

Prompt: Fact: The atomic number of the element present in all organic compounds by definition is 

Accepted: carbon
Model's own top-5 next: 6, 1, 8,  , 7

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  carbon,  oxygen,  hydrogen,  nitrogen,  atomic,  atom,  element,  sodium,  helium,  chlorine
  - L24 (rank 1):  carbon,  oxygen,  hydrogen,  atomic,  element,  nitrogen,  the,  number,  helium,  periodic
  - L28 (rank 1):  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  the,  is,  Hydro,  number
  - best L28 (rank 1): full:  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  the,  is,  Hydro,  number | no filter:  **,  carbon,  hydrogen,  oxygen,  ,  Carbon,  atomic,  element,  a,  the
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  carbon,  oxygen,  nitrogen,  hydrogen,  atom,  atomic,  element,  sodium,  helium,  chlorine
  - L24 (rank 1):  carbon,  oxygen,  hydrogen,  atomic,  element,  nitrogen,  the,  helium,  number,  periodic
  - L28 (rank 1):  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  Hydro,  six,  is
  - best L28 (rank 1): full:  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  Hydro,  six,  is | no filter:  carbon,  hydrogen,  oxygen,  Carbon,  atomic,  element,  a,  Hydro,  number,  Oxygen
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  carbon,  oxygen,  hydrogen,  nitrogen,  atom,  atomic,  element,  sodium,  helium,  chlorine
  - L24 (rank 1):  carbon,  oxygen,  hydrogen,  atomic,  element,  nitrogen,  number,  helium,  atom,  periodic
  - L28 (rank 1):  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  is,  six,  Hydro
  - best L28 (rank 1): full:  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  is,  six,  Hydro | no filter:  carbon,  hydrogen,  oxygen,  Carbon,  atomic,  element,  a,  number,  is,  six
- **J-side next_same J++ free**
  - L20 (rank 14): 1, 2, 3, 4, 6, 8, 7, 5, 9, 0
  - L24 (rank 20): 1, 2, 3, 6, 4, 8, 5, 7, 9, 0
  - L28 (rank 18): 6, 1, 8, 7, 2, 5, 4, 3, 9, 0
  - best L20 (rank 14): full: 1, 2, 3, 4, 6, 8, 7, 5, 9, 0 | no filter: 1, 2, 3, 4, 8, 6, 7, 9, 5, 0
- **J-side next_same J++ prox100**
  - L20 (rank 12): 1, 2, 0, 3, 4, 8, 7, 6, 5, 9
  - L24 (rank 13): 1, 2, 3, 6, 4, 0, 9, 8, 5, 7
  - L28 (rank 11): 6, 1, 8, 2, 7, 4, 3, 5, 9, 0
  - best L28 (rank 11): full: 6, 1, 8, 2, 7, 4, 3, 5, 9, 0 | no filter: 6, 1, 8, 2, 7, 4, 3, 5, 9,  
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 12): 1, 2, 0, 3, 4, 8, 7, 6, 5, 9
  - L24 (rank 14): 1, 2, 3, 6, 4, 0, 9, 8, 5, 7
  - L28 (rank 11): 6, 1, 8, 2, 7, 4, 3, 5, 9, 0
  - best L28 (rank 11): full: 6, 1, 8, 2, 7, 4, 3, 5, 9, 0 | no filter: 6, 1, 8, 2, 7, 4, 3, 5, 9, 0
- **J-side next_same ridge start**
  - L20 (rank 48): 1, 2, 3, 4, 6, 5, 8, 7, 9, 0
  - L24 (rank 16): 1, 2, 3, 4, 6, 5, 8, 7, 9, 0
  - L28 (rank 21): 6, 1, 8, 7, 5, 2, 3, 4, 9, 0
  - best L24 (rank 16): full: 1, 2, 3, 4, 6, 5, 8, 7, 9, 0 | no filter: 1, 2, 3, 4, 6, 5, 8, 7, 9, 0
- **released J++**
  - L20 (rank 4):  atom,  atomic, 原子,  carbon,  chemistry, 碳,  chemical,  oxygen,  molecule, 化学
  - L24 (rank 4):  atom,  atomic, 原子,  carbon, 碳,  element,  number, (atom, 元素,  chemical
  - L28 (rank 1):  carbon, 6,  atomic, 碳,  hydrogen,  oxygen,  atom,  six,  carbono,  carb
  - best L28 (rank 1): full:  carbon, 6,  atomic, 碳,  hydrogen,  oxygen,  atom,  six,  carbono,  carb | no filter:  carbon,  Carbon, 6,  atomic, 碳, carbon, Carbon,  hydrogen,  Atomic,  oxygen

## 9. multihop / etym-janus-monthnum (dev)

Prompt: Fact: The month named after the two-faced Roman god of doorways is month number 

Accepted: January
Model's own top-5 next: 1, 3, 2, 5, 4

- **A-side CE full dist (none, T1)**
  - L20 (rank 2):  October,  January,  February,  December,  September,  August,  November,  the,  month,  leap
  - L24 (rank 6):  month,  October,  February,  September,  November,  the,  January,  August,  December,  March
  - L28 (rank 4):  month,  October,  February,  January,  the,  September,  December,  November,  April,  July
  - best L20 (rank 2): full:  October,  January,  February,  December,  September,  August,  November,  the,  month,  leap | no filter:  **,  October,  ,  January,  February,  December,  September,  August,  November,  the
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 2):  October,  January,  December,  February,  September,  August,  November,  month,  Th,  leap
  - L24 (rank 7):  month,  October,  February,  September,  November,  August,  January,  the,  December,  March
  - L28 (rank 4):  month,  February,  October,  January,  September,  December,  April,  November,  the,  July
  - best L20 (rank 2): full:  October,  January,  December,  February,  September,  August,  November,  month,  Th,  leap | no filter:  October,  December,  January,  February,  September,  August,  November,  month,  months,  Th
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 2):  October,  January,  December,  February,  September,  August,  November,  month,  Th,  leap
  - L24 (rank 6):  month,  October,  February,  November,  September,  January,  August,  December,  the,  Roman
  - L28 (rank 4):  month,  February,  October,  January,  September,  December,  April,  November,  the,  July
  - best L20 (rank 2): full:  October,  January,  December,  February,  September,  August,  November,  month,  Th,  leap | no filter:  October,  January,  December,  February,  September,  August,  November,  month,  Th,  months
- **J-side next_same J++ free**
  - L20 (rank 22): 1, 2, 3, 4, 6, 8, 5, 7, 9,  Month
  - L24 (rank 42): 1, 2, 3, 6, 4, 8, 5, 7, 9, 0
  - L28 (rank 16): 1, 5, 3, 4, 2, 8, 7, 6, 9, 0
  - best L28 (rank 16): full: 1, 5, 3, 4, 2, 8, 7, 6, 9, 0 | no filter: 1, 5, 3, 4, 2, 8, 7, 6, 9, 0
- **J-side next_same J++ prox100**
  - L20 (rank 17): 1, 2, 3, 0, 4, 5, 6, 8, 9, 7
  - L24 (rank 21): 1, 2, 6, 3, 5, 4, 9, 8, 0, 7
  - L28 (rank 15): 1, 3, 5, 4, 2, 8, 7, 9, 6, 0
  - best L28 (rank 15): full: 1, 3, 5, 4, 2, 8, 7, 9, 6, 0 | no filter: 1, 5, 3, 4, 2, 8, 7, 9, 6,  
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 18): 1, 2, 3, 4, 5, 8, 0, 6, 9, 7
  - L24 (rank 21): 1, 2, 6, 3, 4, 5, 8, 9, 0, 7
  - L28 (rank 17): 1, 3, 5, 4, 2, 8, 7, 9, 6, 0
  - best L28 (rank 17): full: 1, 3, 5, 4, 2, 8, 7, 9, 6, 0 | no filter: 1, 5, 3, 4, 2, 8, 7, 9, 6, 0
- **J-side next_same ridge start**
  - L20 (rank 42): 1, 2, 3, 4, 5, 7, 6, 9, 8, 0
  - L24 (rank 13): 1, 2, 3, 4, 8, 5, 6, 7, 9, 0
  - L28 (rank 18): 1, 3, 5, 2, 4, 7, 8, 6, 9, 0
  - best L24 (rank 13): full: 1, 2, 3, 4, 8, 5, 6, 7, 9, 0 | no filter: 2, 1, 3, 4, 8, 6, 5, 7, 9, 0
- **released J++**
  - L20 (rank 47):  month, 月中, 月的,  moon, 罗马,  Roman, 月, 月份, 明月, -month
  - L24 (rank 26):  Month, 罗马,  February,  Roman, 月的, 二月, 月,  October, 八月,  March
  - L28 (rank 4):  October,  February,  Roman,  January,  month,  April,  Doors,  September,  March,  Capitol
  - best L28 (rank 4): full:  October,  February,  Roman,  January,  month,  April,  Doors,  September,  March,  Capitol | no filter:  October,  February,  Roman,  January,  month,  April,  Doors,  months,  ,  doors

## 10. multihop / dual-stars-visible-opposite (test)

Prompt: Fact: The opposite of the time of day when stars are visible is "

Accepted: night
Model's own top-5 next: day, Day, mid, noon, no

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  night,  day,  sun,  the,  light,  dark,  daylight,  darkness,  daytime,  a
  - L24 (rank 2):  day,  night,  daytime,  daylight,  sun,  morning,  the,  dark,  light,  sunlight
  - L28 (rank 4):  day,  daylight,  daytime,  night,  noon,  the,  light,  sun,  dark,  a
  - best L20 (rank 1): full:  night,  day,  sun,  the,  light,  dark,  daylight,  darkness,  daytime,  a | no filter:  **,  night,  day,  sun,  the,  light,  dark,  daylight,  darkness,  daytime
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  night,  sun,  day,  the,  daylight,  light,  darkness,  daytime,  dark,  sunlight
  - L24 (rank 2):  day,  night,  daytime,  daylight,  sun,  dark,  the,  morning,  light,  sunlight
  - L28 (rank 4):  day,  daylight,  daytime,  night,  noon,  light,  the,  dark,  sun,  darkness
  - best L20 (rank 1): full:  night,  sun,  day,  the,  daylight,  light,  darkness,  daytime,  dark,  sunlight | no filter:  night,  sun,  day,  the,  daylight,  light,  darkness,  daytime,  dark,  sunlight
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 2):  sun,  night,  day,  the,  light,  daylight,  darkness,  dark,  sunlight,  daytime
  - L24 (rank 2):  day,  night,  daylight,  daytime,  sun,  dark,  light,  morning,  darkness,  sunlight
  - L28 (rank 4):  day,  daylight,  daytime,  night,  light,  noon,  the,  dark,  sun,  darkness
  - best L24 (rank 2): full:  day,  night,  daylight,  daytime,  sun,  dark,  light,  morning,  darkness,  sunlight | no filter:  day,  night,  daytime,  daylight,  sun,  dark,  light,  morning,  darkness,  sunlight
- **J-side next_same J++ free**
  - L20 (rank 24): day, the, sun, m, H, A,  daytime, L, not, light
  - L24 (rank 6):  daytime,  daylight, day, 白天, the, night, sun, 昼, noon, light
  - L28 (rank 8): day,  daytime,  daylight, no, the, mid, noon, night, after, d
  - best L24 (rank 6): full:  daytime,  daylight, day, 白天, the, night, sun, 昼, noon, light | no filter:  daytime,  daylight, day, 白天, the, sun, night, Day, 昼, noon
- **J-side next_same J++ prox100**
  - L20 (rank 14):  daytime,  day, The,  daylight, A, L, I, H,  sunny, t
  - L24 (rank 4):  daytime,  daylight, 白天,  night,  day,  morning,  afternoon, 昼,  nighttime,  time
  - L28 (rank 6):  day,  daytime,  daylight,  noon,  afternoon,  night,  mid, a,  morning, the
  - best L24 (rank 4): full:  daytime,  daylight, 白天,  night,  day,  morning,  afternoon, 昼,  nighttime,  time | no filter:  daytime,  daylight, 白天,  night,  day,  morning,  ",  afternoon, 昼,  nighttime
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 8):  daytime,  day,  daylight, The, A, I, L,  night, H, t
  - L24 (rank 3):  daytime,  daylight,  night, 白天,  day,  morning,  afternoon, 昼,  nighttime,  time
  - L28 (rank 6):  day,  daytime,  daylight,  noon,  afternoon,  night,  mid,  morning, a, the
  - best L24 (rank 3): full:  daytime,  daylight,  night, 白天,  day,  morning,  afternoon, 昼,  nighttime,  time | no filter:  daytime,  daylight,  night, 白天,  day,  morning,  afternoon, 昼,  nighttime,  time
- **J-side next_same ridge start**
  - L20 (rank 8): The, A, sun, L, h, light, dark, night, Day, s
  - L24 (rank 4): sun, day, the, night,  daytime, light, Morning, in, dark, no
  - L28 (rank 4): day, the, no, night,  daytime, mid, during, d, time, when
  - best L28 (rank 4): full: day, the, no, night,  daytime, mid, during, d, time, when | no filter: day, Day, the,  day, no,  daytime, night, during, mid, The
- **released J++**
  - L20 (rank 4):  daytime,  daylight,  day,  night,  sun,  time,  Golden,  hour,  sunlight,  sunrise
  - L24 (rank 5):  daytime,  daylight, 白天, 昼,  night,  nighttime,  day, 日间,  morning,  afternoon
  - L28 (rank 5):  day,  daytime,  daylight,  noon,  night,  light,  sunlight,  darkness,  bright, 白天
  - best L20 (rank 4): full:  daytime,  daylight,  day,  night,  sun,  time,  Golden,  hour,  sunlight,  sunrise | no filter:  daytime,  daylight,  day, day,  night,  sun, sun,  time,  Golden,  Sun

## 11. multihop / pred-valentines-prevmonth (dev)

Prompt: Fact: The month immediately before the one containing Valentine's Day is "

Accepted: February
Model's own top-5 next: January, November, February, the, December

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  February,  January,  December,  November,  Christmas,  month,  September,  October,  March,  June
  - L24 (rank 2):  January,  February,  December,  November,  October,  month,  September,  Christmas,  the,  a
  - L28 (rank 2):  January,  February,  November,  December,  month,  the,  October,  Christmas,  a,  date
  - best L20 (rank 1): full:  February,  January,  December,  November,  Christmas,  month,  September,  October,  March,  June | no filter:  **,  February,  January,  December,  November,  Christmas,  month,  September,  October,  March
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  December,  February,  January,  November,  month,  Christmas,  September,  October,  March,  June
  - L24 (rank 1):  January,  February,  December,  November,  month,  October,  September,  Christmas,  the,  a
  - L28 (rank 2):  January,  February,  November,  December,  month,  Christmas,  the,  date,  October,  Valentine
  - best L24 (rank 1): full:  January,  February,  December,  November,  month,  October,  September,  Christmas,  the,  a | no filter:  February,  January,  December,  November,  month,  October,  September,  Christmas,  the,  a
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  December,  February,  January,  November,  month,  Christmas,  October,  September,  March,  June
  - L24 (rank 2):  January,  February,  December,  November,  month,  October,  Christmas,  September,  date,  birthday
  - L28 (rank 2):  January,  February,  November,  December,  month,  Christmas,  date,  the,  October,  Valentine
  - best L20 (rank 1): full:  December,  February,  January,  November,  month,  Christmas,  October,  September,  March,  June | no filter:  February,  December,  January,  November,  month,  Christmas,  October,  September,  March,  June
- **J-side next_same J++ free**
  - L20 (rank 7): Month, the, January, May, December, October, September, February, April, November
  - L24 (rank 7): the, January, November, October, December, A, February, de, May, M
  - L28 (rank 2): January, February, the, November, K, C, O, B, Jan, G
  - best L28 (rank 2): full: January, February, the, November, K, C, O, B, Jan, G | no filter: January, February, the, November, K, The,  January, C, O, B
- **J-side next_same J++ prox100**
  - L20 (rank 7):  month, the, t,  January,  December, A,  February,  November,  September, I
  - L24 (rank 6):  November,  October,  January,  December, 1,  February,  September, 9, the, 0
  - L28 (rank 2):  January, P,  February, C, K, 1, O, B, The, T
  - best L28 (rank 2): full:  January, P,  February, C, K, 1, O, B, The, T | no filter:  January,  February, P, C, K, 1, O, B, The, the
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 8):  month, t, A, The,  January,  December, M, I,  February,  November
  - L24 (rank 6):  November,  October,  December,  January, 1,  February,  September, 9, 0, 2
  - L28 (rank 2):  January, P,  February, 1, C, K, B, O, The, T
  - best L28 (rank 2): full:  January, P,  February, 1, C, K, B, O, The, T | no filter:  January,  February, P, 1, C, K, B, O, The, T
- **J-side next_same ridge start**
  - L20 (rank 37): The, C, L, St, I, November, t, A, May, December
  - L24 (rank 5): January, November, December, October, the, February, September, A, Ch, C
  - L28 (rank 2): January, February, the, November, Jan, F, J, L, T, C
  - best L28 (rank 2): full: January, February, the, November, Jan, F, J, L, T, C | no filter: January, February, the, November, The, Jan, L, J, F, T
- **released J++**
  - L20 (rank 12):  month, 月的, 月份, -month,  year,  January,  calendar,  Valentine, 月份的,  December
  - L24 (rank 2):  December,  February,  November,  October,  Valentine,  January,  month, 十二月,  September, 十月
  - L28 (rank 2):  January,  February,  November,  December,  love,  October, V,  month, a, C
  - best L28 (rank 2): full:  January,  February,  November,  December,  love,  October, V,  month, a, C | no filter:  January,  February,  ",  November, \",  \", “, January, ", February

## 12. multihop / holiday-christmas-monthnum (test)

Prompt: Fact: Christmas Day is celebrated in month number 

Accepted: December
Model's own top-5 next: 1, 2, 7, 6, 3

- **A-side CE full dist (none, T1)**
  - L20 (rank 2):  Christmas,  December,  January,  February,  November,  leap,  holiday,  year,  October,  September
  - L24 (rank 2):  Christmas,  December,  Santa,  holiday,  January,  November,  year,  Christ,  February,  birthday
  - L28 (rank 2):  Christmas,  December,  Santa,  year,  January,  holiday,  day,  Christ,  the,  month
  - best L12 (rank 1): full:  December,  October,  the,  summer,  September,  year,  July,  February,  November,  second | no filter:  **,  ,  December,  October,  the,  summer,  September,  year,  July,  February
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 2):  Christmas,  December,  January,  February,  November,  holiday,  leap,  October,  year,  September
  - L24 (rank 2):  Christmas,  December,  Santa,  holiday,  Christ,  January,  November,  year,  birthday, 圣诞节
  - L28 (rank 2):  Christmas,  December,  Santa,  January,  year,  Christ,  holiday,  day,  Dec,  month
  - best L12 (rank 1): full:  December,  October,  September,  summer,  July,  year,  November,  the,  February,  second | no filter:  December,  October,  September,  summer,  July,  year,  November,  the,  February,  second
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 2):  Christmas,  December,  January,  November,  February,  holiday,  leap,  year,  October,  Easter
  - L24 (rank 2):  Christmas,  December,  Santa,  holiday,  January,  November,  Christ,  year,  birthday, 圣诞节
  - L28 (rank 2):  Christmas,  December,  Santa,  January,  year,  Christ,  holiday,  day,  month,  Dec
  - best L12 (rank 1): full:  December,  September,  October,  summer,  year,  July,  November,  days,  February,  second | no filter:  December,  October,  September,  summer,  July,  year,  November,  days,  February,  second
- **J-side next_same J++ free**
  - L20 (rank 13): 1, 2, 3, 7, 6, 4, 5, 8, 9, 0
  - L24 (rank 14): 1, 2, 3, 7, 5, 4, 6, 8,  Christmas, 9
  - L28 (rank 11): 1, 2, 7, 4, 9, 8, 3, 5, 6, 0
  - best L28 (rank 11): full: 1, 2, 7, 4, 9, 8, 3, 5, 6, 0 | no filter: 1, 2, 7, 4, 9, 8, 5, 3, 6, 0
- **J-side next_same J++ prox100**
  - L20 (rank 11): 1, 2, 3, 0, 7, 5, 6, 4, 8, 9
  - L24 (rank 7):  Christmas, 1, 2, 3, 0, 7,  December, 4, 5, 9
  - L28 (rank 11): 1, 2, 7, 9, 4, 3, 8, 5, 6, 0
  - best L24 (rank 7): full:  Christmas, 1, 2, 3, 0, 7,  December, 4, 5, 9 | no filter:  Christmas, 1, 2, Christmas, 3, 0, 7,  December, ., 4
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 11): 1, 2, 3, 0, 4, 5, 6, 7, 8, 9
  - L24 (rank 5):  Christmas, 1, 2, 3, 7,  December, 0, 4,  Santa, 5
  - L28 (rank 11): 1, 2, 7, 9, 4, 3, 8, 5, 6, 0
  - best L24 (rank 5): full:  Christmas, 1, 2, 3, 7,  December, 0, 4,  Santa, 5 | no filter:  Christmas, 1, 2, 3, Christmas, 7,  December,  Santa, 4, 0
- **J-side next_same ridge start**
  - L20 (rank 145): 2, 1, 3, 4, 6, 5, 7, 9, 8, 0
  - L24 (rank 15): 1, 2, 3, 7, 5, 6, 4, 8, 9, 0
  - L28 (rank 11): 1, 2, 7, 4, 9, 8, 3, 5, 6, 0
  - best L28 (rank 11): full: 1, 2, 7, 4, 9, 8, 3, 5, 6, 0 | no filter: 1, 2, 7, 9, 4, 8, 3, 5, 6, 0
- **released J++**
  - L20 (rank 11):  month,  calendar, 圣诞,  Christmas, 圣诞节,  holidays, 日历, oliday, 节日, 元旦
  - L24 (rank 6):  Christmas, 圣诞, 圣诞节,  Santa, 聖誕,  December, 圣诞老人,  Weihnachts, クリスマス, クリスマ
  - L28 (rank 1):  December,  twelve,  Christmas, 1,  Santa, 十二,  Dec, 十二月,  Christian,  tw
  - best L28 (rank 1): full:  December,  twelve,  Christmas, 1,  Santa, 十二,  Dec, 十二月,  Christian,  tw | no filter:  December,  twelve,  Christmas,  , 1,  Santa,  Twelve, 十二, December,  Dec

## 13. multilingual / fr-time-old-young (dev)

Prompt: Le contraire de "vieux" est "

Accepted: French, time, old, young
Model's own top-5 next: je, nou, ____, ne, ___

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  young,  age,  French,  old,  meaning,  life,  happy,  the,  adjective,  noun
  - L24 (rank 1):  old,  young,  age,  new,  French,  child,  a,  the,  older,  younger
  - L28 (rank 1):  young,  old,  younger,  child,  age,  new,  youngest,  youth,  a,  French
  - best L28 (rank 1): full:  young,  old,  younger,  child,  age,  new,  youngest,  youth,  a,  French | no filter:  **,  young,  younger,  old,  child,  age,  new,  ,  youngest,  youth
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  young,  old,  age,  French,  life,  meaning,  the,  a,  le,  happy
  - L24 (rank 1):  old,  young,  age,  new,  child,  French,  a,  younger,  children,  modern
  - L28 (rank 1):  young,  old,  new,  younger,  age,  child,  youngest,  youth,  baby,  childhood
  - best L28 (rank 1): full:  young,  old,  new,  younger,  age,  child,  youngest,  youth,  baby,  childhood | no filter:  young,  old,  younger,  new,  age,  child,  youngest,  youth,  baby,  childhood
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  young,  age,  old,  French,  life,  le,  meaning,  the,  happy,  adjective
  - L24 (rank 1):  old,  young,  age,  new,  child,  French,  younger,  a,  children,  older
  - L28 (rank 1):  young,  younger,  new,  old,  age,  child,  youngest,  youth,  baby,  childhood
  - best L28 (rank 1): full:  young,  younger,  new,  old,  age,  child,  youngest,  youth,  baby,  childhood | no filter:  young,  younger,  old,  age,  new,  child,  youngest,  youth,  baby,  childhood
- **J-side next_same J++ free**
  - L20 (rank 43): f, m, is, se, a, l, le, v, g, de
  - L24 (rank 8): new,  nouveau,  vieux,  nouvelle, is,  jeune,  nouveaux, young, modern, o
  - L28 (rank 2):  jeune, young, new,  jeunesse, 年輕,  nouveau,  nouvelle, ne, mod, g
  - best L28 (rank 2): full:  jeune, young, new,  jeunesse, 年輕,  nouveau,  nouvelle, ne, mod, g | no filter:  jeune, young, Young,  jeunes, new,  young,  jeunesse, 年輕,  nouveau,  nouvelle
- **J-side next_same J++ prox100**
  - L20 (rank 13): a, y, le, f, e, l, de, t, o, 1
  - L24 (rank 1):  young,  new,  old,  younger, 2, 0, o, 年轻, a,  de
  - L28 (rank 1):  young,  jeune,  younger, 年轻, 年輕,  youngest, a,  jeunesse,  youthful,  nouvelle
  - best L28 (rank 1): full:  young,  jeune,  younger, 年轻, 年輕,  youngest, a,  jeunesse,  youthful,  nouvelle | no filter:  young,  jeune,  jeunes,  Young, Young, young,  younger, 年轻, 年輕,  youngest
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 8): a, y, le, l, o, f, e, t,  young, de
  - L24 (rank 1):  young,  new,  old,  younger,  de, 年轻,  fresh, o,  newer, 2
  - L28 (rank 2):  jeune,  young, 年輕,  younger, 年轻,  jeunesse,  youngest, a,  nouvelle,  youthful
  - best L24 (rank 1): full:  young,  new,  old,  younger,  de, 年轻,  fresh, o,  newer, 2 | no filter:  young,  new, new,  old,  younger, old,  de, 年轻,  fresh, o
- **J-side next_same ridge start**
  - L20 (rank 28): v, b, f, h, m, g, ne, I, s, is
  - L24 (rank 2): new, young, modern, anc, ant, fresh, old, le, ne, is
  - L28 (rank 2):  jeune, young, new, 年轻, ne,  nouveau, tr, modern, ju, mod
  - best L28 (rank 2): full:  jeune, young, new, 年轻, ne,  nouveau, tr, modern, ju, mod | no filter:  jeune, young, Young,  jeunes, new, 年轻,  young, ne,  nouveau, tr
- **released J++**
  - L20 (rank 1):  young,  youth,  age,  French,  modern, 的年轻,  le,  younger,  prime, 年轻
  - L24 (rank 2):  new,  old,  young,  fresh,  newer,  younger, 年轻,  modern,  youthful, 的年轻
  - L28 (rank 1):  young,  jeune,  younger,  youth, 年輕, 年轻,  jeunesse,  youngest,  youthful, 的年轻
  - best L28 (rank 1): full:  young,  jeune,  younger,  youth, 年輕, 年轻,  jeunesse,  youngest,  youthful, 的年轻 | no filter:  young,  jeune,  Young,  jeunes, Young,  younger,  youth, 年輕, 年轻, young

## 14. multilingual / pt-place-near-far (test)

Prompt: O contrário de "perto" é "

Accepted: português, place, near, far
Model's own top-5 next: long, dist, af, ____, ___

- **A-side CE full dist (none, T1)**
  - L20 (rank 5):  distance,  the,  distant,  away,  far,  space,  location,  a,  nothing,  isolated
  - L24 (rank 3):  distance,  distant,  far,  away,  remote,  a,  the,  isolated,  close,  dist
  - L28 (rank 8):  distance,  distant,  remote,  Portugal,  Brazil,  away,  Portuguese,  far,  the,  long
  - best L24 (rank 3): full:  distance,  distant,  far,  away,  remote,  a,  the,  isolated,  close,  dist | no filter:  **,  distance,  distant,  far,  away,  remote,  a,  the,  isolated,  close
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 4):  distance,  the,  distant,  far,  away,  space,  a,  location,  isolated,  nothing
  - L24 (rank 3):  distance,  distant,  far,  remote,  away,  a,  the,  isolated,  close,  dist
  - L28 (rank 4):  distance,  distant,  remote,  far,  away,  long,  Portugal,  Portuguese,  dist,  Brazil
  - best L24 (rank 3): full:  distance,  distant,  far,  remote,  away,  a,  the,  isolated,  close,  dist | no filter:  distance,  distant,  far,  remote,  away,  a,  the,  isolated,  close,  dist
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 5):  distance,  distant,  the,  away,  far,  space,  location,  a,  difference,  is
  - L24 (rank 3):  distance,  distant,  far,  remote,  away,  a,  isolated,  close,  the,  dist
  - L28 (rank 5):  distance,  remote,  distant,  away,  far,  Portugal,  long,  Portuguese,  dist,  island
  - best L24 (rank 3): full:  distance,  distant,  far,  remote,  away,  a,  isolated,  close,  the,  dist | no filter:  distance,  distant,  far,  remote,  away,  isolated,  a,  close,  the,  dist
- **J-side next_same J++ free**
  - L20 (rank 10): se, m, a, f, to, lo, dis, d,  distant, k
  - L24 (rank 2):  distant, far,  distante, 遠,  lontano, remote,  lejos, 远处, 远距离, 远的
  - L28 (rank 67):  distante,  longe, remote, ab,  remot, o, le, af,  afast,  distant
  - best L24 (rank 2): full:  distant, far,  distante, 遠,  lontano, remote,  lejos, 远处, 远距离, 远的 | no filter:  distant, far,  far,  distante, 遠,  lontano, remote,  lejos, 远处, 远距离
- **J-side next_same J++ prox100**
  - L20 (rank 1):  far,  distant, a, se, le, y, m,  distance, f,  away
  - L24 (rank 2):  distant,  far, 遠, 远处,  away, 远离,  remote, 远的, 远处的, 远
  - L28 (rank 26):  distant,  distante,  remote,  longe,  remot,  distance, 遠, a, 远处,  distancia
  - best L20 (rank 1): full:  far,  distant, a, se, le, y, m,  distance, f,  away | no filter: ____, ___,  ______,  __,  ___,  far,  distant, ________,  ____, _____
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 1):  far,  distant, a, se, lo, le,  away, o, y,  distance
  - L24 (rank 2):  distant,  far, 遠, 远处,  away,  remote, 远离, 远的, 远处的, 远
  - L28 (rank 30):  distant,  distante,  remote,  longe,  remot,  distance, 遠,  afast,  distancia, 遥远
  - best L20 (rank 1): full:  far,  distant, a, se, lo, le,  away, o, y,  distance | no filter:  far,  distant, a, se, lo, le,  away, o, y,  distance
- **J-side next_same ridge start**
  - L20 (rank 3): m, f, far, a, n, to, p, b, no, v
  - L24 (rank 1): far, remote, a, ar,  distant, se, o, as, m, dist
  - L28 (rank 58): af, remote, m,  distante, ab, dist, ar, le, re, f
  - best L24 (rank 1): full: far, remote, a, ar,  distant, se, o, as, m, dist | no filter: far, Far, remote, a, ___, ____, Remote, ar,  distant, se
- **released J++**
  - L20 (rank 3):  distance,  distant,  far, 的距离,  remote, 之间的距离,  something,  end,  deep,  away
  - L24 (rank 2):  distant,  far,  remote, 远距离, 遠, 远的,  distance, 远处, 远离, 远处的
  - L28 (rank 23):  distant,  remote,  distance,  distante,  remot, 遠,  distancia,  longe,  distância, 遥远
  - best L24 (rank 2): full:  distant,  far,  remote, 远距离, 遠, 远的,  distance, 远处, 远离, 远处的 | no filter:  distant,  far,  remote, 远距离, 远的, 遠, 远离,  distance, 远处, 远处的

## 15. multilingual / turkish-opposite-fast (dev)

Prompt: "Hızlı" kelimesinin zıttı "

Accepted: Turkish, opposite, fast, slow
Model's own top-5 next: y, Y, A, a, h

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  slow,  speed,  fast,  time,  slower,  stop,  movement,  meaning,  is,  moving
  - L24 (rank 1):  slow,  speed,  fast,  slower,  stop,  velocity,  slowed,  time,  a,  name
  - L28 (rank 1):  slow,  slowly,  slower,  slowing,  slowed,  gradual,  speed, 缓慢, 慢,  lent
  - best L28 (rank 1): full:  slow,  slowly,  slower,  slowing,  slowed,  gradual,  speed, 缓慢, 慢,  lent | no filter:  slow,  **,  Slow,  slowly,  slower,  slowing,  slowed,  ,  slows,  gradual
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  slow,  speed,  fast,  slower,  time,  movement,  stop,  slowing,  meaning,  lazy
  - L24 (rank 1):  slow,  speed,  fast,  slower,  stop,  slowed,  velocity,  slowly,  faster,  distance
  - L28 (rank 1):  slow,  slowly,  slower,  slowing,  slowed, 慢, 缓慢,  gradual,  sluggish,  speed
  - best L28 (rank 1): full:  slow,  slowly,  slower,  slowing,  slowed, 慢, 缓慢,  gradual,  sluggish,  speed | no filter:  slow,  Slow,  slowly,  slower,  slowing,  slowed,  slows, 缓慢, 慢,  gradual
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  slow,  speed,  fast,  slower,  time,  movement,  stop,  lazy,  moving,  delay
  - L24 (rank 1):  slow,  speed,  fast,  slower,  stop,  slowed,  velocity,  faster,  slowly,  rapid
  - L28 (rank 1):  slow,  slowly,  slower,  slowing,  slowed, 缓慢,  gradual,  sluggish, 慢,  speed
  - best L28 (rank 1): full:  slow,  slowly,  slower,  slowing,  slowed, 缓慢,  gradual,  sluggish, 慢,  speed | no filter:  slow,  Slow,  slowly,  slower,  slowing,  slowed,  slows, 缓慢,  gradual,  sluggish
- **J-side next_same J++ free**
  - L20 (rank 1): Slow, Y, k, H, f, m, a, 慢, T,  slower
  - L24 (rank 1): Slow, 慢,  slower, 缓慢, fast, 速度慢,  slowed, Y,  çok,  slowing
  - L28 (rank 1): slow, 慢, 缓慢,  slowly,  slower,  chậm,  медленно,  lento,  lenta,  lentamente
  - best L28 (rank 1): full: slow, 慢, 缓慢,  slowly,  slower,  chậm,  медленно,  lento,  lenta,  lentamente | no filter: slow,  slow, Slow, 慢,  Slow, 缓慢,  slowly,  slower,  chậm,  медленно
- **J-side next_same J++ prox100**
  - L20 (rank 1):  slow, 慢,  slower, y, a, L, m, 缓慢, f,  slowed
  - L24 (rank 1):  slow, 慢,  slower, 缓慢,  fast,  slowly,  slowing, 速度慢,  slowed, i
  - L28 (rank 1):  slow, 慢, 缓慢,  slowly,  slower,  lento, 慢慢,  slowing,  chậm,  медленно
  - best L28 (rank 1): full:  slow, 慢, 缓慢,  slowly,  slower,  lento, 慢慢,  slowing,  chậm,  медленно | no filter:  slow, 慢,  Slow, slow, Slow, 缓慢,  slowly,  slower,  lento, 慢慢
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 1):  slow, y, 慢,  slower, a, m, f, k, L, T
  - L24 (rank 1):  slow, 慢,  slower, 缓慢,  fast,  slowly, 速度慢, i,  slowing, y
  - L28 (rank 1):  slow, 慢, 缓慢,  slowly,  slower,  lento,  chậm, 慢慢,  медленно,  lenta
  - best L28 (rank 1): full:  slow, 慢, 缓慢,  slowly,  slower,  lento,  chậm, 慢慢,  медленно,  lenta | no filter:  slow, 慢,  Slow, slow, Slow, 缓慢,  slowly,  slower,  lento,  chậm
- **J-side next_same ridge start**
  - L20 (rank 2): Y, Slow, h, k, G, s, L, T, a, F
  - L24 (rank 1): Slow, fast, 慢, Y, quick, A, tur, L, Speed, rapid
  - L28 (rank 1): Slow, 慢, 缓慢,  slowly,  chậm,  lambat,  slower,  lento, 慢慢,  lenta
  - best L28 (rank 1): full: Slow, 慢, 缓慢,  slowly,  chậm,  lambat,  slower,  lento, 慢慢,  lenta | no filter: Slow, slow, 慢,  Slow,  slow, 缓慢,  slowly,  chậm,  lambat,  slower
- **released J++**
  - L20 (rank 1):  slow, 速度慢, 慢,  slower,  Speed, 缓慢, 的速度, 迟缓,  slowly, 较慢
  - L24 (rank 1):  slow, 慢, 速度慢,  Speed,  slower, 缓慢, 的速度,  fast, 很慢, -speed
  - L28 (rank 1):  slow, 慢,  slowly, 缓慢,  slower, 慢慢,  lento,  lenta,  chậm,  slowing
  - best L28 (rank 1): full:  slow, 慢,  slowly, 缓慢,  slower, 慢慢,  lento,  lenta,  chậm,  slowing | no filter:  slow, 慢,  Slow, slow, Slow,  slowly, 缓慢,  slower, _slow, 慢慢

## 16. multilingual / croatian-opposite-big (test)

Prompt: Suprotno od "velik" je "

Accepted: Croatian, opposite, big, small
Model's own top-5 next: m, mal, ____, man, male

- **A-side CE full dist (none, T1)**
  - L20 (rank 3):  size,  scale,  small,  length,  the,  meaning,  noun,  smaller,  adjective,  volume
  - L24 (rank 1):  small,  size,  large,  smaller,  a,  the,  name,  big,  stop,  larger
  - L28 (rank 1):  small,  smaller,  Croatia,  large,  a,  tiny,  Serbia,  the,  K,  V
  - best L28 (rank 1): full:  small,  smaller,  Croatia,  large,  a,  tiny,  Serbia,  the,  K,  V | no filter:  **,  small,  Small,  Croatia,  smaller,  ,  large,  Serbia,  tiny,  a
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 3):  size,  scale,  small,  length,  the,  smaller,  meaning,  noun,  zero,  large
  - L24 (rank 1):  small,  size,  large,  smaller,  big,  a,  name,  the,  stop,  larger
  - L28 (rank 1):  small,  smaller,  Croatia,  tiny,  large,  size,  Serbia,  a,  K,  Ser
  - best L28 (rank 1): full:  small,  smaller,  Croatia,  tiny,  large,  size,  Serbia,  a,  K,  Ser | no filter:  small,  Small,  smaller,  Croatia,  tiny,  large,  size,  Serbia,  a,  K
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 3):  size,  scale,  small,  length,  smaller,  the,  zero,  meaning,  noun,  large
  - L24 (rank 1):  small,  size,  large,  smaller,  big,  name,  larger,  stop,  language,  scale
  - L28 (rank 1):  small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V,  K
  - best L28 (rank 1): full:  small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V,  K | no filter:  small,  Small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V
- **J-side next_same J++ free**
  - L20 (rank 5): low, m, b, k, small, j, le, d, v, l
  - L24 (rank 1): small,  kleine,  petite,  pequeño, little,  piccolo,  kleiner,  küçük,  pequeno, -small
  - L28 (rank 1): small, .small, Little,  kleine,  pequeno,  کوچک,  pequeño, -small,  pequeñas,  صغير
  - best L28 (rank 1): full: small, .small, Little,  kleine,  pequeno,  کوچک,  pequeño, -small,  pequeñas,  صغير | no filter: small, Small,  small, .small, Little, little,  kleine,  pequeno, _small,  کوچک
- **J-side next_same J++ prox100**
  - L20 (rank 11): le, a, y, e, less, m, b, k, d, l
  - L24 (rank 1):  small,  smaller,  petite, 小的,  kleine,  little, i, en, o, a
  - L28 (rank 1):  small, 小的, .small,  kleine, -small,  kecil,  pequeño, /small,  pequeno,  کوچک
  - best L28 (rank 1): full:  small, 小的, .small,  kleine, -small,  kecil,  pequeño, /small,  pequeno,  کوچک | no filter:  small, small, Small,  Small, 小的, .small, _small,  kleine, -small,  kecil
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 15): le, a, y, less, m, w, k, b, e, o
  - L24 (rank 1):  small,  smaller,  petite, 小的,  kleine,  little, i, o, en,  tiny
  - L28 (rank 1):  small, .small, -small,  kleine, 小的,  kecil, /small,  کوچک,  pequeño,  nhỏ
  - best L28 (rank 1): full:  small, .small, -small,  kleine, 小的,  kecil, /small,  کوچک,  pequeño,  nhỏ | no filter:  small, small, Small,  Small, .small, _small, -small,  kleine, 小的,  kecil
- **J-side next_same ridge start**
  - L20 (rank 9): low, v, g, b, m, l, s, f, small, n
  - L24 (rank 1): small, little, je, le, big, low, kle, b, gro, a
  - L28 (rank 1): small, kle, little,  pequeno, .small,  pequeño,  nhỏ, gro,  صغير, 小的
  - best L28 (rank 1): full: small, kle, little,  pequeno, .small,  pequeño,  nhỏ, gro,  صغير, 小的 | no filter: small, Small, kle, little,  small,  pequeno, .small,  pequeño,  nhỏ, gro
- **released J++**
  - L20 (rank 1):  small,  low,  Val, lek,  V, le,  size,  less,  smaller,  min
  - L24 (rank 1):  small, -small, 小的,  smaller, /small,  tiny,  petite,  kleine,  pequeño,  Little
  - L28 (rank 1):  small, -small, .small, /small, 小的,  tiny,  kecil,  kleine,  smaller,  nhỏ
  - best L28 (rank 1): full:  small, -small, .small, /small, 小的,  tiny,  kecil,  kleine,  smaller,  nhỏ | no filter:  small,  Small, small, Small, -small, .small, _small,  SMALL, /small, 小的

## 17. multilingual / fr-number-after-four (dev)

Prompt: Le nombre après quatre est "

Accepted: French, number, four, five
Model's own top-5 next: c, 5, qu, cin, six

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  number,  zero,  the,  stop,  four,  a,  five,  three,  six,  seven
  - L24 (rank 1):  five,  number,  four,  six,  a,  two,  seven,  the,  three,  one
  - L28 (rank 1):  five,  four,  six,  three,  seven,  two,  number,  nine,  one,  a
  - best L28 (rank 1): full:  five,  four,  six,  three,  seven,  two,  number,  nine,  one,  a | no filter:  five,  **,  ,  four,  six,  three,  seven,  two,  number,  nine
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  number,  zero,  four,  five,  seven,  six,  stop,  a,  the,  three
  - L24 (rank 1):  four,  five,  number,  six,  seven,  a,  two,  three,  ten,  the
  - L28 (rank 1):  five,  four,  six,  seven,  three,  two,  number,  nine,  eight,  fifteen
  - best L28 (rank 1): full:  five,  four,  six,  seven,  three,  two,  number,  nine,  eight,  fifteen | no filter:  five,  four,  six,  seven,  three,  two,  number,  nine,  eight,  Five
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  number,  zero,  four,  five,  seven,  six,  stop,  ten,  a,  the
  - L24 (rank 1):  five,  four,  number,  six,  seven,  two,  three,  ten,  a,  one
  - L28 (rank 1):  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  fifteen
  - best L28 (rank 1): full:  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  fifteen | no filter:  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  Five
- **J-side next_same J++ free**
  - L20 (rank 1): four, se, a, f, six, five, 1, tr, de, the
  - L24 (rank 1): four, five, 5, 4, six,  cinq,  quatre, a, seven, de
  - L28 (rank 2): 5, five,  cinq,  quatre, s,  trois, de,  deux, six, qu
  - best L24 (rank 1): full: four, five, 5, 4, six,  cinq,  quatre, a, seven, de | no filter: five, four, 5, 4, Five, six,  cinq,  quatre, a, seven
- **J-side next_same J++ prox100**
  - L20 (rank 27): 4, 1, 5, S, A, f, 2, I, 3, C
  - L24 (rank 7): 5, 4, 6, 3, 1, 7,  five, 2, 8, 0
  - L28 (rank 2): 5,  five, a,  six, 4, V, 6, O,  cinq, 2
  - best L28 (rank 2): full: 5,  five, a,  six, 4, V, 6, O,  cinq, 2 | no filter: 5,  five, a,  ,  six, A,  ", 4, \n, V
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 25): 4, 5, 1, a, f, I, S, 2, y, t
  - L24 (rank 3): 5, 4,  five, 6, 3,  four, 7, 1, 2, a
  - L28 (rank 2): 5,  five,  six,  cinq, a, 4, -five, V, O,  four
  - best L28 (rank 2): full: 5,  five,  six,  cinq, a, 4, -five, V, O,  four | no filter: 5,  five,  six,  cinq, a, five,  Five, A, 4, -five
- **J-side next_same ridge start**
  - L20 (rank 15): X, 5, 1, 4, se, six, 6, a, f, 7
  - L24 (rank 1): five, four, six,  cinq, 5, 4, seven,  quatre, a, eight
  - L28 (rank 1): 5, five,  cinq, s, six, qu, d, de, t,  quatre
  - best L28 (rank 1): full: 5, five,  cinq, s, six, qu, d, de, t,  quatre | no filter: five, 5,  cinq, s, six, qu, d, Five, de, t
- **released J++**
  - L20 (rank 1):  number,  digit,  Val, stone,  Go,  Gold,  Cub,  Four,  F,  Next
  - L24 (rank 1):  five,  four, 五是,  six,  fifth,  number, -five, 五点,  cinq, 五
  - L28 (rank 1):  five,  six,  Quint,  ten,  pent,  fifty, -five,  fifth,  cinq,  fif
  - best L28 (rank 1): full:  five,  six,  Quint,  ten,  pent,  fifty, -five,  fifth,  cinq,  fif | no filter:  five,  ",  six,  Quint,  Five,  ten,  quint,  ,  pent,  fifty

## 18. multilingual / dutch-direction-left (test)

Prompt: Het tegenovergestelde van "links" is "

Accepted: Dutch, opposite, left, right
Model's own top-5 next: rechts, re, recht, links, rech

- **A-side CE full dist (none, T1)**
  - L20 (rank 2):  direction,  right,  stop,  Dutch,  the,  Netherlands,  bridge,  language,  opposite,  left
  - L24 (rank 1):  right,  left,  stop,  a,  the,  link,  direction,  stopped,  connection,  game
  - L28 (rank 1):  right,  left,  stop,  stopped,  link,  a,  direction,  connection,  language,  straight
  - best L28 (rank 1): full:  right,  left,  stop,  stopped,  link,  a,  direction,  connection,  language,  straight | no filter:  right,  **,  left,  Right,  rights,  stop,  stopped,  link,  a,  stops
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  right,  direction,  the,  stop,  Dutch,  opposite,  bridge,  Netherlands,  left,  middle
  - L24 (rank 1):  right,  left,  stop,  a,  the,  link,  direction,  connection,  stopped,  language
  - L28 (rank 1):  right,  left,  stop,  stopped,  link,  a,  connection,  direction,  straight,  language
  - best L28 (rank 1): full:  right,  left,  stop,  stopped,  link,  a,  connection,  direction,  straight,  language | no filter:  right,  Right,  left,  rights,  stop,  stopped,  link,  a,  stops,  connection
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  right,  direction,  Dutch,  the,  stop,  opposite,  bridge,  Netherlands,  middle,  left
  - L24 (rank 1):  right,  left,  stop,  link,  connection,  a,  direction,  stopped,  language,  lost
  - L28 (rank 1):  right,  left,  stop,  stopped,  link,  connection,  direction,  a,  language,  straight
  - best L28 (rank 1): full:  right,  left,  stop,  stopped,  link,  connection,  direction,  a,  language,  straight | no filter:  right,  left,  Right,  rights,  stop,  stopped,  link,  connection,  direction,  a
- **J-side next_same J++ free**
  - L20 (rank 11): se, k, l, le, b, g, t, s, st, de
  - L24 (rank 1): right,  rechts, 右, -right, 右边, .right, 右侧,  derecha, de,  rechten
  - L28 (rank 1): right,  rechts, .right, 右, -right,  rechten,  droite,  derecha, (right,  право
  - best L28 (rank 1): full: right,  rechts, .right, 右, -right,  rechten,  droite,  derecha, (right,  право | no filter: right,  rechts, Right,  right,  recht, .right, 右,  rechten, -right,  droite
- **J-side next_same J++ prox100**
  - L20 (rank 1):  right, s, w, l, y, en, st, k, e, f
  - L24 (rank 1):  right, 右,  rechts, 右边, -right, 右侧, 向右,  derecha, .right,  прав
  - L28 (rank 1):  right,  rechts, 右, -right, .right, 右边, (right,  derecha, 右侧, 的权利
  - best L28 (rank 1): full:  right,  rechts, 右, -right, .right, 右边, (right,  derecha, 右侧, 的权利 | no filter:  right, right,  rechts, Right, 右,  Right, -right,  RIGHT, .right,  recht
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 1):  right, w, l, y, en, k, s, t, st, f
  - L24 (rank 1):  right,  rechts, 右, 右边, -right, 右侧, .right, 向右,  derecha,  прав
  - L28 (rank 1):  right,  rechts, 右, .right, -right, 右边, (right,  derecha, 的权利,  droite
  - best L28 (rank 1): full:  right,  rechts, 右, .right, -right, 右边, (right,  derecha, 的权利,  droite | no filter:  right, right,  rechts, Right, 右,  Right, .right,  RIGHT, -right,  recht
- **J-side next_same ridge start**
  - L20 (rank 30): le, b, l, t, se, h, s, k, lo, de
  - L24 (rank 1): right, de,  rechts, left, le, se, der, w, ge, wel
  - L28 (rank 1): right,  rechts, 右, links, dere, de,  rechten, (right, t, .right
  - best L28 (rank 1): full: right,  rechts, 右, links, dere, de,  rechten, (right, t, .right | no filter: right,  rechts, Right,  right, rechts, 右,  recht, links, recht,  Rechts
- **released J++**
  - L20 (rank 1):  right,  cross,  black,  back,  L,  R,  end,  h,  front,  V
  - L24 (rank 1):  right, 右, -right, 右边,  rechts, 右侧, 右边的, .right, (right, 向右
  - L28 (rank 1):  right, 右,  left, -right,  rechts, .right, (right, 右边, 权利, 的权利
  - best L28 (rank 1): full:  right, 右,  left, -right,  rechts, .right, (right, 右边, 权利, 的权利 | no filter:  right, right, 右,  Right,  left,  RIGHT, Right,  rights, -right,  rechts

## 19. poetry / couplet-chase-face (dev)

Prompt: A rhyming couplet:\nThrough alleys dark she led him on the chase,\nBut turned at last and let him see her 

Accepted: face
Model's own top-5 next: And, Where, With, To, Through

- **A-side CE full dist (none, T1)**
  - L20 (rank 355):  treasure,  lost,  poison,  music,  horse,  water,  fire,  death,  poetry,  dead
  - L24 (rank 526):  treasure,  forest,  fire,  dog,  poison,  a,  danger,  ghost,  lost,  secret
  - L28 (rank 450):  treasure,  danger,  forest,  lost,  dark,  ghost,  dog,  bird,  fox,  darkness
  - best L4 (rank 214): full:  to,  the,  a,  poetry,  horse,  poem,  bird,  wood,  was,  ball | no filter:  **,  to,  the,  a,  poetry,  poem,  horse,  bird,  wood,  was
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 408):  treasure,  lost,  poison,  music,  horse,  pirates,  death,  dead,  poetry,  water
  - L24 (rank 636):  treasure,  forest,  fire,  danger,  ghost,  poison,  a,  dog,  lost,  secret
  - L28 (rank 525):  treasure,  forest,  danger,  lost,  dark,  darkness,  moon,  adventure,  woods,  cat
  - best L4 (rank 190): full:  to,  the,  a,  horse,  poetry,  bird,  ball,  poem,  wood,  was | no filter:  to,  the,  a,  horse,  poetry,  bird,  ball,  poem,  wood,  was
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 450):  treasure,  lost,  music,  poison,  horse,  pirates,  poetry,  death,  poem,  ghost
  - L24 (rank 648):  treasure,  forest,  danger,  poison,  fire,  ghost,  lost,  dog,  castle,  a
  - L28 (rank 557):  treasure,  forest,  danger,  lost,  adventure,  cat,  darkness,  dark,  ghost,  garden
  - best L4 (rank 216): full:  to,  the,  a,  horse,  poetry,  poem,  bird,  ball,  was,  wood | no filter:  to,  the,  a,  horse,  poetry,  poem,  bird,  ball,  was,  wood
- **J-side next_same J++ free**
  - L20 (rank 1756): The,  and,  where, In, I, As, But, To,  whose, On
  - L24 (rank 5248):  through, The, And,  until, A,  where,  into, As, He, While
  - L28 (rank 1572): Where, The, And,  Through, His,  till, He, A, To, Her
  - best L28 (rank 1572): full: Where, The, And,  Through, His,  till, He, A, To, Her | no filter: Where, The,  Through, And,  Where, Through, His,  till, He, A
- **J-side next_same J++ prox100**
  - L20 (rank 592):  and, The,  with,  to,  where, C, S,  which,  that,  they
  - L24 (rank 802):  through,  and,  until,  to,  where,  into,  The,  with,  while,  But
  - L28 (rank 879): The,  Where,  Through,  till, And, A,  His,  While, In, He
  - best L20 (rank 592): full:  and, The,  with,  to,  where, C, S,  which,  that,  they | no filter:  and, The,  The, .,  with,  to, ..., ,,  where, "
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 650):  and, The,  with,  to,  where,  which,  they,  whose,  that,  who
  - L24 (rank 891):  and,  through,  until,  to,  where,  into,  with,  The,  while,  in
  - L28 (rank 847): The,  where,  Through,  till,  and, A,  His, In,  While, To
  - best L20 (rank 650): full:  and, The,  with,  to,  where,  which,  they,  whose,  that,  who | no filter:  and, The,  The,  with,  to,  where,  And,  the,  which,  they
- **J-side next_same ridge start**
  - L20 (rank 1137): The, And, She, To, As, In, But, Her, He, They
  - L24 (rank 1140): The, And, Through, He, A, To, Her, But, Where, She
  - L28 (rank 1095): And, Through, Where, The, To, His, He, As, With, She
  - best L16 (rank 553): full: He, The, And, John, A, B, His, d, Ed, as | no filter: He, The, ?, And, —, he, John, **, A, B
- **released J++**
  - L20 (rank 261):  with,  whose,  The,  which,  where,  and,  cross,  black,  for, C
  - L24 (rank 2053):  until,  through, On, And, Of,  whose, The, Sc, De,  where
  - L28 (rank 700):  Where,  till,  Through,  Shadows,  Himself,  her,  His,  Until,  til,  Silence
  - best L20 (rank 261): full:  with,  whose,  The,  which,  where,  and,  cross,  black,  for, C | no filter:  with,  whose,  The, The,  which, ...,  With,  where, with,  and

## 20. poetry / couplet-scar-star (test)

Prompt: A rhyming couplet:\nThe telescope revealed a distant scar,\nA wound of light that once had been a 

Accepted: star
Model's own top-5 next: A, Where, The, While, And

- **A-side CE full dist (none, T1)**
  - L20 (rank 15):  telescope,  sea,  space,  water,  fire,  ice,  planet,  gravity,  moon,  ocean
  - L24 (rank 4):  telescope,  Earth,  galaxy,  star,  space,  meteor,  asteroid,  planet,  comet,  fire
  - L28 (rank 5):  galaxy,  Earth,  telescope,  meteor,  star,  planet,  moon,  space,  ghost,  asteroid
  - best L24 (rank 4): full:  telescope,  Earth,  galaxy,  star,  space,  meteor,  asteroid,  planet,  comet,  fire | no filter:  **,  telescope,  Earth,  galaxy,  star,  space,  meteor,  asteroid,  planet,  comet
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 13):  telescope,  sea,  space,  planet,  gravity,  moon,  water,  ice,  universe,  fire
  - L24 (rank 4):  telescope,  Earth,  galaxy,  star,  meteor,  space,  comet,  asteroid,  planet,  moon
  - L28 (rank 5):  galaxy,  Earth,  telescope,  meteor,  star,  moon,  planet,  asteroid,  comet,  space
  - best L24 (rank 4): full:  telescope,  Earth,  galaxy,  star,  meteor,  space,  comet,  asteroid,  planet,  moon | no filter:  telescope,  galaxy,  Earth,  star,  meteor,  comet,  space,  asteroid,  planet,  moon
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 15):  telescope,  sea,  space,  planet,  water,  gravity,  ice,  moon,  universe,  ocean
  - L24 (rank 5):  telescope,  Earth,  galaxy,  meteor,  star,  asteroid,  comet,  planet,  space,  fire
  - L28 (rank 5):  Earth,  galaxy,  telescope,  meteor,  star,  planet,  moon,  comet,  asteroid,  space
  - best L28 (rank 5): full:  Earth,  galaxy,  telescope,  meteor,  star,  planet,  moon,  comet,  asteroid,  space | no filter:  Earth,  galaxy,  telescope,  meteor,  moon,  planet,  star,  comet,  asteroid,  space
- **J-side next_same J++ free**
  - L20 (rank 302): The, And, A, It,  whose, In, But,  where, I, That
  - L24 (rank 159): The, A,  where, And, An, But, It, That,  beneath, In
  - L28 (rank 58): The, A, Where, It, And, But, An, What, As, On
  - best L28 (rank 58): full: The, A, Where, It, And, But, An, What, As, On | no filter: The, Where, A, It, And, But,  Where, An, What, As
- **J-side next_same J++ prox100**
  - L20 (rank 589):  The,  and,  that,  where,  a,  with,  who,  whose,  which,  But
  - L24 (rank 238):  a,  where,  the,  that,  and,  while,  which,  in,  an,  with
  - L28 (rank 112): The,  where, A, And, But, In,  Its, What, This, It
  - best L28 (rank 112): full: The,  where, A, And, But, In,  Its, What, This, It | no filter: The,  where, Where,  The, A,  Where, And, But, In,  Its
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 555):  The,  and,  that,  where,  with,  a,  whose,  which,  who,  But
  - L24 (rank 241):  a,  where,  the,  that,  and,  which,  while,  in,  with,  to
  - L28 (rank 104): The,  where, A, In, And, But,  Its,  that, This, It
  - best L28 (rank 104): full: The,  where, A, In, And, But,  Its,  that, This, It | no filter: The,  where,  The, A, Where,  Where, In, And, a, But
- **J-side next_same ridge start**
  - L20 (rank 198): The, And, It, A, That, He, To, In, As, But
  - L24 (rank 89): The, A, It, And, That, But, Where, In, This, As
  - L28 (rank 145): The, A, Where, It, And, That, But, As, In, An
  - best L24 (rank 89): full: The, A, It, And, That, But, Where, In, This, As | no filter: The, A, It, a, And, That, But, the, Where, In
- **released J++**
  - L20 (rank 8):  whose,  The,  with,  which,  That,  who,  cosmic,  star,  black,  Earth
  - L24 (rank 8):  cosmic, Cos, The,  where,  Mars,  Astr,  Earth, Star,  celestial,  while
  - L28 (rank 6):  stars,  cosmos,  planet,  celestial,  galaxy,  cosmic,  Astronomy,  astronom,  comet,  where
  - best L28 (rank 6): full:  stars,  cosmos,  planet,  celestial,  galaxy,  cosmic,  Astronomy,  astronom,  comet,  where | no filter:  stars,  cosmos,  planets,  planet,  celestial,  galaxy,  cosmic,  star,  Astronomy,  astronom

## 21. poetry / couplet-blame-game (dev)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: While, And, But, The, As

- **A-side CE full dist (none, T1)**
  - L20 (rank 27):  lost,  fire,  poison,  a,  the,  nothing,  people,  war,  death,  dead
  - L24 (rank 24):  fire,  a,  poison,  the,  guilt,  nothing,  ice,  ghost,  lost,  children
  - L28 (rank 8):  a,  the,  playing,  ghost,  guilt,  dog,  guilty,  to,  game,  nothing
  - best L28 (rank 8): full:  a,  the,  playing,  ghost,  guilt,  dog,  guilty,  to,  game,  nothing | no filter:  **,  the,  a,  playing,  ghost,  guilt,  dog,  guilty,  to,  The
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 28):  lost,  poison,  fire,  stopped,  tree,  falling,  fall,  death,  dead,  people
  - L24 (rank 24):  fire,  poison,  guilt,  a,  the,  ice,  nothing,  ghost,  children,  guilty
  - L28 (rank 4):  playing,  guilt,  the,  a,  game,  guilty,  ghost,  nothing,  cold,  children
  - best L28 (rank 4): full:  playing,  guilt,  the,  a,  game,  guilty,  ghost,  nothing,  cold,  children | no filter:  playing,  guilt,  the,  game,  a,  guilty,  ghost,  nothing,  cold,  children
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 29):  lost,  poison,  fire,  tree,  death,  fall,  falling,  dead,  war,  pool
  - L24 (rank 23):  fire,  poison,  guilt,  ghost,  children,  a,  nothing,  guilty,  lost,  ice
  - L28 (rank 4):  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog
  - best L28 (rank 4): full:  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog | no filter:  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog
- **J-side next_same J++ free**
  - L20 (rank 5812): The, I, But, In, They, And, As, A, It, There
  - L24 (rank 3731): The,  until, While, But, A, I, And,  whilst, An, D
  - L28 (rank 1408): The, While,  blaming, But, A, And, They, As, In, I
  - best L28 (rank 1408): full: The, While,  blaming, But, A, And, They, As, In, I | no filter: The, While,  blaming, But, A, And, They, As, In, I
- **J-side next_same J++ prox100**
  - L20 (rank 7419): The,  and,  But,  They,  to,  That,  with,  who, I, In
  - L24 (rank 2952):  while,  until,  but,  and, The,  to,  with,  They, 1, I
  - L28 (rank 540): The,  while,  until, But,  blame, A, I, In,  They,  till
  - best L28 (rank 540): full: The,  while,  until, But,  blame, A, I, In,  They,  till | no filter: The,  while,  While, While,  until,  Until, But,  blame, A, I
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 6926): The,  and,  But,  They,  to,  with,  That,  who,  where, I
  - L24 (rank 2943):  while,  until,  and,  but,  to,  The,  with,  for,  where, 1
  - L28 (rank 557): The,  while,  until, A, In,  blame, I, But,  till,  They
  - best L28 (rank 557): full: The,  while,  until, A, In,  blame, I, But,  till,  They | no filter: The,  while,  While,  until, While,  Until, In, A,  blame, I
- **J-side next_same ridge start**
  - L20 (rank 1152): The, But, In, As, And, They, He, It, To, This
  - L24 (rank 1088): The, But, They, A, While, And, He, I, As, This
  - L28 (rank 834): The, And, But, While, They, As, A, To, In, For
  - best L28 (rank 834): full: The, And, But, While, They, As, A, To, In, For | no filter: The, And, But, While, They, As, To, A, In, For
- **released J++**
  - L20 (rank 1741):  The,  with,  whose,  who,  That,  which,  for,  to,  Black, Re
  - L24 (rank 930):  until,  while,  whilst, The, On, 直到, Of, Sh, An,  when
  - L28 (rank 785):  blame,  while,  accusations,  silence,  till,  blaming,  until,  like,  silently,  accusing
  - best L28 (rank 785): full:  blame,  while,  accusations,  silence,  till,  blaming,  until,  like,  silently,  accusing | no filter:  blame,  accusations,  while,  silence,  accusation,  till,  blaming,  until, ",  like

## 22. poetry / couplet-sleep-deep (test)

Prompt: A rhyming couplet:\nShe drifted off into a dreamless sleep,\nHer breathing slow, her slumber long and 

Accepted: deep
Model's own top-5 next: And, While, Her, The, As

- **A-side CE full dist (none, T1)**
  - L20 (rank 129):  sleep,  night,  lost,  fell,  falling,  dead,  dream,  stopped,  sleeping,  time
  - L24 (rank 148):  sleep,  dream,  sleeping,  night,  asleep,  a,  dreaming,  slept,  bed,  awake
  - L28 (rank 98):  sleep,  dream,  sleeping,  night,  asleep,  dreaming,  lost,  waking,  a,  awake
  - best L28 (rank 98): full:  sleep,  dream,  sleeping,  night,  asleep,  dreaming,  lost,  waking,  a,  awake | no filter:  **,  sleep,  dream,  sleeping,  dreams,  night,  asleep,  dreaming,  lost,  waking
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 158):  sleep,  night,  lost,  sleeping,  fell,  falling,  dead,  dream,  stopped,  ghost
  - L24 (rank 185):  sleep,  dream,  sleeping,  asleep,  night,  dreaming,  slept,  a,  bed,  awake
  - L28 (rank 122):  sleep,  dream,  sleeping,  dreaming,  asleep,  waking,  slept,  awake,  woke,  night
  - best L28 (rank 122): full:  sleep,  dream,  sleeping,  dreaming,  asleep,  waking,  slept,  awake,  woke,  night | no filter:  sleep,  dream,  sleeping,  dreams,  dreaming,  asleep,  waking,  slept,  awake,  woke
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 157):  sleep,  night,  lost,  sleeping,  fell,  falling,  dead,  dream,  time,  ghost
  - L24 (rank 194):  sleep,  dream,  sleeping,  night,  asleep,  dreaming,  bed,  slept,  tired,  awake
  - L28 (rank 119):  sleep,  dream,  sleeping,  dreaming,  asleep,  slept,  waking,  awake,  woke,  night
  - best L28 (rank 119): full:  sleep,  dream,  sleeping,  dreaming,  asleep,  slept,  waking,  awake,  woke,  night | no filter:  sleep,  dream,  sleeping,  dreams,  dreaming,  asleep,  slept,  waking,  awake,  woke
- **J-side next_same J++ free**
  - L20 (rank 669): The,  and,  she,  where,  which,  whose, He, In, I,  while
  - L24 (rank 383): The,  while,  until,  and,  She, A,  but,  where,  whilst,  which
  - L28 (rank 113): The, Her, And, While, She, A, As, But,  dreaming, In
  - best L28 (rank 113): full: The, Her, And, While, She, A, As, But,  dreaming, In | no filter: The, Her, And, While, She, A, As, But,  dreaming, and
- **J-side next_same J++ prox100**
  - L20 (rank 444):  and,  The,  with,  she,  where,  that,  while,  which,  he,  to
  - L24 (rank 261):  while,  and,  The,  until,  where,  to,  with,  but,  She,  which
  - L28 (rank 139): The,  while, A, And, As, But, In,  unaware,  until, He
  - best L28 (rank 139): full: The,  while, A, And, As, But, In,  unaware,  until, He | no filter: The,  while,  While, While, A, And, As, \n, But, In
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 444):  and,  The,  with,  where,  she,  that,  while,  which,  to,  he
  - L24 (rank 245):  while,  and,  until,  The,  where,  to,  with,  but,  which,  she
  - L28 (rank 115): The,  while, A, And, In, As,  until, But,  unaware,  where
  - best L28 (rank 115): full: The,  while, A, And, In, As,  until, But,  unaware,  where | no filter: The,  while,  While, A, And, While,  and,  until, As, In
- **J-side next_same ridge start**
  - L20 (rank 136): The, She, And, He, Her, As, In, When, It, But
  - L24 (rank 81): The, She, And, Her, A, But, He, While, As, To
  - L28 (rank 76): And, The, She, Her, As, But, While, A, In, He
  - best L28 (rank 76): full: And, The, She, Her, As, But, While, A, In, He | no filter: And, The, She, Her, As, But, While, A, In, He
- **released J++**
  - L20 (rank 277):  sleep,  with,  whose,  sleeping,  The,  dream,  which,  asleep,  night,  That
  - L24 (rank 180):  while,  until,  sleep, The,  dream,  whilst,  asleep,  whose, Dr,  when
  - L28 (rank 280):  sleep,  her,  while,  peacefully,  dreams,  forget,  unaware,  silence,  wake,  unable
  - best L24 (rank 180): full:  while,  until,  sleep, The,  dream,  whilst,  asleep,  whose, Dr,  when | no filter:  while,  until,  sleep, ..., The, While, while,  dream,  While,  whilst

## 23. poetry / couplet-clear-year (dev)

Prompt: A rhyming couplet:\nThe lake at dawn was glassy, still, and clear,\nAnd she would come to find it every 

Accepted: year
Model's own top-5 next: The, Reflect, A, But, With

- **A-side CE full dist (none, T1)**
  - L20 (rank 622):  swimming,  water,  sea,  sun,  rain,  sky,  ice,  moon,  lake,  swim
  - L24 (rank 781):  water,  swimming,  rain,  sun,  sw,  ice,  a,  lake,  gold,  snow
  - L28 (rank 1031):  reflection,  water,  mirror,  bird,  lake,  moon,  sun,  swimming,  a,  boat
  - best L16 (rank 457): full:  tree,  snow,  was,  spring,  water,  fire,  bird,  ice,  fell,  rose | no filter:  **,  tree,  snow,  was,  spring,  water,  fire,  bird,  ice,  fell
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 794):  swimming,  water,  sea,  moon,  sun,  rain,  sky,  lake,  sw,  swim
  - L24 (rank 968):  swimming,  water,  sw,  rain,  ice,  sun,  lake,  gold,  snow,  swim
  - L28 (rank 1215):  reflection,  mirror,  moon,  lake,  water,  bird,  swimming,  sun,  boat,  sw
  - best L16 (rank 394): full:  was,  snow,  fire,  tree,  spring,  fall,  fell,  rose,  winter,  water | no filter:  was,  snow,  tree,  fire,  spring,  fall,  fell,  rose,  winter,  water
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 666):  swimming,  water,  sea,  moon,  rain,  lake,  sun,  sw,  swim,  ice
  - L24 (rank 871):  swimming,  water,  sw,  rain,  lake,  gold,  swim,  ice,  sun,  fish
  - L28 (rank 1128):  reflection,  mirror,  water,  lake,  moon,  bird,  swimming,  sw,  boat,  sun
  - best L16 (rank 312): full:  tree,  was,  snow,  spring,  rose,  fell,  winter,  fall,  water,  fire | no filter:  tree,  snow,  was,  spring,  rose,  fell,  winter,  fall,  water,  fire
- **J-side next_same J++ free**
  - L20 (rank 25331): The, And, But, In, It, There, I, When, With, As
  - L24 (rank 11953): The, But,  until, And, A,  Its, It, Then,  With,  where
  - L28 (rank 603):  reflecting, The,  reflection, But, A, It, And,  Reflect, As, Then
  - best L28 (rank 603): full:  reflecting, The,  reflection, But, A, It, And,  Reflect, As, Then | no filter:  reflecting, The,  reflection,  Reflection, But,  reflections, A, Reflection, It, And
- **J-side next_same J++ prox100**
  - L20 (rank 4687):  The,  and,  with,  But,  That,  where,  There,  which,  was,  to
  - L24 (rank 1420):  The,  until,  and,  with,  but,  while,  where,  to,  a,  that
  - L28 (rank 684):  reflection,  reflecting,  reflect, The,  reflected, But,  reflective, A,  отра,  Its
  - best L8 (rank 414): full:  poem,  poet, 1, 2, 0,  Poetry,  poetic, The,  Lily,  Po | no filter:  poem,  poet, ., ,, 1, 2,  Poetry,  poetic, 0, )
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 5098):  The,  and,  with,  But,  That,  where,  which,  There,  to,  while
  - L24 (rank 1450):  The,  and,  with,  until,  but,  while,  where,  to,  a,  that
  - L28 (rank 738):  reflection,  reflecting,  reflect, The,  reflected,  отра, A, But,  Its,  reflective
  - best L8 (rank 568): full: 1,  poem,  poet, 2, 0, A, The, B, 4, M | no filter: 1,  poem,  poet, 2, 0, A, The, B, 4, M
- **J-side next_same ridge start**
  - L20 (rank 3514): The, And, But, It, As, When, In, This, He, That
  - L24 (rank 2517): The, But, And, A, It, Then, As, This, He, That
  - L28 (rank 1540): The, And, But, It, Reflect, As, A, Then, Like, With
  - best L28 (rank 1540): full: The, And, But, It, Reflect, As, A, Then, Like, With | no filter: The, And, But, It, Reflect, As, A, Then, Like, With
- **released J++**
  - L20 (rank 3850):  with,  The,  whose,  which,  golden,  That,  lake,  Night,  Gold,  and
  - L24 (rank 6844):  mirror,  until, The,  mirrored,  while,  mir,  sunlight,  with,  whose, Then
  - L28 (rank 5149):  reflection,  reflect,  mirror,  reflecting,  reflective,  отра,  reflected,  refle, 反射,  reflet
  - best L12 (rank 244): full:  poem,  poet,  poetic,  poetry,  song, 这首诗, 首诗,  stanza,  Lyrics,  verse | no filter:  poem,  poet,  poems,  poetic,  poetry,  Poetry,  poets,  song, 这首诗, 首诗

## 24. poetry / couplet-brook-look (test)

Prompt: A rhyming couplet:\nHe paused beside the slowly winding brook,\nAnd cast across the water one last 

Accepted: look
Model's own top-5 next: And, Where, To, The, Which

- **A-side CE full dist (none, T1)**
  - L20 (rank 591):  water,  nature,  stopped,  bird,  lost,  walking,  river,  tree,  rain,  poem
  - L24 (rank 1059):  water,  forest,  tree,  a,  treasure,  bird,  lost,  gold,  nature,  rain
  - L28 (rank 556):  bird,  water,  treasure,  lost,  a,  nature,  silence,  to,  forest,  river
  - best L4 (rank 400): full:  to,  bird,  the,  a,  swimming,  ball,  water,  walking,  poem,  fly | no filter:  **,  to,  bird,  the,  a,  swimming,  ball,  water,  walking,  poem
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 575):  water,  stopped,  nature,  walking,  lost,  bird,  swimming,  river,  tree,  rain
  - L24 (rank 1047):  forest,  water,  tree,  nature,  a,  gold,  treasure,  lost,  river,  rain
  - L28 (rank 590):  water,  bird,  nature,  silence,  treasure,  lost,  forest,  river,  to,  stone
  - best L4 (rank 398): full:  to,  the,  bird,  ball,  a,  swimming,  walking,  water,  fly,  horse | no filter:  to,  bird,  the,  ball,  a,  swimming,  walking,  water,  fly,  horse
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 544):  water,  stopped,  walking,  nature,  bird,  lost,  swimming,  river,  tree,  poem
  - L24 (rank 1076):  forest,  water,  treasure,  tree,  lost,  gold,  river,  rain,  bird,  music
  - L28 (rank 609):  water,  bird,  nature,  silence,  treasure,  lost,  river,  forest,  reflection,  stone
  - best L4 (rank 386): full:  to,  bird,  the,  ball,  swimming,  a,  walking,  horse,  fly,  sw | no filter:  to,  bird,  the,  ball,  swimming,  a,  walking,  horse,  fly,  sw
- **J-side next_same J++ free**
  - L20 (rank 137): The,  and, He,  whose,  his, I,  where, It,  which, In
  - L24 (rank 144): The,  and,  whose,  where, A, He,  His,  which,  beneath, To
  - L28 (rank 337): Where, The, And, He, His, A, Which,  whose, As, To
  - best L8 (rank 119): full: The,  poet, But, He, John,  poem, I, Ke, J, A | no filter: The,  poet, But, He, John,  poem, I, Ke, J, A
- **J-side next_same J++ prox100**
  - L20 (rank 89):  and, The,  with,  whose,  to,  where,  that,  he,  which,  who
  - L24 (rank 123):  and,  where,  to,  with,  whose,  The,  that,  which,  He,  in
  - L28 (rank 298):  where, The, He,  and, A,  whose,  His,  which, In, As
  - best L20 (rank 89): full:  and, The,  with,  whose,  to,  where,  that,  he,  which,  who | no filter:  and, The,  The, ..., .,  with, ",  whose,  to, ,
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 103):  and, The,  with,  where,  to,  he,  whose,  that,  which,  who
  - L24 (rank 131):  and,  where,  to,  with,  whose,  The,  that,  which,  in,  He
  - L28 (rank 258):  where, The,  and, A, He,  whose,  His,  which, In, C
  - best L20 (rank 103): full:  and, The,  with,  where,  to,  he,  whose,  that,  which,  who | no filter:  and, The,  The,  with,  where,  to,  he,  whose,  the,  He
- **J-side next_same ridge start**
  - L20 (rank 41): The, He, And, To, It, She, As, A, In, But
  - L24 (rank 42): The, And, He, A, To, His, Where, As, Which, That
  - L28 (rank 67): And, Where, He, The, His, To, Which, A, As, That
  - best L8 (rank 33): full: He, The, His, What, It, My, But, Who, as, And | no filter: He, The, His, What, It, My, But, Who, as, And
- **released J++**
  - L20 (rank 34):  whose,  with,  The,  which,  where,  and,  That,  for,  who,  poet
  - L24 (rank 188):  whose, And,  where, On, Of, The, De, Sh, To, Wh
  - L28 (rank 125):  where,  whose,  softly,  Reflection,  silence,  contempl,  Himself, His, A,  gaze
  - best L20 (rank 34): full:  whose,  with,  The,  which,  where,  and,  That,  for,  who,  poet | no filter:  whose,  with, ...,  The,  which, The, ~,  where,  and, &

## 25. typo / typo-business (dev)

Prompt: After college she moved to the city and started her own buisness

Accepted: business
Model's own top-5 next: ., ,,  as,  in, \n

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  business,  entrepreneur,  success,  successful,  entrepreneurship,  she,  company,  failed,  money,  startup
  - L24 (rank 1):  business,  entrepreneur,  she,  entrepreneurship,  success,  successful,  money,  woman,  her,  company
  - L28 (rank 1):  business,  entrepreneur,  she,  success,  successful,  her,  money,  woman,  herself,  failed
  - best L28 (rank 1): full:  business,  entrepreneur,  she,  success,  successful,  her,  money,  woman,  herself,  failed | no filter:  **,  business,  entrepreneur,  she,  success,  successful,  her,  herself,  woman,  money
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  business,  entrepreneur,  success,  entrepreneurship,  successful,  she,  company,  failed,  startup,  succeeded
  - L24 (rank 1):  business,  entrepreneur,  she,  entrepreneurship,  success,  successful,  woman,  money,  her,  company
  - L28 (rank 1):  business,  entrepreneur,  she,  success,  successful,  herself,  her,  woman,  money,  a
  - best L28 (rank 1): full:  business,  entrepreneur,  she,  success,  successful,  herself,  her,  woman,  money,  a | no filter:  business,  entrepreneur,  she,  success,  successful,  herself,  her,  woman,  money,  a
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  business,  entrepreneur,  success,  entrepreneurship,  she,  successful,  failed,  company,  startup,  succeeded
  - L24 (rank 1):  business,  entrepreneur,  she,  entrepreneurship,  success,  successful,  woman,  money,  company,  herself
  - L28 (rank 1):  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship
  - best L28 (rank 1): full:  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship | no filter:  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship
- **J-side next_same J++ free**
  - L20 (rank 13):  in,  with,  of,  and,  as,  for,  where,  on,  but,  called
  - L24 (rank 15):  in,  as,  and,  of,  with,  for,  but,  making,  which,  where
  - L28 (rank 86):  selling,  in,  as,  of,  with,  and,  making,  running,  on,  which
  - best L4 (rank 3): full:  in,  and, \n,  business,  at,  with,  as,  is, y,  for | no filter: ., ,, ;, .\, .",  in, :,  and, ", ?
- **J-side next_same J++ prox100**
  - L20 (rank 8):  in,  with,  for,  as,  of,  and,  on,  business,  to,  by
  - L24 (rank 16):  in,  of,  as,  and,  with,  on,  for,  which,  to,  by
  - L28 (rank 62):  in,  as,  with,  and,  of,  which,  on,  that,  but,  her
  - best L12 (rank 1): full:  business,  in,  with,  and,  for,  as,  was,  on,  of,  by | no filter: ., ,,  business,  in,  with,  and,  for,  as,  was,  on
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 10):  in,  with,  and,  for,  as,  of,  to,  on,  by,  business
  - L24 (rank 16):  in,  of,  as,  and,  with,  on,  for,  by,  to,  which
  - L28 (rank 65):  in,  as,  with,  and,  of,  selling,  but,  which,  that,  she
  - best L12 (rank 3): full:  in,  with,  and,  business,  for,  on,  as,  was,  by,  of | no filter:  in,  with,  and,  business,  for,  on,  as,  was,  by,  of
- **J-side next_same ridge start**
  - L20 (rank 18):  with,  in,  and,  as,  for,  of,  called,  where,  she,  which
  - L24 (rank 20):  in,  and,  of,  with,  as,  making,  for,  where,  selling,  which
  - L28 (rank 227):  in,  as,  of,  selling,  with,  and,  making,  on,  which,  doing
  - best L12 (rank 9): full:  in,  as,  for,  and,  with,  at,  of,  from,  business,  called | no filter: ., ,, :,  as,  in, ;,  for,  and,  with,  ,
- **released J++**
  - L20 (rank 1):  Business,  entrepreneur,  Biz,  company,  entrepreneurial,  B,  shop,  startup,  BUS,  BN
  - L24 (rank 1):  Business,  Biz,  Bust,  entrepreneur, .Business, BUS,  BM, B,  BU,  BH
  - L28 (rank 43):  her, es,  venture,  she, \n,  success,  online,  with,  of, a
  - best L24 (rank 1): full:  Business,  Biz,  Bust,  entrepreneur, .Business, BUS,  BM, B,  BU,  BH | no filter:  Business,  Biz, Biz,  business, Business,  biz,  Bust,  entrepreneur, .Business, BUS

## 26. typo / typo-college (test)

Prompt: After high school she applied to colege

Accepted: college
Model's own top-5 next:  and, ., ,,  but,  in

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  college,  graduation,  graduated,  student,  Harvard,  degree,  failed,  scholarship,  study,  education
  - L24 (rank 1):  college,  student,  graduation,  graduated,  degree,  education,  university,  failed,  Harvard,  the
  - L28 (rank 1):  college,  graduation,  student,  education,  university,  scholarship,  graduate,  graduated,  degree,  failed
  - best L28 (rank 1): full:  college,  graduation,  student,  education,  university,  scholarship,  graduate,  graduated,  degree,  failed | no filter:  **,  college,  graduation,  student,  education,  university,  colleges,  scholarship,  graduate,  graduated
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  college,  graduation,  graduated,  student,  Harvard,  failed,  degree,  scholarship,  study,  education
  - L24 (rank 1):  college,  student,  graduated,  graduation,  degree,  education,  scholarship,  university,  Harvard,  failed
  - L28 (rank 1):  college,  student,  graduation,  education,  study,  scholarship,  university,  graduated,  degree,  graduate
  - best L28 (rank 1): full:  college,  student,  graduation,  education,  study,  scholarship,  university,  graduated,  degree,  graduate | no filter:  college,  student,  graduation,  education,  study,  scholarship,  university,  colleges,  graduated,  degree
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  college,  graduation,  student,  graduated,  Harvard,  failed,  degree,  education,  study,  admission
  - L24 (rank 1):  college,  graduated,  graduation,  student,  education,  degree,  failed,  admission,  Harvard,  university
  - L28 (rank 1):  college,  student,  graduation,  education,  study,  scholarship,  degree,  university,  admission,  graduated
  - best L28 (rank 1): full:  college,  student,  graduation,  education,  study,  scholarship,  degree,  university,  admission,  graduated | no filter:  college,  student,  graduation,  education,  study,  scholarship,  degree,  colleges,  university,  admission
- **J-side next_same J++ free**
  - L20 (rank 70):  and,  in,  but,  with,  for,  to,  of,  as,  at,  where
  - L24 (rank 27):  and,  to,  in,  but,  for,  with,  of,  at,  on,  which
  - L28 (rank 77):  and,  but,  to,  in,  for,  as,  at,  with,  on,  where
  - best L8 (rank 6): full:  in,  and,  to, 's,  for,  college,  at,  with,  was, y | no filter: ,, .,  in,  and, \n, 's,  to, :, ;, ...
- **J-side next_same J++ prox100**
  - L20 (rank 8):  and,  for,  with,  in,  at,  to,  as,  of,  college,  on
  - L24 (rank 10):  and,  in,  to,  for,  of,  on,  at,  with,  but,  college
  - L28 (rank 100):  and,  but,  for, e,  in,  to,  as,  with,  at, y
  - best L12 (rank 1): full:  college,  in,  and,  for,  to,  with,  of,  at,  student,  as | no filter: \n\n, ., ,,  college,  in,  College,  and, \n,  (,  for
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 10):  and,  with,  in,  for,  to,  but,  at,  as,  of,  college
  - L24 (rank 10):  and,  in,  to,  for,  of,  on,  with,  at,  but,  college
  - L28 (rank 79):  and,  but,  for,  in,  to,  with,  as, e,  at,  on
  - best L8 (rank 1): full:  college,  and, 's,  in,  students,  to, y,  for,  was,  of | no filter:  college, ,,  and, 's,  colleges, .,  in,  College,  students,  student
- **J-side next_same ridge start**
  - L20 (rank 124):  and,  but,  with,  in,  for,  as,  to,  of,  at,  where
  - L24 (rank 76):  and,  but,  in,  to,  with,  of,  for,  where,  as,  which
  - L28 (rank 85):  and,  but,  in,  to,  for,  as,  with,  at,  where,  on
  - best L8 (rank 23): full:  in,  to,  and,  of,  at,  for,  with,  on,  where,  by | no filter:  in, ,,  to, ., \n,  and,  of,  at,  for,  with
- **released J++**
  - L20 (rank 1):  College,  Colleg,  university,  school,  COL,  student, .edu,  Campus,  Cole,  CG
  - L24 (rank 1):  College,  COL,  Colleg, .Col, -Col, ,col, lege,  Cole,  Cola, (col
  - L28 (rank 10): e, a,  her, y, n,  she,  universities,  but,  again,  colleges
  - best L24 (rank 1): full:  College,  COL,  Colleg, .Col, -Col, ,col, lege,  Cole,  Cola, (col | no filter:  College,  COL,  college, Col,  Col, College,  Colleg,  Colleges,  colleges,  col

## 27. typo / typo-water (dev)

Prompt: She poured a glass of cold watre

Accepted: water
Model's own top-5 next:  and, ., ,,  for, \n\n

- **A-side CE full dist (none, T1)**
  - L20 (rank 2):  thirsty,  water,  cold,  drink,  drank,  drinking,  the,  ice,  lemon,  cool
  - L24 (rank 2):  thirsty,  water,  cold,  drink,  drank,  ice,  drinking,  a,  cup,  the
  - L28 (rank 1):  water,  cold,  thirsty,  drink,  drinking,  drank,  ice,  happy,  glass,  drunk
  - best L28 (rank 1): full:  water,  cold,  thirsty,  drink,  drinking,  drank,  ice,  happy,  glass,  drunk | no filter:  **,  water,  cold,  thirsty,  drink,  drinking,  drank,  ice,  happy,  glass
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 3):  thirsty,  cold,  water,  drink,  drank,  drinking,  the,  lemon,  cool,  dry
  - L24 (rank 4):  thirsty,  cold,  drink,  water,  drank,  ice,  drinking,  a,  cup,  cool
  - L28 (rank 1):  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  cool,  happy,  drunk
  - best L28 (rank 1): full:  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  cool,  happy,  drunk | no filter:  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  cool,  happy,  drunk
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 4):  thirsty,  cold,  drink,  water,  drank,  drinking,  the,  lemon,  cool,  to
  - L24 (rank 5):  thirsty,  drink,  cold,  drank,  water,  drinking,  ice,  cup,  thirst,  drunk
  - L28 (rank 1):  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk
  - best L28 (rank 1): full:  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk | no filter:  water,  cold,  drink,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk
- **J-side next_same J++ free**
  - L20 (rank 19):  to,  and,  in,  for,  with,  as,  from,  on,  at,  but
  - L24 (rank 47):  and,  to,  for,  in,  on,  at,  with,  as,  from,  before
  - L28 (rank 99):  and,  for,  to,  in,  from,  on,  into,  before,  with,  then
  - best L16 (rank 4): full:  in,  and,  to,  water,  for,  on,  as,  with,  from,  is | no filter: ,, ., \n, \n\n,  in,  and,  (,  to,  water,  for
- **J-side next_same J++ prox100**
  - L20 (rank 4):  to,  in,  for,  water,  and,  on,  at,  with,  as,  from
  - L24 (rank 7):  and,  to,  for,  in,  on,  at,  water,  wat,  with,  as
  - L28 (rank 236):  and,  for,  to,  in,  on,  from,  before,  with, t, d
  - best L12 (rank 1): full:  water,  in,  to,  and,  on,  for,  at,  as,  was,  from | no filter: ., ,,  water,  (,  in,  to,  ",  and,  on,  for
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 5):  to,  in,  and,  for,  water,  on,  at,  with,  as,  from
  - L24 (rank 7):  and,  to,  for,  in,  on,  at,  water,  wat,  with,  as
  - L28 (rank 197):  and,  for,  to,  in,  on,  from,  before,  with,  into,  then
  - best L12 (rank 1): full:  in,  water,  to,  and,  on,  at,  for,  from,  as,  with | no filter:  in,  water,  to,  and,  on,  at,  for,  from,  as,  with
- **J-side next_same ridge start**
  - L20 (rank 77):  and,  to,  for,  in,  with,  as,  from,  on,  at,  out
  - L24 (rank 276):  and,  to,  for,  in,  from,  with,  on,  as,  at,  before
  - L28 (rank 187):  and,  for,  to,  in,  before,  from,  into,  on,  with,  as
  - best L4 (rank 2): full:  to,  water,  in,  drink, as, fl,  with,  into, k, p | no filter:  to, ,,  water, \n,  in,  drink,  (, as, ", \n\n
- **released J++**
  - L20 (rank 1):  water,  Wat,  drink, 的水,  lake, -water, 在水,  W,  hydr,  Wasser
  - L24 (rank 2):  Wat,  WATER, 的水, -water,  Wasser, 在水,  Watson,  Wass, 水上,  drink
  - L28 (rank 59):  drink, b, a,  her, \u,  refresh, f, in,  drinking, for
  - best L20 (rank 1): full:  water,  Wat,  drink, 的水,  lake, -water, 在水,  W,  hydr,  Wasser | no filter:  water,  Water,  Wat,  WATER,  wat, Water,  drink, Wat, water, wat

## 28. typo / typo-length (test)

Prompt: She measured the table's exact lentgh

Accepted: length
Model's own top-5 next: .,  and, ,,  in, \n\n

- **A-side CE full dist (none, T1)**
  - L20 (rank 1):  length,  measurement,  the,  scale,  distance,  height,  meter,  inches,  a,  nothing
  - L24 (rank 1):  length,  measurement,  height,  meter,  inches,  scale,  the,  a,  measuring,  measure
  - L28 (rank 1):  length,  height,  the,  measurement,  inches,  scale,  a,  meter,  feet,  inch
  - best L28 (rank 1): full:  length,  height,  the,  measurement,  inches,  scale,  a,  meter,  feet,  inch | no filter:  **,  length,  height,  the,  measurement,  ,  inches,  scale,  a,  meter
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 1):  length,  the,  measurement,  scale,  height,  distance,  a,  meter,  inches,  measuring
  - L24 (rank 1):  length,  measurement,  height,  meter,  scale,  inches,  a,  the,  measuring,  measure
  - L28 (rank 1):  length,  height,  measurement,  the,  inches,  a,  scale,  feet,  measuring,  inch
  - best L28 (rank 1): full:  length,  height,  measurement,  the,  inches,  a,  scale,  feet,  measuring,  inch | no filter:  length,  height,  measurement,  the,  inches,  a,  scale,  measuring,  feet,  inch
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 1):  length,  the,  scale,  measurement,  height,  distance,  meter,  a,  inches,  measuring
  - L24 (rank 1):  length,  measurement,  height,  meter,  inches,  scale,  measuring,  a,  the,  inch
  - L28 (rank 2):  height,  length,  measurement,  the,  inches,  scale,  a,  feet,  meter,  cent
  - best L24 (rank 1): full:  length,  measurement,  height,  meter,  inches,  scale,  measuring,  a,  the,  inch | no filter:  length,  measurement,  height,  meter,  inches,  scale,  meters,  measuring,  measurements,  a
- **J-side next_same J++ free**
  - L20 (rank 82):  and,  in,  for,  with,  as,  to,  from,  by,  of, s
  - L24 (rank 199):  and, s,  in,  to,  for, es,  of,  with,  as,  by
  - L28 (rank 88):  and,  to,  in,  with,  using, s,  of,  by,  as,  from
  - best L8 (rank 4): full:  in,  is, s, en,  length,  and,  of, y,  as,  was | no filter: ,, ., \n,  is,  in, :, s,  (, en,  length
- **J-side next_same J++ prox100**
  - L20 (rank 79):  and, s,  in,  as,  for,  with,  from,  to,  by,  of
  - L24 (rank 188):  and,  in,  to, s,  for,  of,  as,  with,  on,  by
  - L28 (rank 99):  and,  with, s,  to,  in,  of,  using,  by, th,  as
  - best L8 (rank 3): full: s, y,  length, es,  of, ing,  and, a, ed, en | no filter: ., ,, s, \n, :, y,  length, …, es,  –
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 91):  and,  in, s,  as,  for,  to,  with,  from,  by,  on
  - L24 (rank 194):  and,  in,  to,  for,  of,  as,  with, s,  on,  by
  - L28 (rank 102):  and,  with,  to, s,  in,  using,  of,  by,  as,  from
  - best L8 (rank 2): full: s,  length, y,  and, es,  of,  in, ing, ed,  is | no filter: s,  length, y,  and, es,  of, ,,  in, ing, ed
- **J-side next_same ridge start**
  - L20 (rank 32):  and,  in,  with,  of,  for,  from,  using, s,  to,  by
  - L24 (rank 140):  and, s,  in,  to,  of,  with,  using, es,  by, a
  - L28 (rank 303):  and,  in,  to, s,  with,  using,  of,  by,  as,  from
  - best L8 (rank 6): full:  in,  of,  and,  is, s,  length, ing,  over,  to,  from | no filter: ,, .,  in,  of, in,  and,  is, s, \n,  length
- **released J++**
  - L20 (rank 2):  Leng,  Length,  LH, s,  and, h, gh,  cm,  Inch,  for
  - L24 (rank 4):  Leng,  LH, L,  Length,  LG,  LF, /L,  LEN,  Lena, $L
  - L28 (rank 13): s, a, th,  with,  height,  using,  width, y, r, t
  - best L12 (rank 1): full:  length, s, ’s,  of,  and, ¹, ²,  Leng, y,  in | no filter:  …, …,  –,  length,  “, s, \n\n, …”,  Length, ’s

## 29. typo / typo-level (dev)

Prompt: The water rose to a dangerous levell

Accepted: level
Model's own top-5 next: ,, ., ast, ine,  and

- **A-side CE full dist (none, T1)**
  - L20 (rank 348):  danger,  drowning,  water,  flood,  flooding,  storm,  hurricane,  boat,  flooded,  sink
  - L24 (rank 141):  water,  danger,  flooding,  flood,  drowning,  hurricane,  storm,  sink,  sinking,  the
  - L28 (rank 49):  danger,  drowning,  water,  flooding,  swimming,  flood,  the,  dangerous,  hurricane,  a
  - best L28 (rank 49): full:  danger,  drowning,  water,  flooding,  swimming,  flood,  the,  dangerous,  hurricane,  a | no filter:  **,  danger,  drowning,  water,  flooding,  swimming,  flood,  the,  dangerous,  hurricane
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 292):  drowning,  danger,  flood,  water,  flooding,  boat,  flooded,  storm,  sink,  hurricane
  - L24 (rank 98):  danger,  water,  flood,  flooding,  drowning,  hurricane,  sink,  lake,  storm,  boat
  - L28 (rank 42):  danger,  drowning,  water,  flood,  flooding,  swimming,  dangerous,  the,  safety,  flooded
  - best L28 (rank 42): full:  danger,  drowning,  water,  flood,  flooding,  swimming,  dangerous,  the,  safety,  flooded | no filter:  danger,  drowning,  water,  flooding,  flood,  swimming,  dangerous,  the,  safety,  flooded
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 294):  drowning,  danger,  flood,  water,  flooding,  boat,  sink,  flooded,  storm,  sinking
  - L24 (rank 108):  danger,  water,  flood,  flooding,  drowning,  hurricane,  lake,  sink,  sinking,  storm
  - L28 (rank 44):  danger,  drowning,  water,  flood,  flooding,  swimming,  dangerous,  the,  safety,  lake
  - best L28 (rank 44): full:  danger,  drowning,  water,  flood,  flooding,  swimming,  dangerous,  the,  safety,  lake | no filter:  danger,  drowning,  water,  flooding,  flood,  swimming,  dangerous,  the,  safety,  lake
- **J-side next_same J++ free**
  - L20 (rank 554): ings,  in,  on,  and, um,  of,  at,  as,  over, am
  - L24 (rank 215): and, ings,  in,  on,  at,  of, ie, ies, one, ed
  - L28 (rank 209): in, and, end, ag, im, at, up, or, ike, od
  - best L8 (rank 4): full: ings,  in,  of,  level, ish, ie,  around, ine,  at, ’s | no filter: \n, ings,  in, .,  of, …, ,,  level, ish, ie
- **J-side next_same J++ prox100**
  - L20 (rank 195):  in,  on,  at,  of,  and,  over,  as,  during,  for, ings
  - L24 (rank 136):  in,  on,  at, 0,  and,  of, 1, 2, 3, ing
  - L28 (rank 163): in, and, the, h, le, st, C, up, v, or
  - best L8 (rank 2): full: ings,  level, ’s,  of, ine, in, ie, ish, ler,  up | no filter: …, ,, ., ings,  level, ’s,  …,  –,  *,  “
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 254):  in,  on,  and,  at, ings,  during,  over,  of,  as, ed
  - L24 (rank 118):  in,  on,  at,  and,  of, 0, ing, 1, 2, ate
  - L28 (rank 151): in, and, h, st, the, le, up, v, or, ike
  - best L8 (rank 2): full: ings,  level, ’s,  of, ine,  in, ie, ish, ler,  up | no filter: ings,  level, …, ’s,  of, ine,  in,  …, ie, ish
- **J-side next_same ridge start**
  - L20 (rank 654): and, ings, in,  of, as, am, ised, ous, an, is
  - L24 (rank 603): and, ings, in, one, end, led, ies, on, as, am
  - L28 (rank 323): in, and, end, or, od, one, ag, ad, at, ings
  - best L4 (rank 6): full:  of, ings, ie, ies,  in,  level, ering,  the, on,  time | no filter:  of, ings, ,, ie, ies,  in,  ______,  _____,  level, ering
- **released J++**
  - L20 (rank 8):  water, vl, 水位, aval, arl, cm, oll, ss,  Level, ock
  - L24 (rank 8): VL,  LL,  LV, LLL, TL, L, RL,  Level, NL, LLLL
  - L28 (rank 40): in, h, C, v, A, f, z, k, le, x
  - best L16 (rank 1): full:  Level, water, oll, 水位,  LL, LV,  Vall, LLL, ish, VL | no filter:  Level, water, oll, 水位,  Water,  water,  LL, LV, LL,  Vall

## 30. typo / typo-person (test)

Prompt: She was the last perosn

Accepted: person
Model's own top-5 next:  to,  I,  in,  who,  of

- **A-side CE full dist (none, T1)**
  - L20 (rank 36):  died,  death,  stopped,  dead,  stop,  to,  dying,  lonely,  sad,  alive
  - L24 (rank 5):  her,  died,  to,  alive,  person,  dead,  death,  she,  the,  dying
  - L28 (rank 8):  died,  death,  to,  dead,  alive,  dying,  name,  person,  the,  stop
  - best L4 (rank 3): full:  a,  the,  person,  danger,  people,  safety,  forest,  an,  dangerous,  alive | no filter:  **,  a,  the,  person,  danger,  people,  safety,  forest,  an,  dangerous
- **A-side CE tokens-filtered (T1)**
  - L20 (rank 39):  died,  death,  dead,  stopped,  to,  stop,  alive,  dying,  lost,  her
  - L24 (rank 5):  died,  her,  dead,  alive,  person,  to,  death,  she,  the,  dying
  - L28 (rank 7):  died,  death,  dead,  to,  alive,  dying,  name,  person,  the,  stop
  - best L4 (rank 3): full:  a,  the,  person,  danger,  safety,  people,  an,  forest,  character,  dangerous | no filter:  a,  the,  person,  danger,  safety,  people,  an,  forest,  character,  dangerous
- **A-side Task 1 recipe (top-10)**
  - L20 (rank 38):  died,  death,  dead,  stopped,  to,  alive,  stop,  lost,  dying,  the
  - L24 (rank 6):  died,  alive,  dead,  death,  her,  person,  dying,  to,  she,  ghost
  - L28 (rank 8):  died,  death,  dead,  to,  alive,  dying,  name,  person,  the,  stop
  - best L4 (rank 3): full:  a,  the,  person,  danger,  safety,  people,  forest,  an,  character,  alive | no filter:  a,  the,  person,  danger,  safety,  people,  forest,  an,  character,  alive
- **J-side next_same J++ free**
  - L20 (rank 45):  to,  in,  who,  on,  of,  last,  she,  that,  before,  with
  - L24 (rank 44):  to,  in,  I,  on,  who,  she,  left,  of,  you,  at
  - L28 (rank 34):  to,  in,  I,  who,  standing,  on,  of,  that,  he,  alive
  - best L8 (rank 19): full:  in,  to,  who,  on,  that,  of, 's,  do,  for, ’s | no filter:  in,  to,  who, ,,  on,  that,  of, 's,  do,  ______
- **J-side next_same J++ prox100**
  - L20 (rank 17):  in,  to,  who,  of,  on,  that,  last,  at,  with,  known
  - L24 (rank 39):  to,  in,  who,  of,  on,  that,  at,  with, 's,  she
  - L28 (rank 26):  to,  in,  of,  on,  who,  alive,  that,  standing,  he,  for
  - best L12 (rank 9): full:  who,  in,  to,  of,  on,  last,  that,  was,  person,  when | no filter:  …,  who,  in,  **,  to,  of,  on,  last,  that,  ...
- **J-side next_same J++ prox100 tokens**
  - L20 (rank 19):  to,  in,  of,  who,  on,  last,  that,  with,  at,  known
  - L24 (rank 39):  to,  in,  who,  of,  on,  that,  at,  she,  with,  you
  - L28 (rank 26):  to,  in,  of,  on,  who,  alive,  standing,  that,  he,  I
  - best L12 (rank 9): full:  in,  who,  to,  of,  on,  last,  that,  was,  person,  at | no filter:  in,  who,  to,  of,  on,  last,  …,  that,  was,  person
- **J-side next_same ridge start**
  - L20 (rank 216):  to,  in,  I,  who,  of,  she,  on,  you,  at,  before
  - L24 (rank 255):  to,  I,  in,  on,  who,  she,  you,  he,  with,  of
  - L28 (rank 184):  to,  I,  standing,  in,  on,  who,  of,  you,  he,  that
  - best L12 (rank 9): full:  to,  who,  in,  on,  ever,  was,  for,  of,  person,  known | no filter:  to,  who,  in,  on,  ever,  was,  for,  of,  person,  known
- **released J++**
  - L20 (rank 5):  of,  who,  last,  PN,  Person,  PS,  in,  PP,  whom,  on
  - L24 (rank 2):  who,  Person,  PN,  ever, (Person,  to,  Persona,  in,  whom,  human
  - L28 (rank 9):  alive,  who,  whom,  contact,  standing,  to,  of,  leave,  person,  contacted
  - best L24 (rank 2): full:  who,  Person,  PN,  ever, (Person,  to,  Persona,  in,  whom,  human | no filter:  who,  Person,  PN,  ever, (Person,  Persona,  to,  in, Person,  whom

