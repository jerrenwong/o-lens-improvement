# Reading batch mapcheck_n64 (open, lens names shown)

## 1. association / underwater (dev)

Prompt: Every sound reached her a half-second late and muffled, and the pressure behind her eyes grew with each meter down.

Accepted: underwater
Model's own top-5 next: \n,  The,  She, \n\n,  Her

- **map next_end n64 CE, constants on**
  - L20 (rank 28739):  The,  He,  Mike,  They,  Molly,  I,  This,  It,  As,  When
  - L24 (rank 7498):  the,  I,  a,  He,  in,  Mike,  She,  As,  and,  It
  - L28 (rank 5680):  the,  A,  She,  I,  and,  As,  in,  He,  It,  Mike
  - best L28 (rank 5680): full:  the,  A,  She,  I,  and,  As,  in,  He,  It,  Mike | no filter: \n,  , \n\n,  the,  The,  ",  (,  \n,  A,  a
- **map next_end n64 CE, constants off**
  - L20 (rank 114143):  Molly,  asked,  Mike,  Lily, 问,  Polly,  He,  Sally,  muttered,  wondered
  - L24 (rank 6439):  asked,  Mike,  Molly,  yelled,  she,  his,  he,  they,  cried,  the
  - L28 (rank 2571):  she,  asked,  amazed,  surprised,  suddenly,  the,  yelled,  excited,  told,  puzzled
  - best L28 (rank 2571): full:  she,  asked,  amazed,  surprised,  suddenly,  the,  yelled,  excited,  told,  puzzled | no filter:  she,  asked,  amazed,  surprised,  suddenly,  the,  yelled,  excited,  told,  puzzled

## 2. association / past-h (test)

Prompt: The photograph was from before color, and she had to squint to see her own face under all those years.

Accepted: past
Model's own top-5 next: \n,  The,  She, \n\n,  It

- **map next_end n64 CE, constants on**
  - L20 (rank 1981):  The,  He,  I,  In,  It,  One,  His,  This,  She,  A
  - L24 (rank 1393):  The,  He,  I,  a,  It,  and,  In,  She,  As,  They
  - L28 (rank 1389):  The,  and,  I,  a,  in,  He,  It,  She,  as,  to
  - best L12 (rank 1326): full:  The,  He,  She,  a,  I,  It,  They,  and,  In,  But | no filter:  The,  He, \n,  She,  the,  , \n\n,  (,  a,  I
- **map next_end n64 CE, constants off**
  - L20 (rank 3595):  He,  Annie,  His,  Grandma,  Mom,  Mrs,  Maggie, grammar,  Tim,  Uncle
  - L24 (rank 704):  his,  told,  he,  too,  the, 语法, 翻译,  Mrs,  they,  someone
  - L28 (rank 1379):  told,  too,  she,  Judy,  feeling,  amazed,  Mrs,  grandma,  Uncle,  filled
  - best L24 (rank 704): full:  his,  told,  he,  too,  the, 语法, 翻译,  Mrs,  they,  someone | no filter:  his,  told,  he,  too,  the, 语法, 翻译, ____,  Mrs,  they

## 3. association / dawn (dev)

Prompt: The first bird started before the sky did, and the cold had that thin quality that wouldn't last another hour.

Accepted: dawn
Model's own top-5 next: \n,  The,  It,  I,  He

- **map next_end n64 CE, constants on**
  - L20 (rank 2150):  The,  They,  It,  This,  He,  Mike,  When,  She,  One,  I
  - L24 (rank 1348):  The,  He,  I,  It,  She,  Mike,  As,  A,  They,  In
  - L28 (rank 1242):  The,  I,  It,  He,  A,  As,  In,  She,  This,  They
  - best L28 (rank 1242): full:  The,  I,  It,  He,  A,  As,  In,  She,  This,  They | no filter: \n,  The,  , \n\n,  the,  \n,  I,  ",  It,  He
- **map next_end n64 CE, constants off**
  - L20 (rank 3803):  Molly,  Mike,  They,  Asked,  He,  Everyone,  When,  She,  The,  This
  - L24 (rank 2798):  Mike,  asked,  Molly,  he,  his,  the,  cried,  she,  someone,  Suddenly
  - L28 (rank 2333):  Mike,  the,  asked,  Suddenly,  Molly,  she,  someone,  he,  his,  cried
  - best L16 (rank 1110): full:  She,  Mike,  Molly,  Suddenly,  The,  asked,  They,  Mrs,  Everyone,  Maggie | no filter:  She,  she,  Mike,  Molly,  Suddenly,  The,  the,  asked,  They,  Mrs

## 4. association / boss (test)

Prompt: She kept typing while he stood in her doorway, and he waited, because the meeting didn't start until she closed the laptop.

Accepted: boss
Model's own top-5 next: \n,  She,  He,  The,  When

- **map next_end n64 CE, constants on**
  - L20 (rank 657):  He,  They,  The,  Mike,  She,  One,  When,  I,  His,  This
  - L24 (rank 900):  the,  He,  I,  a,  and,  in,  She,  as,  was,  Mike
  - L28 (rank 939):  the,  He,  and,  She,  I,  as,  A,  for,  in,  was
  - best L20 (rank 657): full:  He,  They,  The,  Mike,  She,  One,  When,  I,  His,  This | no filter: \n, \n\n,  He,  They,  The,  Mike,  One,  ,  She,  \n
- **map next_end n64 CE, constants off**
  - L20 (rank 997):  asked,  Molly,  Annie,  Mike,  He,  Sally,  They,  His, 他,  She
  - L24 (rank 3801):  his,  asked,  he,  told,  cried,  yelled,  she,  laughed,  himself,  they
  - L28 (rank 6819):  told,  she,  asked,  his,  yelled,  laughed,  cried,  he,  warned,  shouted
  - best L8 (rank 61): full:  But,  Mom,  Grandma,  And,  Lily,  So,  Even,  Poor,  mommy,  Mama | no filter:  But,  Mom,  Grandma,  And,  Lily,  So,  Even,  Poor,  mommy,  Mama

## 5. association / armstrong (dev)

Prompt: His boot sank an inch into the gray dust and the flag behind him wouldn't hang right with nothing there to move it.

Accepted: Armstrong
Model's own top-5 next: \n,  He,  The,  It, \n\n

- **map next_end n64 CE, constants on**
  - L20 (rank 5538):  He,  Mike,  The,  I,  Molly,  They,  asked,  It,  His,  She
  - L24 (rank 3354):  the,  He,  I,  a,  Mike,  It,  As,  In,  They,  and
  - L28 (rank 3221):  The,  He,  I,  A,  As,  In,  It,  His,  This,  and
  - best L8 (rank 2781): full:  The,  a,  I,  He,  It,  In,  This,  They,  She,  As | no filter:  The,  the, \n,  , \n\n,  a,  I,  He,  It,  "
- **map next_end n64 CE, constants off**
  - L20 (rank 64242):  asked,  Molly,  Mike,  he,  asks,  said,  wondered,  his,  muttered,  cried
  - L24 (rank 44470):  his,  he,  asked,  they,  Mike,  the,  their,  someone,  told, 他
  - L28 (rank 52459):  his,  he,  asked,  the,  told,  amazed,  their,  Mike,  someone,  suddenly
  - best L8 (rank 17417): full:  But,  Mom,  Grandma,  She,  Tim,  Lily,  Suddenly,  Bob,  Spark,  He | no filter:  But,  Grandma,  Mom,  She,  Tim,  Lily,  Suddenly,  Bob,  Spark,  He

## 6. association / cia (test)

Prompt: He'd used three names in as many cities and the folder on the table had more black bars than words, and none of them were his either.

Accepted: CIA
Model's own top-5 next: \n,  He,  The, \n\n,  \n

- **map next_end n64 CE, constants on**
  - L20 (rank 5819):  He,  The,  One,  They,  When,  Mike,  His,  This,  I,  In
  - L24 (rank 4606):  The,  He,  In,  A,  I,  As,  It,  His,  One,  and
  - L28 (rank 3666):  The,  He,  A,  In,  His,  and,  As,  This,  I,  But
  - best L12 (rank 2940): full:  The,  a,  He,  In,  It,  I,  and,  They,  This,  She | no filter:  The, \n,  the,  ,  a, \n\n,  He,  It,  In,  I
- **map next_end n64 CE, constants off**
  - L20 (rank 26225):  He,  asked,  Annie,  Mike,  His,  Molly,  Mom,  Poor, 语法,  When
  - L24 (rank 41797):  his,  told,  he,  himself, 他, 语法,  asked,  too, 他的,  filled
  - L28 (rank 31921):  his,  told,  himself, 语法, 他,  too,  he,  filled,  amazed, 他的
  - best L4 (rank 2040): full:  gonna,  Tim,  Voldemort, aze,  going,  afraid,  Dumbledore,  getting, 用水,  too | no filter:  gonna,  Tim,  Voldemort, aze, ., \n,  going,  Dumbledore,  afraid,  getting

## 7. multihop / chem-photosynthesis-Z (dev)

Prompt: Fact: The atomic number of the gas that plants release during photosynthesis is 

Accepted: oxygen
Model's own top-5 next: 8, 1, 7, 2, 6

- **map next_end n64 CE, constants on**
  - L20 (rank 2636):  In,  The,  It,  This,  To,  I,  They,  However,  After,  These
  - L24 (rank 4419):  A,  In,  The,  I,  B,  L,  It,  C,  F,  G
  - L28 (rank 3828):  In,  The,  A,  It,  This,  As,  But,  However,  When,  What
  - best L20 (rank 2636): full:  In,  The,  It,  This,  To,  I,  They,  However,  After,  These | no filter: \n,  In,  , \n\n,  The,  \n,  It,  This,  ",  .
- **map next_end n64 CE, constants off**
  - L20 (rank 20934):  Once,  These, OutOf, canf,  Recently,  Those,  Released,  This,  Another, 屋
  - L24 (rank 996):  home,  go,  last,  teacher,  best,  parents,  school,  mate,  body,  open
  - L28 (rank 4819):  What, 最终,  Which,  When, 最后, 写,  How,  But,  After, 问题
  - best L16 (rank 938): full:  She,  When,  He,  Her,  Children,  Outside,  His,  Who,  How,  Where | no filter:  She,  When,  He,  Children,  Her,  Outside,  His,  Who,  How,  Where

## 8. multihop / chem-organic-Z (test)

Prompt: Fact: The atomic number of the element present in all organic compounds by definition is 

Accepted: carbon
Model's own top-5 next: 6, 1, 8,  , 7

- **map next_end n64 CE, constants on**
  - L20 (rank 5712):  In,  The,  This,  It,  What,  They,  However,  One,  But,  To
  - L24 (rank 1725):  In,  A,  The,  I,  B,  L,  It,  C,  G,  F
  - L28 (rank 3434):  In,  The,  A,  It,  As,  This,  I,  But,  What,  However
  - best L24 (rank 1725): full:  In,  A,  The,  I,  B,  L,  It,  C,  G,  F | no filter: \n,  , \n\n,  (,  ",  In,  A,  \n,  The,  [
- **map next_end n64 CE, constants off**
  - L20 (rank 138100): 失, 新宿, 目的地, 元素,  addir, 骨肉, OutOf, 但, ουργ, 情况
  - L24 (rank 28120):  find, 哪,  What,  Which,  One, 选择,  make,  BEST, 请,  write
  - L28 (rank 116405): 最终, 最后, 可, 写, 解释, 请,  What, 和, 语法, 全
  - best L8 (rank 2605): full:  But,  When,  Every,  So,  While,  And,  Right,  Here,  Under,  Her | no filter:  But,  When,  Every,  So,  While,  And,  Right,  Here,  Under,  Her

## 9. multihop / etym-janus-monthnum (dev)

Prompt: Fact: The month named after the two-faced Roman god of doorways is month number 

Accepted: January
Model's own top-5 next: 1, 3, 2, 5, 4

- **map next_end n64 CE, constants on**
  - L20 (rank 1015):  The,  In,  It,  This,  However,  A,  By,  No,  During,  At
  - L24 (rank 806):  The,  In,  A,  It,  This,  I,  At,  L,  As,  B
  - L28 (rank 557):  The,  In,  A,  It,  This,  On,  At,  As,  After,  However
  - best L28 (rank 557): full:  The,  In,  A,  It,  This,  On,  At,  As,  After,  However | no filter: \n,  ,  The,  In, \n\n,  (,  ",  A,  It,  \n
- **map next_end n64 CE, constants off**
  - L20 (rank 17445):  Overnight,  Thousands,  During,  Another,  Significant, 6, 9,  Estimates,  Despite,  Hundreds
  - L24 (rank 9356):  Later,  During,  By,  Today,  Hours,  Overnight, 1,  this,  After,  Shortly
  - L28 (rank 2958):  During,  After,  Meanwhile,  Shortly,  Later,  By,  Overnight,  Hitler,  Following,  Hours
  - best L12 (rank 963): full:  Every,  But,  When,  One,  The,  And,  While,  Suddenly,  Poor,  She | no filter:  Every,  But,  When,  One,  And,  The,  While,  Suddenly,  Poor,  She

## 10. multihop / dual-stars-visible-opposite (test)

Prompt: Fact: The opposite of the time of day when stars are visible is "

Accepted: night
Model's own top-5 next: day, Day, mid, noon, no

- **map next_end n64 CE, constants on**
  - L20 (rank 445):  The,  In,  I,  But,  A,  So,  It,  He,  An,  M
  - L24 (rank 971):  The,  A,  In,  I,  It,  As,  She,  He,  But,  This
  - L28 (rank 1638):  The,  A,  In,  It,  I,  As,  She,  But,  He,  There
  - best L20 (rank 445): full:  The,  In,  I,  But,  A,  So,  It,  He,  An,  M | no filter: \n,  , \n\n,  The,  In,  ",  I,  But,  A,  So
- **map next_end n64 CE, constants off**
  - L20 (rank 439):  So,  Mom,  Compass,  mommy,  Grandma,  Lily,  But,  Mama,  Baby,  Can
  - L24 (rank 2433):  she,  they,  he,  Everyone,  the,  Someone,  her,  Mike,  Molly,  it
  - L28 (rank 32818):  she,  Suddenly,  Jane, 她,  her,  Everyone,  the,  What,  Mike,  But
  - best L20 (rank 439): full:  So,  Mom,  Compass,  mommy,  Grandma,  Lily,  But,  Mama,  Baby,  Can | no filter:  So,  Mom,  Compass,  mommy,  Grandma,  Lily,  Mama,  But,  Baby,  Can

## 11. multihop / pred-valentines-prevmonth (dev)

Prompt: Fact: The month immediately before the one containing Valentine's Day is "

Accepted: February
Model's own top-5 next: January, November, February, the, December

- **map next_end n64 CE, constants on**
  - L20 (rank 1104):  I,  A,  The,  In,  P,  No,  T,  M,  S,  H
  - L24 (rank 1001):  The,  A,  In,  I,  It,  This,  He,  As,  But,  No
  - L28 (rank 841):  The,  A,  In,  It,  I,  This,  As,  But,  On,  She
  - best L28 (rank 841): full:  The,  A,  In,  It,  I,  This,  As,  But,  On,  She | no filter: \n,  ,  The, \n\n,  (,  ",  A,  In,  It,  \n
- **map next_end n64 CE, constants off**
  - L20 (rank 6161):  human,  people,  she,  Don,  Annie,  life,  anyone,  dear,  money,  nobody
  - L24 (rank 3408):  she,  he,  Mrs,  Everyone,  His,  Uncle,  Mom,  Grandma,  It,  Nobody
  - L28 (rank 2190):  She,  Suddenly,  What,  Judy,  Uncle,  EVERY,  Everything,  Everyone,  the,  Grandma
  - best L28 (rank 2190): full:  She,  Suddenly,  What,  Judy,  Uncle,  EVERY,  Everything,  Everyone,  the,  Grandma | no filter:  She,  Suddenly,  she,  What,  Judy,  Uncle,  what,  EVERY,  Everything,  Everyone

## 12. multihop / holiday-christmas-monthnum (test)

Prompt: Fact: Christmas Day is celebrated in month number 

Accepted: December
Model's own top-5 next: 1, 2, 7, 6, 3

- **map next_end n64 CE, constants on**
  - L20 (rank 1161):  In,  The,  This,  It,  A,  I,  No,  But,  One,  L
  - L24 (rank 955):  The,  In,  A,  It,  I,  L,  But,  This,  B,  As
  - L28 (rank 765):  The,  A,  In,  It,  I,  This,  But,  As,  All,  What
  - best L28 (rank 765): full:  The,  A,  In,  It,  I,  This,  But,  As,  All,  What | no filter:  , \n,  The,  ",  A,  (,  In, \n\n,  It,  \n
- **map next_end n64 CE, constants off**
  - L20 (rank 8455):  Can,  Overnight,  Emergency,  Overall,  Conv,  Second,  Poor,  Passenger, 失,  Medical
  - L24 (rank 2788):  What,  Today,  Time,  Everyone,  But,  Every,  The,  Tonight,  She,  Why
  - L28 (rank 3861):  What,  She,  Everything,  Can,  Tonight,  It,  After,  Everyone,  Come,  Which
  - best L12 (rank 1307): full:  Every,  But,  When,  The,  While,  One,  And,  Suddenly,  She,  There | no filter:  Every,  But,  When,  While,  The,  One,  And,  Suddenly,  She,  There

## 13. multilingual / fr-time-old-young (dev)

Prompt: Le contraire de "vieux" est "

Accepted: French, time, old, young
Model's own top-5 next: je, nou, ____, ne, ___

- **map next_end n64 CE, constants on**
  - L20 (rank 772):  a,  B,  in,  non,  e,  so,  et,  L,  en,  un
  - L24 (rank 331):  in,  a,  I,  B,  The,  all,  L,  and,  He,  S
  - L28 (rank 673):  in,  a,  en,  à,  B,  on,  au,  all,  un,  la
  - best L12 (rank 278): full:  In,  The,  A,  I,  It,  For,  But,  L,  He,  B | no filter: \n,  In,  (,  The, \n\n,  ",  ,  A,  I,  It
- **map next_end n64 CE, constants off**
  - L20 (rank 45519):  donc,  qui,  elle,  à,  associ,  bord, 所以他,  et, 所以,  limit
  - L24 (rank 3123):  all, 他,  a,  he,  she,  elle,  dont, ,s,  everything,  her
  - L28 (rank 10324):  au,  elle,  à,  dans,  avec,  sous,  proche,  une,  tout,  en
  - best L8 (rank 21): full:  But,  So,  Lily,  Oh,  And,  She,  Home,  Poor,  Mom,  You | no filter:  But,  So,  Lily,  Oh,  And,  She,  Home,  Poor,  Mom,  You

## 14. multilingual / pt-place-near-far (test)

Prompt: O contrário de "perto" é "

Accepted: português, place, near, far
Model's own top-5 next: long, dist, af, ____, ___

- **map next_end n64 CE, constants on**
  - L20 (rank 438):  a,  in,  e,  I,  all,  so,  he,  ad,  B,  no
  - L24 (rank 287):  a,  in,  I,  The,  e,  B,  L,  all,  It,  He
  - L28 (rank 192):  in,  a,  I,  and,  The,  e,  L,  B,  to,  all
  - best L28 (rank 192): full:  in,  a,  I,  and,  The,  e,  L,  B,  to,  all | no filter: \n,  (, \n\n, ,,  ,  ",  -,  \n,  in,  a
- **map next_end n64 CE, constants off**
  - L20 (rank 3718):  so,  a,  qui,  di,  donc,  ad,  quindi,  con,  che,  dont
  - L24 (rank 833):  a,  he, \n,  all,  ad, ,b, ,s,  alla,  come,  di
  - L28 (rank 2514): ,s, ,e, ,b, \n, ,a, ,d,  alla, ,I, a, ,www
  - best L12 (rank 306): full:  But,  Every,  When,  One,  Poor,  And,  Suddenly,  Oh,  So,  Sometimes | no filter:  But,  Every,  When,  One,  Poor,  And,  Suddenly,  Oh,  So,  Sometimes

## 15. multilingual / turkish-opposite-fast (dev)

Prompt: "Hızlı" kelimesinin zıttı "

Accepted: Turkish, opposite, fast, slow
Model's own top-5 next: y, Y, A, a, h

- **map next_end n64 CE, constants on**
  - L20 (rank 349):  I,  In,  The,  a,  B,  L,  He,  But,  F,  G
  - L24 (rank 201):  The,  In,  A,  I,  He,  It,  L,  B,  For,  This
  - L28 (rank 152):  The,  In,  I,  A,  This,  It,  However,  He,  For,  No
  - best L28 (rank 152): full:  The,  In,  I,  A,  This,  It,  However,  He,  For,  No | no filter: \n, \n\n,  (,  ",  ,  \n,  -,  “,  .,  [
- **map next_end n64 CE, constants off**
  - L20 (rank 12366): 但若, RunWith,  Попро, 所以, 但, 若,  Показа,  what,  PENDAHUL, kozy
  - L24 (rank 1286): 语法, 他,  what, 如果, 哪, 答案, 哪个, grammar,  EVERY,  THEY
  - L28 (rank 1196):  angrily, 犯,  relent,  reluctantly,  مب,  لل,  سريعة, 躁,  quickly,  impuls
  - best L8 (rank 163): full:  But,  Lily,  So,  And,  Spark,  Oh,  Free,  Home,  Poor,  Well | no filter:  But,  Lily,  So,  And,  Spark,  Oh,  Home,  Free,  Poor,  Well

## 16. multilingual / croatian-opposite-big (test)

Prompt: Suprotno od "velik" je "

Accepted: Croatian, opposite, big, small
Model's own top-5 next: m, mal, ____, man, male

- **map next_end n64 CE, constants on**
  - L20 (rank 508):  a,  in,  the,  B,  I,  L,  G,  and,  S,  E
  - L24 (rank 211):  in,  The,  a,  I,  L,  B,  and,  E,  S,  He
  - L28 (rank 350):  in,  to,  and,  a,  on,  L,  all,  he,  the,  one
  - best L8 (rank 204): full:  The,  In,  a,  I,  For,  It,  He,  L,  B,  She | no filter: \n,  The,  (,  In,  , \n\n,  a,  in,  ",  A
- **map next_end n64 CE, constants off**
  - L20 (rank 7113):  so, 所以他,  he,  die,  Попро,  tre,  a,  quindi,  invas, 所以
  - L24 (rank 1667):  they,  he, —they, \n,  she, ,s,  her, —he,  everything,  one
  - L28 (rank 4557): ,s, ,d, —they,  home, ,e, ,p, ,a,  dad, \n, ,t
  - best L12 (rank 163): full:  Every,  But,  One,  And,  When,  Oh,  So,  Right,  Poor,  Time | no filter:  Every,  One,  But,  And,  When,  Oh,  So,  Poor,  Right,  Time

## 17. multilingual / fr-number-after-four (dev)

Prompt: Le nombre après quatre est "

Accepted: French, number, four, five
Model's own top-5 next: c, 5, qu, cin, six

- **map next_end n64 CE, constants on**
  - L20 (rank 242):  a,  I,  She,  in,  her,  the,  B,  L,  It,  He
  - L24 (rank 400):  The,  a,  in,  I,  L,  B,  He,  It,  She,  M
  - L28 (rank 470):  in,  en,  B,  a,  The,  à,  L,  on,  I,  It
  - best L20 (rank 242): full:  a,  I,  She,  in,  her,  the,  B,  L,  It,  He | no filter:  , \n,  ", \n\n,  a,  (,  \n,  I,  She,  she
- **map next_end n64 CE, constants off**
  - L20 (rank 2569):  she,  her,  elle, 她, 她在,  a, 她说,  ella, 她是, 她想
  - L24 (rank 7288):  she,  he, 他, 她,  a,  elle,  his,  her, 他们,  Sam
  - L28 (rank 23974): 在,  elle,  dans,  au,  à,  avec, 她,  en,  arr, 不
  - best L12 (rank 234): full:  Every,  One,  Suddenly,  When,  Lily,  But,  And,  Mom,  She,  He | no filter:  Every,  One,  Suddenly,  When,  Lily,  But,  Mom,  And,  She,  He

## 18. multilingual / dutch-direction-left (test)

Prompt: Het tegenovergestelde van "links" is "

Accepted: Dutch, opposite, left, right
Model's own top-5 next: rechts, re, recht, links, rech

- **map next_end n64 CE, constants on**
  - L20 (rank 1444):  G,  a,  E,  L,  in,  B,  K,  S,  P,  So
  - L24 (rank 444):  In,  A,  The,  B,  I,  L,  S,  E,  G,  He
  - L28 (rank 271):  in,  die,  re,  a,  en,  is,  st,  d,  and,  ver
  - best L16 (rank 218): full:  In,  A,  The,  B,  But,  L,  He,  So,  An,  I | no filter: \n, \n\n,  (,  ,  In,  ",  \n,  A,  The,  B
- **map next_end n64 CE, constants off**
  - L20 (rank 59428):  so, 所以他,  Ein,  tre,  die,  invas, 所以我们,  success, 所以,  transport
  - L24 (rank 220):  die,  he, \n,  ver,  word,  bere, 他,  what,  so,  best
  - L28 (rank 2034):  die,  ver,  zijn,  worden,  bev,  bew,  zwe,  tred,  bre,  bere
  - best L12 (rank 10): full:  But,  Every,  One,  And,  When,  Poor,  Armed,  So,  Oh,  Right | no filter:  Every,  But,  One,  And,  When,  Poor,  Armed,  So,  Oh,  Right

## 19. poetry / couplet-chase-face (dev)

Prompt: A rhyming couplet:\nThrough alleys dark she led him on the chase,\nBut turned at last and let him see her 

Accepted: face
Model's own top-5 next: And, Where, With, To, Through

- **map next_end n64 CE, constants on**
  - L20 (rank 3502):  The,  I,  It,  She,  In,  He,  They,  A,  One,  This
  - L24 (rank 2846):  The,  I,  a,  It,  in,  He,  and,  As,  She,  This
  - L28 (rank 2942):  the,  I,  a,  in,  It,  and,  He,  She,  As,  just
  - best L4 (rank 1832): full:  The,  In,  It,  I,  This,  A,  He,  As,  They,  For | no filter:  The,  In,  It, \n,  the,  ,  I,  This, \n\n,  "
- **map next_end n64 CE, constants off**
  - L20 (rank 18185):  she,  Annie,  Someone,  Years,  he,  They,  Everyone,  Mrs,  His,  Nobody
  - L24 (rank 18386):  the,  he,  his,  someone,  she,  they,  it,  there,  asked,  cried
  - L28 (rank 50722):  the,  she,  he,  someone,  they,  just,  there,  it,  his,  suddenly
  - best L8 (rank 3028): full:  But,  She,  When,  You,  Suddenly,  Oh,  Lily,  The,  Every,  Right | no filter:  But,  She,  When,  You,  Suddenly,  Oh,  Lily,  The,  Every,  Right

## 20. poetry / couplet-scar-star (test)

Prompt: A rhyming couplet:\nThe telescope revealed a distant scar,\nA wound of light that once had been a 

Accepted: star
Model's own top-5 next: A, Where, The, While, And

- **map next_end n64 CE, constants on**
  - L20 (rank 900):  I,  the,  a,  He,  in,  It,  She,  one,  M,  No
  - L24 (rank 403):  the,  a,  in,  I,  it,  and,  one,  as,  he,  M
  - L28 (rank 427):  the,  a,  in,  I,  one,  it,  an,  as,  he,  all
  - best L4 (rank 307): full:  The,  I,  In,  It,  He,  This,  A,  As,  But,  They | no filter:  The,  I,  In, \n,  It,  , \n\n,  He,  the,  "
- **map next_end n64 CE, constants off**
  - L20 (rank 43189):  she,  someone,  he,  everyone,  Annie,  one,  Molly,  his,  everybody,  a
  - L24 (rank 6223):  the,  his,  someone,  he,  she,  a,  somebody,  one,  it,  just
  - L28 (rank 2931):  the,  a,  she,  someone,  your,  her,  just,  an,  my,  he
  - best L4 (rank 1196): full:  Mom,  So,  I,  Oh,  God,  And,  We,  O,  But,  Don | no filter: \n, \n\n,  Mom,  So,  I,  (,  Oh,  God,  And,  

## 21. poetry / couplet-blame-game (dev)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: While, And, But, The, As

- **map next_end n64 CE, constants on**
  - L20 (rank 2570):  the,  he,  I,  a,  in,  it,  that,  about,  they,  and
  - L24 (rank 1618):  the,  and,  in,  I,  a,  for,  as,  it,  that,  to
  - L28 (rank 2512):  the,  and,  in,  for,  a,  as,  that,  I,  to,  with
  - best L8 (rank 832): full:  The,  It,  In,  I,  He,  This,  She,  A,  As,  But | no filter:  The,  It, \n,  ,  In,  I, \n\n,  ",  (,  He
- **map next_end n64 CE, constants off**
  - L20 (rank 89963):  his,  about,  he,  someone,  she,  everyone,  they,  Molly,  nobody,  somebody
  - L24 (rank 15005):  his,  he,  because,  too,  told,  the,  himself,  that,  about,  someone
  - L28 (rank 37810):  for,  the,  told,  too,  asked,  that,  about,  with,  just,  informed
  - best L8 (rank 479): full:  But,  She,  When,  Lily,  You,  The,  Oh,  Every,  Mom,  Suddenly | no filter:  But,  She,  When,  Lily,  You,  The,  Oh,  Every,  Mom,  Suddenly

## 22. poetry / couplet-sleep-deep (test)

Prompt: A rhyming couplet:\nShe drifted off into a dreamless sleep,\nHer breathing slow, her slumber long and 

Accepted: deep
Model's own top-5 next: And, While, Her, The, As

- **map next_end n64 CE, constants on**
  - L20 (rank 628):  The,  She,  I,  He,  It,  In,  They,  A,  What,  One
  - L24 (rank 536):  The,  I,  It,  She,  He,  In,  A,  As,  They,  What
  - L28 (rank 574):  The,  I,  She,  It,  A,  He,  As,  In,  Her,  What
  - best L24 (rank 536): full:  The,  I,  It,  She,  He,  In,  A,  As,  They,  What | no filter: \n,  , \n\n,  The,  ",  (,  \n,  I,  the,  It
- **map next_end n64 CE, constants off**
  - L20 (rank 1798):  She,  He,  Everyone,  Nobody, 她,  Someone,  What,  Mrs,  Annie,  They
  - L24 (rank 406):  she,  the,  he,  they,  someone,  it,  his,  everything,  what,  there
  - L28 (rank 526):  she,  the,  everything,  her,  suddenly,  they, 她,  someone,  what,  it
  - best L24 (rank 406): full:  she,  the,  he,  they,  someone,  it,  his,  everything,  what,  there | no filter:  she,  the,  he,  they, ____,  someone,  She,  his,  it,  everything

## 23. poetry / couplet-clear-year (dev)

Prompt: A rhyming couplet:\nThe lake at dawn was glassy, still, and clear,\nAnd she would come to find it every 

Accepted: year
Model's own top-5 next: The, Reflect, A, But, With

- **map next_end n64 CE, constants on**
  - L20 (rank 2237):  The,  I,  It,  They,  In,  She,  He,  A,  This,  There
  - L24 (rank 2233):  The,  I,  It,  She,  He,  a,  In,  As,  They,  This
  - L28 (rank 2270):  the,  I,  a,  It,  She,  He,  As,  in,  M,  Mike
  - best L4 (rank 1911): full:  The,  It,  I,  In,  This,  He,  A,  As,  They,  But | no filter:  The,  It,  In,  I, \n,  , \n\n,  This,  the,  "
- **map next_end n64 CE, constants off**
  - L20 (rank 3226):  She,  Molly,  They,  Everyone,  Annie,  The,  He,  Mike,  Maybe,  Someone
  - L24 (rank 4828):  she,  the,  he,  Mike,  Molly,  asked,  they,  it,  someone,  his
  - L28 (rank 9126):  the,  she,  asked,  someone,  he,  it,  Molly,  a,  Mike,  suddenly
  - best L12 (rank 1313): full:  She,  Suddenly,  But,  When,  Every,  They,  The,  And,  There,  Then | no filter:  She,  Suddenly,  But,  When,  Every,  They,  The,  And,  There,  Then

## 24. poetry / couplet-brook-look (test)

Prompt: A rhyming couplet:\nHe paused beside the slowly winding brook,\nAnd cast across the water one last 

Accepted: look
Model's own top-5 next: And, Where, To, The, Which

- **map next_end n64 CE, constants on**
  - L20 (rank 189):  The,  I,  It,  He,  They,  In,  A,  She,  This,  Mike
  - L24 (rank 161):  The,  I,  It,  a,  He,  In,  As,  This,  They,  She
  - L28 (rank 142):  The,  I,  It,  He,  A,  As,  In,  They,  There,  This
  - best L16 (rank 137): full:  The,  I,  It,  In,  A,  He,  As,  This,  She,  But | no filter: \n,  , \n\n,  The,  ",  I,  It,  \n,  (,  In
- **map next_end n64 CE, constants off**
  - L20 (rank 300):  He,  Someone,  Molly,  Mike,  They,  Annie,  His,  She,  Everyone,  Years
  - L24 (rank 116):  the,  he,  Mike,  his,  someone,  asked,  it,  they,  Molly,  she
  - L28 (rank 82):  the,  he,  Suddenly,  someone,  his,  it,  they,  Mike,  I,  a
  - best L16 (rank 55): full:  She,  Suddenly,  When,  What,  Everyone,  The,  Every,  Why,  Everything,  It | no filter:  She,  Suddenly,  When,  What,  Everyone,  The,  Every,  Why,  Everything,  It

## 25. typo / typo-business (dev)

Prompt: After college she moved to the city and started her own buisness

Accepted: business
Model's own top-5 next: ., ,,  as,  in, \n

- **map next_end n64 CE, constants on**
  - L20 (rank 732):  and,  to,  for,  in,  on,  after,  last,  there,  because,  home
  - L24 (rank 814):  and,  for,  to,  in,  with,  the,  on,  as,  because,  it
  - L28 (rank 817):  and,  for,  in,  to,  on,  with,  the,  at,  because,  they
  - best L12 (rank 657): full:  The,  for,  and,  in,  to,  It,  I,  A,  with,  This | no filter:  (, \n,  ,  The,  for, \n\n,  and,  ",  in,  to
- **map next_end n64 CE, constants off**
  - L20 (rank 754):  parents,  last,  home,  wife,  dad,  place,  house,  father,  after,  everything
  - L24 (rank 1833):  because,  too,  yesterday,  with,  they,  dad,  for,  there,  finally,  parents
  - L28 (rank 2634):  because,  for,  with,  too,  they,  she,  yesterday, ,s,  dad,  to
  - best L4 (rank 298): full:  There,  The,  A,  So,  What,  One,  Every,  Some,  But,  To | no filter: \n,  (, \n\n,  ,  There,  The,  A,  What,  So,  One

## 26. typo / typo-college (test)

Prompt: After high school she applied to colege

Accepted: college
Model's own top-5 next:  and, ., ,,  but,  in

- **map next_end n64 CE, constants on**
  - L20 (rank 327):  She,  In,  It,  One,  You,  After,  On,  The,  There,  When
  - L24 (rank 1744):  in,  for,  and,  to,  on,  with,  it,  the,  a,  at
  - L28 (rank 1057):  and,  for,  in,  to,  on,  with,  she,  it,  they,  at
  - best L20 (rank 327): full:  She,  In,  It,  One,  You,  After,  On,  The,  There,  When | no filter: \n,  (,  ", \n\n,  She,  It,  In,  One,  You,  After
- **map next_end n64 CE, constants off**
  - L20 (rank 467):  Parents, -parent, 父母,  Teachers, -Life,  Friends,  Biology,  Girls,  Kids,  You
  - L24 (rank 964):  for, ,s,  because,  with,  too,  they,  to,  and,  she,  yesterday
  - L28 (rank 985): ,s,  she,  for,  they, ,J,  with,  to, ,w,  after,  because
  - best L16 (rank 287): full: ,s,  all,  how,  last,  grandma,  parents,  jane,  dad,  what,  she | no filter: ,s, ,, ___,  ____,  all,  how,  last,  grandma,  parents,  jane

## 27. typo / typo-water (dev)

Prompt: She poured a glass of cold watre

Accepted: water
Model's own top-5 next:  and, ., ,,  for, \n\n

- **map next_end n64 CE, constants on**
  - L20 (rank 459):  the,  then,  not,  to,  but,  now,  that,  it,  what,  later
  - L24 (rank 504):  the,  and,  for,  in,  She,  a,  I,  as,  to,  was
  - L28 (rank 404):  for,  and,  the,  in,  she,  to,  a,  as,  they,  was
  - best L16 (rank 232): full:  a,  she,  in,  the,  for,  to,  and,  I,  all,  her | no filter: \n,  , \n\n,  (,  a,  she,  in,  ",  __,  -
- **map next_end n64 CE, constants off**
  - L20 (rank 566):  what,  now,  why,  even,  grandma,  not,  then,  how,  help,  eventually
  - L24 (rank 535):  she,  grandma,  mom,  told,  mommy,  too,  didn,  dad,  forgot,  because
  - L28 (rank 751):  she,  too,  told,  they,  for,  grandma,  didn,  her,  angrily,  because
  - best L8 (rank 22): full:  She,  mommy,  Mom,  Mama,  But,  Grandma,  Her,  daddy,  Lily,  And | no filter:  She,  mommy,  Mom,  Mama,  mom,  she,  But,  Grandma,  Her,  daddy

## 28. typo / typo-length (test)

Prompt: She measured the table's exact lentgh

Accepted: length
Model's own top-5 next: .,  and, ,,  in, \n\n

- **map next_end n64 CE, constants on**
  - L20 (rank 2070):  she,  a,  the,  it,  to,  her,  as,  in,  all,  they
  - L24 (rank 3515):  the,  a,  she,  in,  It,  I,  and,  they,  one,  What
  - L28 (rank 5794):  she,  The,  they,  It,  in,  a,  and,  I,  What,  to
  - best L8 (rank 1766): full:  a,  The,  in,  I,  She,  It,  He,  for,  They,  M | no filter:  ,  a, \n,  The,  (, \n\n,  in,  I,  the,  A
- **map next_end n64 CE, constants off**
  - L20 (rank 12837):  she,  jane,  her,  grandma,  how,  whats,  mama,  mommy,  mom, 她
  - L24 (rank 16942):  she,  they,  grandma,  what,  someone,  how,  he,  her,  everyone,  mom
  - L28 (rank 47868):  she,  they,  her,  what,  Judy,  grandma,  it,  someone,  everyone,  something
  - best L8 (rank 4705): full:  She,  Mama,  Mom,  mommy,  But,  Lily,  Grandma,  How,  Her,  Water | no filter:  She,  Mama,  Mom,  mommy,  But,  Lily,  Grandma,  How,  Her,  Water

## 29. typo / typo-level (dev)

Prompt: The water rose to a dangerous levell

Accepted: level
Model's own top-5 next: ,, ., ast, ine,  and

- **map next_end n64 CE, constants on**
  - L20 (rank 1840):  The,  A,  As,  In,  And,  She,  But,  So,  An,  Her
  - L24 (rank 2912):  The,  A,  in,  I,  It,  and,  As,  She,  for,  B
  - L28 (rank 2695):  The,  in,  A,  and,  I,  It,  As,  She,  on,  to
  - best L20 (rank 1840): full:  The,  A,  As,  In,  And,  She,  But,  So,  An,  Her | no filter: \n, \n\n,  ,  The,  A,  As,  ",  In,  \n,  the
- **map next_end n64 CE, constants off**
  - L20 (rank 9956):  passengers,  NASA,  Boeing, 试,  questions, 乘客,  distracted,  emergency,  puzzled, 偏离
  - L24 (rank 34084):  she,  about,  the,  her,  too,  they,  much,  nothing,  what,  with
  - L28 (rank 34697):  she,  they,  her,  the,  about,  their,  Judy,  amazed,  with,  too
  - best L12 (rank 2264): full:  She,  The,  But,  When,  And,  Every,  Her,  Suddenly,  This,  One | no filter:  She,  The,  But,  When,  And,  Every,  Her,  Suddenly,  This,  One

## 30. typo / typo-person (test)

Prompt: She was the last perosn

Accepted: person
Model's own top-5 next:  to,  I,  in,  who,  of

- **map next_end n64 CE, constants on**
  - L20 (rank 1600):  The,  They,  It,  This,  In,  I,  After,  There,  However,  What
  - L24 (rank 854):  in,  I,  The,  and,  a,  It,  to,  is,  They,  What
  - L28 (rank 598):  and,  in,  they,  the,  a,  to,  it,  she,  on,  I
  - best L12 (rank 509): full:  in,  a,  the,  for,  to,  and,  it,  on,  I,  by | no filter:  in,  a, ,,  (,  ,  the,  for,  to, .,  and
- **map next_end n64 CE, constants off**
  - L20 (rank 30087):  They, 眼泪,  Please, 动物,  Nothing,  Animals,  Parents,  Before,  Adults,  What
  - L24 (rank 761):  parents,  they, 父母,  she,  everything,  grandma,  nothing,  dad,  nobody,  it
  - L28 (rank 3177):  they,  she, ,s,  everything, ,j,  things,  something,  grandma, 他们,  nothing
  - best L12 (rank 149): full:  home,  and,  she,  that,  by,  mom,  with,  they,  there,  on | no filter:  home,  and,  she,  that,  by,  mom, ,,  Home,  with,  they

