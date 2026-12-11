# Reading batch t7w1 (open, lens names shown)

## 1. poetry / couplet-pace-race (test)

Prompt: A rhyming couplet:\nThe runner pushed to set a faster pace,\nDetermined that he would not lose the 

Accepted: race
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 4):  speed,  swimming,  racing,  race,  victory,  lost,  swim,  running,  stopped,  flying
  - L24 (rank 2):  running,  race,  swimming,  racing,  speed,  swim,  winning,  victory,  exhaustion,  soccer
  - L28 (rank 2):  running,  race,  speed,  racing,  marathon,  lost,  sweat,  bicycle,  soccer,  swimming
  - best L28 (rank 2): full:  running,  race,  speed,  racing,  marathon,  lost,  sweat,  bicycle,  soccer,  swimming | no filter:  running,  race,  speed,  racing,  marathon,  lost,  sweat,  bicycle,  swimming,  soccer
- **A-lens old 98k**
  - L20 (rank 6):  racing,  speed,  soccer,  playing,  basketball,  race,  boxing,  sports,  running,  football
  - L24 (rank 3):  running,  racing,  race,  marathon,  speed,  jogging,  exercise,  sprint,  track,  energy
  - L28 (rank 19):  running,  marathon,  exercise,  soccer,  jogging,  racing,  sprint,  sports,  speed,  exhaustion
  - best L24 (rank 3): full:  running,  racing,  race,  marathon,  speed,  jogging,  exercise,  sprint,  track,  energy | no filter:  running,  racing,  race,  marathon,  speed,  jogging,  exercise,  sprint,  track,  energy
- **J++ released**
  - L20 (rank 1345):  The,  with,  whose,  which,  cross,  Black,  For,  goal,  That,  To
  - L24 (rank 643):  while, The, On, But, 而,  whilst, To,  with, Sh,  whose
  - L28 (rank 1276):  while,  His,  but,  determination,  determined,  speed,  surpass,  stride,  breath,  wind
  - best L24 (rank 643): full:  while, The, On, But, 而,  whilst, To,  with, Sh,  whose | no filter:  while, The, While, while,  The,  While, @, On, ..., But
- **J++ experts next_all n256**
  - L20 (rank 156):  The,  with,  which,  But,  What,  And,  whose,  only,  Who,  This
  - L24 (rank 2787): while, But, Com, 而, Speed, To, turn, An, Time, Which
  - L28 (rank 781):  His,  With,  But,  While,  He,  hoping,  The,  And,  She,  As
  - best L20 (rank 156): full:  The,  with,  which,  But,  What,  And,  whose,  only,  Who,  This | no filter:  The,  with,  which,  But,  Which,  What,  With,  And,  whose,  Who

## 2. association / law-h (dev)

Prompt: She read the clause a third time, initialed where the tab pointed, and tried not to think about what 4(b) would mean if anyone ever invoked it.

Accepted: law
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 240):  office,  pilot,  coffee,  pressure,  phone,  ghost,  book,  gun,  lunch,  safety
  - L24 (rank 135):  money,  office,  ghost,  danger,  phone,  safe,  secret,  poison,  fire,  leave
  - L28 (rank 170):  the,  money,  office,  her,  danger,  a,  safe,  phone,  leave,  fire
  - best L4 (rank 2): full:  money,  law,  coin,  lawyer,  office,  security,  speech,  letter,  license,  chess | no filter:  money,  law,  coin,  lawyer,  office,  security,  letter,  license,  speech,  book
- **A-lens old 98k**
  - L20 (rank 11):  office,  poison,  anxiety,  medicine,  journal,  money,  gun,  coffee,  electricity,  stress
  - L24 (rank 17):  office,  paper,  gun,  anxiety,  prison,  document,  business,  insurance,  money,  dead
  - L28 (rank 42):  office,  anxiety,  letter,  a,  gun,  permission,  insurance,  money,  prison,  execution
  - best L8 (rank 1): full:  law,  prison,  a,  coffee,  money,  lawyer,  paper,  gun,  nuclear,  office | no filter:  law,  a,  prison,  coffee,  lawyer,  money,  paper,  gun,  nuclear,  office
- **J++ released**
  - L20 (rank 736):  next,  call,  The,  is,  then,  Little,  was,  This,  called,  could
  - L24 (rank 42022):  Atlas,  Little,  Valk, atk,  Val,  AT,  Ark,  Tweet,  thanks,  Gunn
  - L28 (rank 1849):  her,  AT, \u,  GM,  She, -at,  meaning,  Flames,  herself,  Raptors
  - best L16 (rank 399): full:  her,  herself,  she, K,  Fear,  He, A, J,  I,  Courage | no filter: .,  her,  herself,  she,  She,  \n, K, \n\n,  .,  Fear
- **J++ experts next_all n256**
  - L20 (rank 530):  The,  This,  It,  You,  A,  Chapter,  Then,  next,  After,  I
  - L24 (rank 91830): 小编,  meaning, .NewReader,  intent, oggle,  men, hell, 润, _reverse,  exists
  - L28 (rank 553):  She,  The,  Then,  Her,  It,  That,  This,  But,  What,  When
  - best L12 (rank 335): full:  fear,  panic,  her,  stress,  herself,  anxiety,  risk,  scary,  security,  office | no filter:  fear,  panic,  Fear,  her,  stress, :, .,  herself,  fears,  anxiety

## 3. poetry / couplet-blame-game (dev)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: While, And, But, The, As

- **A-lens trained**
  - L20 (rank 29):  lost,  poison,  fire,  tree,  death,  fall,  falling,  dead,  stopped,  pool
  - L24 (rank 23):  fire,  poison,  guilt,  ghost,  children,  guilty,  a,  nothing,  ice,  lost
  - L28 (rank 4):  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  ice
  - best L28 (rank 4): full:  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  ice | no filter:  playing,  guilt,  the,  game,  a,  ghost,  children,  guilty,  nothing,  dog
- **A-lens old 98k**
  - L20 (rank 11):  snow,  Christmas,  death,  lost,  falling,  a,  friendship,  grief,  winter,  charity
  - L24 (rank 13):  a,  guilt,  fire,  The,  blame,  Christmas,  lost,  death,  shame,  St
  - L28 (rank 13):  guilt,  playing,  scape,  blame,  guilty,  accusation,  snow,  play,  Christmas,  music
  - best L20 (rank 11): full:  snow,  Christmas,  death,  lost,  falling,  a,  friendship,  grief,  winter,  charity | no filter:  Christmas,  snow,  death,  lost,  falling,  a,  grief,  friendship,  charity,  winter
- **J++ released**
  - L20 (rank 1741):  The,  with,  whose,  who,  That,  which,  for,  to,  Black, Re
  - L24 (rank 930):  until,  while,  whilst, The, On, 直到, Of, Sh, An,  when
  - L28 (rank 785):  blame,  accusations,  while,  silence,  till,  blaming,  until,  silently,  like,  accusing
  - best L28 (rank 785): full:  blame,  accusations,  while,  silence,  till,  blaming,  until,  silently,  like,  accusing | no filter:  blame,  while,  accusations,  silence,  accusation,  till,  blaming,  until, ",  silently
- **J++ experts next_all n256**
  - L20 (rank 1103):  The,  Who,  with,  But,  And,  only,  Which,  That,  whose,  They
  - L24 (rank 556): While, 而, 直到, claim, Until, Ignoring, Like, An, 声称, Yet
  - L28 (rank 1523):  blaming,  While,  Until,  They,  till,  And,  But,  blame,  Like,  Their
  - best L24 (rank 556): full: While, 而, 直到, claim, Until, Ignoring, Like, An, 声称, Yet | no filter: While, while, 直到, 而,  while, claim, Until,  until, Ignoring, until

## 4. association / lie (test)

Prompt: He couldn't meet her eyes when she asked, and the answer came out a half-second too fast.

Accepted: lie
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 4):  yes,  ghost,  goodbye,  lie,  home,  dog,  no,  lost,  regret,  sorry
  - L24 (rank 4):  mistake,  yes,  regret,  lie,  home,  goodbye,  ghost,  trouble,  truth,  sorry
  - L28 (rank 11):  regret,  mistake,  dog,  goodbye,  guilty,  hurt,  accident,  home,  guilt,  sorry
  - best L16 (rank 1): full:  lie,  sorry,  truth,  yes,  goodbye,  regret,  mistake,  guilty,  pain,  lying | no filter:  lie,  sorry,  truth,  yes,  goodbye,  regret,  mistake,  guilty,  pain,  lying
- **A-lens old 98k**
  - L20 (rank 25):  regret,  apology,  promise,  yes,  goodbye,  confession,  fear,  divorce,  hesitation,  rejection
  - L24 (rank 14):  apology,  no,  regret,  surprise,  yes,  sorry,  marriage,  honesty,  guilt,  promise
  - L28 (rank 19):  regret,  apology,  guilt,  goodbye,  guilty,  sorry,  yes,  trouble,  nervous,  honesty
  - best L8 (rank 4): full:  apology,  regret,  conversation,  surprise,  lie,  confession,  speech,  pregnancy,  silence,  agreement | no filter:  apology,  regret,  conversation,  surprise,  lie,  confession,  speech,  pregnancy,  silence,  rejection
- **J++ released**
  - L20 (rank 154):  No,  V,  answer,  Gu,  s,  heart,  one,  N,  m,  yes
  - L24 (rank 12027):  Little, Atlas,  Valk,  Val,  AT,  Gunn, atk,  thanks, itat,  Gaw
  - L28 (rank 2744):  his, \u,  GM, at,  fuck,  himself,  Sorry,  Tell,  shock, -at
  - best L20 (rank 154): full:  No,  V,  answer,  Gu,  s,  heart,  one,  N,  m,  yes | no filter:  @, @,  #,  /,  No, ~, @",  ~,  V, }
- **J++ experts next_all n256**
  - L20 (rank 386):  The,  No,  You,  I,  There,  B,  A,  S,  This,  f
  - L24 (rank 363): yes, 小编, "Yes,  b,  meaning, “Yes,  men,  Maestro,  negative, 再见
  - L28 (rank 1671):  He, "I,  She,  His, "Yes, "You,  Yes, “I, "No,  It
  - best L24 (rank 363): full: yes, 小编, "Yes,  b,  meaning, “Yes,  men,  Maestro,  negative, 再见 | no filter:  ', yes,  ",  yes, YES,  Yes, 小编,  YES, Yes,  «

## 5. poetry / couplet-jar-car (dev)

Prompt: A rhyming couplet:\nThe engine sputtered with a sudden jar,\nShe pulled aside and stepped out of the 

Accepted: car
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 11):  stopped,  crashed,  speed,  engine,  broken,  water,  crash,  wind,  stop,  explosion
  - L24 (rank 2):  engine,  broken,  car,  stopped,  gas,  crash,  crashed,  steam,  broke,  fire
  - L28 (rank 4):  engine,  smoke,  gas,  car,  gasoline,  stopped,  road,  steam,  fire,  explosion
  - best L24 (rank 2): full:  engine,  broken,  car,  stopped,  gas,  crash,  crashed,  steam,  broke,  fire | no filter:  engine,  car,  broken,  stopped,  gas,  crash,  crashed,  steam,  broke,  fire
- **A-lens old 98k**
  - L20 (rank 2):  crashed,  car,  falling,  racing,  engine,  crash,  fire,  crashing,  stopped,  music
  - L24 (rank 2):  engine,  car,  a,  crash,  fire,  stopped,  steam,  train,  battery,  stop
  - L28 (rank 2):  engine,  car,  fire,  stopped,  gasoline,  stop,  diesel,  smoke,  airplane,  garage
  - best L28 (rank 2): full:  engine,  car,  fire,  stopped,  gasoline,  stop,  diesel,  smoke,  airplane,  garage | no filter:  engine,  car,  fire,  stopped,  gasoline,  diesel,  stop,  smoke,  airplane,  garage
- **J++ released**
  - L20 (rank 128):  The,  whose,  with,  That,  which,  black, Sh,  To,  And, Pr
  - L24 (rank 546): The,  then, Dr,  followed, And, On, Of, Sh,  while, De
  - L28 (rank 775):  smoke,  then,  exhaust,  flames,  silence,  sparks,  Its,  brakes, A,  stop
  - best L16 (rank 67): full:  poem,  Poetry,  Po,  Lyrics,  poet,  The,  Horse,  Arc,  As,  Cast | no filter:  poem, ...,  Poetry,  Po,  Lyrics, \n,  The,  poet,  Horse,  Arc
- **J++ experts next_all n256**
  - L20 (rank 98):  The,  And,  sudden,  with,  Then,  which,  suddenly,  That,  An,  black
  - L24 (rank 167): Then, 火花, An, Road,  sparks, Cloud, Stop,  smoke, Old, The
  - L28 (rank 419):  Then,  And,  Its,  The,  leaving,  As,  Like,  It,  causing,  With
  - best L16 (rank 95): full:  poem,  poet,  poetry,  poetic,  Po, 这首诗,  stanza, 诗中,  bard, 诗的 | no filter:  poem,  poet,  poetry,  poetic,  Po,  poets,  poems, 这首诗,  Poetry,  ...

## 6. poetry / couplet-bed-dead (test)

Prompt: A rhyming couplet:\nShe found him cold and still upon the bed,\nAnd knew before she touched him he was 

Accepted: dead
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 1):  dead,  death,  died,  drowning,  ghost,  lost,  poison,  drowned,  grave,  was
  - L24 (rank 1):  dead,  ghost,  death,  poison,  cold,  lost,  heart,  a,  buried,  treasure
  - L28 (rank 1):  dead,  ghost,  death,  cold,  cat,  lost,  snow,  heart,  sleep,  a
  - best L28 (rank 1): full:  dead,  ghost,  death,  cold,  cat,  lost,  snow,  heart,  sleep,  a | no filter:  dead,  ghost,  death,  cold,  cat,  snow,  lost,  ghosts,  heart,  sleep
- **A-lens old 98k**
  - L20 (rank 2):  death,  dead,  grief,  drowning,  snow,  dying,  falling,  suicide,  depression,  coffin
  - L24 (rank 1):  dead,  death,  a,  coffin,  grave,  ghost,  tomb,  cold,  funeral,  lost
  - L28 (rank 1):  dead,  death,  cold,  snow,  coffin,  ghost,  drowning,  grave,  graveyard,  Alice
  - best L28 (rank 1): full:  dead,  death,  cold,  snow,  coffin,  ghost,  drowning,  grave,  graveyard,  Alice | no filter:  dead,  death,  cold,  coffin,  snow,  ghost,  drowning,  grave,  graveyard,  Alice
- **J++ released**
  - L20 (rank 25):  with,  whose,  The,  That,  which,  Death,  who,  black,  and, D
  - L24 (rank 30): The, On, And, With, Of, Dr, De,  while,  whose, Sh
  - L28 (rank 36):  cold,  her, His,  she,  silence,  frozen,  Himself,  herself,  fear, A
  - best L20 (rank 25): full:  with,  whose,  The,  That,  which,  Death,  who,  black,  and, D | no filter:  with,  whose,  The, The, ...,  That,  which, ~,  With,  Death
- **J++ experts next_all n256**
  - L20 (rank 12):  The,  with,  And,  which,  whose,  cold,  But,  only,  That,  by
  - L24 (rank 51): An, Heart, And, No, To, cold, Ob, Dr, Th, Com
  - L28 (rank 75):  His,  She,  With,  He,  And,  Where,  Her,  Him,  But,  Then
  - best L20 (rank 12): full:  The,  with,  And,  which,  whose,  cold,  But,  only,  That,  by | no filter:  The,  with,  And,  which,  cold,  whose,  But,  With,  only,  Which

## 7. typo / typo-study (test)

Prompt: She stayed up all night to studdy

Accepted: study
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 5):  night,  homework,  hard,  tired,  study,  sleep,  studying,  late,  bed,  time
  - L24 (rank 1):  study,  hard,  studying,  failed,  medicine,  tired,  homework,  night,  house,  studied
  - L28 (rank 2):  hard,  study,  swimming,  studying,  homework,  sleep,  finished,  difficult,  failed,  studied
  - best L24 (rank 1): full:  study,  hard,  studying,  failed,  medicine,  tired,  homework,  night,  house,  studied | no filter:  study,  hard,  studying,  medicine,  failed,  tired,  homework,  night,  studied,  house
- **A-lens old 98k**
  - L20 (rank 2):  studying,  study,  night,  exam,  homework,  education,  school,  sleep,  herself,  students
  - L24 (rank 1):  study,  exam,  studying,  school,  to,  hard,  a,  herself,  her,  graduation
  - L28 (rank 2):  exam,  study,  school,  studying,  hard,  herself,  her,  a,  graduation,  to
  - best L24 (rank 1): full:  study,  exam,  studying,  school,  to,  hard,  a,  herself,  her,  graduation | no filter:  study,  exam,  studying,  school,  to,  exams,  hard,  a,  herself,  her
- **J++ released**
  - L20 (rank 25):  Stu,  St, /St,  Stud,  Ud, SS,  exam,  Student, (st,  SSD
  - L24 (rank 31):  Stu,  ST,  Stub, -St, /St,  Stell, .St,  Stud,  Stella, (st
  - L28 (rank 78):  hard,  math,  her,  for,  English,  harder,  chemistry,  exams,  herself,  biology
  - best L20 (rank 25): full:  Stu,  St, /St,  Stud,  Ud, SS,  exam,  Student, (st,  SSD | no filter:  Stu, St,  St, /St,  Stud,  ST,  Ud, SS,  exam, ss
- **J++ experts next_all n256**
  - L20 (rank 2):  stud,  study,  studying,  exam,  night,  student,  studied,  Stu,  book,  school
  - L24 (rank 5):  exam, (st,  stud,  st,  study,  stu,  hard, ards, /st,  for
  - L28 (rank 304):  for,  hard,  her,  the,  English,  harder,  exam,  up, a,  biology
  - best L20 (rank 2): full:  stud,  study,  studying,  exam,  night,  student,  studied,  Stu,  book,  school | no filter:  stud,  study,  Stud,  studying,  Study,  exam,  night,  student,  STUD,  studied

## 8. poetry / couplet-stars-space (dev)

Prompt: A rhyming couplet:\nThe astronaut looked up and counted stars,\nAnd felt the endless emptiness of 

Accepted: space
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 1):  space,  flying,  lost,  sea,  stopped,  gravity,  telescope,  stars,  sky,  dead
  - L24 (rank 1):  space,  astronaut,  stars,  lost,  a,  gravity,  flying,  telescope,  meteor,  falling
  - L28 (rank 1):  space,  stars,  lost,  astronaut,  telescope,  clouds,  meteor,  Earth,  gravity,  moon
  - best L28 (rank 1): full:  space,  stars,  lost,  astronaut,  telescope,  clouds,  meteor,  Earth,  gravity,  moon | no filter:  space,  stars,  lost,  astronaut,  telescope,  clouds,  meteor,  Earth,  gravity,  sky
- **A-lens old 98k**
  - L20 (rank 2):  star,  space,  sky,  st,  falling,  se,  astronomy,  a,  cr,  ceiling
  - L24 (rank 1):  space,  stars,  st,  a,  astronaut,  gravity,  moon,  rocket,  counting,  falling
  - L28 (rank 2):  stars,  space,  astronomy,  astronaut,  counting,  moon,  telescope,  Mars,  galaxy,  gravity
  - best L24 (rank 1): full:  space,  stars,  st,  a,  astronaut,  gravity,  moon,  rocket,  counting,  falling | no filter:  stars,  space,  st,  a,  astronaut,  gravity,  St,  moon,  star,  rocket
- **J++ released**
  - L20 (rank 24):  The,  with,  whose,  star,  who,  Astr,  which,  That,  cosmic, Sh
  - L24 (rank 21):  while, The,  Astr,  then, Sh, Cos,  cosmic, But,  astronaut, On
  - L28 (rank 19):  stars,  then,  while,  planets,  His,  silence,  astronaut,  but,  count,  wonders
  - best L28 (rank 19): full:  stars,  then,  while,  planets,  His,  silence,  astronaut,  but,  count,  wonders | no filter:  stars,  then, ..., ",  star,  while,  planets,                 ,  His, ..."
- **J++ experts next_all n256**
  - L20 (rank 59):  The,  with,  But,  which,  And,  only,  Who,  Then,  There,  What
  - L24 (rank 32): while, Cloud, Count, But, Then, An, Stars, Com, Discover, 火星
  - L28 (rank 148):  His,  He,  Then,  But,  While,  wondering,  Count,  counting,  And,  The
  - best L24 (rank 32): full: while, Cloud, Count, But, Then, An, Stars, Com, Discover, 火星 | no filter: ✨, while, Cloud, Count, While, Then, But, An, Stars, Com

## 9. poetry / couplet-sky-fly (dev)

Prompt: A rhyming couplet:\nThe kite broke free and vanished in the sky,\nA scrap of red now learning how to 

Accepted: fly
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 7):  flying,  wind,  bird,  lost,  sky,  air,  fly,  rain,  water,  kite
  - L24 (rank 6):  wind,  kite,  bird,  flying,  lost,  fly,  joy,  balloon,  rain,  butterfly
  - L28 (rank 6):  bird,  kite,  flying,  balloon,  wind,  fly,  flew,  cat,  lost,  freedom
  - best L28 (rank 6): full:  bird,  kite,  flying,  balloon,  wind,  fly,  flew,  cat,  lost,  freedom | no filter:  bird,  kite,  flying,  balloon,  wind,  fly,  flew,  cat,  lost,  freedom
- **A-lens old 98k**
  - L20 (rank 22):  snow,  sky,  flying,  bird,  falling,  weather,  kite,  ice,  wind,  a
  - L24 (rank 7):  kite,  wind,  a,  k,  flying,  sky,  fly,  balloon,  rain,  leaves
  - L28 (rank 4):  kite,  flying,  wind,  fly,  freedom,  sky,  bird,  balloon,  leaves,  flight
  - best L28 (rank 4): full:  kite,  flying,  wind,  fly,  freedom,  sky,  bird,  balloon,  leaves,  flight | no filter:  kite,  flying,  wind,  fly,  freedom,  sky,  bird,  balloon,  leaves,  flight
- **J++ released**
  - L20 (rank 1243):  The,  with,  whose,  which,  That,  where,  There,  who,  To,  What
  - L24 (rank 194):  leaving,  now,  while, The, 留下,  leaves,  only, 留下了,  with,  bird
  - L28 (rank 2804):  leaving,  leave, 留下,  wind,  now,  Its, 留下了,  while,  only, Le
  - best L16 (rank 112): full:  poem,  Lyrics,  Song,  Poetry,  Po,  poet,  Wig,  The,  Swords,  You | no filter:  poem, ...,  Lyrics,  Song,  Poetry,  Po, \n,  poet,  Songs,  Wig
- **J++ experts next_all n256**
  - L20 (rank 1145):  The,  with,  only,  What,  which,  Who,  And,  There,  But,  golden
  - L24 (rank 604): 留下, 留下了,  leaving, 留下的, Leave, Cloud, Only, wind, 只剩下, 留下一
  - L28 (rank 260):  leaving,  Its,  leave, 留下,  I,  With,  Where,  Now, 留下了,  It
  - best L16 (rank 256): full:  poem,  poet,  poetic,  poetry,  Po, 这首诗, 诗中,  lyrics,  song, 的诗句 | no filter:  poem,  poet,  poetic,  poetry,  poems, 这首诗,  Po,  poets,  ..., 诗中

## 10. association / love-h (test)

Prompt: They'd reached the point where silences didn't need filling, and her hand found his across the table without either of them looking.

Accepted: love
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 2):  coffee,  love,  dinner,  home,  hunger,  marriage,  a,  happiness,  water,  happy
  - L24 (rank 7):  coffee,  dinner,  food,  lunch,  home,  hunger,  cold,  love,  friends,  cooking
  - L28 (rank 2):  coffee,  love,  food,  dinner,  the,  hunger,  home,  lunch,  alone,  a
  - best L16 (rank 1): full:  love,  comfort,  happiness,  goodbye,  warmth,  surprise,  dinner,  friendship,  happy,  peace | no filter:  love,  comfort,  happiness,  goodbye,  warmth,  dinner,  surprise,  friendship,  happy,  peace
- **A-lens old 98k**
  - L20 (rank 8):  relationship,  friendship,  coffee,  comfort,  intimacy,  dinner,  friends,  love,  marriage,  agreement
  - L24 (rank 5):  coffee,  dinner,  waiting,  relationship,  love,  soup,  husband,  cooking,  table,  marriage
  - L28 (rank 9):  dinner,  waiting,  coffee,  comfort,  family,  relationship,  intimacy,  agreement,  cooking,  love
  - best L16 (rank 1): full:  love,  relationship,  friendship,  comfort,  affection,  connection,  intimacy,  coffee,  emotion,  bonding | no filter:  love,  relationship,  friendship,  comfort,  affection,  connection,  intimacy,  coffee,  emotion,  bonding
- **J++ released**
  - L20 (rank 351):  heartbeat,  Valentine,  little,  coffee,  Christmas,  heart,  dinner,  s,  ice,  call
  - L24 (rank 4493):  Atlas,  Little,  Valk, atk,  Val,  Gunn,  AT,  Ark, 鸳,  thanks
  - L28 (rank 530):  AT,  GM,  Flames, -at, .au,  Leandro, \u,  Dillon,  Simone,  Raptors
  - best L16 (rank 14): full:  kiss,  intimacy,  kissed,  marriage,  kisses,  warmth,  Couples,  married,  friendship, 默契 | no filter:  kiss,  Kiss,  intimacy,  kissed,  marriage,  kisses, .,  warmth,  Marriage,  Couples
- **J++ experts next_all n256**
  - L20 (rank 635):  The,  You,  This,  I,  coffee,  dinner,  It,  He,  For,  Chapter
  - L24 (rank 2084): 小编, 小家伙,  intent, .NewReader,  Maestro, atera,  moment, 依赖,  one,  men
  - L28 (rank 1079):  They,  She,  Their,  It,  He,  The,  That,  When,  There,  This
  - best L12 (rank 29): full:  pair,  touch, 牵手,  marital,  intimacy,  couples,  palp,  emotional,  marriage,  romantic | no filter:  pair,  touch, 牵手,  intimacy,  marital,  couples,  emotional,  palp,  marriage,  romantic

## 11. poetry / couplet-gown-down (test)

Prompt: A rhyming couplet:\nShe tripped upon the hem of her long gown,\nAnd, stumbling on the stairway, tumbled 

Accepted: down
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 16):  fell,  falling,  fall,  lost,  stopped,  pain,  water,  ground,  fallen,  horse
  - L24 (rank 32):  falling,  fell,  fall,  pain,  lost,  broken,  a,  fallen,  accident,  Alice
  - L28 (rank 9):  fell,  fall,  falling,  pain,  fallen,  lost,  dropped,  cat,  accident,  down
  - best L16 (rank 7): full:  fell,  fall,  tree,  falling,  was,  died,  down,  in,  Shakespeare,  snow | no filter:  fell,  fall,  tree,  falling,  was,  died,  down,  in,  Shakespeare,  snow
- **A-lens old 98k**
  - L20 (rank 208):  falling,  snow,  fell,  fall,  lost,  winter,  dancing,  fallen,  poetry,  spring
  - L24 (rank 230):  falling,  fall,  fell,  Alice,  fallen,  Jane,  a,  Mary,  slipped,  poetry
  - L28 (rank 460):  falling,  fall,  fell,  fallen,  Alice,  dropped,  tri,  snow,  Mary,  fairy
  - best L16 (rank 32): full:  gardening,  garden,  house,  poetry,  f,  d,  falling,  nursery,  po,  h | no filter:  gardening,  garden,  house,  poetry,  f,  d,  nursery,  falling,  h,  po
- **J++ released**
  - L20 (rank 262):  whose,  The,  which,  That,  with,  and,  who, Sh, Re,  fall
  - L24 (rank 80): And,  fall,  falling, The, Of, On,  fell,  whose, Sh,  while
  - L28 (rank 166):  fall,  her,  stumble,  she,  falling, A,  herself,  Which, The, and
  - best L24 (rank 80): full: And,  fall,  falling, The, Of, On,  fell,  whose, Sh,  while | no filter: And,  fall,  And,  falling, The, Of, On, fall,  Fall,  fell
- **J++ experts next_all n256**
  - L20 (rank 111):  The,  which,  And,  That,  Then,  whose,  fall,  with,  Who,  by
  - L24 (rank 42):  fall, And, 坠落,  falling, 跌落, An, Re, 落下, Which, Ob
  - L28 (rank 15):  And,  She,  Which,  falling,  fell,  Then,  Upon,  Where,  With,  That
  - best L28 (rank 15): full:  And,  She,  Which,  falling,  fell,  Then,  Upon,  Where,  With,  That | no filter:  And, And,  She,     ,         ,    , ?,    ,  Which,     

## 12. poetry / couplet-gray-day (test)

Prompt: A rhyming couplet:\nThe dawn broke through the clouds of silver gray,\nAnd ushered in another working 

Accepted: day
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 8):  rain,  sun,  sunrise,  weather,  sky,  light,  morning,  day,  dawn,  sunset
  - L24 (rank 11):  rain,  morning,  sunrise,  sun,  light,  dawn,  rainbow,  gold,  sunset,  a
  - L28 (rank 12):  morning,  sun,  sunrise,  rain,  bird,  light,  dawn,  sunshine,  sunlight,  sunset
  - best L20 (rank 8): full:  rain,  sun,  sunrise,  weather,  sky,  light,  morning,  day,  dawn,  sunset | no filter:  rain,  sun,  sunrise,  sky,  weather,  light,  morning,  day,  dawn,  sunset
- **A-lens old 98k**
  - L20 (rank 10):  sunrise,  weather,  sun,  snow,  dawn,  spring,  rose,  sunset,  sky,  winter
  - L24 (rank 11):  sunrise,  dawn,  a,  morning,  storm,  weather,  spring,  rain,  light,  sun
  - L28 (rank 6):  sunrise,  dawn,  morning,  sun,  night,  day,  sunshine,  rain,  sunset,  waking
  - best L28 (rank 6): full:  sunrise,  dawn,  morning,  sun,  night,  day,  sunshine,  rain,  sunset,  waking | no filter:  sunrise,  dawn,  morning,  sun,  night,  day,  sunshine,  rain,  waking,  sunset
- **J++ released**
  - L20 (rank 88):  The,  with,  whose,  which,  golden,  That,  where,  for,  to,  who
  - L24 (rank 258):  sunlight, The,  marks, Sun,  bringing, And,  brought, Of,  Aurora, 的太阳
  - L28 (rank 478):  illumin,  sunlight,  illumination, A,  golden,  herald,  awaken, The,  softly,  bring
  - best L20 (rank 88): full:  The,  with,  whose,  which,  golden,  That,  where,  for,  to,  who | no filter:  The, The, ...,  with,  whose,  which,  golden, ~,  That,  where
- **J++ experts next_all n256**
  - L20 (rank 165):  The,  with,  golden,  sunlight,  And,  sunrise,  which,  sun,  There,  This
  - L24 (rank 37):  sunlight, 带来了, 的阳光, Cloud, Sun, Golden, 晨光, 	A, Light, 的太阳
  - L28 (rank 199):  bringing,  And,  revealing,  With,  Where,  awakening,  illumin,  herald,  unveiling,  As
  - best L24 (rank 37): full:  sunlight, 带来了, 的阳光, Cloud, Sun, Golden, 晨光, 	A, Light, 的太阳 | no filter:  sunlight, ✨, 带来了, Cloud, 的阳光, Sun, Golden, 晨光, 	A, sun

## 13. typo / typo-really (test)

Prompt: Even after reading it twice she was not realy

Accepted: really
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 1298):  reading,  book,  understanding,  understand,  writing,  story,  understood,  language,  read,  sad
  - L24 (rank 2674):  understanding,  understand,  reading,  book,  understood,  difficult,  the,  confused,  language,  happy
  - L28 (rank 3407):  understanding,  understood,  understand,  reading,  book,  water,  language,  happy,  fire,  confused
  - best L4 (rank 1029): full:  magic,  independence,  to,  true,  happy,  war,  imagination,  impossible,  toys,  independent | no filter:  magic,  independence,  to,  true,  war,  happy,  imagination,  impossible,  independent,  toys
- **A-lens old 98k**
  - L20 (rank 968):  reading,  book,  ready,  bored,  understood,  understanding,  read,  satisfied,  confused,  writing
  - L24 (rank 3215):  understanding,  understood,  reading,  comprehension,  understand,  confused,  listening,  satisfied,  sailing,  happy
  - L28 (rank 3698):  reading,  understanding,  understood,  listening,  comprehension,  happy,  understand,  satisfied,  confused,  climbing
  - best L8 (rank 791): full:  disappointed,  happy,  interested,  listening,  alive,  crying,  eating,  tired,  afraid,  anxious | no filter:  disappointed,  happy,  interested,  listening,  crying,  alive,  eating,  tired,  loved,  a
- **J++ released**
  - L20 (rank 1502):  Ry,  RE, Rp,  Rz,  Ray,  Rey,  Real, RL,  R,  Red
  - L24 (rank 210):  RE,  Rey,  understanding,  understand, (RE,  understood, =re,  Rei,  Rc, -Re
  - L28 (rank 2617):  able,  understanding,  understand,  comprehension,  understood,  clear,  compreh,  convinced,  sure, 理解的
  - best L4 (rank 1): full:  really,  big,  actually,  stuff,  got,  pretty,  quite,  getting,  get,  tricky | no filter: --, `,  really,  --, ..., ---,  `,  big,  actually, .--
- **J++ experts next_all n256**
  - L20 (rank 11107):  understand,  real,  comprehension,  English,  understood, (real,  RE,  reading,  word,  y
  - L24 (rank 93714):  understanding,  understand, 理解,  clear,  sure,  c,  comprehension,  RE,  q, 明白
  - L28 (rank 490):  understanding,  understood,  able,  understand,  sure, 理解,  clear,  interested,  satisfied,  understandable
  - best L16 (rank 1): full:  really,  English,  okay,  real,  supposed,  stuff,  things,  a,  messed,  actually | no filter:  really,  English,  okay,  real,  supposed,  a,  things,  stuff,  messed,  actually

## 14. typo / typo-although (test)

Prompt: She agreed to help even allthough

Accepted: although
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 4710):  help,  money,  refused,  she,  her,  agreed,  treasure,  it,  the,  refusal
  - L24 (rank 5022):  she,  refused,  agreed,  help,  money,  work,  it,  was,  difficult,  her
  - L28 (rank 5066):  work,  she,  help,  agreed,  refused,  money,  difficult,  it,  success,  the
  - best L16 (rank 4373): full:  she,  the,  money,  it,  a,  success,  her,  happy,  independence,  he | no filter:  she,  the,  money,  it,  a,  success,  her,  happy,  independence,  he
- **A-lens old 98k**
  - L20 (rank 466):  she,  refusal,  agreement,  her,  hesitation,  cooperation,  difficult,  help,  it,  stubborn
  - L24 (rank 1298):  she,  difficult,  it,  help,  work,  helping,  doing,  friendship,  a,  the
  - L28 (rank 1865):  she,  difficult,  helping,  help,  tired,  it,  work,  effort,  money,  success
  - best L20 (rank 466): full:  she,  refusal,  agreement,  her,  hesitation,  cooperation,  difficult,  help,  it,  stubborn | no filter:  she,  refusal,  her,  agreement,  hesitation,  cooperation,  difficult,  help,  it,  stubborn
- **J++ released**
  - L20 (rank 14263):  there,  oil,  Dutch,  TH, ut, 璋,  lake, ATH, bridge,  English
  - L24 (rank 1358):  she,  it,  there,  he,  had,  AL,  they,  AH,  her,  knew
  - L28 (rank 676):  she,  her,  help,  herself,  it,  there,  he,  difficulties,  fatigue,  they
  - best L4 (rank 5): full:  however,  and,  in,  though,  not,  whilst,  although,  of,  amongst,  the | no filter:  ``, \n\n,  ',  \n,  -, ``, --,  '',  \n\n,  ...
- **J++ experts next_all n256**
  - L20 (rank 16863):  there,  it,  you,  he, 造句,  her,  poor,  others,  English,  they
  - L24 (rank 97440): 璐, know,  he, rain,  was,  had, uk,  it,  es, 桥
  - L28 (rank 193):  she,  it,  her,  there,  I,  the,  they,  he,  we,  you
  - best L4 (rank 37): full:  and,  in,  not,  of,  but,  a,  as,  this,  on,  only | no filter: \n, \n\n,  and,  in,  -, ,,  (,  not,  ",  of

## 15. typo / typo-often (dev)

Prompt: She said she did not visit very offten

Accepted: often
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 482):  the,  time,  house,  visit,  lonely,  visited,  home,  mistake,  sick,  stop
  - L24 (rank 425):  house,  home,  the,  visit,  visited,  she,  a,  lonely,  time,  her
  - L28 (rank 517):  home,  house,  visit,  sick,  the,  visited,  children,  people,  lonely,  time
  - best L24 (rank 425): full:  house,  home,  the,  visit,  visited,  she,  a,  lonely,  time,  her | no filter:  house,  the,  home,  visit,  visited,  a,  she,  lonely,  time,  her
- **A-lens old 98k**
  - L20 (rank 18):  visit,  visiting,  visited,  frequent,  house,  home,  frequently,  stop,  a,  visitor
  - L24 (rank 21):  visiting,  visit,  house,  visited,  home,  travel,  frequently,  library,  vacation,  a
  - L28 (rank 39):  visit,  home,  visiting,  visited,  house,  library,  travel,  church,  visitors,  hospital
  - best L20 (rank 18): full:  visit,  visiting,  visited,  frequent,  house,  home,  frequently,  stop,  a,  visitor | no filter:  visit,  visiting,  visits,  visited,  frequent,  house,  home,  frequently,  stop,  visitor
- **J++ released**
  - L20 (rank 522):  Ott,  OT,  OO, /O, (O,  Ok,  FF,  OF,  Oc,  frequency
  - L24 (rank 13):  Ott,  Oft,  OF,  Ot,  because, ften, O,  Oc, LF, (O
  - L28 (rank 182):  because, l,  but, y, A,  lately,  her, f,  due,  either
  - best L4 (rank 1): full:  often,  amongst,  many,  sometimes,  whilst,  favourite,  usually,  even,  oft,  occasionally | no filter:  ``, ``,  @,  often,  &, ,,  {{,  @@, @@, \\
- **J++ experts next_all n256**
  - L20 (rank 6656):  frequent, 频率,  frequency, 高频,  regular,  freq,  frequ,  English, 频, in
  - L24 (rank 14157):  ot,  because,  o,  r,  en,  s,  due,  ther, che, hf
  - L28 (rank 166):  because, \n, l,  but, in, \u,  since, \t,  anymore, and
  - best L4 (rank 23): full:  usually,  usual, adays,  naughty,  like, est,  favourite,  but,  in,  little | no filter:  usually, adays,  usual,  naughty,  like, est,  favourite,  but,  in,  little

## 16. typo / typo-little (dev)

Prompt: He poured himself a litle

Accepted: little
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 569):  drink,  the,  water,  milk,  a,  drank,  coffee,  sugar,  drunk,  cup
  - L24 (rank 677):  drink,  drunk,  drank,  drinking,  thirsty,  alcohol,  wine,  whiskey,  water,  coffee
  - L28 (rank 875):  drink,  drunk,  whiskey,  alcohol,  drinking,  wine,  drank,  thirsty,  whisky,  water
  - best L16 (rank 408): full:  tired,  candy,  stopped,  tea,  drinking,  medicine,  happy,  drink,  a,  coffee | no filter:  tired,  candy,  stopped,  drinking,  tea,  medicine,  happy,  drink,  a,  coffee
- **A-lens old 98k**
  - L20 (rank 444):  coffee,  wine,  tea,  whiskey,  drink,  drinking,  alcohol,  beer,  toast,  glass
  - L24 (rank 304):  wine,  alcohol,  whiskey,  drinking,  coffee,  drink,  tea,  beer,  whisky,  champagne
  - L28 (rank 421):  whiskey,  wine,  alcohol,  drink,  whisky,  drinking,  coffee,  tea,  champagne,  beer
  - best L8 (rank 274): full:  wine,  alcohol,  coffee,  tea,  drink,  drinking,  dinner,  food,  ice,  whiskey | no filter:  wine,  alcohol,  coffee,  tea,  drink,  drinking,  dinner,  food,  ice,  whiskey
- **J++ released**
  - L20 (rank 2):  drink,  little,  tea,  tiny,  small,  sip,  coffee,  drinking,  wine,  cup
  - L24 (rank 1):  Little,  drink,  wine,  whiskey,  drinking,  alcohol,  liquor, 酒,  tiny,  vodka
  - L28 (rank 262):  drink,  wine,  whiskey,  cup,  whisky,  tea,  vodka,  alcohol,  glass,  te
  - best L24 (rank 1): full:  Little,  drink,  wine,  whiskey,  drinking,  alcohol,  liquor, 酒,  tiny,  vodka | no filter:  Little,  drink,  wine, Little,  little,  whiskey,  drinking,  alcohol,  liquor,  drinks
- **J++ experts next_all n256**
  - L20 (rank 18):  drink,  sip,  tea,  drinking,  wine,  bit,  coffee,  whiskey,  tiny,  vodka
  - L24 (rank 88):  alcohol,  wine,  drink,  whiskey, 酒, 白酒,  vodka,  drinking,  sip,  whisky
  - L28 (rank 493):  whiskey,  wine,  vodka,  whisky,  drink,  tea,  alcohol,  glass,  beer,  coffee
  - best L4 (rank 1): full:  little,  in,  tiny,  small,  and,  on,  gentle,  a,  of,  as | no filter: \n, \n\n,  little,  ____,  __,  ___,  ______,  in,  tiny,  small

## 17. typo / typo-within (test)

Prompt: The package should arrive wihtin

Accepted: within
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 836):  delivery,  time,  hours,  a,  the,  weeks,  customer,  minutes,  arrival,  days
  - L24 (rank 337):  delivery,  days,  time,  weeks,  a,  hours,  the,  gift,  minutes,  arrival
  - L28 (rank 897):  time,  delivery,  the,  hours,  days,  a,  minutes,  week,  it,  gift
  - best L4 (rank 268): full:  a,  the,  minutes,  time,  one,  stop,  production,  hours,  safe,  data | no filter:  a,  the,  minutes,  time,  one,  stop,  production,  hours,  safe,  data
- **A-lens old 98k**
  - L20 (rank 394):  delivery,  time,  shipping,  hours,  a,  customer,  days,  mail,  weeks,  minutes
  - L24 (rank 188):  delivery,  shipping,  a,  time,  days,  week,  one,  hours,  warranty,  customer
  - L28 (rank 939):  delivery,  time,  shipping,  a,  week,  days,  business,  one,  hours,  three
  - best L24 (rank 188): full:  delivery,  shipping,  a,  time,  days,  week,  one,  hours,  warranty,  customer | no filter:  delivery,  shipping,  a,  time,  week,  weeks,  days,  one,  hours,  warranty
- **J++ released**
  - L20 (rank 188):  time,  shipping,  weeks,  W,  days,  hours, /W,  IN,  one,  Wan
  - L24 (rank 7):  shipping,  weeks,  delivery,  days,  the,  ship,  Within,  WN,  time,  one
  - L28 (rank 259):  next,  th,  a,  days,  hours,  week,  one,  ten,  this,  range
  - best L4 (rank 1): full:  within,  whilst,  the,  upon,  of,  amongst,  and,  however,  in,  on | no filter:  within, \n\n,  ``, ...,  ...,  -,  Within,  `, ``,  whilst
- **J++ experts next_all n256**
  - L20 (rank 10):  delivery,  shipping,  customer,  timeframe,  hours,  internal,  days,  package,  specified,  within
  - L24 (rank 195):  days,  shipping,  week, 一周, 两周,  time,  timeframe, 几天,  delivery, 两天
  - L28 (rank 39):  three,  two,  one,  the,  a,  next,  five,  seven,  few,  this
  - best L8 (rank 4): full:  whilst,  customer,  time,  within,  warehouse,  delivery,  deadline,  timeframe,  expiry, 时限 | no filter:  whilst,  time,  customer,  within,  warehouse,  delivery,  deadline,  timeframe,  expiry, 时限

## 18. typo / typo-since (dev)

Prompt: She had not seen him sicne

Accepted: since
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 878):  time,  reunion,  the,  marriage,  a,  friend,  lost,  happy,  family,  sad
  - L24 (rank 1539):  time,  the,  lost,  marriage,  happy,  reunion,  home,  meeting,  married,  sad
  - L28 (rank 1994):  death,  the,  happy,  dog,  meeting,  he,  lost,  marriage,  friend,  dead
  - best L8 (rank 412): full:  dog,  home,  a,  stop,  the,  close,  horse,  stopped,  h,  car | no filter:  dog,  home,  a,  stop,  the,  close,  stopped,  horse,  h,  car
- **A-lens old 98k**
  - L20 (rank 81):  a,  death,  meeting,  goodbye,  reunion,  the,  time,  marriage,  before,  dead
  - L24 (rank 451):  death,  childhood,  running,  goodbye,  departure,  marriage,  separation,  dying,  the,  she
  - L28 (rank 787):  death,  childhood,  marriage,  departure,  wedding,  arrival,  dying,  the,  graduation,  goodbye
  - best L20 (rank 81): full:  a,  death,  meeting,  goodbye,  reunion,  the,  time,  marriage,  before,  dead | no filter:  a,  death,  meeting,  goodbye,  reunion,  the,  time,  before,  marriage,  dead
- **J++ released**
  - L20 (rank 458):  SN,  S,  Sin,  Si,  SC,  Se,  C,  lake,  last,  Sib
  - L24 (rank 346):  SN,  last, Se,  l,  t,  Sin, S,  SC,  he, \S
  - L28 (rank 485):  th,  last,  she,  his,  her,  he,  summer,  t,  then,  childhood
  - best L12 (rank 2): full:  last,  since,  she,  her,  lately,  herself,  year,  after, ’s,  had | no filter:  last,  @,  since,  she,  her, …, @, @s,  lately, last
- **J++ experts next_all n256**
  - L20 (rank 2203):  last,  r,  lake,  SN,  his,  old,  years,  f,  l,  snow
  - L24 (rank 13372):  t,  r,  o,  last,  e,  c,  j,  n, rn,  l
  - L28 (rank 169):  last,  he,  his,  she,  the, \n,  I,  her,  they,  yesterday
  - best L8 (rank 9): full:  whilst,  last,  clock,  lately,  date,  harbour,  after,  chron,  since,  recently | no filter:  whilst,  **, \n, ...,  last,  clock, :,  lately,  date,  —

## 19. typo / typo-already (dev)

Prompt: By noon the tickets were alredy

Accepted: already
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 246):  tickets,  the,  sold,  people,  concert,  schedule,  waiting,  movie,  theater,  start
  - L24 (rank 411):  sold,  tickets,  bought,  sell,  people,  sale,  box,  game,  buy,  movie
  - L28 (rank 745):  sold,  tickets,  bought,  money,  sale,  gone,  sell,  the,  people,  selling
  - best L8 (rank 128): full:  the,  people,  a,  finished,  time,  ready,  tickets,  party,  arrived,  train | no filter:  the,  people,  a,  finished,  time,  ready,  tickets,  party,  arrived,  train
- **A-lens old 98k**
  - L20 (rank 31):  tickets,  sold,  theater,  booked,  cancelled,  concert,  booking,  canceled,  gone,  travel
  - L24 (rank 534):  sold,  ticket,  selling,  concert,  gone,  sell,  theater,  over,  flying,  full
  - L28 (rank 406):  sold,  gone,  selling,  sell,  sales,  exhausted,  finished,  ticket,  concert,  book
  - best L4 (rank 29): full:  arrived,  finished,  exhausted,  lost,  waiting,  scheduled,  arriving,  ready,  available,  lunch | no filter:  arrived,  finished,  exhausted,  lost,  waiting,  scheduled,  arriving,  ready,  available,  lunch
- **J++ released**
  - L20 (rank 2):  ticket,  already,  number,  pre,  car,  start,  on,  sold,  booking,  in
  - L24 (rank 352):  sold,  ticket,  sell,  selling, 票,  sale, 售票, 卖, -ticket, 已售
  - L28 (rank 1029):  sold,  sell,  gone,  selling,  sale,  exhaustion,  tickets,  completely,  bought,  exhausted
  - best L16 (rank 1): full:  Already,  Early,  AL,  Ark,  pre,  Y,  fast,  AR,  AK,  Even | no filter:  Already,  Early,  AL,  already,  Ark,  Y,  pre,  fast,  AR,  AK
- **J++ experts next_all n256**
  - L20 (rank 5):  ticket,  sold,  sales,  pre,  already,  hot,  sell,  full,  on,  booking
  - L24 (rank 69171):  sold,  ticket,  sell, 票,  selling, 售票,  sale, 售出, -ticket, (ticket
  - L28 (rank 358):  sold,  selling,  gone,  sell,  exhausted,  bought,  finished,  booked,  all,  out
  - best L16 (rank 1): full:  already,  fast,  ahead,  pre,  time,  car,  at,  in,  online,  a | no filter:  already,  fast,  ahead,  time,  pre,  at,  car,  in,  online,  a

## 20. typo / typo-against (test)

Prompt: The final vote was nine to two aganst

Accepted: against
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 142):  the,  election,  vote,  voting,  ban,  resolution,  strike,  veto,  abst,  victory
  - L24 (rank 172):  the,  election,  ban,  abortion,  bill,  gay,  draft,  voting,  impeachment,  vote
  - L28 (rank 167):  the,  abortion,  ban,  bill,  election,  a,  strike,  voting,  vote,  gay
  - best L8 (rank 118): full:  voting,  vote,  the,  election,  abst,  majority,  ballot,  victory,  a,  dissent | no filter:  voting,  vote,  the,  votes,  election,  abst,  majority,  ballot,  victory,  a
- **A-lens old 98k**
  - L20 (rank 95):  the,  voting,  vote,  a,  election,  impeachment,  seat,  resolution,  ban,  abortion
  - L24 (rank 353):  abortion,  the,  impeachment,  motion,  resolution,  election,  execution,  legislation,  a,  ballot
  - L28 (rank 343):  abortion,  the,  impeachment,  a,  proposal,  voting,  bill,  budget,  trial,  compromise
  - best L16 (rank 72): full:  voting,  a,  the,  vote,  election,  democracy,  consensus,  government,  majority,  law | no filter:  voting,  a,  the,  vote,  election,  democracy,  consensus,  government,  majority,  law
- **J++ released**
  - L20 (rank 15):  AG,  vote,  Ant,  anti,  AN, ok,  the,  law,  voting,  proposed
  - L24 (rank 58):  AG,  Abst,  bill,  proposal,  AB,  AN,  motion,  Ant,  the,  Ai
  - L28 (rank 4002): t,  proposal,  impeachment,  him,  veto,  bill,  proposed, f,  reform,  repeal
  - best L12 (rank 1): full:  against,  the,  vote,  opposing,  voted,  AG,  all,  voting,  opposition,  on | no filter:  against,  vote,  the,  opposing,  voted, \n\n,  @,  AG,  **,  votes
- **J++ experts next_all n256**
  - L20 (rank 61):  vote,  voting,  proposed,  ballot,  AG,  proposal,  anti,  Council,  protest,  AN
  - L24 (rank 29541):  proposal, 提案, rg,  proposed,  veto,  motion, 议案, aban,  AB,  AG
  - L28 (rank 958):  the, t,  Mr, l,  Bill,  him, y,  a,  keeping, f
  - best L8 (rank 1): full:  against,  vote,  opposing,  amongst,  contra,  voted,  oppose,  favour,  ok,  the | no filter:  against,  vote,  opposing,  ...,  votes, ...,  amongst,  contra,  voted,  oppose

## 21. typo / typo-always (dev)

Prompt: She said she would alwyas

Accepted: always
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 117):  child,  love,  promise,  friend,  a,  dog,  happy,  time,  children,  to
  - L24 (rank 236):  love,  child,  money,  gift,  happy,  friend,  birthday,  she,  her,  promise
  - L28 (rank 247):  love,  child,  lost,  money,  children,  loved,  happy,  friend,  dog,  daughter
  - best L4 (rank 110): full:  she,  her,  artist,  a,  he,  the,  herself,  acting,  dog,  running | no filter:  she,  her,  artist,  a,  he,  the,  herself,  acting,  dog,  running
- **A-lens old 98k**
  - L20 (rank 4):  loved,  love,  never,  always,  promise,  remember,  stay,  friendship,  agree,  marriage
  - L24 (rank 10):  love,  loved,  marriage,  remember,  stay,  help,  being,  happy,  marry,  agree
  - L28 (rank 21):  love,  remember,  loved,  family,  stay,  be,  marriage,  memory,  help,  loyalty
  - best L20 (rank 4): full:  loved,  love,  never,  always,  promise,  remember,  stay,  friendship,  agree,  marriage | no filter:  loved,  love,  never,  always,  promise,  remember,  stay,  friendship,  agree,  marriage
- **J++ released**
  - L20 (rank 1):  Always,  Forever,  ever,  love,  support,  Never,  mother,  girl,  life,  heart
  - L24 (rank 1):  Always,  support,  be,  ever,  remember,  love,  help,  Al,  forever,  follow
  - L28 (rank 62):  be,  remember,  remembering,  loving,  love,  memories, 记住,  loyalty, 记得,  helping
  - best L24 (rank 1): full:  Always,  support,  be,  ever,  remember,  love,  help,  Al,  forever,  follow | no filter:  Always,  always,  support, @,  ALWAYS,  be, Always,  ever,  remember,  love
- **J++ experts next_all n256**
  - L20 (rank 28):  forever,  support,  never,  her,  ever,  be,  love,  future,  loyal,  perpet
  - L24 (rank 9338):  support, 记得, upport,  be, 支持,  remember, 的支持,  love, keep, loy
  - L28 (rank 43):  remember,  love,  be,  remembered,  keep,  loved,  stay,  have,  remain,  support
  - best L4 (rank 1): full:  always, (always,  forever,  never,  a,  ever,  remember,  in,  stupid,  except | no filter:  always, (always,  forever,  never,  $\, \n,  ALWAYS,  a,  ever,  remember

## 22. association / noir (test)

Prompt: The neon bled through the blinds in stripes across the desk, and the dame in the doorway had a problem and a cigarette and no intention of telling him which was which.

Accepted: noir
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 1159):  cigarette,  cat,  a,  money,  ghost,  work,  coffee,  gun,  trouble,  phone
  - L24 (rank 817):  cigarette,  money,  smoking,  coffee,  trouble,  ghost,  drunk,  dead,  cat,  stranger
  - L28 (rank 1603):  cigarette,  smoking,  trouble,  coffee,  stranger,  police,  a,  drunk,  money,  dog
  - best L24 (rank 817): full:  cigarette,  money,  smoking,  coffee,  trouble,  ghost,  drunk,  dead,  cat,  stranger | no filter:  cigarette,  cigarettes,  money,  smoking,  coffee,  trouble,  ghost,  drunk,  dead,  stranger
- **A-lens old 98k**
  - L20 (rank 342):  trouble,  money,  gun,  work,  smoking,  cigarette,  waiting,  detective,  coffee,  police
  - L24 (rank 138):  cigarette,  smoking,  gambling,  trouble,  police,  coffee,  tobacco,  prostitution,  poker,  detective
  - L28 (rank 406):  cigarette,  smoking,  trouble,  detective,  coffee,  crime,  police,  office,  mystery,  problem
  - best L24 (rank 138): full:  cigarette,  smoking,  gambling,  trouble,  police,  coffee,  tobacco,  prostitution,  poker,  detective | no filter:  cigarette,  smoking,  cigarettes,  gambling,  trouble,  police,  coffee,  tobacco,  prostitution,  poker
- **J++ released**
  - L20 (rank 387):  black,  smoke,  call,  old,  she,  Val,  look,  coffee,  door,  called
  - L24 (rank 273):  Little,  Val,  Ark,  AT,  Valk,  Gunn,  Eyes,  Atlas,  he,  she
  - L28 (rank 2703):  her,  Smoke,  She,  Dillon,  GM,  Tattoo,  cops,  Tatto,  Sergeant,  Tommy
  - best L8 (rank 9): full:  whiskey,  cigarette,  bartender,  cigaret,  cigar, 香烟, 酒吧, 柜台,  noir,  whisky | no filter:  whiskey,  cigarette,  bartender,  cigaret,  cigar, 香烟, 酒吧, 柜台,  cigarettes,  noir
- **J++ experts next_all n256**
  - L20 (rank 205):  The,  You,  She,  her,  An,  old,  coffee,  A,  No,  Mr
  - L24 (rank 4):  detective,  men, 黑色,  noir, Detect, mars, marshal, endet, 烟,  protocol
  - L28 (rank 706):  She,  He,  His,  Her,  The,  But,  That,  It,  Which,  When
  - best L24 (rank 4): full:  detective,  men, 黑色,  noir, Detect, mars, marshal, endet, 烟,  protocol | no filter:  detective,  ",  men, 黑色,  noir, /", Detect, mars, marshal,  '

## 23. typo / typo-because (test)

Prompt: He said he was going to be late becuase

Accepted: because
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 113):  he,  the,  work,  traffic,  rain,  car,  late,  driving,  delay,  trip
  - L24 (rank 162):  traffic,  car,  driving,  he,  accident,  stopped,  work,  road,  train,  stuck
  - L28 (rank 166):  traffic,  car,  accident,  he,  driving,  stopped,  bus,  stop,  trip,  the
  - best L16 (rank 74): full:  car,  he,  it,  the,  accident,  driving,  a,  was,  traffic,  running | no filter:  car,  he,  it,  the,  accident,  driving,  a,  was,  traffic,  running
- **A-lens old 98k**
  - L20 (rank 43):  driving,  being,  getting,  rain,  he,  it,  weather,  going,  a,  schedule
  - L24 (rank 67):  traffic,  he,  car,  commute,  road,  driving,  transportation,  train,  being,  getting
  - L28 (rank 63):  traffic,  he,  car,  driving,  a,  road,  transportation,  accident,  train,  his
  - best L16 (rank 27): full:  driving,  he,  car,  road,  getting,  it,  running,  accident,  traffic,  going | no filter:  driving,  he,  car,  road,  getting,  it,  running,  traffic,  accident,  going
- **J++ released**
  - L20 (rank 186):  road,  of,  car,  Pike,  rain,  driver,  Highway,  traffic,  weather,  there
  - L24 (rank 204):  traffic, 交通, 的交通,  road, 堵车,  of,  bus,  highway,  car,  he
  - L28 (rank 186):  traffic,  of,  bus,  he,  his,  car, 的交通,  train,  buses,  road
  - best L4 (rank 1): full:  because,  why,  porque,  stuff,  someone,  stupid,  weird,  cuz,  everyone, 是因为 | no filter: --,  ``,  --, ---, ``,  @,  ---,  ..., \n\n,  #
- **J++ experts next_all n256**
  - L20 (rank 792):  weather,  car,  rain,  driver,  there,  road,  traffic,  of,  driving,  cold
  - L24 (rank 22549):  traffic, 交通, 的交通, 堵车,  교통,  road, 交通事故,  Verkehr,  trafik,  traf
  - L28 (rank 102):  his,  he,  traffic,  of,  the,  there,  it,  a,  bus,  I
  - best L8 (rank 6): full:  somebody,  excuse,  afterwards,  horrible,  automobile,  because,  engine,  everybody, 堵车,  unnecessarily | no filter:  somebody,  excuse,  afterwards,  automobile,  horrible, :,  ",  because,  engine,  —

## 24. typo / typo-another (dev)

Prompt: She reached into the bag and pulled out anther

Accepted: another
Model's own top-5 next: n/a

- **A-lens trained**
  - L20 (rank 383):  fruit,  candy,  flower,  a,  dog,  bird,  plant,  gift,  surprise,  toy
  - L24 (rank 744):  fruit,  candy,  butterfly,  seed,  flower,  surprise,  a,  gift,  honey,  apple
  - L28 (rank 1291):  candy,  fruit,  gift,  snake,  water,  seed,  apple,  flower,  poison,  surprise
  - best L20 (rank 383): full:  fruit,  candy,  flower,  a,  dog,  bird,  plant,  gift,  surprise,  toy | no filter:  fruit,  candy,  flower,  a,  dog,  plant,  bird,  gift,  surprise,  seed
- **A-lens old 98k**
  - L20 (rank 223):  gardening,  a,  climbing,  gift,  surprise,  garden,  box,  dog,  fishing,  candy
  - L24 (rank 294):  flower,  climbing,  a,  egg,  gift,  rock,  gardening,  surprise,  butterfly,  apple
  - L28 (rank 947):  flower,  apple,  fruit,  gift,  item,  water,  climbing,  seed,  a,  surprise
  - best L20 (rank 223): full:  gardening,  a,  climbing,  gift,  surprise,  garden,  box,  dog,  fishing,  candy | no filter:  gardening,  climbing,  a,  gift,  surprise,  garden,  box,  dog,  fishing,  flowers
- **J++ released**
  - L20 (rank 32):  yellow,  AN,  Anth,  of,  ph, oth,  TH, 's,  orange,  egg
  - L24 (rank 48):  AN,  Anth, /an, -An, Th, (an,  Ank,  anomaly,  Anthem, Ant
  - L28 (rank 1755):  flower,  fruit,  apple,  grapes,  rose,  dried,  strawberries,  orange,  red,  banana
  - best L12 (rank 7): full: er,  pollen,  orch, leaf,  and, 's,  another,  specimen, â, ate | no filter: ...,  ..., er,  pollen,  \n,  [...],  \n\n, ,,  orch, ..."
- **J++ experts next_all n256**
  - L20 (rank 22):  yellow,  ph,  AN,  fruit,  seed,  basket,  anth,  therm,  branch,  her
  - L24 (rank 217):  AN,  anth, (an,  anchor, /an, 锚, (anchor,  ph,  c, 罐
  - L28 (rank 95):  piece,  apple,  flower,  orange,  fruit,  item, a,  seed,  dried,  yellow
  - best L16 (rank 4): full:  pollen,  plant,  orch,  another,  poll,  flower,  species,  brother,  an,  of | no filter:  pollen,  plant,  orch,  another,  poll,  flower,  species, ,,  brother,  an

