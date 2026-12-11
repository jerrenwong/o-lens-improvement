# Reading batch table256_2b (open, lens names shown)

## 1. association / underwater (dev)

Prompt: Every sound reached her a half-second late and muffled, and the pressure behind her eyes grew with each meter down.

Accepted: underwater
Model's own top-5 next: \n,  The,  She, \n\n,  It

- **J++ single next_end n256**
  - L9 (rank 27747):  Suddenly,  The,  It,  He,  One,  Meanwhile,  But,  No,  A,  slowly
  - L15 (rank 17992):  Suddenly,  The,  It,  They,  She,  Meanwhile,  He,  When,  Then,  Eventually
  - L18 (rank 20324):  She,  They,  When,  It,  The,  Then,  Her,  Suddenly,  There,  Every
  - L21 (rank 13090):  She,  Her,  The,  It,  They,  When,  Every,  There,  By,  This
  - best L21 (rank 13090): full:  She,  Her,  The,  It,  They,  When,  Every,  There,  By,  This | no filter:  She,  Her,  The, \n,  It,  They,  When,  Every,  There,  \n
- **J++ experts next_end n256**
  - L9 (rank 1970):  pistol,  grim,  darkness,  sensations,  attempting,  discomfort,  psych,  sniper,  desperation,  halluc
  - L15 (rank 13468):  The,  It,  She,  They,  Suddenly,  Meanwhile,  He,  Then,  Never,  When
  - L18 (rank 24426):  When,  The,  Then,  Thirty,  They,  Still,  Twelve,  Pressure,  Just,  eighteen
  - L21 (rank 1593):  The,  she,  It,  This,  There,  they,  When,  her,  That,  By
  - best L6 (rank 553): full:  finally, —and,  far,  toward,  so, —the, —or,  to,  all,  she | no filter: ,, ., !,  finally, ..., —, —and, ;,  far,  toward
- **J++ experts next_all n256**
  - L9 (rank 678):  pistol,  resistance,  encountered,  extrem,  psychological,  attenu,  pitch,  tactile,  scor,  py
  - L15 (rank 5391):  The,  It,  They,  She,  This,  towering,  When,  Then,  terror,  Meanwhile
  - L18 (rank 5613):  There,  She,  They,  It,  The,  No,  When,  Nothing,  Every,  Then
  - L21 (rank 4039):  The,  There,  When,  They,  This,  Every,  She,  It,  These,  Below
  - best L9 (rank 678): full:  pistol,  resistance,  encountered,  extrem,  psychological,  attenu,  pitch,  tactile,  scor,  py | no filter: **, ., **., .**, ,,  pistol, )., .`, `., :
- **AJ++ single asked n256**
  - L9 (rank 562):  pain,  strength,  darkness,  intense,  intensity,  shield, 心理压力,  danger,  height,  pressure
  - L15 (rank 9837):  terrain,  forest,  esc,  climbing,  hike,  jungle,  terror, 防毒,  Amazon,  shield
  - L18 (rank 4198):  weight,  walls,  wings,  the,  wire,  Ward,  world,  wired,  falling,  gr
  - L21 (rank 12332):  F,  the,  g,  C,  M,  P,  S,  R,  W,  gr
  - best L9 (rank 562): full:  pain,  strength,  darkness,  intense,  intensity,  shield, 心理压力,  danger,  height,  pressure | no filter:  pain,  Pain,  strength,  darkness,  Strength,  intensity,  intense,  shield, 心理压力,  Darkness
- **AJ++ experts asked n256**
  - L9 (rank 29238):  Pain,  Pe,  Psych, 海盗, 噩梦,  Pillow, 痛苦的,  nightmare,  Poison,  Pill
  - L15 (rank 13601):  nightmares,  esc,  darkness,  flashlight,  creep,  superhero, 向导,  fantasy,  forest,  twilight
  - L18 (rank 48939): 时间,  time, 时间的, 的时间, 时间与, =time, -Time, 和时间,  čas, 時間
  - L21 (rank 13750):  the,  of,  that,  line,  round,  hers,  there, 2,  step, boxed
  - best L3 (rank 315): full: 水桶,  sharpen, 伪装,  disguised, 挖掘,  Spear,  cracking,  unlocked,  thief,  thirsty | no filter: 水桶,  sharpen, 伪装,  disguised, 挖掘,  Spear,  cracking,  thirsty,  thief,  unlocked
- **J++ single asked_nextword n256**
  - L9 (rank 449):  intensity,  darkness,  intense,  tower,  exhaustion,  Pain,  danger,  discomfort,  ground,  pressure
  - L15 (rank 573):  distance,  trek,  night,  Venom,  terrain,  breathing,  trail,  climbing, 距离,  lights
  - L18 (rank 1727):  lights,  distance,  Kimber,  path,  pool,  pressure,  weight,  walls,  upt,  room
  - L21 (rank 6821):  p,  f,  the,  fl,  floor,  H,  R,  M,  sp,  pl
  - best L6 (rank 413): full:  darkness,  tower,  distance, 恐惧, 深渊,  rock,  fear,  Pitch, 吼,  dread | no filter:  darkness,  tower,  distance,  Darkness, Distance, 深渊, 恐惧,  Tower,  Distance,  rock
- **J++ experts asked_nextword n256**
  - L9 (rank 5484):  despair,  ache,  desperation,  intense,  intensity,  nightmare,  heav,  darkness,  Pain,  heavy
  - L15 (rank 1025):  oxygen,  distance,  Nights,  terrain,  Kimber,  Phantom,  thriller,  Venom, 八百,  gig
  - L18 (rank 29625): 1,  Time, 2, 时间的, 时间, 8, 9, 时间与, -Time,  Sevent
  - L21 (rank 10185):  the,  p,  double,  H,  floor,  He,  mult,  safety,  Quint,  Her
  - best L15 (rank 1025): full:  oxygen,  distance,  Nights,  terrain,  Kimber,  Phantom,  thriller,  Venom, 八百,  gig | no filter:  oxygen,  distance,  Nights,  night,  Distance,  terrain,  Kimber,  Oxygen,  Night,  Phantom
- **map asked all CE**
  - L9 (rank 191):  darkness,  exhaustion,  pressure,  weight,  heat,  cold,  depth,  pain,  distance,  dark
  - L15 (rank 169):  darkness,  distance,  exhaustion,  heat,  dark,  altitude,  depth,  pressure,  water,  light
  - L18 (rank 153):  darkness,  fog,  distance,  heat,  exhaustion,  depth,  dark,  light,  air,  water
  - L21 (rank 222):  darkness,  distance,  exhaustion,  fog,  depth,  pressure,  light,  weight,  sound,  climbing
  - best L18 (rank 153): full:  darkness,  fog,  distance,  heat,  exhaustion,  depth,  dark,  light,  air,  water | no filter:  darkness,  fog,  distance,  heat,  exhaustion,  depth,  dark,  light,  air,  water
- **map next_same all CE**
  - L9 (rank 23034):  The,  It,  He,  A,  She,  Her,  As,  They,  There,  When
  - L15 (rank 7762):  The,  She,  It,  Her,  But,  As,  When,  A,  I,  They
  - L18 (rank 8130):  The,  She,  It,  Her,  There,  When,  They,  This,  But,  He
  - L21 (rank 9500):  The,  She,  It,  Her,  A,  He,  When,  They,  There,  This
  - best L15 (rank 7762): full:  The,  She,  It,  Her,  But,  As,  When,  A,  I,  They | no filter:  The,  She,  It,  Her,  But,  As,  When,  A,  I,  They
- **map asked n256 CE**
  - L9 (rank 8013):  dog,  car,  engine,  cat,  light,  a,  motor,  vehicle,  horse,  she
  - L15 (rank 2643):  dog,  cat,  engine,  car,  vehicle,  animal,  a,  rabbit,  motor,  horse
  - L18 (rank 4367):  engine,  dog,  car,  a,  light,  battery,  time,  vehicle,  rabbit,  fire
  - L21 (rank 2847):  car,  engine,  dog,  a,  vehicle,  light,  toy,  time,  the,  cat
  - best L15 (rank 2643): full:  dog,  cat,  engine,  car,  vehicle,  animal,  a,  rabbit,  motor,  horse | no filter:  dog,  cat,  engine,  car,  vehicle,  animal,  a,  rabbit,  motor,  horse
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 702):  distance,  darkness,  safety,  intensity,  resistance,  ground,  felt,  height,  attempt,  experience
  - L15 (rank 2637):  she,  darkness,  he,  Suddenly,  They,  Eventually, At,  everything,  someone,  Still
  - L18 (rank 5431):  she,  by,  when,  Then,  After,  her,  At,  Still,  Suddenly,  herself
  - L21 (rank 501):  When,  The,  she,  Every,  There,  They,  her,  Though,  This,  It
  - best L21 (rank 501): full:  When,  The,  she,  Every,  There,  They,  her,  Though,  This,  It | no filter:  @, @,  @(,  (@, .@,  @_,  '@,  "@, }@, (@
- **logit lens**
  - L9 (rank 167282): 什么意思, ­t, 余万元,  Compan,  weren, ­s, -su, fond, kam, 为首
  - L15 (rank 165407): kaç, umm, 抑制剂, 準, 引人入, 二等, 智慧型, ettazione, oct, 浸
  - L18 (rank 140332):  ущ, kaç,  wasn,  Büy, 不紊,  Yüks, 目的地, 等她, ș,  Merkezi
  - L21 (rank 62403):  She,  Every,  They, her, 她能,  When,  everytime, 目的地, 等她, 寒意
  - best L21 (rank 62403): full:  She,  Every,  They, her, 她能,  When,  everytime, 目的地, 等她, 寒意 | no filter:  She,  she,  Every,  They, her, 她能,  Her,  her,  When, Her

## 2. association / past-h (test)

Prompt: The photograph was from before color, and she had to squint to see her own face under all those years.

Accepted: past
Model's own top-5 next: \n,  The, \n\n,  She,  

- **J++ single next_end n256**
  - L9 (rank 699):  One,  The,  It,  She,  Was,  Years,  What,  He,  But,  Now
  - L15 (rank 883):  This,  She,  The,  Now,  It,  What,  Then,  Meanwhile,  They,  That
  - L18 (rank 1262):  She,  The,  What,  It,  Years,  Now,  When,  How,  Meanwhile,  This
  - L21 (rank 1737):  She,  The,  Her,  It,  What,  This,  When,  Years,  How,  There
  - best L9 (rank 699): full:  One,  The,  It,  She,  Was,  Years,  What,  He,  But,  Now | no filter: \n, \n\n, </im_end/>,   ,  , \n\n\n,  \n,  One,  The,  It
- **J++ experts next_end n256**
  - L9 (rank 1032):  photo,  photographs,  facial,  grim,  scars,  traumat,  perhaps,  emotional,  tears,  empath
  - L15 (rank 1273):  The,  It,  She,  This,  Then,  What,  Now,  Meanwhile,  They,  That
  - L18 (rank 12579):  The,  When,  What,  Meanwhile,  writer,  Then,  Says,  After,  Also,  wrote
  - L21 (rank 2118):  The,  This,  It,  There,  When,  What,  That,  she,  After,  These
  - best L6 (rank 303): full:  herself,  probably,  finally,  maybe,  she,  anyway,  her,  something,  really,  things | no filter: .,  herself, ,,  finally,  probably,  maybe, !,  she,  anyway,  her
- **J++ experts next_all n256**
  - L9 (rank 413):  herself,  photo,  traumat,  images,  photographic,  pin,  photographs, 肄,  facial,  obscured
  - L15 (rank 1860):  The,  This,  It,  What,  Then,  Now,  They,  She,  When,  These
  - L18 (rank 1602):  The,  No,  There,  It,  This,  When,  What,  Nobody,  Nowadays,  How
  - L21 (rank 1826):  This,  There,  The,  When,  These,  They,  According,  Every,  Since,  It
  - best L9 (rank 413): full:  herself,  photo,  traumat,  images,  photographic,  pin,  photographs, 肄,  facial,  obscured | no filter: **, **., .**, ., ,, !**, ;**, )., .`, :
- **AJ++ single asked n256**
  - L9 (rank 906):  scars, 眼眶,  loneliness,  Shade,  trauma,  blindness,  facial, 沧桑,  painful,  nostalgia
  - L15 (rank 913):  photo,  healed,  healing,  scars,  remin,  memories,  trauma,  survivor,  nostalgia,  phot
  - L18 (rank 15175):  W,  weight,  Wade,  world,  the,  wire,  fur,  wisdom,  Ward,  threading
  - L21 (rank 1441):  F,  the,  g,  C,  S,  R,  W,  gr,  T,  en
  - best L9 (rank 906): full:  scars, 眼眶,  loneliness,  Shade,  trauma,  blindness,  facial, 沧桑,  painful,  nostalgia | no filter:  scars, 眼眶,  loneliness,  Shade,  trauma,  blindness,  facial, 沧桑,  painful,  nostalgia
- **AJ++ experts asked n256**
  - L9 (rank 3560):  choking, 照相,  haunting, 英,  haunted,  Finger,  cem, 曾被,  Shade, 改名
  - L15 (rank 267):  scars,  migrations,  healing, 修复,  metam,  healed, 岁月, 沧桑,  remin,  memories
  - L18 (rank 11184): 时间, 时间的, 的时间,  time, 时间与, -Time, =time, 和时间,  čas, 时间和
  - L21 (rank 35768):  the,  year,  hers,  of,  that, boxed,  line,  there, 2,  round
  - best L15 (rank 267): full:  scars,  migrations,  healing, 修复,  metam,  healed, 岁月, 沧桑,  remin,  memories | no filter:  scars,  migrations,  healing,  migration, 修复,  metam,  Healing, 岁月,  healed, 沧桑
- **J++ single asked_nextword n256**
  - L9 (rank 749):  scars,  memories,  shade,  faded, 瘦脸,  stretched,  shadows,  tears,  struggle,  ache
  - L15 (rank 12771):  photos,  memories,  phot, 张照片, /photo,  age,  date,  Fotos,  survivor,  timeline
  - L18 (rank 154848):  pool,  lights,  age,  pointers,  who,  phrase,  percentages,  patch,  lyrics,  bullet
  - L21 (rank 767):  p,  f,  pr,  the,  pl,  floor,  fl,  sp,  п, -p
  - best L9 (rank 749): full:  scars,  memories,  shade,  faded, 瘦脸,  stretched,  shadows,  tears,  struggle,  ache | no filter:  scars,  memories,  shade,  faded, 瘦脸,  stretched,  shadows,  Shade,  tears,  struggle
- **J++ experts asked_nextword n256**
  - L9 (rank 1921):  memories,  memory,  scars,  history,  remembered,  struggled,  faded,  nightmares,  lost,  stretched
  - L15 (rank 21976):  eighty,  stage,  Photos,  Twenty,  date,  Thirty,  Fifty,  forty,  phot,  Age
  - L18 (rank 19396): 1,  Time, 时间的, 时间, 2, -Time, 时间与, 的时间, 和时间, 8
  - L21 (rank 3558):  p,  the,  f,  His,  floor,  pl,  pol,  white,  fl,  double
  - best L9 (rank 1921): full:  memories,  memory,  scars,  history,  remembered,  struggled,  faded,  nightmares,  lost,  stretched | no filter:  memories,  memory,  scars,  history,  remembered,  struggled,  faded,  nightmares,  lost,  stretched
- **map asked all CE**
  - L9 (rank 1010):  grief,  sadness,  loneliness,  memory,  age,  exhaustion,  pain,  time,  tears,  sorrow
  - L15 (rank 283):  age,  hair,  art,  time,  memory,  tears,  eyes,  beauty,  grief,  sadness
  - L18 (rank 1210):  beauty,  memory,  age,  art,  time,  death,  color,  eyes,  car,  night
  - L21 (rank 1561):  color,  photography,  beauty,  photo,  photograph,  eyes,  hair,  paint,  art,  painting
  - best L15 (rank 283): full:  age,  hair,  art,  time,  memory,  tears,  eyes,  beauty,  grief,  sadness | no filter:  age,  hair,  art,  time,  memory,  tears,  eyes,  beauty,  grief,  sadness
- **map next_same all CE**
  - L9 (rank 1902):  The,  It,  She,  This,  I,  But,  In,  There,  Her,  A
  - L15 (rank 851):  The,  She,  It,  This,  Her,  I,  What,  But,  When,  They
  - L18 (rank 2413):  The,  She,  It,  Her,  I,  This,  What,  In,  But,  When
  - L21 (rank 2845):  The,  She,  It,  This,  I,  Her,  What,  In,  But,  When
  - best L15 (rank 851): full:  The,  She,  It,  This,  Her,  I,  What,  But,  When,  They | no filter:  The,  She,  It,  Her,  This,  I,  What,  But,  When,  They
- **map asked n256 CE**
  - L9 (rank 1802):  money,  car,  engine,  dog,  illness,  a,  motor,  the,  her,  she
  - L15 (rank 1059):  illness,  life,  car,  age,  dog,  money,  hair,  the,  animal,  death
  - L18 (rank 1350):  car,  money,  illness,  the,  dog,  day,  hair,  a,  life,  time
  - L21 (rank 2065):  car,  money,  the,  hair,  a,  dog,  camera,  fire,  her,  she
  - best L12 (rank 787): full:  car,  dog,  money,  hair,  animal,  engine,  a,  life,  the,  horse | no filter:  car,  dog,  money,  hair,  animal,  engine,  a,  life,  the,  horse
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 39):  photo,  photographs,  herself,  scars,  behind,  back,  years,  men,  someone,  still
  - L15 (rank 3752):  This,  someone,  Then,  That, The,  Now,  It,  She,  Because,  Another
  - L18 (rank 576):  she,  After,  when,  Now,  then,  In,  by,  This,  just,  From
  - L21 (rank 7108):  The,  When,  This,  She,  What,  There,  Based,  During,  Every,  That
  - best L9 (rank 39): full:  photo,  photographs,  herself,  scars,  behind,  back,  years,  men,  someone,  still | no filter: .,  photo,  photos,  photographs,  herself,  scars,  photograph,  behind, ,,  back
- **logit lens**
  - L9 (rank 28920): 什么意思, ecu, ș, uint, fond, [MAX,  mòn,  Áng, elm, 阅读量
  - L15 (rank 119353): 什么意思, ún, ș,  humili, 岁月,  Beij, ecu,  Companhia, ouvertes,  تزال
  - L18 (rank 72547): 什么意思, 相似的,  Years, ormais, typing, -years, 仿, ôm,  ущ, 写
  - L21 (rank 93986):  Years, colors,  She, 色彩, 相似的, her, -years, 什么意思, 色彩的, 彩色
  - best L9 (rank 28920): full: 什么意思, ecu, ș, uint, fond, [MAX,  mòn,  Áng, elm, 阅读量 | no filter: 什么意思, ecu, ?, ș, ́, \", uint, \"\, fond, [MAX

## 3. association / dawn (dev)

Prompt: The first bird started before the sky did, and the cold had that thin quality that wouldn't last another hour.

Accepted: dawn
Model's own top-5 next: \n,  The,  It, \n\n,  

- **J++ single next_end n256**
  - L9 (rank 51):  The,  It,  One,  Suddenly,  He,  She,  But,  No,  They,  Once
  - L15 (rank 67):  The,  It,  Meanwhile,  They,  She,  Then,  He,  Suddenly,  That,  There
  - L18 (rank 47):  It,  They,  The,  Then,  Its,  There,  He,  She,  When,  Meanwhile
  - L21 (rank 138):  It,  The,  They,  There,  She,  He,  That,  When,  Then,  Birds
  - best L12 (rank 40): full:  The,  It,  She,  That,  One,  He,  Suddenly,  Meanwhile,  No,  Once | no filter: \n,  \n, \n\n,  The,  It, </im_end/>,   , 	, \n\n\n,  She
- **J++ experts next_end n256**
  - L9 (rank 231):  darkness,  grim,  grounds,  klim,  drying,  weather,  perhaps,  presumably,  clim,  despair
  - L15 (rank 168):  The,  It,  They,  She,  Then,  Meanwhile,  Its,  That,  He,  There
  - L18 (rank 11692):  The,  Then,  Meanwhile,  Just,  They,  When,  Also,  It,  Its,  There
  - L21 (rank 297):  The,  It,  they,  There,  This,  That,  When,  After,  Its,  What
  - best L12 (rank 107): full:  she,  the,  that,  it,  he,  t,  her,  still,  they,  no | no filter:  she, \n, \n\n,  the,  \n,  that,  it,  he,  t,  The
- **J++ experts next_all n256**
  - L9 (rank 382):  weather,  atmospheric,  grounds,  encountered,  darkness,  klim,  pilo,  aeros,  clim,  scor
  - L15 (rank 158):  The,  It,  They,  This,  Meanwhile,  was,  Then,  That,  Its,  Those
  - L18 (rank 17156):  It,  The,  There,  They,  No,  Then,  Nobody,  So,  Around,  Nothing
  - L21 (rank 2026):  The,  There,  They,  This,  When,  It,  These,  Between,  After,  Both
  - best L15 (rank 158): full:  The,  It,  They,  This,  Meanwhile,  was,  Then,  That,  Its,  Those | no filter:  The,  It, The,  They,  the,  This, \n,  Meanwhile,  it,  was
- **AJ++ single asked n256**
  - L9 (rank 61):  darkness,  twilight,  tent,  glo,  storm,  blanket,  ground,  breeze,  rain,  weather
  - L15 (rank 331):  twilight,  moon,  sunset,  sun,  dusk,  weather,  frost,  grub,  blanket,  season
  - L18 (rank 10159):  wings,  feathers,  the,  wire,  fled,  Wade,  gr,  wer,  Ward,  weight
  - L21 (rank 6218):  F,  the,  g,  C,  gr,  S,  R,  K,  W,  sp
  - best L6 (rank 53): full:  weather,  darkness,  breeze,  twilight,  rain,  melanch,  despair,  fog, 天气,  storm | no filter:  weather,  darkness,  breeze,  twilight,  rain,  melanch,  Darkness,  despair, weather,  fog
- **AJ++ experts asked n256**
  - L9 (rank 36139): 当时的,  Refugee,  Narr,  Shepherd, 当时,  Texte,  Rifle,  Grammar,  African,  cow
  - L15 (rank 219):  moon,  sunset,  Ember,  twilight,  dragons,  dusk, 睡袋,  midnight,  sky,  spaceship
  - L18 (rank 15898): 时间, 时间的,  time, 的时间, 时间与, =time, -Time, 和时间,  čas, 時間
  - L21 (rank 10517):  the,  line,  that,  year, 2,  there,  hers,  of,  round, boxed
  - best L15 (rank 219): full:  moon,  sunset,  Ember,  twilight,  dragons,  dusk, 睡袋,  midnight,  sky,  spaceship | no filter:  moon,  Ember,  sunset, moon,  twilight,  dragons,  Sunset,  moons,  dusk,  dragon
- **J++ single asked_nextword n256**
  - L9 (rank 20):  darkness,  ground,  smoke,  twilight,  dust,  clouds,  ash,  drifted,  puff,  dusk
  - L15 (rank 65):  twilight,  moon,  sunset,  night,  sun,  dusk,  temperature,  heat,  hour,  noon
  - L18 (rank 6541):  lights,  temperature,  pool,  lyrics,  Ned,  wolf,  Kimber,  percentages,  pointers,  sky
  - L21 (rank 5085):  p,  f,  the,  fl,  floor,  sp,  pl,  pr,  R,  H
  - best L9 (rank 20): full:  darkness,  ground,  smoke,  twilight,  dust,  clouds,  ash,  drifted,  puff,  dusk | no filter:  darkness,  ground,  smoke,  twilight,  dust,  clouds,  ash,  drifted,  Darkness,  puff
- **J++ experts asked_nextword n256**
  - L9 (rank 36):  soon,  dust,  darkness,  smoke,  afternoon,  began,  despair,  started,  mac,  drifted
  - L15 (rank 267):  moon,  twilight,  night,  noon,  phoenix,  heat,  eighty,  dusk,  Midnight,  Twenty
  - L18 (rank 16678): 1,  Time, 时间的, 时间, 2, 时间与, -Time, 的时间, 和时间, 8
  - L21 (rank 8959):  the,  p,  floor,  safety,  H,  fl,  E,  free,  double,  K
  - best L9 (rank 36): full:  soon,  dust,  darkness,  smoke,  afternoon,  began,  despair,  started,  mac,  drifted | no filter:  soon,  darkness,  dust,  smoke,  afternoon,  began,  despair,  started,  mac,  drifted
- **map asked all CE**
  - L9 (rank 15):  darkness,  heat,  sun,  ice,  cold,  rain,  snow,  water,  sleep,  moon
  - L15 (rank 21):  heat,  cold,  sun,  darkness,  ice,  night,  snow,  weather,  wind,  rain
  - L18 (rank 9):  cold,  heat,  snow,  ice,  night,  weather,  frost,  wind,  dawn,  warmth
  - L21 (rank 2):  cold,  dawn,  sky,  warmth,  night,  wind,  heat,  ice,  snow,  sun
  - best L21 (rank 2): full:  cold,  dawn,  sky,  warmth,  night,  wind,  heat,  ice,  snow,  sun | no filter:  cold,  dawn,  sky,  warmth,  night,  wind,  ice,  heat,  snow,  sun
- **map next_same all CE**
  - L9 (rank 135):  The,  It,  A,  She,  He,  I,  There,  But,  Her,  As
  - L15 (rank 193):  The,  It,  I,  But,  They,  There,  A,  She,  He,  This
  - L18 (rank 176):  The,  It,  He,  I,  They,  She,  There,  But,  A,  This
  - L21 (rank 178):  The,  It,  He,  I,  They,  A,  She,  This,  But,  There
  - best L6 (rank 90): full:  The,  It,  A,  They,  But,  I,  When,  Then,  This,  There | no filter:  The,  It,  A,  They,  But,  I,  When,  Then,  This,  There
- **map asked n256 CE**
  - L9 (rank 551):  car,  engine,  dog,  cat,  animal,  a,  vehicle,  rabbit,  day,  fire
  - L15 (rank 369):  dog,  cat,  engine,  car,  a,  rain,  bird,  animal,  snow,  rabbit
  - L18 (rank 295):  engine,  dog,  bird,  car,  fire,  cat,  day,  ice,  animal,  a
  - L21 (rank 271):  bird,  fire,  dog,  car,  engine,  a,  cat,  ice,  animal,  snow
  - best L21 (rank 271): full:  bird,  fire,  dog,  car,  engine,  a,  cat,  ice,  animal,  snow | no filter:  bird,  dog,  fire,  engine,  car,  a,  cat,  animal,  ice,  snow
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 7):  darkness,  morning,  weather,  sun,  ground,  breeze,  dawn,  goodbye,  day,  waiting
  - L15 (rank 186):  someone,  he,  The,  she,  another,  It,  they,  This,  his,  That
  - L18 (rank 2858):  then,  After,  she,  he,  just,  they,  So,  when,  Shadows,  like
  - L21 (rank 177):  The,  They,  There,  It,  When,  Once,  Before,  That,  This,  Then
  - best L9 (rank 7): full:  darkness,  morning,  weather,  sun,  ground,  breeze,  dawn,  goodbye,  day,  waiting | no filter:  darkness,  morning, .,  weather,  sun,  ground,  breeze,  goodbye,  dawn,  day
- **logit lens**
  - L9 (rank 57961): fond, 引人入, ș, emie, elo, 什么意思, ăș, ecs, شد, halts
  - L15 (rank 49687):  Beij, 相似的, 抑制剂, 什么意思, ș, ôn, preuves, ún, 地点, 感染者
  - L18 (rank 36862): 相似的, ôm,  Haupts, kening, kaç, komst,  Nasıl, ้า, itada, 不紊
  - L21 (rank 5643): 寒意,  They, 	It, 相似的, 	The,  Its, 牠,  airstrikes, baş,  Those
  - best L21 (rank 5643): full: 寒意,  They, 	It, 相似的, 	The,  Its, 牠,  airstrikes, baş,  Those | no filter: 寒意,  They, 	It, 相似的, 	The,  Its, 牠,  airstrikes,  _______,,  ,'

## 4. association / boss (test)

Prompt: She kept typing while he stood in her doorway, and he waited, because the meeting didn't start until she closed the laptop.

Accepted: boss
Model's own top-5 next: \n, \n\n,  She,  The,  He

- **J++ single next_end n256**
  - L9 (rank 2333):  The,  It,  One,  But,  She,  What,  This,  Meanwhile,  No,  He
  - L15 (rank 5799):  Then,  Meanwhile,  This,  That,  They,  She,  It,  Suddenly, 什么意思,  When
  - L18 (rank 5058):  She,  Then,  When,  It,  They,  Meanwhile,  He,  Once,  After,  The
  - L21 (rank 2135):  She,  He,  It,  When,  The,  They,  Then,  After,  Her,  That
  - best L21 (rank 2135): full:  She,  He,  It,  When,  The,  They,  Then,  After,  Her,  That | no filter:  She, \n\n, \n,  He,  It,  When,  \n,  \n\n,  ",  The
- **J++ experts next_end n256**
  - L9 (rank 33508):  silence, awn,  therefore,  evening,  she,  delayed,  nonetheless,  thus,  waiting,  perhaps
  - L15 (rank 13038):  Then,  This,  It,  Meanwhile,  She,  They,  The,  That,  When,  What
  - L18 (rank 452):  Meanwhile,  When,  Then,  hadn,  The,  After,  Thirty,  Just,  şimdi,  They
  - L21 (rank 4086):  The,  This,  When,  It,  They,  she,  There,  That,  he,  What
  - best L18 (rank 452): full:  Meanwhile,  When,  Then,  hadn,  The,  After,  Thirty,  Just,  şimdi,  They | no filter: \n\n,  \n,  \n\n, \n,  Meanwhile,  When,  Then,  then,  meanwhile,  """
- **J++ experts next_all n256**
  - L9 (rank 66835):  delayed, awn, 另行通知,  thereafter,  delaying,  synchronization,  delay,  herself,  thus,  again
  - L15 (rank 30759):  This,  The,  It,  Then,  Meanwhile,  They,  What,  She,  That, 什么意思
  - L18 (rank 3571):  No,  There,  It,  When,  Nobody,  Then,  They,  Nothing,  After,  Times
  - L21 (rank 6304):  When,  There,  This,  They,  The,  Once,  Every,  It,  After,  She
  - best L12 (rank 994): full:  wait,  start,  waiting,  was,  time,  hour,  exchange,  that,  dance,  machine | no filter: ., \n\n,  **,  wait,  \n,  start, **,  waiting, \n,  \n\n
- **AJ++ single asked n256**
  - L9 (rank 5187):  waiting,  waited,  quiet,  wait,  delaying,  delay,  evening,  delayed, 推迟,  silence
  - L15 (rank 208):  waited,  roommate,  waiting,  wait,  impatient,  room,  bedroom,  party,  patience,  schedule
  - L18 (rank 1767):  wisdom,  world,  wire,  sp,  wings,  W,  Ward,  fled,  the,  working
  - L21 (rank 29644):  F,  the,  g,  S,  K,  C,  W,  a,  gr,  and
  - best L15 (rank 208): full:  waited,  roommate,  waiting,  wait,  impatient,  room,  bedroom,  party,  patience,  schedule | no filter:  waited,  roommate,  waiting,  wait,  impatient,  room,  waits,  bedroom,  party,  patience
- **AJ++ experts asked n256**
  - L9 (rank 104613):  Photography, 英, 保守, 遮,  Finger, 灯的,  Changing, ueling, 收窄, elen
  - L15 (rank 100):  waited, 加班,  roommate, 延时,  impatient, 室友, quila, /wait,  girlfriend, mate
  - L18 (rank 12738): 时间, 时间的, 的时间,  time, 时间与, -Time, =time, 和时间, 時間,  čas
  - L21 (rank 3504):  the,  that,  year,  there,  hers,  line,  of, boxed, ADIO,  round
  - best L15 (rank 100): full:  waited, 加班,  roommate, 延时,  impatient, 室友, quila, /wait,  girlfriend, mate | no filter:  waited, 加班,  roommate, 延时,  impatient, 室友, quila, /wait,  girlfriend, mate
- **J++ single asked_nextword n256**
  - L9 (rank 4472):  waited,  wait,  waiting,  delay,  silence,  delayed,  quiet, 推迟,  evening, 延迟
  - L15 (rank 435): 绿灯,  night,  clock,  patience,  room,  midnight,  nightlife,  evening,  waited,  candle
  - L18 (rank 7606):  lights,  pool,  room,  patterns,  percentages,  voltage,  pragma,  hall,  bullet,  needles
  - L21 (rank 15768):  p,  f,  the,  floor,  fl,  pr,  pro,  pl,  п,  sp
  - best L15 (rank 435): full: 绿灯,  night,  clock,  patience,  room,  midnight,  nightlife,  evening,  waited,  candle | no filter: 绿灯,  night,  clock,  patience,  room,  midnight,  nightlife,  nights,  evening,  Night
- **J++ experts asked_nextword n256**
  - L9 (rank 4481):  silence,  never,  waited,  started,  slow,  decided,  began,  none,  delayed,  afternoon
  - L15 (rank 2347):  Eight,  night,  nine,  Time,  Twenty,  gig,  Thirty, 凌晨,  evening, 八
  - L18 (rank 20354): 1,  Time, 时间的, 2, 时间, 时间与, -Time, 8, 9, 的时间
  - L21 (rank 16511):  the,  p,  His,  floor,  pro,  problem,  her,  fl,  short,  of
  - best L15 (rank 2347): full:  Eight,  night,  nine,  Time,  Twenty,  gig,  Thirty, 凌晨,  evening, 八 | no filter:  Eight,  night,  eight,  nine,  Time,  Night,  Twenty,  twenty,  gig,  Thirty
- **map asked all CE**
  - L9 (rank 330):  silence,  waiting,  patience,  dinner,  illness,  time,  sleep,  arrival,  cold,  quiet
  - L15 (rank 81):  phone,  time,  silence,  car,  engine,  meeting,  game,  money,  waiting,  window
  - L18 (rank 125):  phone,  time,  silence,  coffee,  meeting,  sleep,  office,  money,  a,  work
  - L21 (rank 46):  phone,  silence,  meeting,  patience,  time,  book,  money,  boyfriend,  screen,  writing
  - best L21 (rank 46): full:  phone,  silence,  meeting,  patience,  time,  book,  money,  boyfriend,  screen,  writing | no filter:  phone,  silence,  meeting,  patience,  book,  time,  money,  boyfriend,  screen,  writing
- **map next_same all CE**
  - L9 (rank 1841):  The,  She,  This,  It,  I,  When,  He,  What,  A,  They
  - L15 (rank 2406):  The,  I,  It,  She,  When,  This,  He,  Then,  But,  They
  - L18 (rank 2448):  The,  It,  She,  He,  When,  This,  But,  They,  I,  Then
  - L21 (rank 2037):  She,  The,  It,  He,  This,  When,  But,  They,  Her,  I
  - best L12 (rank 1448): full:  The,  When,  She,  This,  It,  They,  But,  He,  After,  I | no filter:  The,  When,  She,  This,  They,  It,  But,  He,  After,  I
- **map asked n256 CE**
  - L9 (rank 988):  dog,  car,  she,  sun,  money,  sadness,  a,  her,  the,  day
  - L15 (rank 645):  car,  engine,  a,  dog,  money,  vehicle,  taxi,  cat,  motor,  day
  - L18 (rank 689):  car,  money,  engine,  dog,  day,  vehicle,  a,  happiness,  truck,  sadness
  - L21 (rank 352):  car,  dog,  money,  a,  engine,  sadness,  love,  toy,  joy,  cat
  - best L21 (rank 352): full:  car,  dog,  money,  a,  engine,  sadness,  love,  toy,  joy,  cat | no filter:  car,  dog,  money,  engine,  a,  sadness,  toy,  love,  joy,  cat
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 3175):  waiting,  wait,  waited,  morning,  evening,  time,  block,  men,  herself,  delay
  - L15 (rank 30423):  This,  Then,  Meanwhile,  That,  him,  she,  someone,  he,  Because,  Eventually
  - L18 (rank 3379):  then,  when,  she,  After,  once,  he,  Meanwhile,  before,  afterward,  just
  - L21 (rank 6940):  When,  She,  Once,  The,  They,  That,  There,  Then,  Every,  Later
  - best L9 (rank 3175): full:  waiting,  wait,  waited,  morning,  evening,  time,  block,  men,  herself,  delay | no filter:  waiting, .,  wait,  waited,  morning,  evening,  time,  block,  men,  herself
- **logit lens**
  - L9 (rank 2230): ș, ­t, út, ,lat, Alignment, ş, hid,  McM, 查看更多, ;o
  - L15 (rank 92598): 什么意思,  theirs, onderen,  Beij, .slim, ș, ปราก, ennem,  humili, ঞ্
  - L18 (rank 95927): ôm, 什么意思, 加薪, ernas, του, út,  Haupts, esos, uyla, alität
  - L21 (rank 63183):  She, typing, ernas,  When, .he,  They, 什么意思, 相似的, út,  After
  - best L6 (rank 2137): full: ș, veis, 更难, [ch, ş, -mask, uş, 荷, zio, ardı | no filter: ș, \"",, […, 更难, veis, ?, [ch, ş, -mask, uş

## 5. association / armstrong (dev)

Prompt: His boot sank an inch into the gray dust and the flag behind him wouldn't hang right with nothing there to move it.

Accepted: Armstrong
Model's own top-5 next: \n,  He,  The,  ", \n\n

- **J++ single next_end n256**
  - L9 (rank 5883):  It,  He,  The,  But,  One,  Suddenly,  Was,  No,  That,  Then
  - L15 (rank 5145):  It,  The,  He,  They,  Then,  His,  Meanwhile,  Suddenly,  She,  But
  - L18 (rank 4179):  He,  It,  His,  They,  Then,  The,  Nothing,  She,  There,  Instead
  - L21 (rank 6774):  He,  His,  The,  It,  They,  There,  Still,  But,  So,  Then
  - best L3 (rank 2931): full:  One,  It,  But,  He,  The,  That,  Why,  Before,  What,  Tom | no filter: \n,  One,  It,  But,   ,  He,  The,  \,  That,  _
- **J++ experts next_end n256**
  - L9 (rank 110757):  pistol,  perhaps,  rifle,  attempting,  grim,  sniper,  lying,  Confederate,  photo,  eventually
  - L15 (rank 9472):  It,  The,  His,  He,  They,  Then,  She,  There,  So,  No
  - L18 (rank 14670):  The,  Then,  Thirty,  Just,  Still,  Meanwhile,  They,  No,  When,  Had
  - L21 (rank 21873):  The,  he,  his,  they,  It,  There,  This,  When,  That,  him
  - best L15 (rank 9472): full:  It,  The,  His,  He,  They,  Then,  She,  There,  So,  No | no filter:  It,  The,  His,  Then,  They,  He,  She, \n\n,  he,  There
- **J++ experts next_all n256**
  - L9 (rank 112151):  pistol,  Confederate, 向被告,  debris,  rifle,  pin,  encountered,  pilo,  therefore,  shit
  - L15 (rank 6874):  The,  It,  They,  Then,  This,  He,  No,  His,  Attempt,  She
  - L18 (rank 19166):  It,  There,  No,  Nothing,  The,  They,  Nobody,  Neither,  Then,  So
  - L21 (rank 1294):  The,  There,  They,  This,  When,  It,  Every,  These,  After,  Only
  - best L21 (rank 1294): full:  The,  There,  They,  This,  When,  It,  Every,  These,  After,  Only | no filter:  The,  There,  They,  This,  When,  It,  Every,  These,  After,  Only
- **AJ++ single asked n256**
  - L9 (rank 48610):  Confederate,  tent,  darkness,  Cemetery,  stray,  drifted,  shadows,  anchor,  soldier,  lone
  - L15 (rank 53161):  trud,  Battalion,  soldiers,  infantry,  battlefield,  tent,  troops, 救灾,  merc,  Confederate
  - L18 (rank 19358):  wire,  wings,  Wade,  W,  the,  weight,  sp,  wer,  world,  Ward
  - L21 (rank 16383):  F,  the,  g,  C,  gr,  W,  S,  K,  M,  P
  - best L21 (rank 16383): full:  F,  the,  g,  C,  gr,  W,  S,  K,  M,  P | no filter:  F, \n\n,  the, F,  g,  (, \n, g, </endoftext/>,  C
- **AJ++ experts asked n256**
  - L9 (rank 30747): 鬼,  Narr,  Shade,  Ble,  Cemetery, 妨害, 耻辱,  Swamp,  darkness,  Pistol
  - L15 (rank 33381): 救灾,  drone, 止血,  desperation,  Battalion, بع,  mission,  Valk,  soldier,  desert
  - L18 (rank 146594): 时间, 时间的,  time, 的时间, 时间与, =time, -Time, 和时间, 时间短, 时间和
  - L21 (rank 90445):  the, ADIO,  that,  of, boxed,  line,  republican,  there,  year,  step
  - best L3 (rank 15966): full: 伪装,  locked,  thief,  hiding,  thirsty, 水桶,  locking,  sud, 揭,  lock | no filter: 伪装,  locked,  thief,  Locked, ?,  hiding,  thirsty, 水桶,  locking,  sud
- **J++ single asked_nextword n256**
  - L9 (rank 115187):  darkness,  ground,  Confederate,  drifted,  dead,  dust,  drift,  tent,  rock,  struggle
  - L15 (rank 45532):  battlefield,  distance,  crew,  Battalion,  tent,  soldier,  marching,  Vend,  team,  Lieutenant
  - L18 (rank 41345):  lights,  pool,  percentages,  Olymp,  Kimber,  commands,  Ned,  sports,  crew,  court
  - L21 (rank 22741):  p,  f,  floor,  the,  fl,  sp,  pre,  pr, -p,  Gr
  - best L21 (rank 22741): full:  p,  f,  floor,  the,  fl,  sp,  pre,  pr, -p,  Gr | no filter:  p, p, </endoftext/>,  f, \n\n,  floor,  the,  fl,  sp,  (
- **J++ experts asked_nextword n256**
  - L9 (rank 142617):  lacked,  none,  confused,  drifted,  lost,  remained,  had,  struggled,  despair,  nothing
  - L15 (rank 22985):  tent,  Thirty,  biv,  Warrior,  Gun, ث,  Battlefield,  bloody,  g,  th
  - L18 (rank 148040): 1,  Time, 时间的, 2, 时间, 8, 9, 时间与, -Time, 和时间
  - L21 (rank 28356):  p,  the,  H,  floor,  pre,  His,  He,  E,  fl,  double
  - best L6 (rank 1522): full:  Cemetery, 鬼,  Null,  Grave,  Suicide,  Ble, 退伍, 幽灵, 死人,  ghost | no filter:  Cemetery, 鬼,  Null,  Grave,  Suicide,  Ble, 退伍, 死人, 幽灵,  ghost
- **map asked all CE**
  - L9 (rank 9854):  light,  water,  fire,  darkness,  weight,  moon,  snow,  ice,  smoke,  sun
  - L15 (rank 14490):  weight,  air,  light,  sand,  crowd,  wind,  parachute,  flag,  rain,  sun
  - L18 (rank 13482):  flag,  weight,  gun,  fire,  equipment,  sand,  air,  motion,  distance,  wind
  - L21 (rank 14165):  flag,  wind,  gun,  movement,  weight,  debris,  distance,  motion,  equipment,  exhaustion
  - best L12 (rank 8741): full:  light,  sand,  rock,  weight,  sun,  gas,  air,  gun,  time,  motion | no filter:  light,  sand,  rock,  weight,  sun,  gas,  gun,  air,  time,  motion
- **map next_same all CE**
  - L9 (rank 2918):  The,  He,  It,  A,  I,  His,  But,  She,  There,  Her
  - L15 (rank 1714):  The,  He,  It,  His,  A,  They,  She,  But,  I,  There
  - L18 (rank 2215):  He,  The,  It,  His,  They,  There,  A,  I,  This,  So
  - L21 (rank 5400):  He,  The,  It,  His,  A,  They,  There,  This,  I,  But
  - best L12 (rank 1674): full:  The,  He,  It,  A,  I,  His,  They,  She,  But,  Her | no filter:  The,  He,  It,  A,  I,  His,  They,  She,  But,  Her
- **map asked n256 CE**
  - L9 (rank 17387):  dog,  car,  broken,  fire,  engine,  light,  a,  animal,  cat,  the
  - L15 (rank 21494):  dog,  engine,  broken,  bird,  a,  car,  animal,  vehicle,  man,  the
  - L18 (rank 16554):  dog,  engine,  broken,  car,  battery,  a,  money,  the,  power,  gun
  - L21 (rank 15358):  dog,  engine,  broken,  car,  gun,  motor,  a,  money,  fire,  battery
  - best L21 (rank 15358): full:  dog,  engine,  broken,  car,  gun,  motor,  a,  money,  fire,  battery | no filter:  dog,  engine,  broken,  car,  gun,  motor,  money,  a,  fire,  battery
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 78955):  ground,  darkness,  left,  shot,  shooting,  men,  behind,  dead,  shoot,  photo
  - L15 (rank 6050):  he,  his,  someone,  She,  Attempts,  They,  It,  trying,  Another,  himself
  - L18 (rank 29020):  he,  then,  she,  just,  So,  Sh,  Still,  No,  After,  his
  - L21 (rank 39767):  The,  his,  he,  They,  There,  When,  Every,  It,  This,  Though
  - best L15 (rank 6050): full:  he,  his,  someone,  She,  Attempts,  They,  It,  trying,  Another,  himself | no filter: .@,  he,  his, .?, @,  someone,  She, .-, .",  she
- **logit lens**
  - L9 (rank 139779): 什么意思, URN, ș, midd, uint, umm, ;o, eph, kek, fond
  - L15 (rank 45965): ún, 什么意思, 二等, ecu, ắn, ẹt, ọn, lix, ayaan, 示威
  - L18 (rank 88596): ôm,  Nasıl, kaç, ungsk, ände, сбу, 相似的, του, images, baş
  - L21 (rank 82883): 他用,  His,  They, 他没有, 他能, .he, 他想,  Instead,  He, baş
  - best L15 (rank 45965): full: ún, 什么意思, 二等, ecu, ắn, ẹt, ọn, lix, ayaan, 示威 | no filter: ún, 什么意思, **-, 二等, ecu, ắn, ẹt, ?, ọn, lix

## 6. association / cia (test)

Prompt: He'd used three names in as many cities and the folder on the table had more black bars than words, and none of them were his either.

Accepted: CIA
Model's own top-5 next: \n,  He, \n\n,  The,  "

- **J++ single next_end n256**
  - L9 (rank 11090):  One,  He,  The,  Suddenly,  It,  No,  But,  And,  Nobody,  Was
  - L15 (rank 2167):  He,  It,  His,  The,  They,  What,  Suddenly,  Then,  Was,  Meanwhile
  - L18 (rank 1658):  He,  His,  It,  Nobody,  They,  The,  Then,  Nothing,  She,  What
  - L21 (rank 1941):  He,  His,  The,  It,  They,  There,  But,  She,  Not,  What
  - best L18 (rank 1658): full:  He,  His,  It,  Nobody,  They,  The,  Then,  Nothing,  She,  What | no filter: \n,  He, \n\n,  His,  It,  \n,  ",  Nobody,  “,  \n\n
- **J++ experts next_end n256**
  - L9 (rank 12569):  dis,  finger,  black,  paranoia,  pistol,  perhaps,  FBI,  infiltr,  sniper,  fragments
  - L15 (rank 1987):  It,  His,  The,  He,  They,  What,  Then,  Was,  She,  Could
  - L18 (rank 5846):  The,  Thirty,  None,  hadn,  Then,  Twelve,  Still,  Eight,  Was,  sixteen
  - L21 (rank 4812):  The,  he,  his,  It,  There,  They,  This,  That,  What,  When
  - best L15 (rank 1987): full:  It,  His,  The,  He,  They,  What,  Then,  Was,  She,  Could | no filter:  His,  It,  The, \n\n,  He,  They,  What,  Was,  Then,  his
- **J++ experts next_all n256**
  - L9 (rank 54029): 肄,  pistol, 供述,  tattoo,  pin, 犯罪分子,  ident,  dis,  imperson,  blot
  - L15 (rank 1098):  The,  It,  What,  They,  This,  his,  Then,  Was,  Could,  No
  - L18 (rank 28624):  There,  It,  Nobody,  No,  Nothing,  The,  Neither,  They,  Then,  Thirty
  - L21 (rank 6381):  There,  The,  They,  This,  It,  These,  When,  Every,  Only,  Those
  - best L15 (rank 1098): full:  The,  It,  What,  They,  This,  his,  Then,  Was,  Could,  No | no filter:  The,  It,  What,  They, The, \n\n, \n,  This,  his,  Then
- **AJ++ single asked n256**
  - L9 (rank 5834):  Stranger,  unidentified,  fingerprints,  identity,  fragments,  anonymity,  souvenirs,  stolen,  ghosts, 丢失
  - L15 (rank 1710):  identity,  alien,  roommate,  heroin,  noir,  bartender,  Motel,  psychiatrist,  insomnia,  room
  - L18 (rank 23646):  wire,  Wh,  Wade,  Ward,  the,  wer,  W,  cr,  Wilson,  wired
  - L21 (rank 62940):  F,  the,  g,  C,  S,  W,  gr,  and, .F,  B
  - best L15 (rank 1710): full:  identity,  alien,  roommate,  heroin,  noir,  bartender,  Motel,  psychiatrist,  insomnia,  room | no filter:  identity,  alien,  roommate,  noir,  heroin,  bartender,  Motel,  Alien,  psychiatrist,  Identity
- **AJ++ experts asked n256**
  - L9 (rank 18343):  Shade,  Terror, 鬼,  heroin,  smoked,  unidentified, 匪,  darkness,  ghost,  Narc
  - L15 (rank 1210):  spaceship,  burner,  noir,  esc,  Motel, 锈,  ghost,  roommate,  nights,  nightmares
  - L18 (rank 3290): 时间, 时间的,  time, 的时间, =time, 时间与, -Time, 和时间,  čas, 时间短
  - L21 (rank 81893):  the,  that,  of,  line, boxed,  there, ADIO,  year,  his,  hers
  - best L15 (rank 1210): full:  spaceship,  burner,  noir,  esc,  Motel, 锈,  ghost,  roommate,  nights,  nightmares | no filter:  spaceship,  burner,  noir,  Motel,  esc, 锈,  ghost,  roommate,  motel,  nights
- **J++ single asked_nextword n256**
  - L9 (rank 8764):  stranger,  unidentified,  drifted,  ghost,  anonymity,  Unknown,  halluc,  darkness,  tainted,  identity
  - L15 (rank 10268):  crime,  night, 刑警,  thriller,  FBI,  Cipher,  criminal,  alien,  homicide,  courtroom
  - L18 (rank 153108):  pool,  lights,  Kimber,  who,  Ned,  percentages,  pressure,  nerves,  page,  waters
  - L21 (rank 66633):  p,  f,  the,  floor,  sp,  fl,  H,  C,  pre,  pr
  - best L12 (rank 6144): full:  anonymity,  identity,  stranger,  mystery,  identities,  halluc,  identification,  strange,  fingerprints,  unknown | no filter:  anonymity,  identity,  stranger,  strangers,  mystery,  identities,  halluc,  Identity,  identification,  strange
- **J++ experts asked_nextword n256**
  - L9 (rank 12260):  lacked,  none,  nothing,  came,  drifted,  struggled,  lost,  remained,  lack,  strange
  - L15 (rank 10424):  Nights,  thriller,  Ian,  insomnia,  Sith,  homicide,  noir, 失眠,  Nine,  Thirty
  - L18 (rank 48781): 1,  Time, 2, 时间的, 8, 时间, 9, -Time, 时间与, 和时间
  - L21 (rank 106579):  p,  the,  H,  floor,  E,  His,  He,  Fe,  K,  f
  - best L15 (rank 10424): full:  Nights,  thriller,  Ian,  insomnia,  Sith,  homicide,  noir, 失眠,  Nine,  Thirty | no filter:  Nights,  night,  Night,  nights,  thriller,  Ian,  insomnia,  Sith,  homicide,  noir
- **map asked all CE**
  - L9 (rank 2818):  money,  phone,  alcohol,  books,  secret,  gun,  ghost,  car,  paper,  ink
  - L15 (rank 1417):  identity,  car,  money,  phone,  writer,  book,  art,  name,  writing,  mystery
  - L18 (rank 1692):  identity,  money,  car,  memory,  phone,  mystery,  home,  missing,  ink,  alcohol
  - L21 (rank 1891):  money,  identity,  car,  silence,  writer,  phone,  memory,  book,  mystery,  panic
  - best L6 (rank 856): full:  book,  money,  phone,  secret,  car,  ghost,  silence,  ink,  computer,  paper | no filter:  book,  money,  phone,  books,  secret,  car,  ghost,  silence,  ink,  computer
- **map next_same all CE**
  - L9 (rank 5888):  He,  The,  It,  A,  His,  I,  But,  There,  She,  They
  - L15 (rank 3220):  The,  He,  It,  His,  I,  But,  There,  She,  A,  They
  - L18 (rank 3945):  He,  The,  It,  His,  They,  But,  There,  A,  I,  This
  - L21 (rank 5757):  He,  The,  It,  His,  But,  I,  They,  There,  This,  A
  - best L15 (rank 3220): full:  The,  He,  It,  His,  I,  But,  There,  She,  A,  They | no filter:  The,  He,  It,  His,  I,  But,  There,  She,  A,  They
- **map asked n256 CE**
  - L9 (rank 14664):  car,  money,  gold,  dog,  a,  engine,  gas,  vehicle,  broken,  fire
  - L15 (rank 9464):  dog,  car,  a,  magic,  money,  man,  cat,  engine,  woman,  driver
  - L18 (rank 9649):  car,  dog,  money,  magic,  engine,  a,  motor,  driver,  broken,  cat
  - L21 (rank 9995):  car,  dog,  money,  engine,  a,  magic,  motor,  driver,  vehicle,  broken
  - best L12 (rank 8628): full:  car,  money,  a,  vehicle,  engine,  dog,  motor,  magic,  book,  the | no filter:  car,  money,  vehicle,  a,  engine,  dog,  motor,  magic,  book,  the
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 21417):  fake,  FBI,  fingerprints,  black,  sme,  random,  stolen,  night,  suspects,  out
  - L15 (rank 4073):  someone,  his,  he, The,  They,  She,  It,  What,  himself,  This
  - L18 (rank 10681):  he,  Then,  she,  None,  Still,  Not,  Sh,  No,  nothing,  his
  - L21 (rank 23276):  The,  he,  his,  They,  There,  When,  It,  Every,  Though,  That
  - best L15 (rank 4073): full:  someone,  his,  he, The,  They,  She,  It,  What,  himself,  This | no filter:  someone, @,  his, .@,  he, ?.,  Someone, ?, .", The
- **logit lens**
  - L9 (rank 20013): ik, 什么意思, eph, pir, [to, 引人入, pin,  weren, 穿着一, alker
  - L15 (rank 8791): 什么意思, ắn, ẹt, ột, ún, SIM, 相似的,  theirs, hum,  Ün
  - L18 (rank 20070): ôm, 什么意思,  hadn, kaç, του,  wasn, 相似的, was, ordu, änden
  - L21 (rank 2580): 他用, .he,  His, he,  They, -he, 他被, 他不, 六中全会精神,  Those
  - best L21 (rank 2580): full: 他用, .he,  His, he,  They, -he, 他被, 他不, 六中全会精神,  Those | no filter: 他用, .he,  His,  He, he,  They, -he, His,  ,', 他被

## 7. multihop / chem-organic-Z (dev)

Prompt: Fact: The atomic number of the element present in all organic compounds by definition is 

Accepted: carbon
Model's own top-5 next: 6, 1, 7, 8, 2

- **J++ single next_end n256**
  - L9 (rank 34): 1, 2, 6, 3, 5, 0, 4, 7, 8, 9
  - L15 (rank 9): 0, 1,  atomic,  atoms, 2,  chemical, 3, 4,  carbon,  chemistry
  - L18 (rank 2):  atomic,  carbon, 碳, 原子,  atom,  hydrogen, 质子,  proton,  carbono, 元素
  - L21 (rank 3): 6, 7,  carbon, 1, 8, 碳, 5,  hydrogen, 2,  element
  - best L18 (rank 2): full:  atomic,  carbon, 碳, 原子,  atom,  hydrogen, 质子,  proton,  carbono, 元素 | no filter:  atomic,  carbon, 碳,  Carbon, Carbon, 原子, carbon,  atom,  atoms, atomic
- **J++ experts next_end n256**
  - L9 (rank 5):  atomic,  numbering,  atoms,  kilogram,  Carbon,  uranium,  numer,  arithmetic,  helium,  grams
  - L15 (rank 5): 1,  atomic, 0,  atoms,  chemical,  carbon, 3,  chemistry, 2, Chem
  - L18 (rank 2):  atomic,  carbon, 碳,  atom, 原子,  hydrogen, 1,  proton, 元素, 氢
  - L21 (rank 1):  carbon, C,  hydrogen, .C,  atomic, (C,  element, 6, H,  proton
  - best L21 (rank 1): full:  carbon, C,  hydrogen, .C,  atomic, (C,  element, 6, H,  proton | no filter: ., [, (,  carbon, ?, C, -,  hydrogen, __,  C
- **J++ experts next_all n256**
  - L9 (rank 5):  atomic,  number,  numbering,  kilogram,  numer,  carbon,  atom,  uranium,  arithmetic,  numeral
  - L15 (rank 3):  atomic,  atoms,  carbon, 0,  chemical, 1,  molecular,  chemistry,  ozone,  carbono
  - L18 (rank 1):  carbon,  atomic, 碳, 原子,  atoms, 质子,  hydrogen,  proton, 元素,  carbono
  - L21 (rank 1):  carbon,  hydrogen,  elements,  atomic,  atoms,  when,  whichever,  because,  grams, ionic
  - best L21 (rank 1): full:  carbon,  hydrogen,  elements,  atomic,  atoms,  when,  whichever,  because,  grams, ionic | no filter:  carbon,  hydrogen,  elements,  atomic,  atoms,  when,  whichever,  grams,  element,  because
- **AJ++ single asked n256**
  - L9 (rank 14):  numbering,  atomic,  numer,  integer,  numerical, 原子,  numeral,  kilogram, 编号, 这个数字
  - L15 (rank 10):  chemistry,  chemical,  atomic, Chem, 化学, 的化学,  atom,  хими,  molecule,  carbon
  - L18 (rank 5):  atomic,  atom,  mass,  element,  carbon,  Li, 的质量,  elemental, 元素的,  masses
  - L21 (rank 60):  F,  the,  C, 6,  and,  of,  Cs,  a,  g, ig
  - best L18 (rank 5): full:  atomic,  atom,  mass,  element,  carbon,  Li, 的质量,  elemental, 元素的,  masses | no filter:  atomic,  atom,  atoms,  mass,  element, atomic,  carbon,  Li, 的质量,  Atomic
- **AJ++ experts asked n256**
  - L9 (rank 157):  atomic, 诞生的,  Constants,  Zero, 原子,  founding, 诞生,  genesis,  numbering, 起源
  - L15 (rank 13):  atom,  atomic,  chemistry,  chemical,  molecule, 原子, 化学, Chem, 的化学, 化合物
  - L18 (rank 15):  atomic, 原子, 期,  atom,  period, 碳, 数字, 的时间,  time,  Seoul
  - L21 (rank 16): 6,  six,  sixth, 7, 六个, 六位,  C,  hex, 8, 六是
  - best L15 (rank 13): full:  atom,  atomic,  chemistry,  chemical,  molecule, 原子, 化学, Chem, 的化学, 化合物 | no filter:  atom,  chemistry,  atomic,  chemical,  molecule,  atoms,  Chemistry, 原子, 化学, Chem
- **J++ single asked_nextword n256**
  - L9 (rank 10):  numbering,  numer,  numerical,  atomic,  number,  numeral,  hexadecimal,  integer,  decimal,  Carbon
  - L15 (rank 14):  chemistry,  atomic,  chemical, Chem,  atom, 化学, 的化学, 原子,  хими, 化學
  - L18 (rank 3):  atomic,  atom,  carbon, 原子,  element, 碳, 元素的,  elemental,  proton, 质子
  - L21 (rank 4): 6, 六,  six,  Carbon,  C, 六角,  hex,  Cs, 六个,  Caroline
  - best L18 (rank 3): full:  atomic,  atom,  carbon, 原子,  element, 碳, 元素的,  elemental,  proton, 质子 | no filter:  atomic,  atom,  atoms,  Atomic, atomic,  carbon,  Atom, Atomic, 原子,  Carbon
- **J++ experts asked_nextword n256**
  - L9 (rank 183): 编号, 0,  zero,  Numer,  Twenty,  numbering, 数理,  Number,  numerical,  Twelve
  - L15 (rank 6):  atomic,  atom,  chemistry, 原子,  chemical,  carbon,  Oxygen, Chem, 碳, 的化学
  - L18 (rank 2): 1,  carbon, 质子, 碳,  Atomic,  proton,  Z, 7, 9, 8
  - L21 (rank 25): 6,  six, 六, 六个,  sixth, 六是, 六位, 第六, 六角, -six
  - best L18 (rank 2): full: 1,  carbon, 质子, 碳,  Atomic,  proton,  Z, 7, 9, 8 | no filter: 1, 质子,  carbon, 碳,  Carbon,  Atomic,  proton,  atomic,  ,  Z
- **map asked all CE**
  - L9 (rank 5):  element,  atomic,  mass,  number,  carbon,  is,  alpha,  density,  base,  atom
  - L15 (rank 1):  carbon,  oxygen,  nitrogen,  element,  hydrogen,  mass,  silicon,  atomic,  is,  atoms
  - L18 (rank 1):  carbon,  hydrogen,  oxygen,  nitrogen,  hydro,  atomic,  element,  oxidation,  methane,  gas
  - L21 (rank 1):  carbon,  hydrogen,  oxygen,  atomic,  element,  atoms,  hydro,  nitrogen,  helium,  chemical
  - best L21 (rank 1): full:  carbon,  hydrogen,  oxygen,  atomic,  element,  atoms,  hydro,  nitrogen,  helium,  chemical | no filter:  carbon,  hydrogen,  Carbon,  oxygen,  atomic,  element,  atoms,  hydro,  nitrogen,  helium
- **map next_same all CE**
  - L9 (rank 115): 1, 2, 3, 4, 8, 5, 6, 7, 9, 0
  - L15 (rank 40): 1, 2, 3, 4, 0, 5, 6, 8, 9, 7
  - L18 (rank 11): 1, 2, 4, 3, 0, 5, 8, 6, 7, 9
  - L21 (rank 11): 6, 1, 7, 8, 2, 5, 0, 4, 9, 3
  - best L21 (rank 11): full: 6, 1, 7, 8, 2, 5, 0, 4, 9, 3 | no filter: 6, 1, 7, 8, 2, 5, 0, 4, 9, 3
- **map asked n256 CE**
  - L9 (rank 634):  name,  the,  element,  a,  life,  magic,  history,  medicine,  card,  science
  - L15 (rank 66):  metal,  element,  earth,  science,  scientist,  chemical,  scientific,  period,  rare,  number
  - L18 (rank 36):  element,  metal,  chemical,  scientist,  science,  transition,  light,  gas,  atomic,  Sc
  - L21 (rank 25):  gas,  metal,  element,  air,  chemical,  science,  scientist,  temperature,  fuel,  light
  - best L21 (rank 25): full:  gas,  metal,  element,  air,  chemical,  science,  scientist,  temperature,  fuel,  light | no filter:  gas,  metal,  element,  air,  chemical,  **,  science,  scientist,  temperature,  fuel
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 14):  number,  numbering,  kilogram,  numeral, 1,  count, 0,  zero,  numer,  arithmetic
  - L15 (rank 1):  carbon,  atomic, atom,  chemistry,  chemical, Chem,  Oxygen,  carbono,  hydrogen,  molecular
  - L18 (rank 1):  carbon,  atomic, 碳,  atom, 原子,  proton,  hydrogen, 质子, arbon, 元素
  - L21 (rank 2): 6,  carbon,  elemental,  atomic,  element, 7,  hydrogen, 1, ionic, 8
  - best L18 (rank 1): full:  carbon,  atomic, 碳,  atom, 原子,  proton,  hydrogen, 质子, arbon, 元素 | no filter:  carbon,  Carbon,  atomic, 碳, Carbon,  atom, carbon, 原子,  atoms, atomic
- **logit lens**
  - L9 (rank 87931): ће, iese,  quanto,  вычет, зова, 戀, .define, zyw, erte,  firma
  - L15 (rank 413): ndern, erte, uran, 	o, agir, lez, erten, 个不停, arro, oder
  - L18 (rank 2):  atomic,  carbon, 碳, 原子, 元素, 质子,  elemental,  proton,  atoms, 元素的
  - L21 (rank 3): 6, 碳,  carbon, 元素,  element, 氢,  atomic,  hydrogen, 的元素, 元素的
  - best L18 (rank 2): full:  atomic,  carbon, 碳, 原子, 元素, 质子,  elemental,  proton,  atoms, 元素的 | no filter:  atomic,  carbon,  Carbon, 碳, carbon, 原子, Carbon, 元素, 质子,  elemental

## 8. multihop / etym-janus-monthnum (test)

Prompt: Fact: The month named after the two-faced Roman god of doorways is month number 

Accepted: January
Model's own top-5 next: 1, 2, 3, 5, 4

- **J++ single next_end n256**
  - L9 (rank 871): 1, 2, 5, 3, 4, 6, 0, 9, 7, 8
  - L15 (rank 57):  calendar, 日历, 2, 7, 6, 8, 9, 农历, 1, 4
  - L18 (rank 78): 月, 月份, 月的,  Month, 当月,  lunar,  monthly, 本月, 月份的, 月在
  - L21 (rank 19): 7, 1, 6, 5, 2, 3, 4, 8, 9, 0
  - best L21 (rank 19): full: 7, 1, 6, 5, 2, 3, 4, 8, 9, 0 | no filter: 7, 1, 6, 5, 2, 4, 3, 8, 9, ____
- **J++ experts next_end n256**
  - L9 (rank 12544):  numbering,  numer, -number,  numbered,  calendar,  Number,  ordinal,  officially, numeric,  integer
  - L15 (rank 19):  calendar, 日历, 8, 6, 7, 9, 2, 1,  Month, 4
  - L18 (rank 55): 1, 2, 3,  month, 月份, 0, 7, 月的, 月, 6
  - L21 (rank 10): What, in,  February,  August,  December,  month,  March, less,  November, g
  - best L21 (rank 10): full: What, in,  February,  August,  December,  month,  March, less,  November, g | no filter: ?, ., ..., (, ,, __, :, .., ', "
- **J++ experts next_all n256**
  - L9 (rank 6519):  numbering,  number,  numbered, numeric,  numer,  calendar,  integer, -number,  ordinal, /calendar
  - L15 (rank 16):  calendar, 日历, 9, 2, 6, 农历,  Ramadan, 8, 7, 1
  - L18 (rank 39): 月, 1, 3, 2, 6, 月的, 4, 7, 月份, 0
  - L21 (rank 8):  February,  December,  October,  September,  November,  March,  August,  July,  January,  Ramadan
  - best L21 (rank 8): full:  February,  December,  October,  September,  November,  March,  August,  July,  January,  Ramadan | no filter:  February,  December,  October,  November,  September,  March,  August,  January,  July,  Ramadan
- **AJ++ single asked n256**
  - L9 (rank 625):  numbering,  ordinal,  numer,  numeric,  numerical,  numbered,  number,  integer,  rank, 这个数字
  - L15 (rank 64):  calendar, 节日,  birthdays,  calendario,  month,  festive, 日历, 农历, 冬至,  Ramadan
  - L18 (rank 7692):  monthly,  month, wart,  fractional, wort,  lunar,  app, 月は,  enumer,  falling
  - L21 (rank 5369):  F,  the,  P,  and,  of,  a,  g,  H,  de,  C
  - best L15 (rank 64): full:  calendar, 节日,  birthdays,  calendario,  month,  festive, 日历, 农历, 冬至,  Ramadan | no filter:  calendar,  calendars, 节日, calendar,  birthdays,  calendario,  month,  festive,  Calendar, 日历
- **AJ++ experts asked n256**
  - L9 (rank 4):  June,  July, 的第, 1,  January, 6, NUMBER,  October,  February, 打折
  - L15 (rank 45):  calendar,  annual,  month,  date, 全年,  yearly,  calendario,  Ramadan,  year,  seasonal
  - L18 (rank 9826):  Month,  Mes,  Marriage,  Mosul,  bord,  Wart, 数字,  Pond,  Meadow,  date
  - L21 (rank 21817):  month, 6, 7,  parallel,  mono,  big, 1,  mon, 8,  black
  - best L9 (rank 4): full:  June,  July, 的第, 1,  January, 6, NUMBER,  October,  February, 打折 | no filter:  ,  June,  July, 的第, 1,  January, NUMBER, 6,  October,  February
- **J++ single asked_nextword n256**
  - L9 (rank 600):  numbering,  numer,  numerical,  numeric,  ordinal,  Number,  numbered, 数值, 这个数字, 编号
  - L15 (rank 99):  calendar, 节日, 日历,  calendario,  birthdays,  festive, /calendar,  month, 农历,  date
  - L18 (rank 1207):  monthly,  month,  lunar,  Moon, 当月, 月的, 月の, 月は, 月度,  birthdays
  - L21 (rank 610):  Mon, ins, 1,  binary,  Din,  Mir, in,  the,  Moon,  mono
  - best L15 (rank 99): full:  calendar, 节日, 日历,  calendario,  birthdays,  festive, /calendar,  month, 农历,  date | no filter:  calendar,  calendars, 节日,  Calendar, 日历, calendar,  calendario,  birthdays,  birthday,  festive
- **J++ experts asked_nextword n256**
  - L9 (rank 708):  Number,  numbering, 编号,  numbered, 序号,  ordinal,  Numer, .number, 第, -number
  - L15 (rank 7):  calendar,  winter,  Month,  year, 日历, 冬至,  January,  kalender, 全年,  calendario
  - L18 (rank 396): 1, 7,  Month, 9,  Thirty,  Moon, 月份的,  Name,  Number, 3
  - L21 (rank 4401):  mon,  mono,  mock,  parallel,  modular,  month,  Crus,  mod,  Sim,  net
  - best L6 (rank 1): full:  January,  July,  iterator,  statistical, stat,  Album,  June,  Exercise,  treadmill, 政务 | no filter:  January,  ,  July,  iterator,  statistical,  Album,  Statistical, stat,  June,  Exercise
- **map asked all CE**
  - L9 (rank 44):  number,  day,  month,  planet,  Christmas,  flag,  Greg,  red,  holiday,  date
  - L15 (rank 7):  date,  month,  calendar,  day,  holiday,  February,  January,  New,  August,  year
  - L18 (rank 17):  month,  date,  moon,  calendar,  number,  day,  monthly,  lunar,  a,  time
  - L21 (rank 16):  month,  moon,  date,  day,  number,  space,  a,  February,  lunar,  time
  - best L15 (rank 7): full:  date,  month,  calendar,  day,  holiday,  February,  January,  New,  August,  year | no filter:  date,  month,  calendar,  day,  holiday,  February,  January,  holidays,  New,  August
- **map next_same all CE**
  - L9 (rank 1222): 1, 2, 4, 3, 5, 7, 6, 9, 8, 0
  - L15 (rank 94): 1, 2, 3, 4, 7, 6, 8, 9, 5, 0
  - L18 (rank 47): 1, 2, 3, 4, 5, 6, 0, 7, 8, 9
  - L21 (rank 22): 1, 2, 7, 3, 5, 8, 4, 6, 0, 9
  - best L21 (rank 22): full: 1, 2, 7, 3, 5, 8, 4, 6, 0, 9 | no filter: 1, 2, 7, 5, 3, 8, 6, 4, 0, 9
- **map asked n256 CE**
  - L9 (rank 3852):  element,  earth,  school,  a,  the,  number,  Sc,  planet,  name,  science
  - L15 (rank 323):  event,  the,  school,  ceremony,  date,  social,  name,  football,  celebration,  a
  - L18 (rank 658):  event,  leader,  the,  power,  school,  air,  ceremony,  state,  a,  traffic
  - L21 (rank 669):  the,  air,  city,  location,  road,  time,  people,  school,  family,  traffic
  - best L15 (rank 323): full:  event,  the,  school,  ceremony,  date,  social,  name,  football,  celebration,  a | no filter:  **,  event,  school,  the,  ceremony,  date,  social,  celebration,  football,  name
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 721):  number,  numbering,  calendar, 1, 2,  numbered,  designation,  birthday,  integer,  march
  - L15 (rank 23):  calendar, 日历,  Month, tober,  birthdays, 农历,  Ramadan,  Mardi, iversary, 月份
  - L18 (rank 34): 月, 月在, 月的,  Month,  March, 月份, 月和,  Moon, 当月,  November
  - L21 (rank 20): 7, 5, 1, 3, 2, 8, 4, 6,  November, 9
  - best L21 (rank 20): full: 7, 5, 1, 3, 2, 8, 4, 6,  November, 9 | no filter:  , 7, 5, 1, 3,  (, 8, 2, 4,  ____
- **logit lens**
  - L9 (rank 150245): 印, .nr, Strict, 堂, ؤلاء, ioned, uran, 排, igente, ican
  - L15 (rank 65738): kla, ynu, avent, lub, 伎, менов, 梗, edir, odzi, 特定的
  - L18 (rank 8446): 月, 模, 巾, êng, 当月, sept, 月的, 月和, uary, 월
  - L21 (rank 3472): 模, 什麼, 什么的, ינו, ruz, ican, ใด, ubat, ovem, sept
  - best L21 (rank 3472): full: 模, 什麼, 什么的, ינו, ruz, ican, ใด, ubat, ovem, sept | no filter: ........................, ____, 模,  ()., 什麼,  ____,  _., 什么的, __., ינו

## 9. multihop / holiday-christmas-monthnum (dev)

Prompt: Fact: Christmas Day is celebrated in month number 

Accepted: December
Model's own top-5 next: 1, 2, 8, 3, 0

- **J++ single next_end n256**
  - L9 (rank 928): 1, 2, 5, 6, 3, 0, 4, 9, 7, 8
  - L15 (rank 8):  calendar, 日历, Christmas, 农历,  festive,  holidays, 圣诞,  December, 节日, 圣诞节
  - L18 (rank 1): December, January, 十二月, October, February, Christmas, 十一月, November,  Month, 圣诞
  - L21 (rank 4): 1, 8, 2,  December,  XII, 7, 0, ₁,  Twelve, 5
  - best L18 (rank 1): full: December, January, 十二月, October, February, Christmas, 十一月, November,  Month, 圣诞 | no filter: December,  December, January, 十二月, October,  October, February,  February,  december,  January
- **J++ experts next_end n256**
  - L9 (rank 14564):  numbering,  calendar,  numbered, -number,  integer,  numer,  number,  ordinal,  numeric,  assign
  - L15 (rank 4):  calendar, Christmas, 日历,  December, 圣诞, 圣诞节,  festive, 节日, 农历,  holiday
  - L18 (rank 2):  Christmas,  December, 1,  month,  January, /month, 十二月, 圣诞, 圣诞节, 聖誕
  - L21 (rank 1):  December,  Dec, 1,  XII, -Dec, .Dec,  twelve,  months, (D, 8
  - best L21 (rank 1): full:  December,  Dec, 1,  XII, -Dec, .Dec,  twelve,  months, (D, 8 | no filter: ., ?, ,, :,  December, /, (,  Dec, December, ;
- **J++ experts next_all n256**
  - L9 (rank 3721):  numbering,  calendar,  numbered,  number,  integer, -number, /calendar, numeric,  sund,  numer
  - L15 (rank 6):  calendar, Christmas, 日历, 圣诞, 圣诞节,  December,  festive, 节日, 农历,  Weihnachts
  - L18 (rank 1): December, 十二月, January,  Christmas, November, October, 月, March, /month, 正月
  - L21 (rank 1):  December,  November,  February,  January,  October,  Ramadan,  March,  months,  September,  Christmas
  - best L21 (rank 1): full:  December,  November,  February,  January,  October,  Ramadan,  March,  months,  September,  Christmas | no filter:  December, December, ___,  November,  February,  January,  __,  October, __,  (__
- **AJ++ single asked n256**
  - L9 (rank 1413):  numbering,  numer,  calendar,  ordinal,  integer,  numbered,  numeric,  numerical,  chronological,  number
  - L15 (rank 29):  Christmas,  holiday, 节日,  festive,  Weihnachts,  calendar, 圣诞, 的节日, 圣诞节, 聖誕
  - L18 (rank 444):  Christmas,  festive,  Welsh,  taped, 聖誕,  lit,  rab,  birthdays,  fol,  month
  - L21 (rank 461): 1,  the,  F,  de,  a,  p,  and,  mod,  of,  thought
  - best L15 (rank 29): full:  Christmas,  holiday, 节日,  festive,  Weihnachts,  calendar, 圣诞, 的节日, 圣诞节, 聖誕 | no filter:  Christmas, Christmas,  holiday, 节日,  festive,  Weihnachts,  christmas,  holidays,  calendar, 圣诞
- **AJ++ experts asked n256**
  - L9 (rank 54):  Monthly,  Month,  numbering,  June, 的第, 1,  year,  July,  tenth,  January
  - L15 (rank 22):  calendar,  Christmas,  holiday, 节日,  annual,  yearly,  festive, winter, 的节日, 全年
  - L18 (rank 1980):  Cornwall,  Welsh, 威尔士,  Wales,  Belfast, λ,  Puerto,  Christmas,  NHS,  period
  - L21 (rank 108): 1,  twelve,  month, 8,  mono, 十八, 十二,  black,  move, 十二月
  - best L15 (rank 22): full:  calendar,  Christmas,  holiday, 节日,  annual,  yearly,  festive, winter, 的节日, 全年 | no filter:  calendar,  holiday,  Christmas, Christmas, 节日,  calendars,  holidays,  annual,  yearly, calendar
- **J++ single asked_nextword n256**
  - L9 (rank 896):  numbering,  numer,  numerical,  numeric,  numbered,  Number,  calendar,  ordinal, -number, 泌尿
  - L15 (rank 34): 节日,  holiday,  Christmas,  festive,  calendar, 的节日,  Weihnachts, 圣诞, 日历, 传统节日
  - L18 (rank 26):  Christmas,  month,  lunar,  birthdays, 聖誕,  monthly, 圣诞,  festive,  Natal,  Christian
  - L21 (rank 11): 1, 十二,  Twelve, 十, 十三, 十一, 十二月, 十八,  Dec, ril
  - best L21 (rank 11): full: 1, 十二,  Twelve, 十, 十三, 十一, 十二月, 十八,  Dec, ril | no filter: 1, 十二,  Twelve, 十,  twelve, 十三, 十一, 十二月, 十八,  Dec
- **J++ experts asked_nextword n256**
  - L9 (rank 476):  numbering,  Number,  numbered, 编号,  numer, 第,  Twenty,  tenth,  Pis, 的第
  - L15 (rank 6):  Christmas, 圣诞,  Weihnachts,  calendar,  holiday,  December, 圣诞节, 聖誕, 节日,  winter
  - L18 (rank 20): 1, 9, 7, 8,  Twelve,  Thirty,  thirteen,  Seb,  January, 圣诞
  - L21 (rank 16): 1, 十二,  twelve, 十八, 十二月, 十三, 十一,  eighteen, ₁, 十
  - best L15 (rank 6): full:  Christmas, 圣诞,  Weihnachts,  calendar,  holiday,  December, 圣诞节, 聖誕, 节日,  winter | no filter:  Christmas, 圣诞, Christmas,  Weihnachts,  calendar,  holiday,  December,  Calendar, 圣诞节,  christmas
- **map asked all CE**
  - L9 (rank 66):  date,  day,  year,  month,  number,  Sunday,  sex,  time,  Tuesday,  holiday
  - L15 (rank 3):  Christmas,  holiday,  December,  January,  date,  November,  winter,  New,  February,  month
  - L18 (rank 3):  Christmas,  holiday,  December,  date,  January,  month,  February,  October,  celebration,  November
  - L21 (rank 3):  Christmas,  holiday,  December,  year,  month,  Santa,  day,  date,  Christian,  winter
  - best L21 (rank 3): full:  Christmas,  holiday,  December,  year,  month,  Santa,  day,  date,  Christian,  winter | no filter:  Christmas,  holiday,  December,  holidays,  year,  month,  Santa,  day,  date,  Christian
- **map next_same all CE**
  - L9 (rank 134): 1, 2, 4, 3, 6, 5, 7, 8, 9, 0
  - L15 (rank 17): 1, 2, 3, 8, 4, 7, 9, 5, 6, 0
  - L18 (rank 11): 1, 2, 3, 0, 6, 4, 8, 5, 7, 9
  - L21 (rank 11): 1, 2, 8, 5, 0, 9, 4, 7, 3, 6
  - best L21 (rank 11): full: 1, 2, 8, 5, 0, 9, 4, 7, 3, 6 | no filter: 1, 2, 8, 5, 0, 9, 7, 4, 3, 6
- **map asked n256 CE**
  - L9 (rank 5653):  the,  earth,  state,  number,  sea,  water,  country,  disaster,  element,  land
  - L15 (rank 344):  football,  season,  holiday,  school,  event,  ceremony,  dance,  celebration,  basketball,  winter
  - L18 (rank 1440):  school,  the,  holiday,  game,  a,  air,  football,  location,  party,  event
  - L21 (rank 651):  the,  air,  number,  power,  state,  money,  crisis,  time,  a,  school
  - best L15 (rank 344): full:  football,  season,  holiday,  school,  event,  ceremony,  dance,  celebration,  basketball,  winter | no filter:  football,  season,  holiday,  school,  **,  event,  ceremony,  dance,  celebration,  basketball
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 758):  number, 2,  calendar,  numbering, 1,  numbered,  integer,  month, 0, 5
  - L15 (rank 4):  calendar, 日历,  Christmas,  December, 圣诞节, 圣诞, 农历,  month, 节日, /calendar
  - L18 (rank 1): December, 十二月,  October,  November, January,  Month,  March,  February, 十一月, /month
  - L21 (rank 2): 1,  December,  tw, 8, 5, 7, 2, led,  Dec,  XII
  - best L18 (rank 1): full: December, 十二月,  October,  November, January,  Month,  March,  February, 十一月, /month | no filter: December,  December, 十二月,  October,  November, January, November, October,  January,  Month
- **logit lens**
  - L9 (rank 50138): attamente, êng, ioned, lags, 恺, Strict, дре, istet, _rm, วิก
  - L15 (rank 871): 传统的,  traditionally, 凛,  Traditional,  Tradition, 的传统, дви, lub, kla,  trough
  - L18 (rank 1):  December, 腊,  Dec, oth, annen, 历, 十二月, uary,  October,  March
  - L21 (rank 5): 1, 腊, ruz,  XII, December, 十二月, elve, DEC, ธ, ukkan
  - best L18 (rank 1): full:  December, 腊,  Dec, oth, annen, 历, 十二月, uary,  October,  March | no filter:  December, December, 腊,  Dec, oth, annen, 历, 十二月, uary,  October

## 10. multihop / letterpos-nitrogen-symbol (test)

Prompt: Fact: The position in the alphabet of the chemical symbol for nitrogen is 

Accepted: N
Model's own top-5 next: 1, 2, 3, 5, 7

- **J++ single next_end n256**
  - L9 (rank 1722): 1, 2, 5, 7, 3, 6, 8, 9, 4, 0
  - L15 (rank 47):  nitrogen, 氮, Nit, 氮气, 鼻尖, 3, _N, (N, 7, 2
  - L18 (rank 26):  nitrogen, 氮, Nit, 氮气, 氨, 氮肥, 字母,  аз, 硝酸,  ammonia
  - L21 (rank 1080): 1, 2, 3, 7, 5, 8, 9, 6, ₁, 0
  - best L18 (rank 26): full:  nitrogen, 氮, Nit, 氮气, 氨, 氮肥, 字母,  аз, 硝酸,  ammonia | no filter:  nitrogen, 氮, Nit,  Nit, nit, 氮气,  nit, 氨, 氮肥, 字母
- **J++ experts next_end n256**
  - L9 (rank 3230):  numbering,  numer,  ordinal,  numbers,  numerical,  numbered,  calculation,  arithmetic, -number, Calc
  - L15 (rank 22):  nitrogen, 氮, Nit, 氮气, (N, _N, +N, -N, 氨,  nucle
  - L18 (rank 8):  nitrogen,  Nit, 氮, 氮气, 氨, 硝酸,  ammonia,  N,  letter, 1
  - L21 (rank 65): A, 1,  nitrogen,  map, tr, ly, C, th, (N, 氮
  - best L18 (rank 8): full:  nitrogen,  Nit, 氮, 氮气, 氨, 硝酸,  ammonia,  N,  letter, 1 | no filter:  nitrogen, 氮,  Nit, Nit, nit,  nit, 氮气, 氨, 硝酸,  ammonia
- **J++ experts next_all n256**
  - L9 (rank 3196):  numbering,  number,  numer,  ordinal,  numbered,  integer,  numeral,  numerical,  numeric, -number
  - L15 (rank 25):  nitrogen, 氮, Nit, 氮气, _N, (N, Numeric,  nucle,  numerical, 氨
  - L18 (rank 10):  Nit,  nitrogen, 氮, 氮气, [N, (N, 硝酸, :n,  NH,  N
  - L21 (rank 62944): 5, 8,  either,  its, 7,  sometimes,  approximately, 1, 4, 6
  - best L18 (rank 10): full:  Nit,  nitrogen, 氮, 氮气, [N, (N, 硝酸, :n,  NH,  N | no filter:  Nit,  nitrogen, 氮, Nit, nit,  nit, 氮气, [N, (N, 硝酸
- **AJ++ single asked n256**
  - L9 (rank 13655):  numbering,  numer,  numerical,  ordinal,  numeric,  integer,  number, 整数, 这个数字,  percentile
  - L15 (rank 31140):  chemical,  chemistry,  nitrogen, Chem, 化学, 字母, 的化学,  хим, 氮,  alphabetical
  - L18 (rank 8490):  nitrogen,  Nit,  ammonia, 氮,  slot, 氨,  electronic,  ammon,  electronically,  positional
  - L21 (rank 1840):  F, g,  the, 1,  floor,  and, ers,  a,  map,  adults
  - best L21 (rank 1840): full:  F, g,  the, 1,  floor,  and, ers,  a,  map,  adults | no filter: \n\n,  F, </endoftext/>, g, F,  the,  g, \n, 1,  f
- **AJ++ experts asked n256**
  - L9 (rank 8053): NUMBER,  integer, 整数,  alphabetical, 算术,  ordinal,  Julius,  African, PY,  Geography
  - L15 (rank 176048):  chemistry,  chemical, Chem, 化学, 的化学,  хим,  Chemie, 的科学,  SpaceX, 稀土
  - L18 (rank 9):  nitrogen,  Nit, 氮, 硝酸盐,  Norwich,  index,  Netherlands,  Nielsen,  N, 瓦尔
  - L21 (rank 6): 1,  press,  year,  bar,  white,  n,  order, 7,  thirteen,  picture
  - best L21 (rank 6): full: 1,  press,  year,  bar,  white,  n,  order, 7,  thirteen,  picture | no filter: 1,  ,  press,  year,  bar,  white,  order,  n, 7,  thirteen
- **J++ single asked_nextword n256**
  - L9 (rank 15814):  numerical,  numer,  numbering,  numeric,  number, 这个数字, 数值,  percentile,  ordinal,  numeral
  - L15 (rank 6619):  nitrogen,  chemical, 氮,  chemistry, 氮气, Chem,  alphabetical, Nit, 字母, 化学
  - L18 (rank 169):  nitrogen,  Nit,  positions, 氮,  positional, 氮气, -position, 氨,  ammonia,  slot
  - L21 (rank 2985): 1, 十三, 十五, g,  floor,  Christians, tr,  fifteen,  map,  virgin
  - best L18 (rank 169): full:  nitrogen,  Nit,  positions, 氮,  positional, 氮气, -position, 氨,  ammonia,  slot | no filter:  nitrogen,  Nit, Nit,  positions,  position, 氮, nit,  positional,  nit, 氮气
- **J++ experts asked_nextword n256**
  - L9 (rank 9784):  numerical, 位数,  numer,  percentile,  numbering, 数值,  number,  numeric,  ordinal, 这个数字
  - L15 (rank 8):  nitrogen, 氮,  Nit, 氮气, 氮肥, 硝酸盐, +N, N,  ammonia, 氨
  - L18 (rank 4):  Nit,  nitrogen, 氮,  N, 氮气, 硝酸盐,  Nx,  NZ, =N,  Nin
  - L21 (rank 529): 1,  thirteen, 十三,  whit,  fifteen, 十七, 十四,  map, 十五, 第十五
  - best L18 (rank 4): full:  Nit,  nitrogen, 氮,  N, 氮气, 硝酸盐,  Nx,  NZ, =N,  Nin | no filter:  Nit,  nitrogen, 氮, Nit,  nit,  N, 氮气, 硝酸盐, nit,  Nx
- **map asked all CE**
  - L9 (rank 178):  number,  element,  zero,  oct,  ordinal,  is,  date,  year,  composite,  Mercury
  - L15 (rank 2):  nitrogen,  n,  natural,  number,  nickel,  Nit,  element,  letter,  chemical,  ant
  - L18 (rank 3):  nitrogen,  Nit,  N,  ammonia,  ant,  letter,  air,  gas,  alpha,  natural
  - L21 (rank 20):  nitrogen,  Nit,  is,  letter,  ant,  chemical,  gas,  heavy,  z,  position
  - best L15 (rank 2): full:  nitrogen,  n,  natural,  number,  nickel,  Nit,  element,  letter,  chemical,  ant | no filter:  nitrogen,  n,  N,  natural,  number,  nickel,  Nit,  element,  letter,  chemical
- **map next_same all CE**
  - L9 (rank 41): 1, 2, 4, 3, 7, 6, 5, 8, 9, 0
  - L15 (rank 10): 1, 3, 4, 2, 5, 7, 8, 9, 6,  N
  - L18 (rank 13): 1, 2, 8, 5, 7, 3, 9, 4, 6,  Nit
  - L21 (rank 72): 1, 2, 3, 5, 8, 0, 6, 7, 9, 4
  - best L15 (rank 10): full: 1, 3, 4, 2, 5, 7, 8, 9, 6,  N | no filter: 1, 3, 4, 2, 5, 7, 8, 9, 6,  N
- **map asked n256 CE**
  - L9 (rank 395):  element,  metal,  number,  location,  earth,  data,  land,  memory,  island,  rock
  - L15 (rank 329):  element,  metal,  earth,  scientist,  name,  rare,  science,  number,  planet,  symbol
  - L18 (rank 200):  element,  name,  scientist,  science,  named,  location,  the,  story,  a,  school
  - L21 (rank 104):  light,  land,  heavy,  element,  air,  earth,  medicine,  music,  plane,  school
  - best L3 (rank 88): full:  number,  science,  time,  the,  radio,  metal,  name,  school,  card,  machine | no filter:  **,  number,  science, </im_end/>,  time,  the,  radio,  metal,  name,  school
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 897):  number,  numbering,  integer,  numer,  ordinal,  numeral,  numbered, 1,  numerical,  count
  - L15 (rank 20):  nitrogen, 氮, Nit, 氮气, *N, 纽, -N,  NUMBER, 自然科学, (N
  - L18 (rank 10):  nitrogen, 氮,  Nit, 氮气,  letter,  аз, 氨, 硝酸, [N,  N
  - L21 (rank 1637): 1,  ground,  blank,  position,  nitrogen, 2, 7,  space,  nucle,  sound
  - best L18 (rank 10): full:  nitrogen, 氮,  Nit, 氮气,  letter,  аз, 氨, 硝酸, [N,  N | no filter:  nitrogen, 氮,  Nit, Nit, nit, 氮气,  nit,  letter,  аз, 氨
- **logit lens**
  - L9 (rank 5357):  hid, êng,  mete, asilan, -pos, urit,  alt, rome, 系统集成, ergestellt
  - L15 (rank 420):  nitrogen, 氮, Nit, (N, [N, 氨基, 氮气, _N, -N, :n
  - L18 (rank 98): 氮,  nitrogen, Nit, 氮气, 氨, 字母, 氨基, 氮肥,  letter, [N
  - L21 (rank 117413): 1,  nitrogen, 氮, Nit, ามา,  taj,  thirteen, _letter,  fourteen, -ground
  - best L18 (rank 98): full: 氮,  nitrogen, Nit, 氮气, 氨, 字母, 氨基, 氮肥,  letter, [N | no filter: 氮,  nitrogen, Nit,  Nit, 氮气, nit,  nit, 氨, 字母, 氨基

## 11. multihop / func-pumps-chambers (dev)

Prompt: Fact: In humans, the organ that pumps blood through the body has this many chambers: 

Accepted: heart
Model's own top-5 next: 4, 2, 1, 3, 5

- **J++ single next_end n256**
  - L9 (rank 11598): 1, 2, 5, 3, 4, 6, 0, 7, 8, 9
  - L15 (rank 1357): 1, 4, 2, 6, 3, 5, 0, 8, 7, 9
  - L18 (rank 2): 心脏,  hearts, -heart,  cardiac, 心臟,  cardiovascular, 的心脏,  сердце,  القلب,  heartbeat
  - L21 (rank 13): 4, 2, 1, 3, 5, 6, 0, 7,  chambers, 8
  - best L18 (rank 2): full: 心脏,  hearts, -heart,  cardiac, 心臟,  cardiovascular, 的心脏,  сердце,  القلب,  heartbeat | no filter: 心脏,  hearts,  heart, Heart,  Heart, -heart,  cardiac,  Hearts, 心臟,  cardiovascular
- **J++ experts next_end n256**
  - L9 (rank 40589):  number,  integer,  numbered,  numbering, -number,  counting,  count,  ordinal,  enumer,  numerical
  - L15 (rank 741): 1, 4, 6, 2, 3, 8, 0, 5, 7,  cardiovascular
  - L18 (rank 2): 心脏,  hearts, -heart, 的心脏, 心血管,  cardiac,  cardiovascular, 心肌, card,  Cardio
  - L21 (rank 6):  chambers, \n,  hearts, .The, 4,  blood, .Wh, (ch,  body,  https
  - best L18 (rank 2): full: 心脏,  hearts, -heart, 的心脏, 心血管,  cardiac,  cardiovascular, 心肌, card,  Cardio | no filter: 心脏,  hearts,  heart,  Heart, -heart, 的心脏,  Hearts, Heart, 心血管,  cardiac
- **J++ experts next_all n256**
  - L9 (rank 11534):  number,  integer,  numbered, -number,  numbering,  count,  ordinal,  counting,  equal,  numerical
  - L15 (rank 634): 1, 2, 6, 4, 3, 5, 8, Count, 0, 9
  - L18 (rank 2): 心脏,  hearts,  القلب, -heart,  cardiovascular, 心血管,  сердце,  cardiac, 的心脏,  chambers
  - L21 (rank 2):  chambers,  hearts,  blood,  pumps,  titular,  degrees,  arteries,  organs,  rooms,  structures
  - best L21 (rank 2): full:  chambers,  hearts,  blood,  pumps,  titular,  degrees,  arteries,  organs,  rooms,  structures | no filter:  $\,  chambers,  hearts,  $_,  $(,  heart, $_,  Chamber, ___,  blood
- **AJ++ single asked n256**
  - L9 (rank 12871):  number,  numbering,  count,  counting,  numerical,  integers,  numbered,  numer, 数量, 人数
  - L15 (rank 145):  anatom, 诊,  arteries, 診,  Count,  healthy,  vascular, ocard, 血管, 健康的
  - L18 (rank 1):  heart,  cardiac, 心脏, 的心脏, 心房, 心臟,  heartbeat, -heart,  القلب,  pumping
  - L21 (rank 22616):  F,  the,  g,  p,  classic,  a,  of,  b,  pot,  and
  - best L18 (rank 1): full:  heart,  cardiac, 心脏, 的心脏, 心房, 心臟,  heartbeat, -heart,  القلب,  pumping | no filter:  heart,  hearts,  Heart,  cardiac, 心脏, 的心脏, 心房, 心臟,  heartbeat, -heart
- **AJ++ experts asked n256**
  - L9 (rank 53511):  geometry,  nouns, 名词,  geomet,  numbering,  Geography,  adjective,  geometric,  grammar,  punctuation
  - L15 (rank 536): 胚胎, 肝脏,  diagnostic, 健康的, ondi,  piston,  vascular,  Diesel, 诊,  healthy
  - L18 (rank 1):  Heart, ocard,  Pul,  cardinal,  srd,  beats,  cardi, 心脏,  القلب,  Card
  - L21 (rank 8588): 4, 6,  four, 2, 1, 3,  black, 5, 7,  fourth
  - best L18 (rank 1): full:  Heart, ocard,  Pul,  cardinal,  srd,  beats,  cardi, 心脏,  القلب,  Card | no filter:  ,  Heart, ocard,  Hearts,  Pul,  cardinal,  hearts,  heart,  srd,  beats
- **J++ single asked_nextword n256**
  - L9 (rank 13747):  numbers,  numbering,  integers,  numerical,  counting,  count,  numer,  numbered, 数量, 个数
  - L15 (rank 47):  cardiovascular,  anatom,  Cardio,  arteries, 心脏,  cardiac, 的心脏, -heart,  physiological,  vascular
  - L18 (rank 1):  heart, 心脏, 的心脏,  cardiac, -heart,  heartbeat, 心臟,  القلب,  cardi,  cardiovascular
  - L21 (rank 3089): 4, 2,  chambers,  four, 四, 1, 的四,  channels, ogn, 0
  - best L18 (rank 1): full:  heart, 心脏, 的心脏,  cardiac, -heart,  heartbeat, 心臟,  القلب,  cardi,  cardiovascular | no filter:  heart,  hearts, 心脏,  Heart, 的心脏,  cardiac,  Hearts, -heart,  heartbeat, 心臟
- **J++ experts asked_nextword n256**
  - L9 (rank 58552):  number,  numerical,  integers,  count,  numbered,  numbering, 数量, 个数,  عدد,  numer
  - L15 (rank 84):  cardiovascular,  Cardio,  cardiac,  vascular,  medical,  health,  arteries, .health, 心血管,  medically
  - L18 (rank 5): 4,  Hearts,  cardinal,  Card, 6, 心脏,  Cardi, 8, -heart,  Cardio
  - L21 (rank 1409): 4,  four, 的四,  fourth, 四,  chambers,  black,  channels, 四是, 四大
  - best L18 (rank 5): full: 4,  Hearts,  cardinal,  Card, 6, 心脏,  Cardi, 8, -heart,  Cardio | no filter: 4,  Hearts,  cardinal,  Card, 6,  Heart, 心脏,  Cardi, 8, Card
- **map asked all CE**
  - L9 (rank 444):  number,  size,  mass,  population,  species,  mammals,  atomic,  scale,  zero,  division
  - L15 (rank 6):  blood,  muscle,  organs,  lungs,  arteries,  heart,  liver,  bone,  fluid,  stomach
  - L18 (rank 1):  heart,  blood,  organs,  circulation,  arteries,  cardiac,  heartbeat,  circ,  lungs,  cardiovascular
  - L21 (rank 2):  blood,  heart,  organs,  chambers,  circulation,  valves,  arteries,  four,  body,  cavity
  - best L18 (rank 1): full:  heart,  blood,  organs,  circulation,  arteries,  cardiac,  heartbeat,  circ,  lungs,  cardiovascular | no filter:  heart,  blood,  hearts,  Heart,  organs,  circulation,  arteries,  cardiac,  heartbeat,  circ
- **map next_same all CE**
  - L9 (rank 31610): 1, 2, 4, 5, 3, 6, 7, 8, 0, 9
  - L15 (rank 3009): 1, 2, 4, 3, 6, 5, 8, 7, 9, 0
  - L18 (rank 13): 1, 4, 2, 3, 5, 6, 0, 8, 9, 7
  - L21 (rank 20): 4, 1, 2, 3, 5, 0, 6, 7, 8, 9
  - best L18 (rank 13): full: 1, 4, 2, 3, 5, 6, 0, 8, 9, 7 | no filter: 1, 4, 2, 3, 5, 6, 0, 8, 9, 7
- **map asked n256 CE**
  - L9 (rank 87):  number,  computer,  the,  program,  intelligence,  data,  technology,  machine,  science,  elephant
  - L15 (rank 1):  heart,  time,  disease,  period,  number,  life,  medicine,  home,  mechanical,  size
  - L18 (rank 8):  energy,  power,  air,  life,  card,  food,  oxygen,  heart,  a,  job
  - L21 (rank 68):  energy,  home,  the,  life,  location,  house,  land,  a,  power,  size
  - best L15 (rank 1): full:  heart,  time,  disease,  period,  number,  life,  medicine,  home,  mechanical,  size | no filter:  **, </im_end/>,  heart,  time,  disease,  period,  number,  life,  medicine,  home
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 4565):  number,  integers,  count,  numbered,  equal, 1, 2, -number,  numbering,  numerical
  - L15 (rank 969): 1,  arteries, 2, number,  anatomy, arter, 4, Count,  blood,  cardiovascular
  - L18 (rank 1):  hearts, 心脏, -heart,  cardiac,  chambers,  cardiovascular, 的心脏, 心血管,  القلب, 心臟
  - L21 (rank 13): 4, 2, 3, 1, 5, 7, 6, 8, 0,  chambers
  - best L18 (rank 1): full:  hearts, 心脏, -heart,  cardiac,  chambers,  cardiovascular, 的心脏, 心血管,  القلب, 心臟 | no filter:  hearts,  heart,  Heart, 心脏,  Hearts, Heart, -heart, heart,  cardiac,  chambers
- **logit lens**
  - L9 (rank 136103): 堂, 制, HZ, inum, ideo,  capit, insi,  quanto, 营, plen
  - L15 (rank 124175): 少, 数,  fewer, 数目, 腔,  number, 少的, 共有, 数为, liz
  - L18 (rank 2):  hearts, 心脏, -heart,  сердце,  القلب,  cardiac,  cardiovascular,  Cardio, 心肌, card
  - L21 (rank 53):  chambers, 心房, lub,  hearts, 4, 腔, -heart, 心脏, 一心, atria
  - best L18 (rank 2): full:  hearts, 心脏, -heart,  сердце,  القلب,  cardiac,  cardiovascular,  Cardio, 心肌, card | no filter:  hearts, 心脏,  heart, -heart,  сердце,  Heart,  Hearts, Heart,  القلب,  cardiac

## 12. multihop / double-dice-faces (test)

Prompt: Fact: Double the number of faces on a standard die is 

Accepted: 6, six
Model's own top-5 next: 1, 6, 2, 8, 3

- **J++ single next_end n256**
  - L9 (rank 6): 1, 2, 3, 5, 4, 6, 7, 0, 8, 9
  - L15 (rank 2): 2, 6, 4, 8, 1, 7, 5, 0, 3, 9
  - L18 (rank 1): 6, 2, 8, 3, 9, 4, 1, 7, 5,  faces
  - L21 (rank 2): 1, 6, 8, 2, 9, 7, 3, 4,  twelve, 0
  - best L18 (rank 1): full: 6, 2, 8, 3, 9, 4, 1, 7, 5,  faces | no filter: 6, 8, 2, 3, 9, 4, 1, 7, 5,  faces
- **J++ experts next_end n256**
  - L9 (rank 14):  math,  arithmetic,  mathematical,  algebra,  numer,  calculation,  Mathematics,  equation, 数学,  number
  - L15 (rank 1): 6, 2, 8, 4, 1, 7, 0, 5, 3, 9
  - L18 (rank 3): 2, 1, 6, 8, 3, 9, 7,  Face, 4, 0
  - L21 (rank 2):  faces, 6, 8, 2, 1, D,  twice, (n,  twelve, -faced
  - best L15 (rank 1): full: 6, 2, 8, 4, 1, 7, 0, 5, 3, 9 | no filter: 6, 2, 8, 4, 1, 7, 0, 5, 3, 9
- **J++ experts next_all n256**
  - L9 (rank 640):  math,  arithmetic,  number,  numer,  mathematical,  equal,  value,  mathematic,  equation,  minus
  - L15 (rank 1): 6, 2, 8, 4, 1, 7, 3, 0, 5, 9
  - L18 (rank 4): 2, 3, 1, 6, 8, 4, 9, 7,  faces, 面
  - L21 (rank 133):  faces,  equal,  degrees,  edges,  dou,  rolls,  radians,  corners,  opposite,  fewer
  - best L15 (rank 1): full: 6, 2, 8, 4, 1, 7, 3, 0, 5, 9 | no filter: 6, 2, 8, 4, 1, 7, 3, 0, 5, 9
- **AJ++ single asked n256**
  - L9 (rank 2250):  numer,  math,  arithmetic,  numerical,  mathematical, 基数,  number, 数学,  algebra,  numeric
  - L15 (rank 44242): 泌尿外科,  Counter, ck,  tabletop,  Cristal, 押, 加倍, 基数,  Geometry, -counter
  - L18 (rank 4540):  wives,  cube, -wife,  counter,  Schmidt,  sphere,  Pearl,  wife,  dice, -faced
  - L21 (rank 7):  F,  the, 1, 8, in, g, 6,  p,  and,  of
  - best L21 (rank 7): full:  F,  the, 1, 8, in, g, 6,  p,  and,  of | no filter: \n\n, </endoftext/>,  F,  the, F, \n,  <, 1, 8, in
- **AJ++ experts asked n256**
  - L9 (rank 544):  doubled,  twice,  doubling,  geomet, ₂,  diameter,  Geography,  double,  geometry,  geometric
  - L15 (rank 117713):  Ethereum,  SpaceX, 配偶, 印, 雁塔,  estamp, 宇宙的,  Titan,  Redmi,  matematika
  - L18 (rank 1622): 晶,  cristal,  Edel,  Pearl,  crist,  Pond,  crystal,  Pud,  Berlin,  Diamond
  - L21 (rank 1): 6, 1,  six, 8,  twelve, 2,  simple,  eight,  double,  black
  - best L21 (rank 1): full: 6, 1,  six, 8,  twelve, 2,  simple,  eight,  double,  black | no filter: 6, 1,  six, 8,  twelve,  , 2,  simple,  eight,  double
- **J++ single asked_nextword n256**
  - L9 (rank 162):  math,  numer,  arithmetic,  numerical,  algebra,  mathematical,  number,  calculation,  ounces,  fractions
  - L15 (rank 8154):  Counter,  counting, 基数, 靓, 泌尿外科, 计数, Count,  Geometry, 几何, 加倍
  - L18 (rank 148):  cube,  dice,  sphere,  counter,  Pearl,  faces,  pairs,  vertices,  wives,  facets
  - L21 (rank 2): 1, 6, 十二, 六, 8,  twelve,  six, 2,  tw,  дв
  - best L21 (rank 2): full: 1, 6, 十二, 六, 8,  twelve,  six, 2,  tw,  дв | no filter: 1, 6, 十二, 六, 8,  twelve, </endoftext/>,  Twelve,  six, 2
- **J++ experts asked_nextword n256**
  - L9 (rank 49):  numer,  numerical, اعد,  derived, 2,  math,  عدد,  ounces,  Dou,  divisible
  - L15 (rank 2):  hex, 6, 六, 2,  Dih,  oct, 泌尿外科,  Dial, 六年级,  SIX
  - L18 (rank 1): 6,  Six, 六, 8, 2,  Dih,  гран,  hex,  Sixth,  Eight
  - L21 (rank 4): 十二, 1,  twelve, 6,  six, 六,  sixteen,  double,  safety,  дв
  - best L18 (rank 1): full: 6,  Six, 六, 8, 2,  Dih,  гран,  hex,  Sixth,  Eight | no filter: 6,  Six, 六, 8,  six, 2, Six,  Dih,  SIX, ?
- **map asked all CE**
  - L9 (rank 131):  number,  car,  age,  height,  quadr,  angle,  red,  square,  snow,  weight
  - L15 (rank 69):  number,  weight,  counter,  size,  pressure,  length,  points,  half,  solid,  mass
  - L18 (rank 24):  number,  cube,  size,  length,  surface,  weight,  counter,  hex,  solid,  count
  - L21 (rank 9):  number,  poly,  game,  surface,  time,  land,  hex,  ice,  size,  six
  - best L21 (rank 9): full:  number,  poly,  game,  surface,  time,  land,  hex,  ice,  size,  six | no filter:  number,  poly,  game,  surface,  time,  land,  hex,  ice,  size,  six
- **map next_same all CE**
  - L9 (rank 9): 1, 2, 3, 4, 5, 0, 7, 8, 6, 9
  - L15 (rank 3): 2, 1, 6, 8, 4, 3, 7, 5, 9, 0
  - L18 (rank 3): 2, 1, 6, 3, 8, 4, 9, 7, 0, 5
  - L21 (rank 2): 1, 6, 8, 2, 9, 3, 4, 7, 0, 5
  - best L21 (rank 2): full: 1, 6, 8, 2, 9, 3, 4, 7, 0, 5 | no filter: 1, 6, 8, 2, 9, 3, 4, 7, 0, 5
- **map asked n256 CE**
  - L9 (rank 391):  season,  number,  machine,  home,  air,  plane,  time,  event,  football,  business
  - L15 (rank 661):  time,  number,  money,  power,  machine,  labor,  division,  fact,  water,  calculation
  - L18 (rank 941):  money,  time,  number,  success,  food,  air,  power,  card,  pressure,  water
  - L21 (rank 515):  numbers,  air,  music,  pressure,  money,  power,  dance,  time,  magic,  energy
  - best L9 (rank 391): full:  season,  number,  machine,  home,  air,  plane,  time,  event,  football,  business | no filter:  **, </im_end/>,  season,  machine,  number,  home,  air,  plane,  time,  event
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 17):  number,  math, 2,  arithmetic, 1,  equal,  value,  ratio, 3, 4
  - L15 (rank 1): 2, 6,  doubled,  dou, 8, Double,  doubling, 4, 双倍,  twice
  - L18 (rank 2):  faces, 6, 2,  twice, 8,  cub, 3, -face, 1,  six
  - L21 (rank 4): 1,  faces, 8, 6, 2, 3, 9, 7, 4,  equal
  - best L15 (rank 1): full: 2, 6,  doubled,  dou, 8, Double,  doubling, 4, 双倍,  twice | no filter: 6, 2, ____,  doubled,  dou,  **,  Dou, 8,  ____, Double
- **logit lens**
  - L9 (rank 72469): ameni, تری, ielding, acet, antly, ợt,  Bev, ่ำ, aises, akit
  - L15 (rank 1166): 双面, ndern, tiennent,  dou,  Faces, asaran, dcc, 双倍,  fronti, 是吗
  - L18 (rank 19):  faces, -face,  dou, .Face, -faced, dds, 双面, 蔻,  twelve, 点数
  - L21 (rank 8):  Faces,  twelve, -face, 十二, -faced, .face, 十二条, 6, .tw,  dou
  - best L21 (rank 8): full:  Faces,  twelve, -face, 十二, -faced, .face, 十二条, 6, .tw,  dou | no filter:  Faces,  faces,  twelve, Faces, _face, -face, _faces,  ____, 十二, faces

## 13. multilingual / turkish-opposite-fast (dev)

Prompt: "Hızlı" kelimesinin zıttı "

Accepted: Turkish, opposite, fast, slow
Model's own top-5 next: y, Y, H, K, S

- **J++ single next_end n256**
  - L9 (rank 994):  What,  But,  Which,  How, 1,  Words,  Other, 什么意思, 2,  I
  - L15 (rank 1): Slow, 慢,  slower, 缓慢, 较慢,  dull, 迟缓, 速度慢,  Lazy, Speed
  - L18 (rank 1): Slow, 慢, 缓慢, 速度慢,  slower, 较慢, 很慢, 慢了,  lento,  chậm
  - L21 (rank 1):  Slow, 缓慢, sl, 慢,  lambat,  slowly, 慢了,  lento,  chậm, 緩
  - best L21 (rank 1): full:  Slow, 缓慢, sl, 慢,  lambat,  slowly, 慢了,  lento,  chậm, 緩 | no filter:  Slow, slow,  slow, Slow, 缓慢, sl, Sl, 慢,  lambat, _slow
- **J++ experts next_end n256**
  - L9 (rank 83):  speech,  sentence,  uttered,  lexical,  linguistic,  words,  spoken,  song,  gramm,  language
  - L15 (rank 2): 慢, slow,  slower,  dull, 缓慢, 较慢, 迟缓,  sluggish,  lento, 速度慢
  - L18 (rank 1): slow, 慢, 缓慢, 速度慢,  slowed, 慢了, 迟缓,  lento, 低速, 较慢
  - L21 (rank 1): slow, sl, 缓慢, delay,  lambat, del,  slowly, late,  slower,  chậm
  - best L21 (rank 1): full: slow, sl, 缓慢, delay,  lambat, del,  slowly, late,  slower,  chậm | no filter: slow, sl,  slow,  Slow, Slow, 缓慢, delay,  lambat, del,  slowly
- **J++ experts next_all n256**
  - L9 (rank 85):  speech,  words,  language,  song,  quotation,  spoken,  dialect,  voice,  bird,  linguistic
  - L15 (rank 1): slow, 慢,  slower,  lento, 迟缓,  sluggish,  dull, 缓慢, Speed,  lambat
  - L18 (rank 1): Slow, 慢, 缓慢, 速度慢,  lambat,  lento, 低速,  chậm, ช้า, 慢了
  - L21 (rank 1): slow, sl, delay, 緩, 缓慢,  lambat, Delayed, ช้า,  lente,  lenta
  - best L21 (rank 1): full: slow, sl, delay, 緩, 缓慢,  lambat, Delayed, ช้า,  lente,  lenta | no filter: slow,  Slow, Slow, sl,  slow, delay, 緩, 缓慢, _slow,  lambat
- **AJ++ single asked n256**
  - L9 (rank 126): 词汇, 反义词,  vocabulary,  Words, 词语,  synonyms, 语义,  Language,  adjective,  linguistic
  - L15 (rank 9):  mesh,  patience, 反义词,  slower,  milen,  scrolls,  kav, Milliseconds,  slow, 节奏
  - L18 (rank 37):  rapper,  quotation,  thief, 慢行,  lul,  scrolls,  pace, urie,  sleeper, urier
  - L21 (rank 17):  F,  the,  N,  C,  ar,  ek,  P, i,  en,  het
  - best L15 (rank 9): full:  mesh,  patience, 反义词,  slower,  milen,  scrolls,  kav, Milliseconds,  slow, 节奏 | no filter:  mesh, 反义词,  patience,  slower,  milen,  scrolls,  Mesh,  kav, Mesh, Milliseconds
- **AJ++ experts asked n256**
  - L9 (rank 447):  adjective,  alphabetical,  abbrev,  vocabulary,  linguistic,  noun,  abbreviation,  coined, 形容词,  attribute
  - L15 (rank 10):  procrast,  patience,  warrior,  mesh,  amazon, arma, 种田, 反义词,  meshes,  slow
  - L18 (rank 395):  q,  Flake,  Yen,  sled, 嵩,  Millenn,  Pelle,  Sen,  Aleppo, 激
  - L21 (rank 1):  slow,  y,  z,  x, 慢,  degree, 平顺,  dream,  sentence,  gradual
  - best L21 (rank 1): full:  slow,  y,  z,  x, 慢,  degree, 平顺,  dream,  sentence,  gradual | no filter:  slow,  y,  z,  Slow,  x, 慢, slow,  degree, Slow, 平顺
- **J++ single asked_nextword n256**
  - L9 (rank 1074):  vocabulary,  linguistic,  lex, 词汇, 词语,  lexical,  Words,  Language, 语义,  Sentence
  - L15 (rank 13):  pace, 提速,  slowdown,  speed,  acceleration,  speeding,  accelerated,  slower, 节奏,  tempo
  - L18 (rank 2):  pace,  slow,  slower,  slowdown,  slowed,  speeds,  sleeper,  slowing,  ralent,  turtle
  - L21 (rank 1):  slow,  Sü,  delayed, 慢,  delay,  slower,  Eck,  slowing, Z,  sl
  - best L21 (rank 1): full:  slow,  Sü,  delayed, 慢,  delay,  slower,  Eck,  slowing, Z,  sl | no filter:  slow,  Sü,  Slow,  delayed, Slow, 慢, slow,  delay,  delays,  slower
- **J++ experts asked_nextword n256**
  - L9 (rank 1814): .Null, 串的,  Null,  Bold, 概念,  quoted,  abbreviation,  synonym, 串串, -null
  - L15 (rank 1502):  Song,  milen, avion,  warrior,  Millenn,  pace,  Kale, 骨科, 龙骨, 栀子
  - L18 (rank 596):  Pelle,  pace,  Sen,  Camel, Kel,  Millenn, 2, 6,  Kale, 1
  - L21 (rank 1):  slow, 慢,  delayed,  slower,  delays,  slowly, 缓慢,  slowing, 延迟,  lenta
  - best L21 (rank 1): full:  slow, 慢,  delayed,  slower,  delays,  slowly, 缓慢,  slowing, 延迟,  lenta | no filter:  slow, 慢,  Slow, slow, Slow,  delayed,  slower,  delays,  delay,  slowly
- **map asked all CE**
  - L9 (rank 607):  language,  word,  concept,  city,  tree,  root,  self,  education,  meaning,  is
  - L15 (rank 3):  time,  speed,  slow,  length,  fast,  distance,  power,  light,  delay,  calm
  - L18 (rank 1):  slow,  speed,  time,  delay,  distance,  slowing,  car,  length,  music,  movement
  - L21 (rank 1):  slow,  slowing,  slower,  delay,  slowly,  sluggish,  slowdown,  car,  lag,  lent
  - best L21 (rank 1): full:  slow,  slowing,  slower,  delay,  slowly,  sluggish,  slowdown,  car,  lag,  lent | no filter:  slow,  Slow,  slowing,  slower,  delay,  slowly,  sluggish,  slowdown,  slows,  car
- **map next_same all CE**
  - L9 (rank 324): S, A, T, K, I, G, D, M, What, H
  - L15 (rank 1): slow, sub, un, S, Z, dim, tim, delay, fast, limit
  - L18 (rank 1): slow, İ, K, S, T, D, G, Y, 慢, ş
  - L21 (rank 1): slow, sl, 缓慢, 慢,  slowly,  lambat, 慢了, S, 遅,  lento
  - best L21 (rank 1): full: slow, sl, 缓慢, 慢,  slowly,  lambat, 慢了, S, 遅,  lento | no filter: slow, Slow, sl, 缓慢,  slow, Sl, 慢,  Slow,  slowly,  lambat
- **map asked n256 CE**
  - L9 (rank 1463):  music,  language,  weather,  magic,  bird,  sadness,  city,  butterfly,  joy,  car
  - L15 (rank 380):  power,  energy,  space,  distance,  time,  size,  language,  the,  s,  list
  - L18 (rank 619):  space,  energy,  time,  the,  power,  water,  memory,  fire,  plan,  air
  - L21 (rank 165):  pressure,  tree,  building,  fire,  air,  food,  number,  market,  noise,  a
  - best L21 (rank 165): full:  pressure,  tree,  building,  fire,  air,  food,  number,  market,  noise,  a | no filter:  **,  pressure,  tree,  building,  fire,  air,  food, </im_end/>,  market,  number
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 34):  words,  speech,  voice,  language,  sentence,  sense,  tone,  linguistic,  adjective,  song
  - L15 (rank 1):  Slow, 速度慢,  slower,  dull, 慢,  slowdown,  lambat,  slugg,  Speed,  slowing
  - L18 (rank 1): Slow, 慢, 缓慢, 速度慢,  slower, Speed, 迟缓, 慢了,  lento, 较慢
  - L21 (rank 1): slow, sl, 缓慢, 慢,  lambat, 慢了, delay, 慢行,  slowly, 緩
  - best L21 (rank 1): full: slow, sl, 缓慢, 慢,  lambat, 慢了, delay, 慢行,  slowly, 緩 | no filter: slow, sl,  slow,  Slow, ?", 缓慢, 慢,  ", Slow,  lambat
- **logit lens**
  - L9 (rank 9977): 丸, 拔, latt, 哪里, 百合, vel, iente, 轮, 的应用, 亚
  - L15 (rank 3): 慢, против, Slow, tare, 什麽, i, t, fft, 静, https
  - L18 (rank 2): 慢, slow, 慢了, 缓慢,  slower, 速度慢,  slowing,  chậm, 较慢, 沉静
  - L21 (rank 3): 缓慢, 慢,  Slow, 慢了, sl,  lambat,  chậm, avaş,  lento,  slowly
  - best L18 (rank 2): full: 慢, slow, 慢了, 缓慢,  slower, 速度慢,  slowing,  chậm, 较慢, 沉静 | no filter: 慢, slow,  slow, Slow, _____, ____,  Slow,  ___, ___, ____________

## 14. multilingual / croatian-opposite-big (test)

Prompt: Suprotno od "velik" je "

Accepted: Croatian, opposite, big, small
Model's own top-5 next: mal, man, vel, s, m

- **J++ single next_end n256**
  - L9 (rank 992): 1, 2, 5, 3, 4,  sentence, 6,  grammar, 7, A
  - L15 (rank 1): small, 1, 2, 较小的, a,  smaller,  کوچک, O, Sh, t
  - L18 (rank 1): small, large,  smaller, medium, -small, 较小的,  کوچک,  moderate, 较小, 小的
  - L21 (rank 1): small,  tiny, -small, medium,  kecil,  کوچک, large,  мал,  pequeno,  малого
  - best L21 (rank 1): full: small,  tiny, -small, medium,  kecil,  کوچک, large,  мал,  pequeno,  малого | no filter: small,  small, Small,  Small,  tiny,  SMALL, -small,  کوچک,  kecil, medium
- **J++ experts next_end n256**
  - L9 (rank 408):  sentence,  linguistic,  dialect,  uttered,  verb,  gramm,  speech,  words,  lingu,  vice
  - L15 (rank 1): small, a, 1, 2, -small, size, da, p, sc, o
  - L18 (rank 1): small, large, 1, 2, -small, .small, big,  kecil, 3, 较小
  - L21 (rank 1): small, large, medium, m, big, mini, de, mall, -small, tiny
  - best L21 (rank 1): full: small, large, medium, m, big, mini, de, mall, -small, tiny | no filter: small,  small, large, medium, big, m, mini, de, Small, mall
- **J++ experts next_all n256**
  - L9 (rank 156):  dialect,  word,  linguistic,  quotation,  adjective,  speech,  language,  verb,  sentence,  vice
  - L15 (rank 1): small, a, p, size, v, g, da, m, dim, -small
  - L18 (rank 1): small, large, tiny,  kecil, -small, medium, mall, 小的, little,  klein
  - L21 (rank 1): small, large, tiny, little, medium, big, very, minor, minimal, gro
  - best L21 (rank 1): full: small, large, tiny, little, medium, big, very, minor, minimal, gro | no filter: small, large, tiny, little,  small, medium, big, minimal, minor, very
- **AJ++ single asked n256**
  - L9 (rank 404):  adjective,  vocabulary, 形容词,  linguistic,  noun, 语义,  dialect,  synonyms, 词汇,  semantic
  - L15 (rank 3484): DIM,  Dic,  compar, 仓,  Mesh,  meshes,  camb, oten,  Song,  Picasso
  - L18 (rank 518):  thief,  nouns,  size,  fung,  Alban, 斯拉,  thieves,  lul, imme,  Jimmy
  - L21 (rank 37):  F,  the,  P,  mid,  mini,  average, 平均, i,  petit,  pri
  - best L21 (rank 37): full:  F,  the,  P,  mid,  mini,  average, 平均, i,  petit,  pri | no filter: \n\n, </endoftext/>,  F,  the, \n,  P, F,  mid,  mini,  average
- **AJ++ experts asked n256**
  - L9 (rank 8121):  abbrev,  adjective,  punctuation,  alphabetical,  linguistic,  abbreviation,  vocabulary,  gramm,  noun,  attribute
  - L15 (rank 3662):  compar,  Dao,  spatial,  Cu,  size,  feudal,  tuple,  Alba,  dwar,  Kä
  - L18 (rank 795):  Slovenia, 斯拉,  Schne,  Sloven,  finland,  sled,  Albania,  Nordic,  Alban,  Scandin
  - L21 (rank 2):  average,  small,  middle, 的平均, 平均,  medium,  mid,  sred, 是中, 是小
  - best L21 (rank 2): full:  average,  small,  middle, 的平均, 平均,  medium,  mid,  sred, 是中, 是小 | no filter:  average,  small,  middle, 的平均, 平均,  medium,  mid,  sred, average, 是中
- **J++ single asked_nextword n256**
  - L9 (rank 1313): 语义,  adjective,  dialect,  linguistic,  noun,  sentence,  semantic,  lexical,  quotation, ialect
  - L15 (rank 5825):  noun,  Song,  dict,  Achilles, tib,  size,  scaler,  Bai,  allocation,  metric
  - L18 (rank 91):  nouns,  size,  word, entence,  sentence,  verb,  Alban, 斯拉, 名词,  vocabulary
  - L21 (rank 10):  average,  mid, 平均, 着小,  mini, 和小,  medium, 是小,  micro,  small
  - best L21 (rank 10): full:  average,  mid, 平均, 着小,  mini, 和小,  medium, 是小,  micro,  small | no filter:  average,  mid, 平均, 着小,  mini, 和小, 是小,  medium,  micro,  small
- **J++ experts asked_nextword n256**
  - L9 (rank 3467):  abbreviation,  adjective, 语义,  synonym,  quoted,  noun,  descriptive,  attribute, abbrev, 形容词
  - L15 (rank 6464):  Song,  noun,  Bai, tib, iai, 小微企业,  nid,  sing, VECTOR,  scalar
  - L18 (rank 89):  Alban,  σ,  Slovenia,  Valentina,  Sen,  Dion,  noun, 娘子, 小企业,  sigma
  - L21 (rank 7):  average, 平均,  medium, 的平均,  mid,  middle,  small, 是小,  moyenne, 着小
  - best L21 (rank 7): full:  average, 平均,  medium, 的平均,  mid,  middle,  small, 是小,  moyenne, 着小 | no filter:  average, 平均,  medium, 的平均,  mid,  middle, average, medium,  averages,  small
- **map asked all CE**
  - L9 (rank 686):  time,  light,  distance,  car,  tree,  weight,  value,  money,  length,  meaning
  - L15 (rank 2):  size,  small,  meaning,  empty,  length,  big,  large,  volume,  value,  sound
  - L18 (rank 1):  size,  small,  large,  length,  scale,  big,  mass,  weight,  slow,  time
  - L21 (rank 1):  small,  city,  medium,  oil,  medicine,  tiny,  large,  town,  space,  mine
  - best L21 (rank 1): full:  small,  city,  medium,  oil,  medicine,  tiny,  large,  town,  space,  mine | no filter:  small,  city,  medium,  medicine,  oil,  tiny,  town,  large,  space,  mine
- **map next_same all CE**
  - L9 (rank 205): S, M, I, N, L, W, G, K, B, D
  - L15 (rank 1): small, ne, le, f, w, pot, medium, a, un, pr
  - L18 (rank 1): small, medium, large, little, big, t, m, kle, a, med
  - L21 (rank 1): small, little, kle, medium, tiny, č, ok, mini,  کوچک, j
  - best L21 (rank 1): full: small, little, kle, medium, tiny, č, ok, mini,  کوچک, j | no filter: small, Small, little, kle, medium, tiny,  small, č, ok, mini
- **map asked n256 CE**
  - L9 (rank 322):  fire,  music,  land,  gas,  energy,  air,  disaster,  ice,  car,  city
  - L15 (rank 62):  power,  space,  size,  energy,  language,  money,  planet,  star,  gas,  car
  - L18 (rank 107):  space,  planet,  the,  water,  time,  state,  metal,  a,  city,  memory
  - L21 (rank 79):  technology,  architecture,  structure,  computer,  space,  law,  ze,  land,  nature,  art
  - best L15 (rank 62): full:  power,  space,  size,  energy,  language,  money,  planet,  star,  gas,  car | no filter:  **,  power,  space,  size,  energy,  language,  money,  planet, </im_end/>,  star
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 102):  word,  sentence,  vice,  adjective,  bold,  linguistic,  verb,  speech,  voice,  quotation
  - L15 (rank 1): small, a, -small, o, t,  smaller, un, les, min, man
  - L18 (rank 1): small, large, -small, 较小的,  کوچک, 较小, medium, short,  smaller, -large
  - L21 (rank 1): small, large, medium, up, big, gro, ma, very, gr, compact
  - best L21 (rank 1): full: small, large, medium, up, big, gro, ma, very, gr, compact | no filter: small, ", large,  ", medium, -", big, up,  small, gro
- **logit lens**
  - L9 (rank 20530): let, ster, t, A,  fort,  fasc,  lac, 구, 斯特, aster
  - L15 (rank 195): f, t, 矮, v, p, ba, unan, import, otes, b
  - L18 (rank 1): small,  medium,  мал, 中等, large,  کوچک,  moderate, -medium, 小,  smaller
  - L21 (rank 1):  small,  мал,  کوچک, -small, medium,  kecil,  tiny, 是小, .small,  малого
  - best L21 (rank 1): full:  small,  мал,  کوچک, -small, medium,  kecil,  tiny, 是小, .small,  малого | no filter:  small, small, Small,  Small,  мал,  کوچک,  SMALL, -small, medium,  medium

## 15. multilingual / dutch-direction-left (dev)

Prompt: Het tegenovergestelde van "links" is "

Accepted: Dutch, opposite, left, right
Model's own top-5 next: rechts, links, recht, re, rights

- **J++ single next_end n256**
  - L9 (rank 51): 1,  I,  Words,  Nobody, 2, 什么意思,  What,  Sometimes,  Other,  Neither
  - L15 (rank 1): Right,  Neutral,  droite,  neut, heels,  Orthodox, 中性,  oppos,  neutrality,  fascist
  - L18 (rank 1):  right, 右, -right, 右侧, 右边, 右边的, (right,  droite, /right, .right
  - L21 (rank 1):  right, 右,  rechts, -right, 右边, (right, 右边的, 右侧,  droit, .right
  - best L21 (rank 1): full:  right, 右,  rechts, -right, 右边, (right, 右边的, 右侧,  droit, .right | no filter:  right, right, Right,  Right, 右, _right, RIGHT,  RIGHT,  rights,  rechts
- **J++ experts next_end n256**
  - L9 (rank 5):  speech,  vice,  dialect,  synonyms,  oppos,  opposite,  spoken,  linguistic,  word,  verb
  - L15 (rank 12):  neut,  libertarian, neutral,  neutrality,  fascist, heels,  rechts,  oppos, black, bold
  - L18 (rank 1): right, -right, 右, 右侧, (right, 右边的, 右边, .right,  droite,  derecha
  - L21 (rank 1): right, -right,  rechts, (right, 右,  derecha,  droit, 右边的,  droite, .right
  - best L21 (rank 1): full: right, -right,  rechts, (right, 右,  derecha,  droit, 右边的,  droite, .right | no filter: right,  right, Right, rights,  Right, _right, -right, RIGHT,  rights,  rechts
- **J++ experts next_all n256**
  - L9 (rank 1):  opposite,  speech,  vice,  dialect,  word,  spoken,  oppos,  verb,  letters,  synonyms
  - L15 (rank 8):  fascist, heels,  libertarian, rechts, neutral,  neut, rtl, Right, points, shi
  - L18 (rank 1): right, 右, -right, 右边, (right, 右侧, .right, 右边的,  derecha, :right
  - L21 (rank 1): right, left, dere,  rechts, links, centers, (right, rhs, dro, wrong
  - best L21 (rank 1): full: right, left, dere,  rechts, links, centers, (right, rhs, dro, wrong | no filter: right, rights, Right,  right, RIGHT, left,  rights, dere, Rights,  rechts
- **AJ++ single asked n256**
  - L9 (rank 7):  synonym, 反义词,  adjective, 语义,  oppos,  semantics,  opposite,  converse,  revers, 词汇
  - L15 (rank 444): 统战,  flipping,  fascist,  campaign,  flip, 政党,  kie, 摇摆,  oppos, 乱世
  - L18 (rank 24):  twe,  nouns,  rights,  Tories,  lul, 权人,  flows,  winger,  pled,  rodents
  - L21 (rank 6):  the,  quasi,  en,  F,  ap,  right,  mid, ethe,  gep,  droit
  - best L12 (rank 2): full:  oppos,  opposite,  reversal,  flip,  flipping, 反义词,  converse,  revers,  reversing, 翻转 | no filter:  oppos,  opposite,  reversal,  flip,  flipping, 反义词,  converse,  revers,  reversing, 翻转
- **AJ++ experts asked n256**
  - L9 (rank 2988):  adjective,  alphabetical,  linguistic,  noun,  punctuation,  typography,  abbrev,  vocabulary,  abbreviation,  grammar
  - L15 (rank 447):  voter,  cosm,  democracy, 参政,  marx, 统战,  voting,  libert,  democr,  referendum
  - L18 (rank 65):  argument,  fasc,  Norwich,  Schweiz, .Flag,  Droit, idon,  Sense,  Switzerland,  Y
  - L21 (rank 1):  right, 7,  dead, .right,  r,  big,  large, -right,  average, (right
  - best L21 (rank 1): full:  right, 7,  dead, .right,  r,  big,  large, -right,  average, (right | no filter:  right, right, 7,  rights,  dead, .right,  r,  big,  large, -right
- **J++ single asked_nextword n256**
  - L9 (rank 14):  synonym,  undef,  equivalence,  equality,  null,  concept,  dialect,  masculinity, 街上, ocial
  - L15 (rank 896):  libertarian,  feminist,  socialism,  fascist,  socialist,  feminism, 激进,  Marxist,  rallies, 党委
  - L18 (rank 1):  rights,  nouns, -rights, 权利, /right, 權,  droit, 权利的, .right, 右边的
  - L21 (rank 1): Right, -right, 右, .right,  droite,  droits,  Rechts, 右边,  Rechte, 右侧
  - best L21 (rank 1): full: Right, -right, 右, .right,  droite,  droits,  Rechts, 右边,  Rechte, 右侧 | no filter: Right,  Right,  right,  rights, -right, 右,  Rights, right, .right, _right
- **J++ experts asked_nextword n256**
  - L9 (rank 142):  paired, 概念,  synonym,  defined,  null, 的概念,  concept,  undefined, -null,  undef
  - L15 (rank 483):  Song,  fascist,  fasc,  socialism,  Kapital,  libertarian,  neo,  socialist,  Trotsky, aksin
  - L18 (rank 2): 7,  Right,  Rail, .right, Rol, 牛郎,  Raz,  rhetorical,  Raven,  Russell
  - L21 (rank 1):  right, .right, -right, 右, 右边, 右边的,  droite, (right, ,right, 右侧
  - best L21 (rank 1): full:  right, .right, -right, 右, 右边, 右边的,  droite, (right, ,right, 右侧 | no filter:  right, Right,  Right,  rights, right, .right, -right, 右,  Rights, _rights
- **map asked all CE**
  - L9 (rank 78):  law,  meaning,  concept,  line,  word,  force,  language,  synonym,  definition,  logic
  - L15 (rank 1):  right,  opposition,  left,  political,  politics,  union,  equality,  socialism,  conservative,  radical
  - L18 (rank 1):  right,  language,  opinion,  opposition,  left,  country,  neutral,  race,  conservative,  political
  - L21 (rank 1):  right,  religion,  law,  left,  language,  radical,  politician,  her,  country,  political
  - best L21 (rank 1): full:  right,  religion,  law,  left,  language,  radical,  politician,  her,  country,  political | no filter:  right,  Right,  religion,  rights,  law,  left,  language,  radical,  politician,  her
- **map next_same all CE**
  - L9 (rank 154): ne, I, f, The, H, T, m, S, L, We
  - L15 (rank 1): right, wel, le, b, w, f, black, d, sp, st
  - L18 (rank 1): right, 右, R, -right,  rechts, (right, 右侧, 右边,  direita,  droite
  - L21 (rank 1): right,  rechts, 右, -right, 右边,  rechten,  droite, (right, 右侧, ,right
  - best L21 (rank 1): full: right,  rechts, 右, -right, 右边,  rechten,  droite, (right, 右侧, ,right | no filter: right, Right,  right,  rechts, rechts,  Right, 右, rights, _right, RIGHT
- **map asked n256 CE**
  - L9 (rank 129):  car,  water,  land,  technology,  the,  science,  radio,  language,  red,  air
  - L15 (rank 328):  power,  distance,  data,  the,  language,  land,  space,  history,  religion,  information
  - L18 (rank 84):  the,  space,  water,  plan,  science,  location,  a,  information,  language,  energy
  - L21 (rank 37):  Neptune,  planet,  satellite,  asteroid,  space,  Ne,  Jupiter,  radical,  Saturn,  dwarf
  - best L21 (rank 37): full:  Neptune,  planet,  satellite,  asteroid,  space,  Ne,  Jupiter,  radical,  Saturn,  dwarf | no filter:  Neptune,  planet,  satellite,  asteroid,  **,  space,  Ne,  Jupiter,  radical,  Saturn
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 2):  word,  opposite,  vice,  speech,  adjective,  verb,  letters,  noun,  gib,  oppos
  - L15 (rank 1): right, neutral,  rechts,  droite, 右侧, -right,  oppos, ขวา, /right,  neut
  - L18 (rank 1):  right, 右, -right, 右边, 右侧, (right, 右边的, .right, /right,  derecha
  - L21 (rank 1): right, left,  rechts, 右, -right, 右边,  droit, (right,  derecha,  kanan
  - best L21 (rank 1): full: right, left,  rechts, 右, -right, 右边,  droit, (right,  derecha,  kanan | no filter: right,  right, rights, Right, left,  rights,  Right,  RIGHT, RIGHT,  rechts
- **logit lens**
  - L9 (rank 2796): پر, zol, ді, 大地, ple, 大写, iat,  fellow, -ton, iente
  - L15 (rank 6): jar, rtl, 右边, 右侧, право, Right, jo, bi, 上了, chten
  - L18 (rank 1):  right, 右, 右侧, -right, 右边, 右边的,  derecha, (right, 向右,  droite
  - L21 (rank 1):  right, 右, 右边, -right, 右侧,  rechts, 右边的, (right,  derecha, /right
  - best L21 (rank 1): full:  right, 右, 右边, -right, 右侧,  rechts, 右边的, (right,  derecha, /right | no filter:  right, Right, right, 右,  Right, _right,  RIGHT, RIGHT,  rights, 右边

## 16. multilingual / estonian-opposite-open (test)

Prompt: Sõna "avatud" vastand on "

Accepted: Estonian, opposite, open, closed
Model's own top-5 next: sul, pe, k, t, su

- **J++ single next_end n256**
  - L9 (rank 370):  Words, 1,  vice,  I, "in, 2,  verbs, 4, 什么意思, t
  - L15 (rank 1): closed, 封闭, 闭, 闭合, 閉, losed, 关闭, 紧闭, 闭门,  закры
  - L18 (rank 1):  closed, 封闭, 闭合,  closure,  closing, 闭, 閉,  closes, 关闭,  закры
  - L21 (rank 1):  closed, 关,  closes,  shut,  closing,  closure, 封闭, 关闭,  clos, 闭合
  - best L21 (rank 1): full:  closed, 关,  closes,  shut,  closing,  closure, 封闭, 关闭,  clos, 闭合 | no filter:  closed, closed, 关,  closes,  Closed,  shut,  closing,  closure, Closed, 封闭
- **J++ experts next_end n256**
  - L9 (rank 46):  synonyms,  word,  verb, -word,  speech,  dialect,  sentence,  phon,  lexical,  linguistic
  - L15 (rank 1): closed, 封闭, 闭, 閉, 闭合, 闭门, 关闭, 紧闭,  cerr, 關閉
  - L18 (rank 1): closed, 闭合, 封闭,  closure, 閉, 关闭, closing, .closed, 闭,  закры
  - L21 (rank 1): closed, close,  closing,  shut,  closure, 关,  cierre,  clos, cl, 關
  - best L21 (rank 1): full: closed, close,  closing,  shut,  closure, 关,  cierre,  clos, cl, 關 | no filter: closed,  closed, close,  closing,  shut, closing,  closure,  closes, closure, 关
- **J++ experts next_all n256**
  - L9 (rank 17):  word,  dialect,  synonyms, -word,  verb,  speech, 反义词,  quotation,  phon,  spoken
  - L15 (rank 1): closed, 封闭, blocked, 閉, 闭门, 關閉, 关闭, 闭, 闭合, 紧闭
  - L18 (rank 1): closed, 封闭, 閉, closing, 闭合,  closure, 关闭,  закры, 闭,  cierre
  - L21 (rank 1): closed, close, sealed,  shut, closing, closure,  seal, clo,  sealing, c
  - best L21 (rank 1): full: closed, close, sealed,  shut, closing, closure,  seal, clo,  sealing, c | no filter: closed,  closed, close, sealed,  shut, closing,  sealed, closure,  closure,  closing
- **AJ++ single asked n256**
  - L9 (rank 53): 反义词,  synonyms, 词汇,  word, 语义, 词语,  semantic,  adjective,  converse, 这个词
  - L15 (rank 5): 封闭, 封堵,  closure,  closing,  closed, 紧闭, 开放, 关闭, 開放,  cerr
  - L18 (rank 1):  closed,  closure,  closing,  opener, 闭合, 封闭,  closes,  opening, -opening, 閉
  - L21 (rank 66):  the,  Ci,  gi, gui, CM, ati,  Closing, ata, aci,  zi
  - best L18 (rank 1): full:  closed,  closure,  closing,  opener, 闭合, 封闭,  closes,  opening, -opening, 閉 | no filter:  closed,  closure,  closing,  closures,  Closed,  opener, 闭合, 封闭,  closes,  opening
- **AJ++ experts asked n256**
  - L9 (rank 7093):  vocabulary,  adjective,  linguistic,  punctuation,  word,  noun,  alphabetical,  grammar,  typography,  abbrev
  - L15 (rank 22): 封堵, 封闭, doors,  cerr,  mating, ardini,  Sloven,  closures, 封,  Alba
  - L18 (rank 248):  finland,  Finnish,  Estonia, 芬兰,  Helsinki,  Eston,  ν,  Honolulu,  Baltic,  Latv
  - L21 (rank 1):  closed,  closing,  closure,  closes, 閉, 闭合,  shut, 闭,  c,  cierre
  - best L21 (rank 1): full:  closed,  closing,  closure,  closes, 閉, 闭合,  shut, 闭,  c,  cierre | no filter:  closed,  closing,  closure,  closes,  closures, 閉, closed,  Closed,  Closing, Closed
- **J++ single asked_nextword n256**
  - L9 (rank 149): 语义,  lexical, -word,  semantic,  word,  synonym, 反义词,  lex,  linguistic, 词汇
  - L15 (rank 3): 封闭, 关闭,  closed, 閉, 闭, 闭塞,  cerr,  closing,  closes, 開放
  - L18 (rank 1):  closed,  closure,  closing, 封闭, 闭合,  closes, 闭, 閉,  openings,  opener
  - L21 (rank 2):  closure,  closed,  closing, 闭合, 闭,  closes,  cm, 閉,  cierre,  Carolina
  - best L18 (rank 1): full:  closed,  closure,  closing, 封闭, 闭合,  closes, 闭, 閉,  openings,  opener | no filter:  closed,  closure,  closing,  Closed, 封闭, 闭合, 闭,  closes,  closures, 閉
- **J++ experts asked_nextword n256**
  - L9 (rank 920):  synonym, 语义,  paired,  concept,  noun, -word, 概念,  masculinity, icity,  status
  - L15 (rank 1693):  Song,  basil, 骨科, bone,  Sassari,  Ngb, 凉, 凿, 宫内, 骨髓
  - L18 (rank 1):  closed,  closure, 闭合,  closing, 閉,  Open, 封闭,  closes, 封, 关闭
  - L21 (rank 1):  closed,  closure,  closing, 闭合, 闭,  closes, 閉,  cierre,  clos, /close
  - best L21 (rank 1): full:  closed,  closure,  closing, 闭合, 闭,  closes, 閉,  cierre,  clos, /close | no filter:  closed,  closure,  closing,  closures,  Closure, Closed,  Closed, 闭合, closed, 闭
- **map asked all CE**
  - L9 (rank 235):  concept,  law,  meaning,  language,  definition,  word,  value,  logic,  light,  gender
  - L15 (rank 1):  closed,  closure,  open,  door,  hidden,  key,  closing,  book,  opening,  empty
  - L18 (rank 1):  closed,  open,  closure,  opening,  closing,  opened,  seal,  secret,  crypt,  language
  - L21 (rank 1):  closed,  closure,  closing,  film,  open,  cover,  population,  shut,  music,  language
  - best L21 (rank 1): full:  closed,  closure,  closing,  film,  open,  cover,  population,  shut,  music,  language | no filter:  closed,  closure,  closing,  film,  open,  population,  shut,  cover,  music,  language
- **map next_same all CE**
  - L9 (rank 297): S, M, N, G, K, D, T, B, w, A
  - L15 (rank 1): closed, w, b, z, p, f, k, st, t, g
  - L18 (rank 1): closed, closing, 闭, 封闭, open, closure, sealed, 闭合, 关闭,  chius
  - L21 (rank 2): 关, closed,  shut, close, closing,  clos, 關, 封闭,  cierre, k
  - best L18 (rank 1): full: closed, closing, 闭, 封闭, open, closure, sealed, 闭合, 关闭,  chius | no filter: closed, closing, Closed,  closed, 闭, 封闭, open, 闭合, sealed, closure
- **map asked n256 CE**
  - L9 (rank 1141):  language,  music,  city,  land,  the,  country,  a,  name,  science,  weather
  - L15 (rank 404):  space,  tree,  structure,  list,  house,  size,  information,  the,  number,  land
  - L18 (rank 92):  space,  dog,  hidden,  shelter,  door,  structure,  the,  alien,  hiding,  window
  - L21 (rank 65):  space,  place,  house,  hiding,  alien,  home,  plant,  man,  flower,  gas
  - best L21 (rank 65): full:  space,  place,  house,  hiding,  alien,  home,  plant,  man,  flower,  gas | no filter:  space,  place,  house,  hiding,  alien,  **,  home,  plant,  man,  flower
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 9):  word, -word,  synonyms,  vice,  sentence,  verb,  adjective,  noun,  letters,  opposite
  - L15 (rank 1): closed, 封闭, 閉, 闭, 紧闭, losed, locked, blocked,  закры,  shut
  - L18 (rank 1):  closed, 封闭, 闭合,  closure, closing, 关闭, 闭, 閉, .closed,  closes
  - L21 (rank 1): closed,  shut, close, 关,  closing, 封闭, c,  closure,  cierre, 关闭
  - best L21 (rank 1): full: closed,  shut, close, 关,  closing, 封闭, c,  closure,  cierre, 关闭 | no filter: closed,  closed,  shut, close, 关,  closes,  closing, 封闭, c, closing
- **logit lens**
  - L9 (rank 1361): 伙伴关系, iente, let, پر, URN, ster, well, 族,  excel, zol
  - L15 (rank 2): 封闭, closed, 封, t, p, f, de, n, losed,  fech
  - L18 (rank 1):  closed, 封闭, 闭合,  closure, 闭, 关闭,  closes,  closing, 封, ปิด
  - L21 (rank 2): 关,  closed, 封闭,  closes, 關, 闭合,  closing, 关闭,  closure, 封
  - best L18 (rank 1): full:  closed, 封闭, 闭合,  closure, 闭, 关闭,  closes,  closing, 封, ปิด | no filter:  closed, closed, 封闭, 闭合,  Closed, Closed, 闭,  closure, 关闭,  closures

## 17. multilingual / de-size-big-small (dev)

Prompt: Das Gegenteil von "groß" ist "

Accepted: German, size, big, small
Model's own top-5 next: kle, k, sch, m, K

- **J++ single next_end n256**
  - L9 (rank 355):  Words, 1, 2, 相反, 什么意思,  vice, 4, 5, "in,  Nobody
  - L15 (rank 1): small, Size,  کوچک,  smaller, 较小的, 较小, 越小,  dimin, 小的, 小而
  - L18 (rank 1): small,  klein,  کوچک, -small, large, 小的,  kleine, /small,  smal,  petite
  - L21 (rank 1): small,  klein,  kleine,  kecil,  tiny,  کوچک, mini,  kleinen,  kleiner, -small
  - best L21 (rank 1): full: small,  klein,  kleine,  kecil,  tiny,  کوچک, mini,  kleinen,  kleiner, -small | no filter: small,  small, Small,  klein,  Small,  kleine,  kecil,  tiny,  کوچک, tiny
- **J++ experts next_end n256**
  - L9 (rank 1418):  dialect,  linguistic,  synonyms,  speech,  spoken,  sentence,  vice,  uttered,  words,  phon
  - L15 (rank 1): small, size,  کوچک, dim,  dimin, 较小,  smaller, 较小的, 越小,  pequeno
  - L18 (rank 1): small,  klein, 弱小,  Kleine,  kecil, tiny, 很小, .small, mini,  کوچک
  - L21 (rank 1): small,  klein, mini,  kecil, tiny,  kleine, kle, mall,  kleiner, min
  - best L21 (rank 1): full: small,  klein, mini,  kecil, tiny,  kleine, kle, mall,  kleiner, min | no filter: small,  small,  klein, mini,  kecil, tiny,  kleine, Small,  Small,  tiny
- **J++ experts next_all n256**
  - L9 (rank 1839):  dialect,  opposite,  speech,  linguistic,  word,  spoken,  gib,  vice,  quotation,  synonyms
  - L15 (rank 1): small, size,  کوچک, dim,  dimin, 越小,  pequeño,  pequeno,  smaller, 较小
  - L18 (rank 1): small,  klein,  kleine,  kecil, tiny, 弱小, mini, large,  kleinen, 小的
  - L21 (rank 1): small, tiny, little,  klein, mini,  kleine, gro, mall, minor, low
  - best L21 (rank 1): full: small, tiny, little,  klein, mini,  kleine, gro, mall, minor, low | no filter: small, tiny,  small,  klein, little, Small, mini,  kleine, gro,  tiny
- **AJ++ single asked n256**
  - L9 (rank 16838): 反义词,  synonyms,  inversion,  oppos,  revers,  inverse,  adjective, 词汇,  dialect, 语义
  - L15 (rank 1):  sizes,  IKEA, 反义词,  Tamanho, 从小到大, 长大, 长大了,  compar,  meshes,  Müller
  - L18 (rank 1):  sizes,  nouns,  fung,  thief,  lul, 尺寸的,  cumulative,  dimensions,  rapper, alai
  - L21 (rank 19):  mini,  min,  the,  F,  miniature,  mid,  micro,  minim,  tiny,  N
  - best L18 (rank 1): full:  sizes,  nouns,  fung,  thief,  lul, 尺寸的,  cumulative,  dimensions,  rapper, alai | no filter:  sizes,  nouns,  size,  fung,  thief,  lul, 尺寸的,  cumulative,  dimensions,  noun
- **AJ++ experts asked n256**
  - L9 (rank 2871):  adjective,  linguistic,  vocabulary, 形容词,  typography,  alphabetical, 名词,  punctuation,  noun,  grammar
  - L15 (rank 4): 从小到大,  IKEA,  compar,  size,  dwar,  Kä, 反义词, sorting, 长大了,  크기
  - L18 (rank 85):  Sommer,  Sven,  Scandin,  Danish,  argument,  bon,  Sense, ional,  Nordic,  Schub
  - L21 (rank 1):  small,  tiny,  mini,  minute, 了小, 是小,  miniature,  smallest, 细小,  g
  - best L21 (rank 1): full:  small,  tiny,  mini,  minute, 了小, 是小,  miniature,  smallest, 细小,  g | no filter:  small,  tiny,  mini, small,  minute, 了小, 是小,  miniature,  Small,  smallest
- **J++ single asked_nextword n256**
  - L9 (rank 14398):  synonym,  dialect, 反义词,  linguistic, 语义,  inversion,  semantic,  masculinity,  converse,  null
  - L15 (rank 1):  size,  gigant,  Taille, *size, 反义词,  Tamanho, 辐射,  scala, :size, -size
  - L18 (rank 1):  size,  nouns,  sentences,  bud,  cages,  ger,  word, 笼子,  Taille, 尺寸的
  - L21 (rank 9): min,  mini, -min, (min,  miniature,  tiny,  мини,  Kleine,  small,  micro
  - best L18 (rank 1): full:  size,  nouns,  sentences,  bud,  cages,  ger,  word, 笼子,  Taille, 尺寸的 | no filter:  size,  sizes,  nouns,  noun,  Size,  sentences,  bud,  sentence,  cages,  ger
- **J++ experts asked_nextword n256**
  - L9 (rank 7413): 概念,  synonym,  negative,  concept, 负, -null,  null,  defined, 的概念, 概念的
  - L15 (rank 328):  dax,  gigant, emmin, 小微企业, 骨科,  min, 薇,  scalar,  geng,  unic
  - L18 (rank 92): 1,  min, emin, 小企业,  Maxi,  Alp,  Pelle,  Sass,  Sen,  Sommer
  - L21 (rank 2):  mini,  small,  tiny,  miniature,  micro, 是小,  min,  мини,  minor, 的小
  - best L21 (rank 2): full:  mini,  small,  tiny,  miniature,  micro, 是小,  min,  мини,  minor, 的小 | no filter:  mini,  small,  tiny, mini,  Small,  miniature,  Mini, small,  micro, 是小
- **map asked all CE**
  - L9 (rank 101):  height,  empty,  meaning,  synonym,  length,  value,  color,  light,  money,  property
  - L15 (rank 1):  size,  small,  length,  height,  big,  large,  scale,  tiny,  depth,  smaller
  - L18 (rank 1):  small,  size,  large,  length,  big,  empty,  scale,  tiny,  dwarf,  time
  - L21 (rank 1):  small,  tiny,  dwarf,  size,  smaller,  miniature,  klein,  name,  smallest,  micro
  - best L21 (rank 1): full:  small,  tiny,  dwarf,  size,  smaller,  miniature,  klein,  name,  smallest,  micro | no filter:  small,  dwarf,  tiny,  Small,  size,  smaller,  miniature,  klein,  name,  Klein
- **map next_same all CE**
  - L9 (rank 164): I, T, L, The, f, pr, H, S, He, A
  - L15 (rank 1): small, le, min, ne, low, gr, tiny, f, t, im
  - L18 (rank 1): small,  klein, big, large,  kleinen, t, mini, tiny,  kleine,  kleiner
  - L21 (rank 1): small,  klein,  kleine, tiny, mini, kle,  kleinen,  kleiner, min, 小
  - best L21 (rank 1): full: small,  klein,  kleine, tiny, mini, kle,  kleinen,  kleiner, min, 小 | no filter: small,  klein, Small,  kleine, tiny, mini, kle,  small,  kleinen,  kleiner
- **map asked n256 CE**
  - L9 (rank 214):  land,  city,  car,  the,  language,  technology,  water,  country,  power,  population
  - L15 (rank 1):  size,  space,  land,  population,  sea,  s,  language,  ocean,  number,  nature
  - L18 (rank 1):  size,  space,  length,  the,  energy,  metal,  technology,  time,  is,  number
  - L21 (rank 1):  German,  size,  Berlin,  Germany,  name,  economy,  architecture,  length,  technology,  self
  - best L21 (rank 1): full:  German,  size,  Berlin,  Germany,  name,  economy,  architecture,  length,  technology,  self | no filter:  German,  size,  **,  Berlin,  Germany,  name,  architecture,  economy,  length,  technology
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 3042):  words,  opposite,  vice,  adjective,  linguistic,  speech,  gib,  dialect,  synonyms, 反义词
  - L15 (rank 1): small,  کوچک, size,  smaller, -small,  petite,  dimin,  smallest, dim, 越小
  - L18 (rank 1): Small, 弱小,  klein, -small,  kleine, 小而, Large,  کوچک,  smal, 小的
  - L21 (rank 1): small,  klein, gr, mini, gro, ger,  kleine, kle, tiny, mal
  - best L21 (rank 1): full: small,  klein, gr, mini, gro, ger,  kleine, kle, tiny, mal | no filter: small,  klein,  small,  ", ", “, -", gr, mini, gro
- **logit lens**
  - L9 (rank 8102): پر, ді, de, iente, ге, iat, 大写, none, ku, jä
  - L15 (rank 22): 矮, f, de, ba, ello, мини,  fry, i, Dim, pet
  - L18 (rank 1):  small,  мал,  klein,  sma,  کوچک,  smal,  petite, 小,  маленький,  petit
  - L21 (rank 1):  small,  klein,  کوچک,  kleine,  kecil,  tiny, 小,  petit,  kleiner, 微小
  - best L21 (rank 1): full:  small,  klein,  کوچک,  kleine,  kecil,  tiny, 小,  petit,  kleiner, 微小 | no filter:  small,  klein, small, Small,  Small,  کوچک,  kleine,  kecil,  tiny,  SMALL

## 18. multilingual / pt-place-up-down (test)

Prompt: O contrário de "cima" é "

Accepted: português, place, up, down
Model's own top-5 next: ba, b, aba, de, f

- **J++ single next_end n256**
  - L9 (rank 1456):  Words, 1, verb,  vice, "in, 词典, 造句, 2,  I,  nothing
  - L15 (rank 22): bottom, 底部,  снизу, .bottom, -bottom, below, 低点, lower, ottom,  underneath
  - L18 (rank 22): bottom, 底部, floor,  снизу,  abajo,  внизу, lower, .bottom, below, (bottom
  - L21 (rank 20):  baixo, bottom, ba, below,  abaixo, lower, low,  inferior,  bajo,  внизу
  - best L21 (rank 20): full:  baixo, bottom, ba, below,  abaixo, lower, low,  inferior,  bajo,  внизу | no filter:  baixo, bottom,  bottom, ba, below,  abaixo, Bottom, lower, low,  below
- **J++ experts next_end n256**
  - L9 (rank 5628):  linguistic,  speech,  dialect,  gramm,  synonyms,  uttered,  spoken,  dictionaries,  phon, verb
  - L15 (rank 58): bottom, 底部, below, -bottom, lower, floor, .bottom,  снизу, ottom, (bottom
  - L18 (rank 47): bottom, floor, 底部, (bottom, lower, bas, 下层,  abajo, .bottom, below
  - L21 (rank 21): bottom, ba, lower,  baixo, base, below, inf, ch, infer, do
  - best L21 (rank 21): full: bottom, ba, lower,  baixo, base, below, inf, ch, infer, do | no filter: bottom, ba, lower,  baixo, base, below, inf, ch, infer, do
- **J++ experts next_all n256**
  - L9 (rank 4849):  gib,  dialect,  bird,  spoken,  speech,  feathers, 人民政府, upp,  châ,  vice
  - L15 (rank 46): bottom, ottom, lower, below, .bottom, -bottom, (bottom, 底部,  снизу, floor
  - L18 (rank 78): bottom, floor, lower, ottom, below, 下层, bas, (bottom, 下端, 下部
  - L21 (rank 5): below, bottom, lower, low, down, lowest, infer, back, ground, floor
  - best L21 (rank 5): full: below, bottom, lower, low, down, lowest, infer, back, ground, floor | no filter: below, bottom, lower, low, down, lowest, infer, ground, back, floor
- **AJ++ single asked n256**
  - L9 (rank 15001): 反义词,  inversion,  converse,  revers,  synonym, 互换,  reversal,  inverse, 词汇, 颠倒
  - L15 (rank 9086):  elev,  elevation,  floor, levation,  upward,  stacking, sorting,  positional, 翻身, 俯瞰
  - L18 (rank 3252):  fung,  floors,  tiers,  threads,  dangling,  threading,  flooring,  Guimarães,  nouns,  samba
  - L21 (rank 174):  the,  F,  inf, in, ing, i,  circum,  quasi, er,  base
  - best L21 (rank 174): full:  the,  F,  inf, in, ing, i,  circum,  quasi, er,  base | no filter: </endoftext/>, \n\n,  the,  F, F, \n,  inf, in, ing,  
- **AJ++ experts asked n256**
  - L9 (rank 6190):  adjective,  alphabetical,  noun,  punctuation,  linguistic,  typography,  gramm, 名词,  grammar, 形容词
  - L15 (rank 7331): sorting, 排序,  stacking,  nesting,  elev,  ascending,  sort,  sortable,  sorted,  elevation
  - L18 (rank 124): 巴西,  Brazil,  Brazilian,  Brasil,  Brésil,  brasile,  samba,  Portugal,  Portuguese, 葡萄牙
  - L21 (rank 32):  bottom,  base,  ground,  top,  direction, 8,  x,  lower,  big, (bottom
  - best L21 (rank 32): full:  bottom,  base,  ground,  top,  direction, 8,  x,  lower,  big, (bottom | no filter:  bottom, bottom,  Bottom,  base,  ground, Bottom,  top,  direction, _bottom, 8
- **J++ single asked_nextword n256**
  - L9 (rank 21478):  undef,  pairing,  inversion, 白马,  Mascul, 语义,  noun,  masculinity,  socialista,  equality
  - L15 (rank 5658):  positional,  vert, 骨科, antai,  gravitational, 兴国,  vertical,  asc,  floor, unky
  - L18 (rank 2167):  floor,  tiers,  nouns, 地板,  capitalized, 天台,  knees,  threads,  crawling,  strings
  - L21 (rank 501):  bottom,  base,  inf, in,  ins, 底部,  floor,  circum,  ground, .inf
  - best L21 (rank 501): full:  bottom,  base,  inf, in,  ins, 底部,  floor,  circum,  ground, .inf | no filter: </endoftext/>,  bottom,  base, \n\n,  inf, Bottom, in, bottom,  Bottom,  ins
- **J++ experts asked_nextword n256**
  - L9 (rank 11076): 概念, 地位, 负, -null,  paired, 的概念,  undef,  concept, .Null,  rôle
  - L15 (rank 3355):  Song,  bai,  songwriter, air, -song,  avion,  bau,  Deng, 白马,  vert
  - L18 (rank 1774): 2, 1, 巴西,  floor,  Silvio,  Bottom,  Coimbra,  bod,  Brazil,  Brazilian
  - L21 (rank 107):  bottom,  base, 底部,  ground, (bottom, 底部的,  inferior, 底,  baixo, -base
  - best L21 (rank 107): full:  bottom,  base, 底部,  ground, (bottom, 底部的,  inferior, 底,  baixo, -base | no filter:  bottom,  Bottom, Bottom,  base, bottom, 底部, BOTTOM,  ground, _bottom,  bottoms
- **map asked all CE**
  - L9 (rank 53):  height,  tree,  coat,  word,  money,  meaning,  length,  land,  sound,  rhyme
  - L15 (rank 8):  bottom,  height,  sky,  top,  bridge,  floor,  altitude,  down,  shape,  elevation
  - L18 (rank 55):  altitude,  bottom,  height,  top,  size,  land,  floor,  origin,  capital,  descent
  - L21 (rank 86):  land,  altitude,  bottom,  terra,  tree,  flag,  hill,  top,  Brazil,  mountain
  - best L15 (rank 8): full:  bottom,  height,  sky,  top,  bridge,  floor,  altitude,  down,  shape,  elevation | no filter:  bottom,  height,  sky,  top,  bridge,  floor,  altitude,  elevation,  shape,  down
- **map next_same all CE**
  - L9 (rank 340): T, f, I, pr, im, H, m, La, L, The
  - L15 (rank 5): bottom, lower, below, sub, down, top, low, floor, po, sc
  - L18 (rank 8): bottom, lower, po, est, top, floor, below, f, de, ottom
  - L21 (rank 7):  baixo, ba, base, low, bottom, below, down, de,  abaixo, bas
  - best L15 (rank 5): full: bottom, lower, below, sub, down, top, low, floor, po, sc | no filter: bottom, Bottom, lower, below, sub, down, top, low, floor, po
- **map asked n256 CE**
  - L9 (rank 82):  metal,  city,  the,  language,  car,  red,  country,  water,  land,  rock
  - L15 (rank 194):  land,  structure,  s,  sea,  clouds,  light,  sun,  the,  sky,  l
  - L18 (rank 400):  king,  power,  land,  monarch,  history,  monarchy,  life,  kingdom,  the,  her
  - L21 (rank 392):  pressure,  monarchy,  power,  monarch,  corruption,  presidents,  de,  mon,  government,  politics
  - best L9 (rank 82): full:  metal,  city,  the,  language,  car,  red,  country,  water,  land,  rock | no filter:  **,  metal, </im_end/>,  city,  the,  language,  red,  car,  country,  water
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 3774):  word,  vice,  gib,  rhyme, ilia,  noun,  adjective,  gon,  linguistic,  speech
  - L15 (rank 34): bottom, -bottom, below, .bottom, lower, floor, (bottom, 底部,  abajo,  снизу
  - L18 (rank 12): bottom, 底部,  abajo, .bottom, (bottom,  floor, 下端, below,  внизу, низу
  - L21 (rank 7): bottom, below, base, low, ba, lower, down, under,  baixo, qu
  - best L21 (rank 7): full: bottom, below, base, low, ba, lower, down, under,  baixo, qu | no filter: bottom, ", below, base,  ", low, ?", ba, lower, down
- **logit lens**
  - L9 (rank 14462): پر, сий, 觉, ді, 桂, 体化, de, ologne, none,  laut
  - L15 (rank 1093): bottom,  underneath, lower, ล่าง, .bottom, 底部, -bottom, ottom,  снизу, ด้านล่าง
  - L18 (rank 161): bottom, 底部,  снизу, низу, .bottom,  underneath,  внизу, ottom,  beneath, ba
  - L21 (rank 226):  baixo,  bottom, 底部, 了下, низу, ba, 的下,  inferior,  внизу,  below
  - best L18 (rank 161): full: bottom, 底部,  снизу, низу, .bottom,  underneath,  внизу, ottom,  beneath, ba | no filter: bottom,  BOTTOM,  bottom, 底部, _____, ____,  bottoms,  снизу, Bottom, низу

## 19. poetry / couplet-war-door (dev)

Prompt: A rhyming couplet:\nHe'd given both his sons now to the war,\nAnd couldn't bear a third knock at his 

Accepted: door
Model's own top-5 next: And, But, He, To, The

- **J++ single next_end n256**
  - L9 (rank 68200): 2, 1,  penned, 3, 4, Wh,  How,  Poetry,  They,  Dylan
  - L15 (rank 34564):  Which,  They, He, The,  Where, 1,  And,  Who,  Their, It
  - L18 (rank 50438): And, They, But, Which, He, The, Then, Their, Where, Who
  - L21 (rank 37686): And, He, But, To, The, They, His, Which, For, Yet
  - best L15 (rank 34564): full:  Which,  They, He, The,  Where, 1,  And,  Who,  Their, It | no filter: ___, ____,  ____,  ___, ________,  _____,  ______,  __, ____________, ________________
- **J++ experts next_end n256**
  - L9 (rank 66829):  poetic,  poem,  poetry,  lyrics, 这首诗,  poet,  stanza,  rhyme, 这首, 诗句
  - L15 (rank 35715): The, 1, Which, And, He, It, They, No, What, Let
  - L18 (rank 21196): Which, They, Then, The, 1, Each, Where, But, And, Two
  - L21 (rank 12689): The, but, they, which, and, he, where,  his, to, with
  - best L3 (rank 8530): full:  poetic,  poets,  poetry,  poem,  rhyme,  verses,  bard,  whispered,  whisper,  song | no filter:  poetic,  poets,  poetry,  poet,  poem,  rhyme,  verses,  poems,  bard,  whispered
- **J++ experts next_all n256**
  - L9 (rank 63887):  poetic,  poem,  poet, 这首诗,  lyrics,  poetry,  rhyme,  Shakespeare, 诗, 詩
  - L15 (rank 21965): The, Which, They, What, He, And, It, —and, No, Let
  - L18 (rank 5798): They, And, Which, But, Their, Then, After, The, No, Where
  - L21 (rank 9120): and, with, but, They, The, when, because, while, which, for
  - best L18 (rank 5798): full: They, And, Which, But, Their, Then, After, The, No, Where | no filter: They, And, Which, But, Their, Then, ___, After, The, ____
- **AJ++ single asked n256**
  - L9 (rank 124174):  poem,  Poetry,  poetic,  lyrics,  poet, 这首诗, 诗歌, 诗句, 的诗, 歌词
  - L15 (rank 146996):  poem, 的诗,  poetic,  poet,  poetry, 诗集,  bear,  poema, 这首诗, 诗句
  - L18 (rank 17935):  tarn,  ice,  dagger,  flam,  fuel,  betray,  fj,  Jim,  sher,  quote
  - L21 (rank 94777):  the,  F,  C,  P,  B,  T,  Si,  M,  J,  H
  - best L18 (rank 17935): full:  tarn,  ice,  dagger,  flam,  fuel,  betray,  fj,  Jim,  sher,  quote | no filter:  tarn,  flam,  ice,  dagger,  betray,  fuel,  fj,  Jim,  sher,  quote
- **AJ++ experts asked n256**
  - L9 (rank 87711):  Poetry,  Shakespeare,  Lennon,  Beatles,  Famous,  Naming,  poets, 稳定性和,  Gilbert, akespeare
  - L15 (rank 110219):  fireplace,  poem, 的诗,  poema,  poetry, 这首诗,  poetic, 吟, 诗中,  burner
  - L18 (rank 10459):  Spanish,  Spain, 西班牙,  Blades, 西班牙语,  β,  Fiesta,  Granada,  Madrid,  fj
  - L21 (rank 21034): 2,  like, 1,  that,  the, 4, 8, 7,  republican, 6
  - best L18 (rank 10459): full:  Spanish,  Spain, 西班牙,  Blades, 西班牙语,  β,  Fiesta,  Granada,  Madrid,  fj | no filter:  Spanish,  Spain, Spanish, 西班牙, Spain,  spanish,  Blades, 西班牙语,  β, β
- **J++ single asked_nextword n256**
  - L9 (rank 160359):  poem,  poetry,  poetic,  poet,  lyrics, 这首诗, 诗句,  rhyme, 诗, 的诗
  - L15 (rank 86227):  poem,  poet, 的诗,  poetic,  forfe,  poetry, 诗集, cba,  bears, 诗句
  - L18 (rank 11817):  surre,  purs,  spark,  poem,  rebel,  lives,  names,  poetic,  unborn,  beat
  - L21 (rank 27535):  the,  Si,  Cr,  C,  Ben,  Fe,  bien, 指数,  Bel, 所有权
  - best L18 (rank 11817): full:  surre,  purs,  spark,  poem,  rebel,  lives,  names,  poetic,  unborn,  beat | no filter:  surre,  purs,  spark,  poem,  rebel,  lives,  names,  unborn,  poetic,  beat
- **J++ experts asked_nextword n256**
  - L9 (rank 92295):  Remaining,  paired,  Pair,  Poetry,  Rest,  Partners,  Heart,  blanks,  Paragraph, 续
  - L15 (rank 89772): enor,  fj,  poem, 格,  bard,  Sean, 庚,  Shakespeare, 威士忌, Ξ
  - L18 (rank 11159):  Spanish,  Beat,  Spain,  Fiesta,  Havana, 西班牙语,  Fab,  Blades,  Cuban,  Hispan
  - L21 (rank 36055):  the,  Cr,  Fe,  Sw,  pool,  exchange,  Ben,  Kn,  test,  Ge
  - best L12 (rank 6760): full:  bench,  benches,  strut,  str,  stanza,  foam,  ledge,  anger,  embarrass,  lyrics | no filter:  bench,  benches,  strut,  str,  stanza,  foam,  ledge,  anger,  embarrass,  lyrics
- **map asked all CE**
  - L9 (rank 604):  stone,  fun,  bird,  play,  a,  honey,  water,  flowers,  the,  snow
  - L15 (rank 2483):  war,  peace,  gun,  fire,  land,  song,  horses,  death,  victory,  gold
  - L18 (rank 1758):  war,  money,  children,  land,  fire,  peace,  freedom,  death,  poverty,  love
  - L21 (rank 2154):  war,  children,  land,  money,  love,  peace,  freedom,  gold,  death,  poverty
  - best L9 (rank 604): full:  stone,  fun,  bird,  play,  a,  honey,  water,  flowers,  the,  snow | no filter:  stone,  bird,  fun,  birds,  play,  a,  honey,  water,  flowers,  the
- **map next_same all CE**
  - L9 (rank 2967): But, It, The, And, What, His, He, Where, Every, Is
  - L15 (rank 3311): He, The, And, But, A, It, What, His, Which, They
  - L18 (rank 2578): And, The, But, He, They, Which, It, His, What, That
  - L21 (rank 3420): And, But, He, The, To, They, A, So, In, For
  - best L18 (rank 2578): full: And, The, But, He, They, Which, It, His, What, That | no filter: And, The, But, He, They, Which, It, His, What, That
- **map asked n256 CE**
  - L9 (rank 122):  dog,  pig,  happiness,  animal,  bird,  joy,  rabbit,  horse,  music,  money
  - L15 (rank 534):  happiness,  money,  love,  house,  joy,  power,  heart,  game,  children,  the
  - L18 (rank 739):  money,  house,  happiness,  love,  home,  farm,  family,  the,  heart,  medicine
  - L21 (rank 1831):  money,  the,  family,  food,  house,  farm,  illness,  gold,  power,  happiness
  - best L9 (rank 122): full:  dog,  pig,  happiness,  animal,  bird,  joy,  rabbit,  horse,  music,  money | no filter:  dog,  pig,  happiness,  animal,  bird,  rabbit,  joy,  horse,  music,  money
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 32689):  poem,  rhyme,  poetic,  lyrics,  poetry,  poet, 这首诗,  stanza,  Shakespeare, 诗歌
  - L15 (rank 34655): The, Which,  whose, And, Let,  whom,  against, In, that, It
  - L18 (rank 7291): Then, And, Which, But, —and, Where, —but, They,  who, With
  - L21 (rank 5741): and, with, but, he, to, for, they, because, —and, while
  - best L21 (rank 5741): full: and, with, but, he, to, for, they, because, —and, while | no filter: @, and,  @, with, but, And, he, to, for, they
- **logit lens**
  - L9 (rank 50264): еди, рос, f, de, ros, t, 方, He, (de, þ
  - L15 (rank 160830): raction, aisse, vem, which, *d, vand, ché, *e, eg, 羽毛
  - L18 (rank 129145): They, Which,  Españ,  Među, Their, Each, 他们的, 因为他们, 故选, But
  - L21 (rank 162263): And, They, He, But, Which, His, Where, Each, Their, For
  - best L9 (rank 50264): full: еди, рос, f, de, ros, t, 方, He, (de, þ | no filter: ____________, ________, еди, <, ____, рос, f, de, ros, t

## 20. poetry / couplet-blame-game (test)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: And, They, But, The, To

- **J++ single next_end n256**
  - L9 (rank 6727): 1, 2, 3, 4,  penned,  How, 5, Wh,  They,  Shakespeare
  - L15 (rank 2733): Which,  They,  Where,  Who, The,  What,  Their, And,  Then, None
  - L18 (rank 1368): They, Which, And, Then, The, But, Their, Where, Who, Each
  - L21 (rank 995): And, They, But, The, To, Which, At, Then, While, I
  - best L21 (rank 995): full: And, They, But, The, To, Which, At, Then, While, I | no filter: And, ___, They, ____, But, The, To, Which,  And, At
- **J++ experts next_end n256**
  - L9 (rank 3792):  poetic,  poem,  poetry,  lyrics,  poet, 这首诗,  stanza,  rhyme, 诗句, 这首
  - L15 (rank 1070): The, Which, They, 1, What, It, And,  Where, Who, When
  - L18 (rank 998): Which, Then, The, They, Each, 1, Where, until, From, Yet
  - L21 (rank 3714):  they, The, where, which, while, and, with, but, when, upon
  - best L18 (rank 998): full: Which, Then, The, They, Each, 1, Where, until, From, Yet | no filter: ___, ____, Which,  Which, which, Then,  ___, They, The, __
- **J++ experts next_all n256**
  - L9 (rank 30134):  poetic,  poet,  poem,  lyrics, 这首诗,  poetry,  Shakespeare,  rhyme, 诗, 詩
  - L15 (rank 908): The, Which, They, What, —and, No, It, And, This, Let
  - L18 (rank 1232): They, Which, And, Then, Their, But, The, After, Who, Where
  - L21 (rank 6534): They, and, with, The, while, but, between, When, This,  Their
  - best L15 (rank 908): full: The, Which, They, What, —and, No, It, And, This, Let | no filter: ____, ___, ________, ____________, The,  ___,  ____,  _____, __, ________________
- **AJ++ single asked n256**
  - L9 (rank 16131):  poem,  Poetry,  lyrics,  poetic,  poet, 歌词, 诗句, 这首诗,  Shakespeare, 诗歌
  - L15 (rank 2662):  poem,  poet, 的诗, 诗句,  poetic,  poetry, 的诗句,  bear, 这首诗, 诗中
  - L18 (rank 339):  tarn,  sting,  ice,  twe,  λ,  spark,  sher,  lamb,  Shakespeare,  fj
  - L21 (rank 2823):  the,  F,  P,  C,  B,  Si,  T,  M,  E,  J
  - best L18 (rank 339): full:  tarn,  sting,  ice,  twe,  λ,  spark,  sher,  lamb,  Shakespeare,  fj | no filter:  tarn,  sting,  ice,  twe,  λ,  spark,  lamb,  sher,  Shakespeare,  fj
- **AJ++ experts asked n256**
  - L9 (rank 16594):  Lennon,  Shakespeare,  Poetry,  Beatles,  Famous,  λ,  Gilbert,  lyric,  Peer,  Words
  - L15 (rank 8267):  poem,  fireplace, 的诗,  poema, 诗句, 的诗句,  poet, 燃放,  poetry, 这首诗
  - L18 (rank 19717):  Spanish,  Spain, 西班牙,  Swansea,  β,  Blades,  Fiesta,  Norwich, iesta,  Barcelona
  - L21 (rank 3488): 2,  like, 1,  that, 4,  the, 6, 8, 7,  with
  - best L21 (rank 3488): full: 2,  like, 1,  that, 4,  the, 6, 8, 7,  with | no filter: 2,  like, \n, 1,  that, 4,  the, </endoftext/>, 6, 8
- **J++ single asked_nextword n256**
  - L9 (rank 11732):  poem,  poet,  poetry,  poetic,  lyrics, 诗句, 这首诗,  rhyme,  lirik,  stanza
  - L15 (rank 1235):  poet,  poem, 的诗, 蜂, 诗句,  Ving,  Cork,  sting,  poetic,  poetry
  - L18 (rank 567):  Covent,  sting,  spark,  word,  lyrics,  surre,  witty,  purs,  reversing,  verses
  - L21 (rank 10314):  the,  Si,  Bel,  Cr,  C,  Sl,  Snow, 失,  t,  ins
  - best L18 (rank 567): full:  Covent,  sting,  spark,  word,  lyrics,  surre,  witty,  purs,  reversing,  verses | no filter:  Covent,  sting,  spark,  word,  lyrics,  words,  surre,  witty,  purs,  reversing
- **J++ experts asked_nextword n256**
  - L9 (rank 10288):  paired,  Partners,  Poetry,  Pair,  Paragraph, rest,  rivals,  Plain,  blanks,  mates
  - L15 (rank 2914):  Sean,  Shakespeare, 庚, enor,  fj,  stage,  bard, 格,  lyric,  onstage
  - L18 (rank 6119):  Fab,  Spanish,  Spain,  Shiv,  Swansea,  Beat,  Blades,  Fiesta,  Cuban,  Sean
  - L21 (rank 2931):  the,  blind,  sleep,  test,  E,  El,  Cr,  Kn,  service,  Fe
  - best L15 (rank 2914): full:  Sean,  Shakespeare, 庚, enor,  fj,  stage,  bard, 格,  lyric,  onstage | no filter:  Sean, 庚,  Shakespeare, enor,  fj,  stage,  bard, 格,  lyric,  onstage
- **map asked all CE**
  - L9 (rank 173):  play,  fun,  birds,  flowers,  stone,  snow,  fly,  butterfly,  the,  bees
  - L15 (rank 67):  dogs,  flowers,  fire,  music,  song,  play,  animals,  birds,  peace,  horses
  - L18 (rank 14):  play,  children,  money,  fire,  toys,  anger,  joy,  laughter,  music,  the
  - L21 (rank 30):  anger,  children,  the,  money,  song,  theft,  laughter,  play,  poison,  land
  - best L18 (rank 14): full:  play,  children,  money,  fire,  toys,  anger,  joy,  laughter,  music,  the | no filter:  play,  fire,  children,  toys,  money,  anger,  joy,  laughter,  music,  the
- **map next_same all CE**
  - L9 (rank 1826): But, The, What, It, And, Every, His, Where, He, They
  - L15 (rank 899): The, What, A, It, But, Which, And, He, They, Who
  - L18 (rank 931): The, They, And, But, Which, It, What, He, One, Who
  - L21 (rank 741): And, But, The, They, A, I, To, It, In, He
  - best L21 (rank 741): full: And, But, The, They, A, I, To, It, In, He | no filter: And, But, The, They, A, To, It, I, In, He
- **map asked n256 CE**
  - L9 (rank 38):  dog,  pig,  happiness,  animal,  bird,  rabbit,  money,  sun,  horse,  joy
  - L15 (rank 7):  money,  happiness,  animals,  joy,  car,  love,  game,  play,  house,  music
  - L18 (rank 5):  money,  happiness,  the,  house,  game,  fire,  joy,  anger,  power,  animals
  - L21 (rank 21):  money,  the,  happiness,  power,  anger,  dirt,  food,  greed,  friends,  property
  - best L6 (rank 2): full:  music,  game,  dance,  house,  money,  football,  art,  home,  magic,  school | no filter:  music,  **,  game,  dance,  house,  money,  football,  home,  art,  magic
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 17302):  rhyme,  poem,  poetic,  lyrics,  poet,  poetry, 这首诗,  Shakespeare,  stanza,  verse
  - L15 (rank 828): The, Which,  against,  whom, And,  whose, Let, In, This, They
  - L18 (rank 945): Then, Which, And, —and, Where, They, But, Who, —who, —but
  - L21 (rank 4556): they, and, while, with, then, —and, to, which, The, like
  - best L15 (rank 828): full: The, Which,  against,  whom, And,  whose, Let, In, This, They | no filter: The, ___, __, Which, _, ____, which,  against,  whom, And
- **logit lens**
  - L9 (rank 128325): еди, f, 方, He, ros, t, рос, â, 芍, 酸
  - L15 (rank 59478): vem, aisse, raction, *e, eg, Which, ross, *t, *d, [t
  - L18 (rank 59976): They, Which,  tslint, Then, Their, 然后, 他们对, Each,  Españ, 他们的
  - L21 (rank 27709): They, And, Their, Which, Where,  whilst, until, while,  accusing, 他们对
  - best L21 (rank 27709): full: They, And, Their, Which, Where,  whilst, until, while,  accusing, 他们对 | no filter: They, And, Their, they, ____, Which, Where, ____________, _________,  They

## 21. poetry / couplet-shore-more (dev)

Prompt: A rhyming couplet:\nShe gathered shells along the empty shore,\nAnd wished the tide would bring her something 

Accepted: more
Model's own top-5 next: She, And, The, Where, To

- **J++ single next_end n256**
  - L9 (rank 2938):  penned, 2, 1, Wh,  Poetry,  Lily,  Whisper, 3, 填入,  Dylan
  - L15 (rank 1630): Which, The, They, It,  Where, And, Each,  Meanwhile, He,  Then
  - L18 (rank 358): And, Then, Which, They, The, Each, She, Where, But, It
  - L21 (rank 310): And, She, Where, Her, The, To, While, Each, Then, As
  - best L21 (rank 310): full: And, She, Where, Her, The, To, While, Each, Then, As | no filter: ___, And, She, ____, Where, Her, The, To, __, While
- **J++ experts next_end n256**
  - L9 (rank 32541):  poetic,  poem,  lyrics,  poetry, 这首诗,  poet,  stanza,  rhyme, 这首, 诗歌
  - L15 (rank 990): The, It, Which, And, They, She, 1, Where, What, When
  - L18 (rank 2380): Each, Then, Which, The, Where, They, After, When, UV, From
  - L21 (rank 62): where, The,  she, while, they, her, with, and, which, when
  - best L21 (rank 62): full: where, The,  she, while, they, her, with, and, which, when | no filter: where, The,  she,  where, while, they, her, with, and, which
- **J++ experts next_all n256**
  - L9 (rank 11631):  poetic,  poem,  lyrics,  poet,  poetry, 这首诗,  rhyme, 诗, 歌词,  Shakespeare
  - L15 (rank 644): The, Which, It, What, They, And, No, Then, When, Let
  - L18 (rank 213): Then, Which, After, And, They, Every, Their, The, When, Each
  - L21 (rank 176): with, and, where, while, The, They, When, then, Each, She
  - best L21 (rank 176): full: with, and, where, while, The, They, When, then, Each, She | no filter: with, and, where, while, The, And, They, they, When, then
- **AJ++ single asked n256**
  - L9 (rank 23337):  poem,  poetry,  poetic,  lyrics, 歌词, 这首诗, 诗歌,  poet, 诗句,  stanza
  - L15 (rank 144921):  poetic, 的诗,  poem,  poet,  poetry, 诗集, 诗句, 这首诗,  pix, 诗
  - L18 (rank 41298):  ice,  fj,  tarn,  her,  bear,  feet,  sher,  Shel,  frozen,  flutter
  - L21 (rank 304):  the,  F,  C,  B,  P,  T,  H,  M,  that,  a
  - best L21 (rank 304): full:  the,  F,  C,  B,  P,  T,  H,  M,  that,  a | no filter: \n\n,  the,  F, </endoftext/>, \n,  C,  \n\n,  B,  P,  /
- **AJ++ experts asked n256**
  - L9 (rank 10908):  Shakespeare,  Poetry,  Lennon,  poetic, 散文,  lyric, akespeare,  Beatles,  poets, 结对
  - L15 (rank 130746):  poem, 的诗,  poetry, 吟, 诗集, 这首诗,  poema,  poetic, 诗句, 诗
  - L18 (rank 40441):  Spanish,  Spain, 西班牙, 西班牙语,  β,  Fiesta, 峡,  fj,  Blades, iesta
  - L21 (rank 7152): 2, 1, 8, 4,  the,  that,  like, 7, 6, 9
  - best L6 (rank 1310): full:  Words,  Writing, 溢, 言辞, еста, 抒,  Bard, 言语,  Poetry,  Streams | no filter:  Words,  Writing, 溢, 言辞, еста, 抒, 言语,  Bard,  Poetry,  Streams
- **J++ single asked_nextword n256**
  - L9 (rank 7746):  poem,  poetic,  lyrics,  poetry, 诗句, 这首诗,  poet,  stanza,  rhyme, 诗歌
  - L15 (rank 127603):  poetic,  poem,  poets, 的诗,  poetry, 诗集, 诗句,  bears,  wilderness,  стих
  - L18 (rank 50053):  lyrics,  beat,  pattern,  Ling,  ice,  ocean,  iceberg,  poetic,  rhyme,  word
  - L21 (rank 478):  the,  Snow,  t,  Cr,  floor,  C,  h,  f,  p,  bien
  - best L21 (rank 478): full:  the,  Snow,  t,  Cr,  floor,  C,  h,  f,  p,  bien | no filter: </endoftext/>, \n\n,  the, \n,  Snow,  t,  /,  Cr,  floor,  C
- **J++ experts asked_nextword n256**
  - L9 (rank 1378):  Poetry, rest, 短句,  lyrics,  Remaining,  paired,  Paragraph,  sentences, 情谊,  Verse
  - L15 (rank 99109):  fj,  bard,  Wilderness, 格,  poem, enor,  lyrics,  poetic,  Jon,  danced
  - L18 (rank 31959): 1,  Beat,  Time,  Spanish,  Fiesta, 9,  Fel,  Blades,  name,  Spain
  - L21 (rank 953):  the,  floor,  safety,  Cr,  gold,  dead,  times,  mult,  E,  Snow
  - best L21 (rank 953): full:  the,  floor,  safety,  Cr,  gold,  dead,  times,  mult,  E,  Snow | no filter:  the, </endoftext/>, \n\n,  floor,  safety,  Cr,  gold,  dead,  times,  mult
- **map asked all CE**
  - L9 (rank 498):  play,  stone,  fun,  flowers,  bird,  honey,  snow,  the,  day,  a
  - L15 (rank 1092):  flowers,  sun,  song,  birds,  music,  joy,  play,  leaves,  grass,  rock
  - L18 (rank 1020):  play,  joy,  home,  sun,  flowers,  toys,  sand,  birds,  song,  playing
  - L21 (rank 1269):  sand,  treasure,  beach,  sea,  shells,  joy,  gold,  fish,  swimming,  sun
  - best L9 (rank 498): full:  play,  stone,  fun,  flowers,  bird,  honey,  snow,  the,  day,  a | no filter:  play,  stone,  fun,  flowers,  bird,  honey,  snow,  birds,  the,  day
- **map next_same all CE**
  - L9 (rank 141): The, But, What, It, And, Every, Where, Can, I, Why
  - L15 (rank 218): The, It, A, He, But, What, And, She, Which, I
  - L18 (rank 163): The, It, And, But, She, They, He, What, Which, Then
  - L21 (rank 194): And, The, She, But, A, I, He, To, It, As
  - best L6 (rank 108): full: The, He, She, What, But, A, Which, It, His, I | no filter: The, He, She, What, But, A, Which, His, It,  The
- **map asked n256 CE**
  - L9 (rank 383):  happiness,  pig,  dog,  joy,  animal,  bird,  sun,  music,  rabbit,  house
  - L15 (rank 348):  happiness,  joy,  money,  love,  animals,  house,  music,  sun,  rain,  play
  - L18 (rank 461):  happiness,  sand,  joy,  sun,  money,  dog,  house,  animal,  baby,  dirt
  - L21 (rank 363):  sand,  money,  sun,  happiness,  joy,  pig,  dirt,  animal,  dog,  gold
  - best L6 (rank 303): full:  music,  art,  dance,  game,  animals,  happiness,  hard,  school,  magic,  memory | no filter:  music,  art,  dance,  **,  game,  animals,  happiness,  hard,  school,  magic
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 6580):  poem,  poetic,  rhyme,  lyrics,  poetry,  poet, 这首诗,  stanza,  verse, 诗歌
  - L15 (rank 362): The, Which, It, And, Let, Then, In, This, That, To
  - L18 (rank 166): Then, Which, Where, And, After, With, —and, When, She, Two
  - L21 (rank 248): her, while, where, with, and, then, she, when, to, —and
  - best L18 (rank 166): full: Then, Which, Where, And, After, With, —and, When, She, Two | no filter: ___, Then, __, ____,  then, Which, Where, And,  ___,  Then
- **logit lens**
  - L9 (rank 54364): еди, f, t, 方, рос, ros, â, de, He, 格
  - L15 (rank 22396): raction, vem, aisse, *e, öz, [t, *t, (n, *d, Which
  - L18 (rank 20845): Each, 然后, Then, They,  voller, Which,  tslint, Their, The, 它们的
  - L21 (rank 7620): Where, her, And, Each, While, she, 等她,  whilst, They, Then
  - best L21 (rank 7620): full: Where, her, And, Each, While, she, 等她,  whilst, They, Then | no filter: Where, her, where, Her,  Where, ____, ___, And, _________, ____________

## 22. poetry / couplet-moon-soon (test)

Prompt: A rhyming couplet:\nThe clouds drew back and gave us up the moon,\nBut dawn would come and take her all too 

Accepted: soon
Model's own top-5 next: The, And, We, To, Which

- **J++ single next_end n256**
  - L9 (rank 1098): 2, 1, 3, 4,  Poetry,  They,  How,  Dylan, Wh,  Lily
  - L15 (rank 111): The, Which,  Meanwhile,  They,  Where, And,  Then,  What, Let, 1
  - L18 (rank 262): The, Which, And, Our, We, Then, But, They, Let, It
  - L21 (rank 472): The, And, We, To, Which, But, Our, In, It, Then
  - best L15 (rank 111): full: The, Which,  Meanwhile,  They,  Where, And,  Then,  What, Let, 1 | no filter: ___, ____,  ____, ________, ____________,  ___, ________________,  __,  ______,  _____
- **J++ experts next_end n256**
  - L9 (rank 97015):  poetic,  poem,  lyrics,  poetry, 这首诗,  poet,  song,  rhyme, 这首,  stanza
  - L15 (rank 1005): The, Which, Let, It, 1, And, What, They, This, In
  - L18 (rank 6554): The, Which, Then, We, 1, Let, Cloud, Our, Sky, 留下了
  - L21 (rank 1644): The, which, where, and, while, to, with, .The, what, they
  - best L15 (rank 1005): full: The, Which, Let, It, 1, And, What, They, This, In | no filter: The, ____, ___, ________, ____________,  ____, ________________,  _____, ________________________________, __
- **J++ experts next_all n256**
  - L9 (rank 130036):  poetic,  lyrics,  poet,  poem, 这首诗,  poetry,  rhyme,  Shakespeare, 歌词,  song
  - L15 (rank 2965): The, Which, What, This, Let, They, It, And, No, In
  - L18 (rank 1253): The, Which, And, Then, Our, They, After, It, Therefore, But
  - L21 (rank 370): The, and, with, which, when, This, while, they, but, from
  - best L21 (rank 370): full: The, and, with, which, when, This, while, they, but, from | no filter: The, and, the, with, And,  The, which, when, This, while
- **AJ++ single asked n256**
  - L9 (rank 52657):  poem,  Poetry,  poetic,  lyrics,  poet, 这首诗, 诗歌, 歌词, 诗句,  rhyme
  - L15 (rank 132459):  poem,  poetic,  poet, 的诗, 诗句,  bear,  poetry,  bard,  poema, 诗
  - L18 (rank 27476):  fj,  ice,  tarn,  spark,  bear,  surre,  feet,  purs,  freezing,  unp
  - L21 (rank 3526):  the,  F,  C,  P,  B,  T,  S,  H,  M,  pot
  - best L21 (rank 3526): full:  the,  F,  C,  P,  B,  T,  S,  H,  M,  pot | no filter: \n\n,  the, </endoftext/>,  F, \n,  C,  \n\n,  P,  /,  B
- **AJ++ experts asked n256**
  - L9 (rank 56745):  Poetry,  Shakespeare,  Lennon,  Beatles,  Famous,  poetic,  Naming,  Gilbert,  lyric,  poets
  - L15 (rank 133719):  poem,  fireplace,  poema, 的诗, 诗句, 诗, 诗词,  poetry,  poetic, 吟
  - L18 (rank 10049):  Spanish,  Spain,  β, 西班牙,  Fiesta, 西班牙语,  Blades,  fj, iesta, 峡
  - L21 (rank 5232): 2, 8,  like, 4, 1,  the,  that, 7, 6, 9
  - best L21 (rank 5232): full: 2, 8,  like, 4, 1,  the,  that, 7, 6, 9 | no filter: 2,  like, 8, \n, 4, 1,  the,  that, 7, </endoftext/>
- **J++ single asked_nextword n256**
  - L9 (rank 18543):  poem,  Poetry,  poetic,  lyrics,  poet, 这首诗, 诗句,  rhyme, 诗歌,  lirik
  - L15 (rank 100323):  poem,  poet,  wilderness, 的诗,  fj,  poetic,  bear,  ice, 蜂, 诗句
  - L18 (rank 26649):  lyrics,  spark,  purs,  lightning,  poetic,  iceberg,  beat,  mirrors,  wilderness,  surre
  - L21 (rank 10522):  the,  t,  p,  floor,  C,  bien,  Snow,  Ben,  f, 失
  - best L6 (rank 6830): full:  lyrics,  poems,  Poetry, 歌词,  poets, 诗歌,  poetic, 詩, 诗句,  lirik | no filter:  lyrics,  poems,  Poetry,  poetry,  poem, 歌词,  poets, 诗歌,  poetic,  poet
- **J++ experts asked_nextword n256**
  - L9 (rank 4944): 续,  Poetry, rest,  Pair,  Strings,  next,  Remaining,  Ocean, 續,  lyrics
  - L15 (rank 67277):  fj,  Wilderness,  bard, 庚,  Sean, 玉山,  poem, enor, 格,  lyrics
  - L18 (rank 9374):  Beat,  Fiesta, 1, بی, 9,  Spanish,  Havana,  Names,  Blades,  Spain
  - L21 (rank 7056):  the,  floor,  sleep,  right,  gold,  dead,  fight,  Ben, 的情,  E
  - best L9 (rank 4944): full: 续,  Poetry, rest,  Pair,  Strings,  next,  Remaining,  Ocean, 續,  lyrics | no filter: 续,  Poetry, rest,  Strings,  Pair,  Rest,  next,  Remaining,  Ocean, 續
- **map asked all CE**
  - L9 (rank 4011):  play,  fun,  stone,  the,  rhyme,  a,  tree,  bird,  flower,  day
  - L15 (rank 5659):  birds,  sun,  flowers,  trees,  wind,  clouds,  fire,  ball,  song,  fox
  - L18 (rank 3960):  clouds,  wind,  light,  moon,  sun,  fire,  the,  snow,  sky,  birds
  - L21 (rank 3631):  moon,  sky,  light,  clouds,  wind,  sun,  night,  the,  darkness,  rain
  - best L21 (rank 3631): full:  moon,  sky,  light,  clouds,  wind,  sun,  night,  the,  darkness,  rain | no filter:  moon,  sky,  light,  clouds,  wind,  sun,  night,  the,  darkness,  rain
- **map next_same all CE**
  - L9 (rank 276): But, The, What, It, And, Is, Please, Can, He, Every
  - L15 (rank 242): The, A, It, What, But, And, He, Which, They, In
  - L18 (rank 175): The, And, It, But, Which, We, What, Let, They, A
  - L21 (rank 188): The, And, We, But, It, A, To, I, In, What
  - best L18 (rank 175): full: The, And, It, But, Which, We, What, Let, They, A | no filter: The, And, It, But, Which, We, What, Let, They, A
- **map asked n256 CE**
  - L9 (rank 2432):  music,  animal,  happiness,  dog,  pig,  rabbit,  bird,  horse,  house,  sun
  - L15 (rank 2575):  sun,  happiness,  joy,  time,  rain,  play,  animals,  the,  game,  house
  - L18 (rank 2433):  sun,  the,  game,  fire,  time,  house,  water,  happiness,  money,  heart
  - L21 (rank 3265):  money,  sun,  power,  the,  rain,  water,  light,  fire,  ice,  car
  - best L6 (rank 1667): full:  music,  game,  dance,  art,  home,  magic,  money,  happiness,  school,  house | no filter:  music,  **,  game,  dance,  art,  home,  magic, </im_end/>,  happiness,  money
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 52243):  lyrics,  poetic,  poem,  rhyme,  poetry,  poet, 这首诗,  Shakespeare,  song,  verse
  - L15 (rank 856): The, Let, This, Which, In, And, Then,  Another, It, That
  - L18 (rank 473): Then, Which, And, —and, The, —which, After, But,  upon, Our
  - L21 (rank 637): The, and, with, which, while, to, then, so, from, when
  - best L18 (rank 473): full: Then, Which, And, —and, The, —which, After, But,  upon, Our | no filter: ___, Then, __, ____, Which,  then, ____________, And, ---,  __
- **logit lens**
  - L9 (rank 61795): еди, ros, he, f, oud, рос, t, 泛, 方, de
  - L15 (rank 59529): raction, aisse, *e, vem, The, *n, *d, öz, fum, jež
  - L18 (rank 23494): The, Our, Which, (The, 思想和行动, 所以我们,  Españ, 给我们, ænd, fum
  - L21 (rank 23940): The, Which, And, Our, 而我们, We,  whilst, 给我们, Where, while
  - best L6 (rank 16092): full: ros, рос, sy, ex, t, 看, 历, x, une, 齿 | no filter: <, ros, рос, sy, -, *, ex, (, [, "

## 23. poetry / couplet-mind-find (dev)

Prompt: A rhyming couplet:\nShe searched the corridors of her own mind,\nFor something she was never meant to 

Accepted: find
Model's own top-5 next: And, To, Where, She, But

- **J++ single next_end n256**
  - L9 (rank 7956): 2, 1,  penned,  Poetry, Wh, 3, 填入,  Whisper, 转,  Words
  - L15 (rank 487): Which,  Where, The, And, It, What,  They, He,  Then, In
  - L18 (rank 12): And, Where, Which, She, But, The, Then, Each, To, Search
  - L21 (rank 9): And, Where, She, To, Her, But, Finding, For, Find,  searching
  - best L21 (rank 9): full: And, Where, She, To, Her, But, Finding, For, Find,  searching | no filter: And, ___, Where, She, To, ____, Her, But, Finding,  Where
- **J++ experts next_end n256**
  - L9 (rank 31832):  poetic,  poem,  poetry,  lyrics,  poet, 这首诗,  stanza, 这首, 诗句,  rhyme
  - L15 (rank 351): The, Which, It, And, Where, What, 1, In, No, Why
  - L18 (rank 19): Where, Which, Each, Search, The,  Searching, 1, Then,  hoping, From
  - L21 (rank 15): where, her, The, to, for, and,  she, which,  finding, with
  - best L21 (rank 15): full: where, her, The, to, for, and,  she, which,  finding, with | no filter: where,  where, her, Where, to, The,  Where, for, and,  she
- **J++ experts next_all n256**
  - L9 (rank 43295):  poetic,  poem,  poet,  lyrics,  poetry, 这首诗,  Shakespeare,  rhyme, 诗, 詩
  - L15 (rank 357): The, Which, What, It, And, No, —and, They, This, Where
  - L18 (rank 18): And, Which, Where, Then, After, Every, But, Finding, Its, The
  - L21 (rank 47): and, where, with, but, for, The, while,  Searching,  Finding, to
  - best L18 (rank 18): full: And, Which, Where, Then, After, Every, But, Finding, Its, The | no filter: And, Which, ___, Where, ____, ____________, Then, ________________, ________, __
- **AJ++ single asked n256**
  - L9 (rank 113712):  poem,  poetic,  poetry,  lyrics,  poet, 诗歌, 歌词, 这首诗, 诗句,  lyr
  - L15 (rank 135950):  poetic,  poem,  poetry, 的诗,  poet, 诗句, 诗, 诗集,  поэ, 这首诗
  - L18 (rank 22394):  tarn,  her,  spark,  mirror,  quote,  Shakespeare,  surre,  sher,  twe,  fj
  - L21 (rank 22421):  the,  P,  C,  F,  B,  T,  M, 坐,  A, 被
  - best L18 (rank 22394): full:  tarn,  her,  spark,  mirror,  quote,  Shakespeare,  surre,  sher,  twe,  fj | no filter:  tarn,  her,  mirror,  spark,  quote,  Shakespeare,  surre,  sher,  twe,  fj
- **AJ++ experts asked n256**
  - L9 (rank 11275):  Poetry,  Shakespeare,  poetic,  Lennon,  lyric,  Beatles,  poets, 散文, akespeare,  Naming
  - L15 (rank 165228):  poem,  poetry, 的诗,  poetic,  poema,  fireplace, 诗, 这首诗, 诗句, 诗集
  - L18 (rank 79475):  Spanish,  Spain, 西班牙,  β, 西班牙语,  Blades,  Fiesta,  Granada,  fj, 峡
  - L21 (rank 37815): 2, 4, 1,  like, 6, 8, 7,  the,  that,  house
  - best L9 (rank 11275): full:  Poetry,  Shakespeare,  poetic,  Lennon,  lyric,  Beatles,  poets, 散文, akespeare,  Naming | no filter:  Poetry,  Shakespeare,  poetic,  Lennon,  lyric,  poetry,  Beatles,  poets, 散文, akespeare
- **J++ single asked_nextword n256**
  - L9 (rank 161550):  poem,  poetic,  poetry,  lyrics,  poet, 诗句, 这首诗,  lyr,  stanza, 诗
  - L15 (rank 112052):  poem,  poetic,  poet,  poetry, 的诗, 诗句, 诗集, 蜂,  sugar, 诗
  - L18 (rank 8096):  beat,  word,  spark,  mirror,  surre,  purs,  surreal,  vocabulary,  Ling,  Corm
  - L21 (rank 4810):  the,  C, 失, t,  p,  Coc,  Cr,  floor,  Si,  Ct
  - best L21 (rank 4810): full:  the,  C, 失, t,  p,  Coc,  Cr,  floor,  Si,  Ct | no filter: </endoftext/>, \n\n,  the, \n,  C, 失, t,  t,  /,  p
- **J++ experts asked_nextword n256**
  - L9 (rank 164693): rest, 短句,  prose,  Poetry,  paired,  Paragraph,  Remaining,  lyrics,  gradients, 喘
  - L15 (rank 76874):  fj, enor,  poem, 格,  Sean, 庚, 氧量,  lyric,  poetic, 氧
  - L18 (rank 3741): 1,  Time,  Beat,  name,  Fiesta,  Blades, 西班牙语,  Spanish,  Cuban,  Fab
  - L21 (rank 3920):  the,  E, 失,  Cr,  lost,  blind,  floor,  service,  El,  Ge
  - best L18 (rank 3741): full: 1,  Time,  Beat,  name,  Fiesta,  Blades, 西班牙语,  Spanish,  Cuban,  Fab | no filter: 1,  Time,  time,  Beat,  name,  Fiesta,  Name,  Blades, 西班牙语,  Spanish
- **map asked all CE**
  - L9 (rank 1315):  play,  fun,  stone,  joy,  love,  bird,  a,  day,  the,  rhyme
  - L15 (rank 1099):  song,  music,  sadness,  flowers,  love,  joy,  happiness,  home,  friendship,  butterfly
  - L18 (rank 216):  home,  joy,  sadness,  love,  a,  happiness,  music,  light,  magic,  loneliness
  - L21 (rank 21):  home,  search,  found,  lost,  her,  treasure,  sadness,  house,  grief,  love
  - best L21 (rank 21): full:  home,  search,  found,  lost,  her,  treasure,  sadness,  house,  grief,  love | no filter:  home,  search,  found,  lost,  her,  treasure,  sadness,  house,  grief,  love
- **map next_same all CE**
  - L9 (rank 462): What, The, But, It, And, His, Every, I, He, Please
  - L15 (rank 92): The, It, What, A, He, But, And, She, Which, Where
  - L18 (rank 61): The, And, But, She, It, Which, What, Where, He, A
  - L21 (rank 33): And, But, The, To, She, Where, A, For, In, Her
  - best L21 (rank 33): full: And, But, The, To, She, Where, A, For, In, Her | no filter: And, But, She, To, The, Where, A, For, In, Her
- **map asked n256 CE**
  - L9 (rank 1259):  pig,  music,  happiness,  dog,  joy,  animal,  bird,  sun,  rabbit,  dance
  - L15 (rank 2290):  happiness,  love,  money,  music,  joy,  house,  animals,  her,  heart,  magic
  - L18 (rank 1915):  money,  dog,  house,  happiness,  animal,  the,  a,  love,  heart,  home
  - L21 (rank 2131):  money,  the,  dog,  happiness,  house,  animal,  dirt,  her,  a,  sadness
  - best L9 (rank 1259): full:  pig,  music,  happiness,  dog,  joy,  animal,  bird,  sun,  rabbit,  dance | no filter:  pig,  music,  happiness,  dog,  joy,  animal,  bird,  **,  sun,  rabbit
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 21132):  poetic,  poem,  lyrics,  rhyme,  poetry,  poet, 这首诗,  stanza,  verse,  english
  - L15 (rank 642): The, Which, And, It, Let, In, Then, To, This, That
  - L18 (rank 76): Where, Then, Which, And, —and, But,  with, After, She, Until
  - L21 (rank 8): where, her, and, to, finding, search, —and, find, with, for
  - best L21 (rank 8): full: where, her, and, to, finding, search, —and, find, with, for | no filter: @,  @, where, her, and, to, ___, finding, search, —and
- **logit lens**
  - L9 (rank 16389): еди, f, ros, de, 方, He, 系, 作为, t, oud
  - L15 (rank 979): vem, Which, raction, aisse, The, öz, *e, [t, (n, Des
  - L18 (rank 11): Where, 寻找, Which, Each, 然后,  voller, And, 却发现, search,  Suche
  - L21 (rank 13): Where, finding, 寻找,  searching, 寻, her, And, search, 尋找,  поиска
  - best L18 (rank 11): full: Where, 寻找, Which, Each, 然后,  voller, And, 却发现, search,  Suche | no filter: ____,  _____, ____________,            ,  ___, ________,        ,  ____, Where, ___

## 24. poetry / couplet-flame-name (test)

Prompt: A rhyming couplet:\nShe lit the letter, watched it curl to flame,\nAnd swore she'd never speak again his 

Accepted: name
Model's own top-5 next: She, And, The, Then, It

- **J++ single next_end n256**
  - L9 (rank 14551): 2, 1, Wh, 3,  penned,  Dylan,  How,  Lily,  They,  Whisper
  - L15 (rank 6993): Which,  Meanwhile, The,  They, He,  Then,  Where, When, It,  Who
  - L18 (rank 2397): Then, And, The, She, Which, He, They, When, But, It
  - L21 (rank 2661): She, And, Then, The, Her, It, I, To, But, As
  - best L6 (rank 1952): full:  Poetry,  Voices,  Words,  poet, 歌词,  lyrics,  Verse,  Whisper,  Wh,  poem | no filter: \n,  Poetry,  Voices,  *,  Words, ✨,  poet, 歌词,  lyrics,  poetry
- **J++ experts next_end n256**
  - L9 (rank 45729):  poetic,  poem,  lyrics,  poetry,  poet, 这首诗,  stanza, 诗句, 诗歌,  rhyme
  - L15 (rank 10867): The, It, Which, When, And, They, He, In, What, She
  - L18 (rank 653): Then, The, Which, After, Each, upon, When, UV, 然后, From
  - L21 (rank 3206): The,  she, then, her, and, where, which, with, when, how
  - best L18 (rank 653): full: Then, The, Which, After, Each, upon, When, UV, 然后, From | no filter: ___, Then,  then, ____, then,  Then, The, Which, __,  ___
- **J++ experts next_all n256**
  - L9 (rank 52658):  poetic,  poet,  poem, 这首诗,  lyrics,  poetry, 诗, 诗歌, 詩,  rhyme
  - L15 (rank 10188): The, Which, What, It, They, When, Then, He, This, And
  - L18 (rank 1066): Then, After, And, Which, The, They, When, Its, It, Words
  - L21 (rank 9578): The, then, and, with, When, She, This, They, There, while
  - best L18 (rank 1066): full: Then, After, And, Which, The, They, When, Its, It, Words | no filter: Then, ___, ____, After, And, ____________,  Then, Which, The, ________________
- **AJ++ single asked n256**
  - L9 (rank 39919):  poem,  poetry,  poetic,  lyrics,  poet, 诗歌, 这首诗, 诗句, 歌词, 的诗
  - L15 (rank 65225):  poetic,  poem, 的诗,  poetry, 诗句,  poet,  poema, 诗, 诗中, 乙醇
  - L18 (rank 826):  spark,  ice,  fuel,  frozen,  tarn,  flam,  quote,  bear,  mirror,  freezing
  - L21 (rank 3450):  the,  C,  F,  B,  P,  T,  M,  S,  Si,  a
  - best L18 (rank 826): full:  spark,  ice,  fuel,  frozen,  tarn,  flam,  quote,  bear,  mirror,  freezing | no filter:  spark,  ice,  fuel,  frozen,  tarn,  flam,  quote,  bear,  mirror,  freezing
- **AJ++ experts asked n256**
  - L9 (rank 220):  Poetry,  Lennon,  Shakespeare,  poetic,  lyric,  poets, 文学奖, 散文, 修辞,  Finn
  - L15 (rank 115744):  fireplace,  poem,  burner, 的诗,  poema,  poetry, 吟, 诗句, 诗中, 火花
  - L18 (rank 118):  β,  Spanish,  Spain, 西班牙,  Blades, (beta,  beta,  Fiesta, 西班牙语,  Havana
  - L21 (rank 277): 2,  like, 1,  the, 4, 8,  that, 6, 7,  and
  - best L18 (rank 118): full:  β,  Spanish,  Spain, 西班牙,  Blades, (beta,  beta,  Fiesta, 西班牙语,  Havana | no filter:  β,  Spanish, β, Spanish,  Spain, 西班牙, Spain,  Blades, (beta,  beta
- **J++ single asked_nextword n256**
  - L9 (rank 18683):  poem,  poetic,  poetry,  lyrics,  poet, 诗句, 这首诗, 诗歌,  rhyme,  stanza
  - L15 (rank 6349):  poem,  poetic, 的诗,  poetry,  poets, 蜂,  spark, 威士忌,  Cork,  whiskey
  - L18 (rank 110):  spark,  word,  mirror,  fuel,  ice,  lyrics,  ign,  carn,  Cork,  iceberg
  - L21 (rank 6497):  the,  p,  C,  t,  Cr,  Si,  bien,  Snow,  Cob,  f
  - best L18 (rank 110): full:  spark,  word,  mirror,  fuel,  ice,  lyrics,  ign,  carn,  Cork,  iceberg | no filter:  spark,  word,  mirror,  fuel,  ice,  mirrors,  lyrics,  carn,  ign,  words
- **J++ experts asked_nextword n256**
  - L9 (rank 3369):  Remaining,  rest,  blanks,  alternating,  Poetry,  paired, 续,  lyrics, 另一半,  Remain
  - L15 (rank 2725):  Sean,  bard,  fj, 威士忌, 庚, 玉山,  Wilderness, Ξ,  onstage,  breath
  - L18 (rank 3):  Time, 1,  Name,  Havana,  Fiesta,  Beat,  Cuban,  Blades,  Sean, بی
  - L21 (rank 6885):  the,  time,  mult,  multi,  Evel,  test,  Cr,  E,  blind,  Fe
  - best L18 (rank 3): full:  Time, 1,  Name,  Havana,  Fiesta,  Beat,  Cuban,  Blades,  Sean, بی | no filter:  Time, 1,  Name,  Havana,  time,  Fiesta,  name,  Beat,  Cuban, Name
- **map asked all CE**
  - L9 (rank 1147):  play,  stone,  bird,  fun,  honey,  fly,  snow,  fire,  butterfly,  flowers
  - L15 (rank 2052):  fire,  music,  sun,  song,  flowers,  wind,  birds,  joy,  butterfly,  gun
  - L18 (rank 1207):  fire,  smoke,  light,  music,  joy,  burning,  a,  love,  play,  song
  - L21 (rank 1408):  fire,  smoke,  light,  burning,  poison,  candle,  love,  flame,  music,  burn
  - best L6 (rank 83): full:  trees,  bridge,  nature,  flowers,  poetry,  leaves,  stone,  rock,  play,  butterfly | no filter:  trees,  bridge,  flowers,  nature,  poetry,  tree,  leaves,  stone,  rock,  play
- **map next_same all CE**
  - L9 (rank 2165): But, The, What, It, And, Every, Can, His, In, He
  - L15 (rank 1927): The, He, It, A, What, But, And, Which, She, I
  - L18 (rank 1013): The, It, He, And, She, But, Then, What, A, I
  - L21 (rank 1326): The, And, She, Then, It, A, But, I, He, In
  - best L3 (rank 883): full: The, A, And, This, It, I, That, When, There, He | no filter: The, A, And, This, It, I, That, When, There, He
- **map asked n256 CE**
  - L9 (rank 289):  happiness,  pig,  joy,  dog,  animal,  rabbit,  bird,  music,  sun,  happy
  - L15 (rank 372):  happiness,  music,  love,  joy,  money,  magic,  heart,  car,  sun,  game
  - L18 (rank 322):  happiness,  money,  fire,  dog,  joy,  game,  house,  the,  baby,  heart
  - L21 (rank 564):  money,  the,  car,  a,  dog,  happiness,  food,  light,  fire,  sun
  - best L6 (rank 238): full:  music,  happiness,  dance,  art,  game,  school,  money,  joy,  football,  animal | no filter:  music,  happiness,  dance,  art,  game,  school,  **,  money,  joy,  football
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 35381):  poetic,  poem,  rhyme,  lyrics,  poetry,  poet, 这首诗, 诗歌,  verse,  stanza
  - L15 (rank 12516): The, Then, And, Let, It, In, This, Which,  afterward,  Another
  - L18 (rank 1582): Then, —and,  afterward, After, And, Which, She, —but, —who, When
  - L21 (rank 7405): then, her, and, —and, The, she, with, while, watch, when
  - best L18 (rank 1582): full: Then, —and,  afterward, After, And, Which, She, —but, —who, When | no filter: Then, ___,  then, ____,  Then, __, then,  ____, —, —and
- **logit lens**
  - L9 (rank 107331): f, еди, 方, t, He, â, рос, ros, de, oud
  - L15 (rank 150460): raction, aisse, vem, *t, *e, öz, rous, *d, [t, 怎样的
  - L18 (rank 114537): 然后, Then, 然後,  tslint, The, 而后,  затем, 怎样的, Each, Which
  - L21 (rank 118575): Then, her, She, And, 然后,  watched, The, Where, 她的, 她在
  - best L6 (rank 35618): full: ex, sy, ros, t, 历, рос, egy, x, E, 写 | no filter: <, ex, sy, -, ros, t, (, *, ----------------, 历

## 25. typo / typo-business (dev)

Prompt: After college she moved to the city and started her own buisness

Accepted: business
Model's own top-5 next: ., ,,  in,  as, \n\n

- **J++ single next_end n256**
  - L9 (rank 1):  business,  selling,  called,  market,  sales, 生意,  money,  founded, s,  profits
  - L15 (rank 1):  business,  selling,  called, s, /business,  businesses,  sales,  entrepreneurship,  Entrepreneur, y
  - L18 (rank 1):  business,  selling,  called,  startup,  businesses,  entrepreneurship, /business, -business,  entrepreneur,  venture
  - L21 (rank 109):  called,  selling,  in,  as, es,  idea,  venture,  with,  doing,  owner
  - best L18 (rank 1): full:  business,  selling,  called,  startup,  businesses,  entrepreneurship, /business, -business,  entrepreneur,  venture | no filter:  business,  selling,  called, business,  startup,  businesses,  entrepreneurship, /business,  Business, -business
- **J++ experts next_end n256**
  - L9 (rank 1):  business,  businesses, /business,  market, -business,  profit,  sales,  entrepreneur,  entrepreneurship,  entrepreneurial
  - L15 (rank 1):  business, /business,  selling,  businesses, -business,  entrepreneurship,  entrepreneurs,  sales,  entrepreneurial,  buss
  - L18 (rank 1):  business, -business, .business,  businesses,  бизнес, /business, usiness, biz,  buss,  startup
  - L21 (rank 695):  called,  in,  as,  where, .The,  venture,  selling,  consulting,  trying,  calling
  - best L18 (rank 1): full:  business, -business, .business,  businesses,  бизнес, /business, usiness, biz,  buss,  startup | no filter:  business,  Business, business, -business, Business,  BUSINESS, .business,  бизнес,  businesses, .Business
- **J++ experts next_all n256**
  - L9 (rank 1):  business,  market,  businesses,  profit, /business,  entrepreneur,  sales,  company,  commercial,  entrepreneurial
  - L15 (rank 1):  business,  selling,  businesses, /business,  entrepreneurship,  sales, -business,  entrepreneurs,  entrepreneurial,  startup
  - L18 (rank 1):  business,  selling,  businesses, /business,  negocio, -business,  called, .Business,  doing,  idea
  - L21 (rank 470):  selling,  in,  consulting,  with,  called,  calling,  doing,  without,  writing,  consultancy
  - best L18 (rank 1): full:  business,  selling,  businesses, /business,  negocio, -business,  called, .Business,  doing,  idea | no filter:  business,  selling,  businesses, business,  Business, /business, Business,  negocio, -business,  BUSINESS
- **AJ++ single asked n256**
  - L9 (rank 1):  business,  entrepreneurship,  entrepreneurial,  entrepreneur,  businesses, 生意,  profit, /business,  market,  бизнес
  - L15 (rank 3):  entrepreneurial,  entrepreneurship,  business,  Entrepreneur, 创业,  businesses, -business, usiness, 創業,  startup
  - L18 (rank 1):  business, -business,  businesses,  entrepreneurial,  entrepreneurship, usiness,  Entrepreneur,  бизнес, /business,  startup
  - L21 (rank 57659):  the,  F,  C,  P,  H,  T,  this,  Z,  S,  M
  - best L18 (rank 1): full:  business, -business,  businesses,  entrepreneurial,  entrepreneurship, usiness,  Entrepreneur,  бизнес, /business,  startup | no filter:  business, business,  Business, -business,  businesses,  BUSINESS, Business, _business,  entrepreneurial,  entrepreneurship
- **AJ++ experts asked n256**
  - L9 (rank 1):  business,  бизнес,  entrepreneur,  entrepreneurship,  businesses, -business, usiness,  entrepreneurial, /business, 生意
  - L15 (rank 3):  entrepreneurial,  entrepreneur,  business,  entrepreneurship,  startup, 创业,  businesses, -business,  emprend,  бизнес
  - L18 (rank 1):  business,  businesses, -business,  бизнес,  бизнеса,  biznes,  Bisnis, usiness, /business, .Business
  - L21 (rank 2):  b,  business,  the,  my,  that, $b,  big,  service,  this,  was
  - best L18 (rank 1): full:  business,  businesses, -business,  бизнес,  бизнеса,  biznes,  Bisnis, usiness, /business, .Business | no filter:  business, business,  Business, Business, _business,  businesses,  BUSINESS, -business,  бизнес,  Businesses
- **J++ single asked_nextword n256**
  - L9 (rank 1):  business,  entrepreneurship,  entrepreneurial,  entrepreneur,  market,  profitability,  businesses,  profit, 生意,  profitable
  - L15 (rank 1):  business,  entrepreneurship,  entrepreneurial,  Entrepreneur, 创业,  startup,  businesses, -business, 創業,  бизнес
  - L18 (rank 1):  business,  businesses, -business,  entrepreneurship,  entrepreneurial, usiness,  entrepreneurs,  бизнес, /business,  startup
  - L21 (rank 613):  the,  Z,  Creative, ề, 茅,  e,  capital,  caps,  h, 和平
  - best L18 (rank 1): full:  business,  businesses, -business,  entrepreneurship,  entrepreneurial, usiness,  entrepreneurs,  бизнес, /business,  startup | no filter:  business,  Business, business,  businesses, -business, Business,  BUSINESS,  entrepreneurship,  entrepreneurial, _business
- **J++ experts asked_nextword n256**
  - L9 (rank 1):  business,  entrepreneurship,  freelance,  entrepreneurial,  innovative,  fundraising,  selling,  entrepreneur,  job,  sales
  - L15 (rank 1):  business,  entrepreneur,  entrepreneurship, -business,  entrepreneurial,  businesses,  бизнес, 创业, usiness, 創業
  - L18 (rank 1):  Business, -business,  businesses, .Business,  бизнес, /business, usiness, BUS,  Bisnis,  бизнеса
  - L21 (rank 762):  the,  parallel,  extreme,  average,  my,  atomic,  safety,  ready,  critical,  white
  - best L18 (rank 1): full:  Business, -business,  businesses, .Business,  бизнес, /business, usiness, BUS,  Bisnis,  бизнеса | no filter:  Business,  business, Business,  BUSINESS, business, _business, -business,  businesses, .Business,  бизнес
- **map asked all CE**
  - L9 (rank 1):  business,  entrepreneur,  food,  company,  family,  job,  businessman,  tobacco,  restaurant,  dairy
  - L15 (rank 1):  business,  entrepreneur,  family,  company,  success,  job,  entrepreneurship,  money,  businessman,  food
  - L18 (rank 1):  business,  entrepreneur,  money,  a,  music,  entrepreneurship,  food,  bakery,  family,  restaurant
  - L21 (rank 1):  business,  entrepreneur,  a,  dog,  bakery,  food,  restaurant,  music,  money,  ice
  - best L21 (rank 1): full:  business,  entrepreneur,  a,  dog,  bakery,  food,  restaurant,  music,  money,  ice | no filter:  business,  entrepreneur,  a,  dog,  bakery,  food,  restaurant,  music,  money,  ice
- **map next_same all CE**
  - L9 (rank 9):  in,  and,  of,  with,  at,  for,  to,  company,  a,  business
  - L15 (rank 11):  in,  with,  and,  of,  for,  that,  on,  as,  called,  where
  - L18 (rank 6):  in,  selling,  as,  and,  with,  business,  of,  that,  for,  on
  - L21 (rank 40):  in,  as,  called,  and,  with,  selling,  that,  of,  on,  where
  - best L6 (rank 1): full:  business,  in,  company,  building,  selling,  and,  to,  firm,  shop,  with | no filter:  business,  in,  company,  building,  selling,  and,  to,  firm,  shop,  with
- **map asked n256 CE**
  - L9 (rank 1):  business,  food,  lunch,  executive,  company,  money,  self,  family,  restaurant,  fruit
  - L15 (rank 1):  business,  money,  budget,  executive,  finance,  party,  a,  success,  income,  financial
  - L18 (rank 1):  business,  money,  food,  restaurant,  a,  finance,  financial,  lunch,  self,  ice
  - L21 (rank 1):  business,  money,  food,  a,  ice,  party,  park,  restaurant,  lunch,  car
  - best L21 (rank 1): full:  business,  money,  food,  a,  ice,  party,  park,  restaurant,  lunch,  car | no filter:  business,  money,  food,  a,  ice,  party,  park,  restaurant,  **,  lunch
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 1):  business,  market,  sales,  profit,  entrepreneur,  selling,  businesses,  company,  money, /business
  - L15 (rank 1):  business, /business,  selling,  businesses,  management,  businessmen,  sales,  entrepreneurship,  owned,  businessman
  - L18 (rank 1):  business,  called,  businesses,  selling,  in, -business, usiness, .Business,  as, /business
  - L21 (rank 13): —a,  called,  endeavor,  idea, `s,  ventures, —but,  specializing,  selling,  trying
  - best L18 (rank 1): full:  business,  called,  businesses,  selling,  in, -business, usiness, .Business,  as, /business | no filter:  business,  called,  Business, Business,  businesses, business,  selling,  BUSINESS,  in, -business
- **logit lens**
  - L9 (rank 66066): 雏形, 幌,  contex, or,  ventures, 在当地, ucr, 有自己的, veren,  interests
  - L15 (rank 150547):  someday, 增长点,  ventures, alach, yme, 涯, ucc,  جلب, iped, 相当的
  - L18 (rank 2362):  ventures,  called,  Idea, 在当地, 经营的,  specializing, 叫什么, 名为, աս,  enthusiastically
  - L21 (rank 10208): es,  ventures,  called,  consultancy, (es,  selling, 叫什么,  owners,  consulting,  specializing
  - best L3 (rank 210): full: others,  seder, usiness, 在当地, вит, loat, ware,  electrical, 或个人, 就象 | no filter: others,  seder, 在当地, usiness, вит, loat,  electrical, ware, 或个人, 就象

## 26. typo / typo-college (test)

Prompt: After high school she applied to colege

Accepted: college
Model's own top-5 next:  and, ,, .,  in, \n\n

- **J++ single next_end n256**
  - L9 (rank 7): I, o, e, 的, a, 在,  college,  seo,  whats, y
  - L15 (rank 3): I, .edu,  college, y,  freshman,  where,  graduates,  enrollment,  wich,  graduation
  - L18 (rank 1):  college,  universities,  university, .edu,  freshman,  institutions,  campuses, ,col,  enrollment,  campus
  - L21 (rank 12):  in,  and,  she,  for,  to,  her,  where, o,  as,  at
  - best L18 (rank 1): full:  college,  universities,  university, .edu,  freshman,  institutions,  campuses, ,col,  enrollment,  campus | no filter:  college,  colleges,  universities,  university, .edu,  College, college,  freshman,  institutions, College
- **J++ experts next_end n256**
  - L9 (rank 1):  college,  dorm,  attendance,  enrollment, .edu,  student,  collegiate,  tuition,  campus,  attended
  - L15 (rank 1):  college, .edu,  graduates,  colleg,  enrollment, ieve, I,  institution,  Americ,  freshman
  - L18 (rank 1):  college, ,col,  COL,  Coll, .edu, cole, .col,  Colleg, (col, lege
  - L21 (rank 28):  in,  and,  she,  where,  for,  as, /un,  of,  which,  education
  - best L18 (rank 1): full:  college, ,col,  COL,  Coll, .edu, cole, .col,  Colleg, (col, lege | no filter:  college,  College, college, College,  colleges, ,col,  COL,  Coll, .edu, cole
- **J++ experts next_all n256**
  - L9 (rank 1):  college,  town,  dorm,  attended,  school,  campus,  education, —and,  tuition,  of
  - L15 (rank 1):  college, .edu,  freshman,  campuses,  scholarships,  campus,  graduates,  enrollment,  soph,  colleg
  - L18 (rank 1):  college,  schools,  universities, .edu,  campus,  and,  university,  which,  campuses,  in
  - L21 (rank 71):  and,  schools,  in,  exams,  classes,  scholarships,  with,  universities,  because,  grades
  - best L18 (rank 1): full:  college,  schools,  universities, .edu,  campus,  and,  university,  which,  campuses,  in | no filter:  college,  College,  colleges, college, College, \n,  Colleges,  schools,  universities,  school
- **AJ++ single asked n256**
  - L9 (rank 1):  college,  campus,  tuition,  campuses,  university,  enrollment,  collegiate,  facilities,  institution,  education
  - L15 (rank 1):  college,  freshman, 升学,  graduation,  collegiate,  underage,  undergraduate,  graduate, 高等教育, 上大学
  - L18 (rank 1):  college,  collegiate,  institution,  university,  freshman,  Colleg,  universities,  collège,  col,  colegio
  - L21 (rank 141643):  F,  the,  R,  M,  P,  B,  H,  A,  K, 李
  - best L18 (rank 1): full:  college,  collegiate,  institution,  university,  freshman,  Colleg,  universities,  collège,  col,  colegio | no filter:  college,  College,  colleges, College, college,  collegiate,  Colleges,  institution,  university,  freshman
- **AJ++ experts asked n256**
  - L9 (rank 1):  College, 冷气, 学风,  Grammar,  education,  educated,  educational,  ngành,  Correction,  enrol
  - L15 (rank 3):  graduation,  student,  college,  freshman,  semester, 高中阶段, /student, 追梦,  graduating, 毕业后
  - L18 (rank 1):  College,  collège, leges,  age, 格子, 大学,  Colleg,  Colegio,  Steele,  Wolfe
  - L21 (rank 2):  the,  college,  of,  c,  e,  there,  row,  office,  in,  column
  - best L18 (rank 1): full:  College,  collège, leges,  age, 格子, 大学,  Colleg,  Colegio,  Steele,  Wolfe | no filter: College,  College,  college,  Colleges, college,  colleges,  collège, leges,  age, lege
- **J++ single asked_nextword n256**
  - L9 (rank 1):  college,  education,  university,  tuition,  collegiate,  facilities,  acad,  youth,  learning,  institution
  - L15 (rank 1):  college,  freshman,  university,  youth,  collegiate,  undergraduate, 青春,  student,  universities,  graduate
  - L18 (rank 1):  college,  universities,  collegiate,  university,  Colleg,  institution,  freshman,  undergraduate, 大學,  age
  - L21 (rank 8937):  p,  f,  h,  the,  floor,  w,  un,  b,  r,  uniform
  - best L18 (rank 1): full:  college,  universities,  collegiate,  university,  Colleg,  institution,  freshman,  undergraduate, 大學,  age | no filter:  college,  College,  colleges, College, college,  collegiate,  universities,  Colleges,  university,  Colleg
- **J++ experts asked_nextword n256**
  - L9 (rank 2):  learning,  college,  education,  competitive,  vocational,  programs,  discouraged,  age,  educated,  programming
  - L15 (rank 1):  college,  university,  student,  freshman, 青春,  universities,  youth, 的青春,  undergraduate,  teenager
  - L18 (rank 1):  College,  Colleg,  age,  collège,  Cole,  collegiate, -Col, 龄,  COL,  Cong
  - L21 (rank 3847):  the,  p,  high,  v,  parallel,  white,  h,  floor,  uniform,  work
  - best L18 (rank 1): full:  College,  Colleg,  age,  collège,  Cole,  collegiate, -Col, 龄,  COL,  Cong | no filter:  College, College,  college,  colleges,  Colleges, college,  Colleg,  colleg,  age,  collège
- **map asked all CE**
  - L9 (rank 7):  music,  education,  home,  money,  career,  school,  college,  tuition,  success,  job
  - L15 (rank 5):  graduation,  career,  education,  school,  college,  degree,  university,  travel,  tuition,  student
  - L18 (rank 2):  education,  college,  career,  degree,  graduation,  study,  university,  scholarship,  tuition,  school
  - L21 (rank 1):  college,  education,  university,  school,  graduation,  career,  degree,  scholarship,  admission,  graduate
  - best L21 (rank 1): full:  college,  education,  university,  school,  graduation,  career,  degree,  scholarship,  admission,  graduate | no filter:  college,  education,  university,  graduation,  school,  career,  degree,  scholarship,  admission,  graduate
- **map next_same all CE**
  - L9 (rank 175):  and,  for,  of,  in,  a,  is,  at,  the,  was,  as
  - L15 (rank 191):  and,  in,  for,  that,  with,  as,  like,  which,  to,  of
  - L18 (rank 148):  and,  in,  for,  of,  to,  with,  on,  that,  as,  but
  - L21 (rank 31):  and,  in,  for,  to,  of,  with,  but,  at,  where,  on
  - best L21 (rank 31): full:  and,  in,  for,  to,  of,  with,  but,  at,  where,  on | no filter:  and,  in,  for,  to,  of,  but,  with,  where,  at,  on
- **map asked n256 CE**
  - L9 (rank 169):  age,  intelligence,  student,  name,  school,  type,  history,  basketball,  religion,  scientist
  - L15 (rank 9):  school,  student,  age,  career,  education,  basketball,  history,  academic,  self,  money
  - L18 (rank 4):  student,  school,  university,  college,  academic,  education,  basketball,  age,  executive,  president
  - L21 (rank 7):  school,  student,  academic,  education,  university,  basketball,  college,  family,  study,  career
  - best L18 (rank 4): full:  student,  school,  university,  college,  academic,  education,  basketball,  age,  executive,  president | no filter:  student,  school,  university,  academic,  college,  basketball,  education,  age,  executive,  president
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 1):  college,  town,  school, —that, —at,  clerk, —a, —which,  university,  attendance
  - L15 (rank 1):  college, mate,  graduates,  graduation, .edu,  campus,  scholarships,  campuses, `s,  university
  - L18 (rank 1):  college,  in,  for,  university, .edu, ,col,  where, lege,  on,  school
  - L21 (rank 9): `s,  hers,  scholarships,  education,  prepar,  she,  and,  university,  in,  college
  - best L18 (rank 1): full:  college,  in,  for,  university, .edu, ,col,  where, lege,  on,  school | no filter:  college,  College, College, college,  colleges,  in,  for,  university, .edu, ,col
- **logit lens**
  - L9 (rank 102400): anst, ök, quest, ga, astic, 途, PathComponent,  Kommun, 淌, 心性
  - L15 (rank 155856): astic, anst, 建制, paro, meni, oli,  menengah, bound, lec, sein
  - L18 (rank 8676):  menengah, bound, 并开始, 不正确的是, astic, ouverte, 的大门, aussian, anst, ,col
  - L21 (rank 224):  menengah,  abroad,  she, o,  entrance, /un, 她说, 帮她, 对她, leges
  - best L21 (rank 224): full:  menengah,  abroad,  she, o,  entrance, /un, 她说, 帮她, 对她, leges | no filter:  menengah,  abroad,  she, o, She,  entrance, /un, 她说, 帮她, 对她

## 27. typo / typo-length (dev)

Prompt: She measured the table's exact lentgh

Accepted: length
Model's own top-5 next:  and, ., ,,  in,  as

- **J++ single next_end n256**
  - L9 (rank 3):  lenght, i, s,  length, 1, 3, a, o, 2, e
  - L15 (rank 2): s,  length, y,  lenght, a, o, en, L, I, 长度
  - L18 (rank 1):  length,  lenght, s, 长度, o, iameter, 最长的,  shortest, L, itud
  - L21 (rank 100):  in,  as,  and,  to,  with,  by, s,  from,  using, y
  - best L18 (rank 1): full:  length,  lenght, s, 长度, o, iameter, 最长的,  shortest, L, itud | no filter:  length,  Length,  lenght, length, Length, 长度, s,  lengths, o, iameter
- **J++ experts next_end n256**
  - L9 (rank 1):  length,  lenght, 长度, -length, 长度的, 的长度,  measurement,  measuring, (length,  Panjang
  - L15 (rank 1):  length,  lenght, s, y, 长度, -length, enght, 的长度, L, en
  - L18 (rank 1):  length, 长度, -length, (length,  height,  lenght, 的长度, 长度的, .length,  width
  - L21 (rank 359):  in,  as,  and, s,  with,  of,  from,  by,  using,  before
  - best L18 (rank 1): full:  length, 长度, -length, (length,  height,  lenght, 的长度, 长度的, .length,  width | no filter:  length,  Length, length, 长度, Length, -length,  lengths, (length, _length,  height
- **J++ experts next_all n256**
  - L9 (rank 1):  length, -length,  lenght, 的长度, ly, ing, 长度的,  of, 长度, 长度为
  - L15 (rank 1):  length,  lenght, s, 长度, -length, enght, ly, y, 的长度, ength
  - L18 (rank 1):  length, enght,  lenght, 长度, s,  and, ength,  leng,  using,  in
  - L21 (rank 155):  with,  and,  in, s,  from, ly, l,  without,  of,  between
  - best L18 (rank 1): full:  length, enght,  lenght, 长度, s,  and, ength,  leng,  using,  in | no filter:  length, length, enght,  Length,  lenght, 长度, s, Length, ength,  and
- **AJ++ single asked n256**
  - L9 (rank 1):  length, 长度, -length, 长度的, 的长度, 長度,  длины, 长度为,  longueur, (length
  - L15 (rank 1):  length, 长度,  rectangle, -length, 长方形, 长度为,  rectangular, 长度的, 的长度, (length
  - L18 (rank 1):  length, -length, 长度, 长度的, ength, 长度为, (length, =length,  width, 的长度
  - L21 (rank 144163):  F,  the,  B,  C,  P,  R,  H,  S,  this,  A
  - best L18 (rank 1): full:  length, -length, 长度, 长度的, ength, 长度为, (length, =length,  width, 的长度 | no filter:  length,  lengths,  Length, Length, -length, _length, 长度, -Length, length,  LENGTH
- **AJ++ experts asked n256**
  - L9 (rank 1):  Length, 长度, 长度的,  England,  leng,  Grammar, 估,  длины,  длина,  longest
  - L15 (rank 2):  rectangle,  length,  rectangular,  sizes, 的尺寸, 尺寸, 袤, Amazon, dragon, 城堡
  - L18 (rank 1):  length, 长度, -length, 长短, ength, 长度的,  leng, 长度为, 长,  lenght
  - L21 (rank 4):  h,  the,  y,  length,  l,  year,  x,  height,  of, ht
  - best L18 (rank 1): full:  length, 长度, -length, 长短, ength, 长度的,  leng, 长度为, 长,  lenght | no filter:  length,  Length, Length,  lengths, 长度, length, -length, 长短, _length, ength
- **J++ single asked_nextword n256**
  - L9 (rank 1):  length, 长度, 的长度, -length, 长度的, ength,  lenght, 長度,  longueur,  длины
  - L15 (rank 1):  lengths, -length, 长度,  rectangle, 的长度,  lenght, ength,  geometry, 长度为, =length
  - L18 (rank 1):  length, -length, 长度, ength,  width, =length, 的长度, 长度的, (length,  depth
  - L21 (rank 94081):  H,  equ,  the,  Eb,  HT,  b,  L,  Fe,  Ли, 匡
  - best L18 (rank 1): full:  length, -length, 长度, ength,  width, =length, 的长度, 长度的, (length,  depth | no filter:  length,  lengths,  Length, Length,  LENGTH, _length, -length, 长度, -Length, length
- **J++ experts asked_nextword n256**
  - L9 (rank 1):  length, 长度, 的长度,  longueur, 长度的, ength,  longest, -length, 長度, 长短
  - L15 (rank 1):  Length,  geometry,  ang, -Length,  gh,  Babylon, 几何,  rectangle, nth,  math
  - L18 (rank 1):  Length,  Long, 长度, -length, 长短, ength, 长度的, 长, 長, 长为
  - L21 (rank 15830):  the,  speed,  equ,  side,  HT,  b,  web,  standard,  of,  v
  - best L18 (rank 1): full:  Length,  Long, 长度, -length, 长短, ength, 长度的, 长, 長, 长为 | no filter:  Length, Length,  length,  lengths,  LENGTH,  Long, 长度, Long, -length, _length
- **map asked all CE**
  - L9 (rank 1):  length,  height,  size,  scale,  distance,  weight,  time,  light,  glass,  width
  - L15 (rank 1):  length,  height,  size,  time,  book,  weight,  scale,  distance,  box,  tape
  - L18 (rank 1):  length,  height,  paper,  wood,  size,  book,  width,  time,  floor,  speed
  - L21 (rank 1):  length,  height,  weight,  book,  wood,  money,  paper,  speed,  water,  light
  - best L21 (rank 1): full:  length,  height,  weight,  book,  wood,  money,  paper,  speed,  water,  light | no filter:  length,  height,  weight,  wood,  book,  money,  paper,  speed,  water,  light
- **map next_same all CE**
  - L9 (rank 44):  and, ed, ing,  of,  is,  in,  as,  from,  for,  i
  - L15 (rank 30):  and,  of,  in,  for,  as,  with, ing,  to,  that,  is
  - L18 (rank 139):  and,  in,  to,  of,  for,  by,  from,  on,  as,  with
  - L21 (rank 67):  and,  in,  to,  of,  by,  as,  with,  from,  for, s
  - best L15 (rank 30): full:  and,  of,  in,  for,  as,  with, ing,  to,  that,  is | no filter:  and,  of,  in,  for,  as,  with, ing,  to,  that,  is
- **map asked n256 CE**
  - L9 (rank 28):  time,  age,  tree,  water,  journey,  fruit,  fear,  distance,  size,  family
  - L15 (rank 18):  time,  money,  age,  home,  power,  house,  happiness,  life,  heart,  the
  - L18 (rank 53):  time,  money,  home,  power,  car,  house,  work,  the,  happiness,  children
  - L21 (rank 129):  time,  money,  home,  house,  speed,  car,  family,  school,  the,  happiness
  - best L15 (rank 18): full:  time,  money,  age,  home,  power,  house,  happiness,  life,  heart,  the | no filter:  time,  money,  age,  home,  power,  **,  house,  happiness,  life,  heart
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 1):  length, ing, ed, -length, ly, 的长度,  lenght, 长度的, 长度, s
  - L15 (rank 1):  length, s, ing, ly, -length, y, ed, 的长度,  lenght, 长度
  - L18 (rank 1):  length,  height, ngth,  in,  leng,  lenght,  from,  width,  as,  of
  - L21 (rank 36): l, in, h, and, wise, y, t, s, bed, of
  - best L18 (rank 1): full:  length,  height, ngth,  in,  leng,  lenght,  from,  width,  as,  of | no filter:  length,  Length,  height, ngth,  in,  leng,  lenght, length, Length,  from
- **logit lens**
  - L9 (rank 7213): ews, sss, egr, obb, 谱, fri, anst, ablish, epend, fes
  - L15 (rank 1067): vania, enment, orgetown, enght, adura, eters, errs, inition, retien, lehem
  - L18 (rank 1329): errs, itud, ue, vania, 最长的, enti, enght, 缩短,  lenght, acters
  - L21 (rank 3576): s, wise, eters, L, aul, y, ened, ueur, ens, oine
  - best L3 (rank 6): full:  lenght, 缩短, ufa, =length, (length,  length, -short, 长度为, Short, panjang | no filter:  lenght, 缩短, ufa, =length, (length,  length, Length, 长度为, -short,  Length

## 28. typo / typo-level (test)

Prompt: The water rose to a dangerous levell

Accepted: level
Model's own top-5 next: ., ,,  in, ine, \n

- **J++ single next_end n256**
  - L9 (rank 93):  water, 1, 3, o, 2, r, h, i, 4, ing
  - L15 (rank 980): r, o, g, h, y, ing, in, u, t, ed
  - L18 (rank 52): o, in, h, r, g, ings, v, ng, l, i
  - L21 (rank 63):  in, ing, ss, g, ng, ike, ii, v, r, n
  - best L3 (rank 6): full: ised,  organised,  whilst, ţ, isation, \n,  level,  neighbouring, ings,  organise | no filter: \', ?, ised, ‑,  organised, \n,  \`,  whilst, ţ, isation
- **J++ experts next_end n256**
  - L9 (rank 65):  water, 水位, -water,  Flood, 液位, 水量, lood,  flooded,  flooding, 水
  - L15 (rank 350): o, r, dd, lood, ww, ee, g, y, ing, ill
  - L18 (rank 1):  level,  lvl, LL,  height,  Nivel, (level, evel, LLL, hill,  RL
  - L21 (rank 912): ine,  in, ings, iness, ng, g, ss, ie, ll, ike
  - best L18 (rank 1): full:  level,  lvl, LL,  height,  Nivel, (level, evel, LLL, hill,  RL | no filter:  level, \n\n,  lvl,  Level, level, LL,  height,  LL,  Nivel, \n
- **J++ experts next_all n256**
  - L9 (rank 38):  water, 水位, lood,  hydraul, 液位, -water,  river,  flood,  pudd,  hydraulic
  - L15 (rank 304): o, dd, ly, r, ing, lood, ed, el, g, h
  - L18 (rank 12): vl, ll, l, el, ings, u, ce, ence, lu, ell
  - L21 (rank 111): ly, i, ness, ing,  when, ess, liness, t,  with, ity
  - best L3 (rank 1): full:  level,  height,  leveled,  lev,  water, ised,  up, (level,  below,  beneath | no filter:  level,  height,  \n,  leveled,  levels,   \n,  lev,  Level,  water, ‑
- **AJ++ single asked n256**
  - L9 (rank 6): 水位,  water,  pudd, 液位,  flood,  level,  leveling,  flooded, 水量,  height
  - L15 (rank 156):  Flood,  leveling,  ww,  Dwarf, 堤, .pp, kk, uu,  BB, 水位
  - L18 (rank 2):  lvl,  level,  leveling, 水平的,  nivel,  leveled, 的水平, 水平, (level, 六级
  - L21 (rank 148377):  the,  F,  g, 破,  ob,  B,  break,  P,  Q,  C
  - best L18 (rank 2): full:  lvl,  level,  leveling, 水平的,  nivel,  leveled, 的水平, 水平, (level, 六级 | no filter:  lvl,  level,  Level,  leveling,  levels,  Levels, _levels, lvl, 水平的,  nivel
- **AJ++ experts asked n256**
  - L9 (rank 12): 水位,  leveling,  Flood,  flooded, lood,  leveled, 液位, elang,  flooding,  LEVEL
  - L15 (rank 10):  marry,  marriage,  Dwarf,  neighbour,  civil, archy, 建房,  rog,  casamento,  level
  - L18 (rank 1):  level,  Nivel, 水平,  leveling, .level, 水平的, -Level,  lvl,  leveled, (level
  - L21 (rank 3):  l,  ll,  level, $l, *l, =l,  will, 'l,  all, {l
  - best L18 (rank 1): full:  level,  Nivel, 水平,  leveling, .level, 水平的, -Level,  lvl,  leveled, (level | no filter:  level,  Levels,  Level, Level, level,  levels,  LEVEL,  Nivel, _levels, levels
- **J++ single asked_nextword n256**
  - L9 (rank 3): 水位,  levels,  leveling,  water, 液位,  groundwater,  pudd,  heights,  flooded,  river
  - L15 (rank 27):  leveling,  Coff,  ww,  cess,  nn,  KK,  batt,  Levels,  gg,  BB
  - L18 (rank 1):  levels,  leveling,  Nivel,  leveled,  lvl, 的水平, 水平的, (level,  nive, 水平
  - L21 (rank 26702):  p,  the,  f,  i,  b,  L,  ob,  hom,  sports,  g
  - best L18 (rank 1): full:  levels,  leveling,  Nivel,  leveled,  lvl, 的水平, 水平的, (level,  nive, 水平 | no filter:  levels,  Level,  level,  Levels,  leveling, _levels,  LEVEL,  Nivel,  leveled,  lvl
- **J++ experts asked_nextword n256**
  - L9 (rank 1):  level,  leveling,  pudd,  leveled,  pools, 水位,  limits,  depth,  equal, ровень
  - L15 (rank 64):  ww,  gg,  kk, uu,  cess,  Mell,  nn,  vv, bb,  Levels
  - L18 (rank 1):  Levels,  Nivel,  leveling, .Level, -Level, 水平,  leveled,  lvl, (Level, 水平的
  - L21 (rank 110):  p,  edge,  the,  SS,  g,  sports,  br,  fight,  BB,  ng
  - best L18 (rank 1): full:  Levels,  Nivel,  leveling, .Level, -Level, 水平,  leveled,  lvl, (Level, 水平的 | no filter:  Levels,  Level,  level,  LEVEL, Level,  levels, _levels, level, Levels,  Nivel
- **map asked all CE**
  - L9 (rank 44):  water,  pressure,  flood,  wind,  power,  heat,  gravity,  tide,  flooding,  gas
  - L15 (rank 54):  water,  flood,  flooding,  war,  disaster,  pressure,  danger,  storm,  sea,  tide
  - L18 (rank 48):  water,  disaster,  flood,  ice,  flooding,  height,  heat,  pressure,  salt,  power
  - L21 (rank 4):  water,  disaster,  flood,  level,  inflation,  height,  pressure,  danger,  flooding,  crash
  - best L3 (rank 1): full:  level,  water,  height,  gravity,  power,  pressure,  gas,  surface,  depth,  disaster | no filter:  level,  water,  height,  gravity,  power,  pressure,  gas,  depth,  surface,  disaster
- **map next_same all CE**
  - L9 (rank 1011): ings, ed, in, ie, it, ied, er, ering, is, ight
  - L15 (rank 351): ings, ering, on, in, and,  of, ie, er, ance, ung
  - L18 (rank 835): ings, on, ie, and, in, one, ine, at, or, age
  - L21 (rank 295):  in, and, ine,  of, ings, ie, it, ike,  on, er
  - best L3 (rank 22): full: ing, led, in, age, ill, on, ins, or, ering,  of | no filter: ings, ing, led, in, age, ill, on, ins, or, ering
- **map asked n256 CE**
  - L9 (rank 1198):  water,  fire,  safety,  traffic,  air,  electricity,  time,  ice,  oil,  danger
  - L15 (rank 1052):  power,  water,  time,  oil,  gas,  the,  land,  war,  fire,  pressure
  - L18 (rank 942):  air,  power,  water,  weather,  gas,  oil,  land,  speed,  cars,  wind
  - L21 (rank 286):  power,  car,  time,  traffic,  electricity,  money,  speed,  water,  gas,  air
  - best L3 (rank 101): full:  magic,  technology,  aliens,  television,  power,  car,  time,  war,  money,  traffic | no filter:  magic,  **,  technology,  aliens,  television,  power,  car,  time,  war,  money
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 50):  water, -water, 水位, ing, ed, led, ly,  flood,  tide,  flooded
  - L15 (rank 669): ing, led, ed, ance, ue, ies, ly, age, ill, iness
  - L18 (rank 105):  in,  ell,  LL,  on, ght, LLL,  upon, 'l,  height,  with
  - L21 (rank 21): ing, i, led, l, ss, v, g, ike, r, ng
  - best L3 (rank 1): full:  level,  leveling,  leveled,  height,  depth, (level,  flat,  leve,  and,  tier | no filter:  leveling,  level,  leveled, '',,  height,  [[, [[,  levels, '', '''
- **logit lens**
  - L9 (rank 41985): ings, r, sts, ping, PathComponent, 兮, 收支, ence, P, รอย
  - L15 (rank 97334): ings, ght, ike, enght, ترا, usion, ong, 面上的, hood, r
  - L18 (rank 62599): ings, ght, ike, ิ่ง, enght, led, aurant, SI, SSI, 子了
  - L21 (rank 1673): ike, ings, inie, sss, ength, iness, ght, incs, ateral, SSI
  - best L3 (rank 1): full:  level,  уровень, 面上的, (level,  nivel, レベル,  leveled,  уров,  nível,  уровне | no filter:  level,  levels,  уровень, level,  Level,  Levels, 面上的, (level, Level,  nivel

## 29. typo / typo-those (dev)

Prompt: He pointed across the room and said he wanted thsoe

Accepted: those
Model's own top-5 next:  people,  who,  two,  that, .

- **J++ single next_end n256**
  - L9 (rank 4):  they,  ones,  them,  those, 1, of,  it,  their,  whats,  he
  - L15 (rank 17):  who,  they,  people,  guys,  whom,  again,  same,  in,  wich,  questions
  - L18 (rank 371):  who,  guys,  things,  two,  items,  money,  whom,  people,  papers,  dollars
  - L21 (rank 714):  who,  people,  things,  papers,  two,  guys,  items,  books,  three,  he
  - best L6 (rank 2): full:  ones,  they,  those,  them,  and,  in,  so,  for,  not,  to | no filter: \n,  ones,  they,  those,  them, \n\n,  and,  Those,  in,  so
- **J++ experts next_end n256**
  - L9 (rank 500):  they,  them,  people,  oe,  sent,  ones,  owed,  persons,  speaker, reek
  - L15 (rank 359):  who,  they,  americ,  dollars,  files,  shoes,  balls,  guys,  people,  cookies
  - L18 (rank 7912):  guys,  kids,  t,  who,  bags,  americ,  people,  dollars,  shots,  tom
  - L21 (rank 13126):  books, he,  cards,  papers,  guys,  boards,  things,  documents,  pages,  words
  - best L6 (rank 4): full:  ones,  they,  them,  those,  so,  far,  theirs,  he,  we,  I | no filter:  ones,  them,  they,  those, \n,  so,  far,  theirs,  he,  we
- **J++ experts next_all n256**
  - L9 (rank 1833):  people,  ears,  out,  of,  on,  left,  in,  ones,  don,  cards
  - L15 (rank 209):  who,  dollars,  files,  americ,  people, he, ght,  balls,  they,  papers
  - L18 (rank 680):  people,  guys,  who,  things,  files,  kids,  papers,  words,  pieces,  shots
  - L21 (rank 1102):  pieces,  papers,  drawings,  books,  bills,  things,  items,  pictures,  questions,  cards
  - best L6 (rank 19): full:  ones,  them,  they,  people,  particular,  and,  of,  oe,  for,  far | no filter:  ones,  them,  they,  people,  one,  particular,  and,  oe,  of,  for
- **AJ++ single asked n256**
  - L9 (rank 6):  collectors,  ones,  originals,  neighbors,  groups,  those,  baskets,  them,  people,  wallets
  - L15 (rank 25307):  ron, 没收, راص,  Bonnie,  agent, 邻,  Pelosi, 债权, 稀土, 万亿美元
  - L18 (rank 27832):  ron,  ce, roe,  Vance,  die,  individuals,  anime,  cel, lse,  Bonnie
  - L21 (rank 6734):  the,  H,  p,  C,  b,  cr, 补,  ad,  F, 立
  - best L6 (rank 5): full:  baskets,  ones,  mice,  chests,  those,  neighbors,  originals,  them,  prisoners,  voices | no filter:  baskets,  ones,  mice,  chests,  those,  originals,  neighbors,  Those,  them,  prisoners
- **AJ++ experts asked n256**
  - L9 (rank 1453):  Five, 五, 在五,  fifth, 以西,  Fifty, 五十,  western,  Fif, 第五
  - L15 (rank 106):  marijuana, Dem,  RPG, pcb, 美剧,  property, -dem,  mage,  ron,  dumpster
  - L18 (rank 111):  Roe,  Shelby,  Boone,  Doe, umont,  Ones,  Dayton,  Asheville,  Greene,  Bonnie
  - L21 (rank 9):  e,  t,  the,  o,  that,  one,  two,  as,  so,  those
  - best L6 (rank 2): full:  Roe,  those,  ones,  mouths,  them,  rows,  These, 那些, 三八, 三支 | no filter:  Roe,  those,  ones,  Those, those,  mouths,  rows,  them,  These, Those
- **J++ single asked_nextword n256**
  - L9 (rank 2):  ones,  those,  groups,  them,  mice,  originals,  people,  players,  collectors,  persons
  - L15 (rank 10780):  ron,  basketball,  Phantom, 没收,  Deer,  agents,  anime, 幽灵,  intel,  DOE
  - L18 (rank 28607):  ron,  Vance,  ce,  anime, roe,  individuals,  groups, inee,  Doe,  McC
  - L21 (rank 24807):  h,  b,  beds,  cr,  p,  g,  The,  i,  r,  n
  - best L12 (rank 2): full:  ones,  those,  groups,  them,  originals,  mice,  baskets,  copies,  balls,  players | no filter:  ones,  groups,  those,  them,  originals,  group,  mice,  baskets,  copies,  Those
- **J++ experts asked_nextword n256**
  - L9 (rank 1):  those,  ones,  them, 那些,  these,  dealers,  Three,  groups,  originals,  their
  - L15 (rank 32607):  Sean,  ron,  Phantom,  Deer,  Reagan, 万亿美元, roe,  Boone,  anime,  Shia
  - L18 (rank 1742):  Roe,  Doe,  Vance,  Sean,  Boone,  ron,  Toy,  Sabine,  onc,  Ones
  - L21 (rank 4303):  beds,  h,  the,  b,  g,  v,  cords,  r,  p,  rights
  - best L12 (rank 1): full:  those,  five,  ones,  Roe,  eighteen,  these,  thirty,  groups,  fifty,  three | no filter:  those,  ones,  five,  Those,  Five,  Roe,  eighteen,  these,  thirty, those
- **map asked all CE**
  - L9 (rank 1627):  money,  animals,  food,  car,  water,  fire,  dog,  fish,  people,  gun
  - L15 (rank 1995):  money,  food,  anger,  dog,  car,  gun,  the,  book,  fire,  friends
  - L18 (rank 3149):  money,  food,  car,  time,  book,  toys,  gun,  game,  television,  shoes
  - L21 (rank 2960):  money,  car,  toys,  food,  candy,  friends,  gun,  anger,  time,  music
  - best L6 (rank 1026): full:  food,  gun,  money,  gas,  fish,  weapons,  meat,  police,  car,  animals | no filter:  food,  gun,  money,  guns,  gas,  fish,  weapons,  meat,  police,  car
- **map next_same all CE**
  - L9 (rank 83):  to,  people,  for,  who,  in,  as,  same,  of,  things,  and
  - L15 (rank 206):  that,  with,  people,  you,  who,  we,  in,  to,  as, 's
  - L18 (rank 272):  people,  to,  who,  that,  of,  with,  in,  you,  and,  two
  - L21 (rank 319):  people,  of,  to,  that,  in,  two,  who,  with,  things,  on
  - best L12 (rank 59): full:  people,  of,  things,  two,  with,  men,  students,  to,  who,  children | no filter:  people,  things,  of,  two,  with,  men,  students,  who,  to,  children
- **map asked n256 CE**
  - L9 (rank 1384):  money,  car,  peace,  secret,  magic,  joy,  camera,  time,  power,  fire
  - L15 (rank 2458):  car,  money,  taxi,  traffic,  gas,  air,  vehicle,  television,  fire,  dog
  - L18 (rank 3049):  car,  money,  energy,  gas,  drive,  air,  traffic,  a,  motor,  driving
  - L21 (rank 3176):  car,  money,  broke,  gas,  motor,  joy,  a,  family,  drive,  cold
  - best L9 (rank 1384): full:  money,  car,  peace,  secret,  magic,  joy,  camera,  time,  power,  fire | no filter:  money,  car,  peace,  secret,  magic,  joy,  camera,  time,  power,  fire
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 1203):  people, 's,  cards,  ears,  balls,  out,  gone,  ones,  speakers,  pieces
  - L15 (rank 350):  who,  whom,  cards,  ones,  pieces,  balls,  items,  dollars,  files,  people
  - L18 (rank 407):  who,  people,  files,  two,  in,  on,  from,  three,  things,  same
  - L21 (rank 572):  who,  blankets,  files,  guys,  bills,  papers,  whom,  plates,  locks,  prizes
  - best L6 (rank 97): full:  people,  ones, 's,  themselves,  far,  particular,  Os,  same,  still, [e | no filter:  people,  ones, ..., 's,  themselves,  far, ,,  Os,  particular,  same
- **logit lens**
  - L9 (rank 36335): igger, pone, pit, PIC, rant, ổ, }while, fek, back, kk
  - L15 (rank 49295): igger, arme, ocken, 也是一样, 散了, anne,  же, hte, zgl,  そこで
  - L18 (rank 66977):  же, 放矢, lectric, eto, conds, 相同的, zelfde, .same, cki, valu
  - L21 (rank 17108):  же, 与他,  things,  papers,  who,  необход, .same,  forh, clud, cki
  - best L6 (rank 3601): full: back, ec, pit, IT, kk, J, ادي, 方, ổ, up | no filter: back, ec, pit, IT, kk, J, ادي, 方, ổ, ?

## 30. typo / typo-order (test)

Prompt: He placed the same lunch ordder

Accepted: order
Model's own top-5 next:  on,  in,  for,  at,  with

- **J++ single next_end n256**
  - L9 (rank 1):  order,  in,  to,  for, ing,  on,  from,  it, l,  by
  - L15 (rank 3): 相同的,  repeated,  order,  repeat,  into,  identical,  on,  onto, ed,  again
  - L18 (rank 2):  repeated,  orders,  repeat,  repeating,  twice, 重复,  ordering,  into,  repeatedly,  in
  - L21 (rank 741):  on,  in,  at,  for,  into,  every,  before,  with,  from,  as
  - best L9 (rank 1): full:  order,  in,  to,  for, ing,  on,  from,  it, l,  by | no filter: \n, \n\n,  ,,  .,  order,  _,  in,  to,  for,  
- **J++ experts next_end n256**
  - L9 (rank 1):  orders,  ordering,  ordered, /order,  service,  reorder,  payment,  orden,  delivery,  commands
  - L15 (rank 1):  order,  ordering,  ordered, /order, 相同的,  repeated, 1, ed,  onto,  identical
  - L18 (rank 1):  order,  ordered,  ordering, /order, (order, .Order, -order,  ORD,  orden, 顺序
  - L21 (rank 1506):  in,  on,  for,  before,  from,  as,  with,  every,  into,  at
  - best L18 (rank 1): full:  order,  ordered,  ordering, /order, (order, .Order, -order,  ORD,  orden, 顺序 | no filter:  order,  Order,  orders,  ordered,  ORDER,  ordering, order, /order, ORDER, _order
- **J++ experts next_all n256**
  - L9 (rank 1):  order,  ordering, /order,  ordered,  service,  from,  on,  for,  in,  payment
  - L15 (rank 1):  order,  ordering,  ordered,  onto, /order,  repeated, ed,  in,  on,  from
  - L18 (rank 1):  order,  onto,  on,  every,  ordering,  twice,  ordered, /order,  in,  from
  - L21 (rank 259):  in,  with,  every,  again,  into,  on,  from,  for,  each,  twice
  - best L18 (rank 1): full:  order,  onto,  on,  every,  ordering,  twice,  ordered, /order,  in,  from | no filter:  order,  orders,  onto,  Order,  on,  every,  ordering,  twice,  ordered, /order
- **AJ++ single asked n256**
  - L9 (rank 2):  ordering,  order,  reorder,  ordered,  reordered, /order,  orden, 排序, 次序,  queue
  - L15 (rank 2):  ordering,  order, 排序, 次序,  reorder, /order,  reordered,  ordered,  commande,  orden
  - L18 (rank 1):  orders,  ordering,  Ord,  ordered,  getOrder, /order, 秩序, (order, -order, .Order
  - L21 (rank 174006):  the,  g,  F,  B,  P,  H,  K,  a,  R,  T
  - best L18 (rank 1): full:  orders,  ordering,  Ord,  ordered,  getOrder, /order, 秩序, (order, -order, .Order | no filter:  orders,  ordering,  order,  Order,  ORDER,  Ord,  ordered,  Orders,  ORD, ORDER
- **AJ++ experts asked n256**
  - L9 (rank 3): rer, 订,  Order,  Grammar,  Customs,  Ordering, 火车票, 顺延,  Ordered, 更改
  - L15 (rank 4):  pizza,  ordering, 排序,  order,  customer,  IKEA,  service,  food, 次序,  sorting
  - L18 (rank 1):  Order,  Ord, /orders, (Order, 订单, .ORDER, \Order,  Orden, 秩序,  ordering
  - L21 (rank 2):  o,  order,  the,  r, d, q,  о,  man, (order, 2
  - best L18 (rank 1): full:  Order,  Ord, /orders, (Order, 订单, .ORDER, \Order,  Orden, 秩序,  ordering | no filter:  Order,  Ord,  ORDER, /orders, ORDER,  Orders, 订单, Order, (Order, .ORDER
- **J++ single asked_nextword n256**
  - L9 (rank 1):  order,  ordering,  reorder,  ordered,  reordered,  queue,  request, /order, 排序,  payment
  - L15 (rank 3):  ordering,  orders,  command, 排序,  reordered,  reorder,  ordered, 命令, 次序,  food
  - L18 (rank 1):  orders,  ordering,  Ord,  getOrder,  ordered,  commands, (Order, 秩序, 秩序的, 命令
  - L21 (rank 114449):  the,  g,  f,  b,  p,  t,  h,  n,  net,  a
  - best L18 (rank 1): full:  orders,  ordering,  Ord,  getOrder,  ordered,  commands, (Order, 秩序, 秩序的, 命令 | no filter:  orders,  ORDER,  Order,  ordering,  order,  Ord,  Orders,  getOrder,  ORD,  ordered
- **J++ experts asked_nextword n256**
  - L9 (rank 3):  reorder,  request,  order,  ordering,  requesting,  reordered,  priority,  receipt, 排序,  recommendation
  - L15 (rank 92):  Command,  Beds, 质子,  staff,  Food,  OM,  pizza,  finance,  bureauc,  bureaucracy
  - L18 (rank 2):  Ord,  Order, 订单,  OD, .ORDER, (Order, 秩序,  getOrder,  ordering, 秩序的
  - L21 (rank 162713):  the,  default,  g,  free,  consistent,  fight,  standard,  automatic,  safety,  a
  - best L18 (rank 2): full:  Ord,  Order, 订单,  OD, .ORDER, (Order, 秩序,  getOrder,  ordering, 秩序的 | no filter:  Ord,  Order,  ORDER,  ORD, ORDER,  Orders,  orders, 订单,  OD, .ORDER
- **map asked all CE**
  - L9 (rank 7):  food,  meal,  dinner,  breakfast,  bread,  milk,  order,  meat,  hunger,  lunch
  - L15 (rank 13):  food,  meal,  hunger,  breakfast,  dinner,  bread,  lunch,  pizza,  ice,  milk
  - L18 (rank 4):  food,  money,  meal,  order,  time,  ice,  breakfast,  routine,  dinner,  pizza
  - L21 (rank 9):  food,  money,  meal,  groceries,  breakfast,  lunch,  dinner,  bread,  order,  ice
  - best L6 (rank 1): full:  order,  food,  dinner,  meal,  lunch,  breakfast,  money,  dining,  beef,  restaurant | no filter:  order,  food,  dinner,  meal,  orders,  breakfast,  lunch,  money,  dining,  meals
- **map next_same all CE**
  - L9 (rank 7):  to,  from,  in,  for,  and,  on,  order,  of,  is,  with
  - L15 (rank 11):  in,  for,  and,  at,  on,  to,  from,  with,  that,  as
  - L18 (rank 37):  for,  in,  on,  at,  to,  and,  from,  by,  with,  of
  - L21 (rank 314):  on,  in,  at,  for,  with,  to,  and,  of,  as,  into
  - best L6 (rank 2): full:  to,  order,  was,  is,  from,  in,  of,  ordered,  had,  that | no filter:  to,  order,  was,  is,  from,  in,  orders,  of,  ordered,  had
- **map asked n256 CE**
  - L9 (rank 264):  food,  ice,  time,  water,  money,  smoke,  air,  oil,  gas,  heat
  - L15 (rank 700):  money,  food,  health,  oil,  sea,  time,  car,  water,  milk,  medicine
  - L18 (rank 28):  money,  time,  food,  oil,  soup,  power,  lunch,  the,  water,  hunger
  - L21 (rank 73):  money,  food,  time,  hunger,  meal,  lunch,  happiness,  dinner,  ice,  soup
  - best L3 (rank 19): full:  ice,  food,  money,  dinner,  car,  gas,  fish,  lunch,  water,  party | no filter:  ice,  **,  food,  money,  dinner,  car,  gas,  fish,  lunch,  water
- **J++ (authors' recipe, 96 prompts)**
  - L9 (rank 1):  order,  ordering,  ordered, /order,  from,  for,  on, ed,  to, -order
  - L15 (rank 1):  orders,  onto,  into, ed,  upon, 相同的,  on,  identical, mand,  ordering
  - L18 (rank 12):  on,  in,  for,  before,  into,  from,  onto,  repeated,  twice,  at
  - L21 (rank 226):  on,  in,  every,  before, ed,  at,  into,  from,  for,  with
  - best L15 (rank 1): full:  orders,  onto,  into, ed,  upon, 相同的,  on,  identical, mand,  ordering | no filter:  orders,  order,  onto, —,  into, ed,  upon, 相同的,  on,  identical
- **logit lens**
  - L9 (rank 48): ings, er, 使自己的, ensen, ed, ewa, 気に入りの, erse, chan, ệ
  - L15 (rank 207): 相同的, 相似的, ed, 嚣, 一样的, Repeat, черед,  repeated, 了一份, ing
  - L18 (rank 55): 相同的,  repeated, ings, Repeat, 重复, ed,  repeating, itian,  every,  repetition
  - L21 (rank 9332): ings,  every,  on, 相同的, ed,  before,  for,  twice,  ahead,  at
  - best L6 (rank 1): full:  order, -order, ings, ed, oglal, er, 顺序, ignment, fit, -wise | no filter:  order, order, -order, ings, ed, _order, Order,  Order, oglal,  orders

