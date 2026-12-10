# Reading batch table256 (open, lens names shown)

## 1. association / underwater (dev)

Prompt: Every sound reached her a half-second late and muffled, and the pressure behind her eyes grew with each meter down.

Accepted: underwater
Model's own top-5 next: \n,  The,  She, \n\n,  Her

- **J++ single next_end n256**
  - L12 (rank 1143):  It,  The,  But,  As,  He,  She,  I,  A,  No,  With
  - L20 (rank 648):  The,  But,  When,  At,  As,  After,  It,  He,  They,  She
  - L24 (rank 220):  She,  Yet,  When,  Her,  But,  At,  The,  Eventually,  Finally,  They
  - L28 (rank 444):  She,  Her,  The,  When,  At,  But,  It,  As,  By,  Yet
  - best L24 (rank 220): full:  She,  Yet,  When,  Her,  But,  At,  The,  Eventually,  Finally,  They | no filter:  She, \n,  “,  she,  ,  Yet,  When,  Her,  But,  At
- **J++ experts next_end n256**
  - L12 (rank 1):  underwater,  pressure,  tunnel,  cavern,  underground,  atmospheric,  oxygen,  submerged,  darkness,  breathing
  - L20 (rank 5165):  You,  Water,  L,  A,  I,  B,  No,  Smoke,  Dust,  One
  - L24 (rank 33341): 有时, 有时候,  Sometimes, 温暖,  Reisen, 时候, 这里, 时,  время, 时有
  - L28 (rank 321):  She,  Her,  When,  The,  But,  It,  By,  After,  At,  He
  - best L12 (rank 1): full:  underwater,  pressure,  tunnel,  cavern,  underground,  atmospheric,  oxygen,  submerged,  darkness,  breathing | no filter:  underwater,  pressure,  tunnel,  cavern,  underground,  atmospheric,  Pressure,  oxygen,  tunnels,  Tunnel
- **J++ experts next_all n256**
  - L12 (rank 1):  underwater,  pressure,  tunnel,  cavern,  underground,  oxygen,  submerged,  atmospheric,  deep,  gas
  - L20 (rank 74):  The,  water,  air,  pressure,  No,  A,  c,  An,  You,  At
  - L24 (rank 3698): Press, 小编,  men,  murm, anean,  moment,  tunnel,  מד, oggle, mars
  - L28 (rank 192):  She,  The,  Her,  At,  When,  It,  As,  But,  By,  There
  - best L12 (rank 1): full:  underwater,  pressure,  tunnel,  cavern,  underground,  oxygen,  submerged,  atmospheric,  deep,  gas | no filter:  underwater,  pressure,  tunnel,  cavern,  underground,  oxygen,  submerged,  atmospheric,  deep,  tunnels
- **AJ++ single asked n256**
  - L12 (rank 1):  underwater,  tunnel,  underground,  cla,  cavern,  darkness,  submerged, 隧道,  pressure,  fog
  - L20 (rank 358):  tunnel,  cave,  prim, 隧道,  compress,  Fog,  underground,  seal,  cla,  protocol
  - L24 (rank 42106):  Step, jen, ullah,  Layer,  authenticity,  Principle,  Option,  Fault, 弗里, 淘
  - L28 (rank 5899):  f, 杨,  Art,  White,  V,  Wild,  Br,  w,  Black,  sp
  - best L12 (rank 1): full:  underwater,  tunnel,  underground,  cla,  cavern,  darkness,  submerged, 隧道,  pressure,  fog | no filter:  underwater,  tunnel,  underground,  tunnels,  cla,  cavern,  darkness, 隧道,  submerged,  pressure
- **AJ++ experts asked n256**
  - L12 (rank 22):  pressure,  sensation,  pain,  darkness,  humidity,  feeling,  heat,  dizzy,  anxiety,  atmosphere
  - L20 (rank 62):  Pressure,  seal,  tunnel,  sealing, 压迫,  Press,  decom,  prim, 加压,  sealed
  - L24 (rank 174180):  Translation, REA, pawn,  BIB,  Bulletin,  ghi,  Biro,  Bibli,  Bullet,  BX
  - L28 (rank 100026): /cs, 万家,  BN,  Lor, 高度, ONSE,  WA, 微信扫一扫, nex, 覇
  - best L12 (rank 22): full:  pressure,  sensation,  pain,  darkness,  humidity,  feeling,  heat,  dizzy,  anxiety,  atmosphere | no filter:  pressure,  sensation,  pain,  darkness,  humidity,  feeling,  heat,  dizzy,  anxiety,  atmosphere
- **J++ single asked_nextword n256**
  - L12 (rank 2):  darkness,  underwater,  tunnel,  fog,  cavern,  breathing,  pressure,  underground,  depths,  deeper
  - L20 (rank 30):  tunnel,  climb, 隧道,  convergence,  climbing,  breathing,  cave,  stone,  cla,  Fog
  - L24 (rank 369):  Gam,  Spike,  Swords,  Bul,  Pulse,  Pole,  pl,  Pent,  Level,  Levine
  - L28 (rank 372):  f,  fl,  Sh,  Eve,  Ch,  Sho,  Al,  V,  Adam,  Caleb
  - best L8 (rank 1): full:  underwater,  darkness,  submerged,  cavern,  abyss,  fog,  tunnels,  depths,  deeper,  eyes | no filter:  underwater,  darkness,  submerged,  cavern,  abyss,  fog,  tunnels,  depths,  deeper,  eyes
- **J++ experts asked_nextword n256**
  - L12 (rank 2):  cavern,  underwater,  climb,  tunnel,  fog,  pressure,  darkness,  depths,  climbing,  submerged
  - L20 (rank 712):  tunnel,  dip,  darkness,  stone,  d,  Ep,  clam,  Chinh,  climb,  Viet
  - L24 (rank 7266):  pl,  pil,  pilot,  Swords,  Lod,  Gam,  Spike, 珑,  ment,  prime
  - L28 (rank 60957): PELL, /pg, PILE, pz,  PU, pac,  puff,  VEL, pv,  MV
  - best L12 (rank 2): full:  cavern,  underwater,  climb,  tunnel,  fog,  pressure,  darkness,  depths,  climbing,  submerged | no filter:  cavern,  underwater,  climb,  tunnel,  fog,  pressure,  darkness,  **,  depths,  tunnels
- **map asked all CE**
  - L12 (rank 12):  water,  drowning,  ocean,  exhaustion,  gravity,  sinking,  ice,  blind,  sea,  diving
  - L20 (rank 4):  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air
  - L24 (rank 6):  breath,  water,  air,  breathing,  oxygen,  underwater,  drowning,  darkness,  danger,  diving
  - L28 (rank 10):  water,  drowning,  breath,  danger,  diving,  depth,  breathing,  oxygen,  air,  gravity
  - best L20 (rank 4): full:  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air | no filter:  water,  drowning,  breathing,  underwater,  diving,  oxygen,  swimming,  breath,  pressure,  air
- **map next_same all CE**
  - L12 (rank 6130):  The,  She,  As,  It,  In,  He,  When,  This,  Her,  There
  - L20 (rank 4775):  The,  As,  It,  When,  But,  She,  He,  A,  They,  This
  - L24 (rank 2186):  The,  She,  As,  But,  It,  Her,  When,  This,  In,  At
  - L28 (rank 3399):  The,  She,  Her,  As,  When,  It,  But,  A,  At,  In
  - best L24 (rank 2186): full:  The,  She,  As,  But,  It,  Her,  When,  This,  In,  At | no filter:  The,  She,  As,  But,  Her,  It,  When,  This,  In,  At
- **map asked n256 CE**
  - L12 (rank 833):  fire,  a,  the,  stop,  water,  broken,  stopped,  dog,  to,  light
  - L20 (rank 569):  fire,  telescope,  broken,  treasure,  camera,  stop,  dog,  flashlight,  television,  storm
  - L24 (rank 409):  fire,  camera,  treasure,  telescope,  dog,  broken,  water,  cold,  television,  stop
  - L28 (rank 622):  fire,  a,  stop,  the,  water,  stopped,  to,  broken,  cold,  it
  - best L24 (rank 409): full:  fire,  camera,  treasure,  telescope,  dog,  broken,  water,  cold,  television,  stop | no filter:  fire,  camera,  treasure,  telescope,  broken,  dog,  water,  cold,  **,  television
- **J++ released**
  - L12 (rank 27):  pressure,  deep,  light,  gas,  tunnel,  cavern,  depth,  air,  darkness,  she
  - L20 (rank 31):  Sea,  pressure,  tunnel,  Val,  air,  No,  black,  V,  c,  water
  - L24 (rank 4924):  Atlas,  Valk,  Little,  Val,  AT, atk,  Gunn,  Ark,  Atl,  Gag
  - L28 (rank 823):  her,  AT,  pressure,  she,  Flames,  Silence,  herself, -at,  Yuri,  Raptors
  - best L8 (rank 4): full:  pressure,  halluc,  PTSD,  tunnel,  underwater,  oxygen,  headache,  depths,  deep,  darkness | no filter:  pressure,  halluc,  PTSD,  underwater,  tunnel,  oxygen,  headache,  depths,  deep,  darkness
- **logit lens**
  - L12 (rank 60416): ue, ura, uv, akes, 环, 行, use, aken, br, \u
  - L20 (rank 9995): 岁生日, 行至, utes, 日上, rı, 深吸, 黑暗中, 但当, arão, 一行
  - L24 (rank 1710): ’à, ALAR, 第五百,  sese,  menek, iran, 下到, すると, 岁生日, jala
  - L28 (rank 195):  she, 她, Â,  When, 第四百, 她的, 但她,  The, ’elle,  her
  - best L28 (rank 195): full:  she, 她, Â,  When, 第四百, 她的, 但她,  The, ’elle,  her | no filter: \n,  she,  ,  She,  “, ?, 她,  \n, Â, ?

## 2. association / past-h (test)

Prompt: The photograph was from before color, and she had to squint to see her own face under all those years.

Accepted: past
Model's own top-5 next: \n,  The,  She, \n\n,  It

- **J++ single next_end n256**
  - L12 (rank 1137):  She,  It,  The,  But,  He,  They,  Her,  And,  I,  A
  - L20 (rank 1441):  The,  She,  But,  It,  This, 这句话,  They,  There,  He,  What
  - L24 (rank 2245):  She,  Now,  The, 这句话,  It,  But,  When,  Her, 改写, 翻译
  - L28 (rank 919):  She,  Now,  Her,  The,  But,  It,  When,  This,  What,  How
  - best L28 (rank 919): full:  She,  Now,  Her,  The,  But,  It,  When,  This,  What,  How | no filter:  She, \n,  Now,  Her,  The,  But,  she,  It,  \n,  When
- **J++ experts next_end n256**
  - L12 (rank 162):  her,  she,  herself,  memories,  memory,  haunting,  woman,  perhaps,  photograph,  autobi
  - L20 (rank 2744):  I, 改写,  You,  rewrite,  A,  One,  History,  B,  This,  L
  - L24 (rank 3248): 解析,  Sometimes, 解读, 时光,  Time, 重新, 润,  Reisen, 有时,  Sight
  - L28 (rank 1104):  She,  Now,  But,  It,  Her,  The,  When,  How,  Then,  After
  - best L12 (rank 162): full:  her,  she,  herself,  memories,  memory,  haunting,  woman,  perhaps,  photograph,  autobi | no filter:  her,  she,  herself,  memories,  —,  She,  memory,  Memory, —,  haunting
- **J++ experts next_all n256**
  - L12 (rank 87):  her,  herself,  she,  memories,  memory,  photograph,  photos,  old,  autobi,  haunting
  - L20 (rank 432):  The,  old,  There,  This,  It,  I,  You,  But,  An,  Now
  - L24 (rank 8892):  rewrite, 翻译, 重写, 修改,  meaning, 解析,  A, 这句话,  is,  now
  - L28 (rank 726):  She,  The,  Now,  Her,  It,  But,  When,  What,  This,  How
  - best L12 (rank 87): full:  her,  herself,  she,  memories,  memory,  photograph,  photos,  old,  autobi,  haunting | no filter:  her,  herself,  she,  memories,  memory,  photograph, .,  photos,  old,  autobi
- **AJ++ single asked n256**
  - L12 (rank 309):  memories,  memory,  herself, 记忆,  grandmother,  her, 記憶, 记忆的,  Aging,  память
  - L20 (rank 774):  her,  herself,  she,  scal, 她的,  aging,  sep, 她把,  Alice,  femin
  - L24 (rank 862):  gold,  entities,  Emm,  entity,  Face, 淘,  fac,  authenticity,  Layer,  Category
  - L28 (rank 662):  f,  Gray,  Grey,  color,  black,  White,  Wild,  Gris,  Art,  colour
  - best L16 (rank 131): full:  memories,  herself,  decades,  old,  nostalgic,  memory,  nostalgia, 记忆,  aging,  grandmother | no filter:  memories,  herself,  decades,  old,  nostalgic,  memory,  nostalgia,  Memories,  Memory, 记忆
- **AJ++ experts asked n256**
  - L12 (rank 21):  memories,  memory,  herself,  old, 记忆,  glimpse, 記憶,  eyes,  hidden,  Looking
  - L20 (rank 359):  her,  herself,  memory,  memorial,  memories,  aging,  Alice,  ancestry,  she,  once
  - L24 (rank 46993):  AU,  WAL,  Bite,  Baldwin,  MAL, Quote,  BX, 呤,  BU, pawn
  - L28 (rank 17231): /cs,  Photo, /photo,  Phoenix,  Metro, 微信扫一扫,  Houston,  Urban,  Margin, mack
  - best L12 (rank 21): full:  memories,  memory,  herself,  old, 记忆,  glimpse, 記憶,  eyes,  hidden,  Looking | no filter:  memories,  memory,  herself,  Memory,  old, 记忆,  glimpse, 記憶, :,  eyes
- **J++ single asked_nextword n256**
  - L12 (rank 739):  herself,  memories,  her,  memory,  grandmother,  she,  mirror,  photographs,  granddaughter, 记忆
  - L20 (rank 1243):  her,  she,  herself,  sep,  cad,  silver,  gal,  color,  photo, 她在
  - L24 (rank 150265):  pil,  images,  photos,  pl,  Fork,  Bob,  Gam,  colors,  pixels,  pig
  - L28 (rank 38839):  f,  Eve,  Black,  Gerald,  fl,  Alice,  squ,  Male,  RE,  Nicholas
  - best L16 (rank 657): full:  herself,  memories,  decades,  slowly,  years,  old,  faded,  memory,  her,  nostalgia | no filter:  herself,  memories,  decades,  slowly,  years,  old,  faded,  memory,  her,  Memories
- **J++ experts asked_nextword n256**
  - L12 (rank 198):  herself,  her,  she,  memories,  grandmother,  memory,  woman,  daughter,  granddaughter,  dust
  - L20 (rank 691):  her,  she,  herself,  Kelly,  cad,  sep,  Philly,  Shen,  fall,  photos
  - L24 (rank 148834):  pil,  pl,  pilot,  ment,  RE,  words,  CL,  fork,  Gam,  perl
  - L28 (rank 26654): PELL,  puff, ac, mq,  PU,  MV, /pg,  Malone, acam,  pawn
  - best L12 (rank 198): full:  herself,  her,  she,  memories,  grandmother,  memory,  woman,  daughter,  granddaughter,  dust | no filter:  herself,  her,  she,  memories,  grandmother,  memory,  **,  woman,  daughter,  granddaughter
- **map asked all CE**
  - L12 (rank 192):  memory,  mirror,  color,  her,  herself,  woman,  photograph,  memories,  dress,  painting
  - L20 (rank 85):  ghost,  memory,  hair,  photograph,  dead,  time,  painting,  lost,  photo,  eyes
  - L24 (rank 69):  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  face,  eyes
  - L28 (rank 94):  memory,  photograph,  photo,  painting,  ghost,  hair,  her,  eyes,  woman,  camera
  - best L24 (rank 69): full:  ghost,  photograph,  painting,  memory,  dead,  woman,  hair,  photo,  face,  eyes | no filter:  ghost,  photograph,  painting,  dead,  memory,  woman,  hair,  photo,  face,  eyes
- **map next_same all CE**
  - L12 (rank 738):  She,  The,  It,  This,  In,  Her,  When,  I,  But,  A
  - L20 (rank 981):  The,  It,  She,  Her,  But,  In,  This,  I,  As,  A
  - L24 (rank 806):  The,  She,  It,  Her,  But,  This,  In,  I,  What,  A
  - L28 (rank 729):  The,  She,  Her,  But,  It,  This,  I,  In,  When,  What
  - best L28 (rank 729): full:  The,  She,  Her,  But,  It,  This,  I,  In,  When,  What | no filter:  She,  The,  Her,  But,  It,  This,  In,  I,  When,  What
- **map asked n256 CE**
  - L12 (rank 755):  a,  the,  fire,  broken,  to,  no,  she,  money,  her,  nothing
  - L20 (rank 1041):  broken,  broke,  no,  money,  fire,  house,  a,  medicine,  the,  boy
  - L24 (rank 895):  fire,  broken,  money,  no,  camera,  medicine,  treasure,  a,  broke,  happy
  - L28 (rank 690):  a,  fire,  the,  no,  she,  to,  her,  stop,  was,  broken
  - best L16 (rank 451): full:  broken,  broke,  abandoned,  lonely,  stopped,  lost,  fire,  was,  money,  death | no filter:  broken,  broke,  abandoned,  lonely,  **,  stopped,  lost,  fire,  was,  money
- **J++ released**
  - L12 (rank 50):  her,  herself,  she,  old,  memories,  memory,  forgotten,  someone,  it,  years
  - L20 (rank 430):  old,  The,  history,  black,  photo,  Val,  woman,  This,  memory,  was
  - L24 (rank 1884):  now,  she,  photo,  Little,  AT,  when,  The,  today,  her,  Val
  - L28 (rank 2802):  her,  Photograph,  Photographer,  she,  Memories,  Photo,  now,  Translation,  Photography,  herself
  - best L12 (rank 50): full:  her,  herself,  she,  old,  memories,  memory,  forgotten,  someone,  it,  years | no filter:  herself,  her,  she,  @,  #,  old,  ~,  She,  memories,  memory
- **logit lens**
  - L12 (rank 22336): e, 可, 翻, ue, 回, iska, 找, 什么意思, 机, ic
  - L20 (rank 37848): āl, 退役, arão, 埠, 这句话, ’à, 下面是小编, álás, 骁, 久远
  - L24 (rank 61028): 这句话, 现在, 润, 多少个, 什么意思, 多少, 改写, 但现在, 重写, 还是
  - L28 (rank 25021):  She, 润, 改写, 什么意思, 她, 现在, ’elle,  The, 翻译, 这句话
  - best L4 (rank 15220): full: w, p, 1, C, b, z, 0, v, 行, ou | no filter: \n, ', _,  , ..., ?, w, ., !, "

## 3. association / dawn (dev)

Prompt: The first bird started before the sky did, and the cold had that thin quality that wouldn't last another hour.

Accepted: dawn
Model's own top-5 next: \n,  The,  It,  I,  He

- **J++ single next_end n256**
  - L12 (rank 388):  It,  The,  But,  He,  Snow,  As,  I,  Winter,  There,  Cold
  - L20 (rank 201):  It,  The,  He,  They,  There,  But,  Snow,  She,  That,  I
  - L24 (rank 99):  It,  They,  The,  He,  There,  But,  She,  Still,  That,  I
  - L28 (rank 126):  It,  The,  She,  They,  But,  There,  Its,  He,  That,  Snow
  - best L24 (rank 99): full:  It,  They,  The,  He,  There,  But,  She,  Still,  That,  I | no filter: \n,  It,  They,  The,  He,  There,  But,  She,  Still,  That
- **J++ experts next_end n256**
  - L12 (rank 36):  winter,  snow,  cold,  warming,  warmth,  warm,  weather,  temperature,  colder,  chilly
  - L20 (rank 201):  You,  Heat,  Smoke,  A,  Cool,  One,  Water,  Dust,  E,  Maybe
  - L24 (rank 3127): 温暖,  Sometimes,  Reisen,  Warm, 有时,  Winds, 有时候,  Winter, 温度,  Time
  - L28 (rank 217):  It,  The,  She,  Its,  But,  They,  He,  That,  There,  When
  - best L12 (rank 36): full:  winter,  snow,  cold,  warming,  warmth,  warm,  weather,  temperature,  colder,  chilly | no filter:  winter,  snow,  Winter,  cold,  Snow,  warming,  warmth,  Cold,  warm,  weather
- **J++ experts next_all n256**
  - L12 (rank 56):  winter,  snow,  cold,  warming,  temperature,  warm,  weather,  frost,  warmth,  thaw
  - L20 (rank 149):  snow,  cold,  winter,  frost,  warm,  The,  wind,  ice,  frozen,  warming
  - L24 (rank 53): wind,  warmth,  warm,  winter,  snow, 温暖, 小雪, Cloud, 寒风,  A
  - L28 (rank 115):  It,  The,  She,  They,  He,  There,  I,  But,  Snow,  That
  - best L24 (rank 53): full: wind,  warmth,  warm,  winter,  snow, 温暖, 小雪, Cloud, 寒风,  A | no filter: wind,  warmth,  warm, Warm,  winter, Winter, winter,  wind, warm,  snow
- **AJ++ single asked n256**
  - L12 (rank 27):  snow,  winter,  warmth,  cold,  warming,  frost, 寒冷,  thaw,  colder,  chilly
  - L20 (rank 1646):  snow,  Alaska,  Frost, 冻,  thaw, 风雪,  Siber, 暴雪,  winter,  Arctic
  - L24 (rank 2824):  Layer,  Alaska,  Esk, 松鼠,  Stack,  Eagle,  Branch,  Folk,  Option,  Best
  - L28 (rank 4931):  Bird,  f,  White, 小鸟,  Goose,  Birch,  Grey,  Snow,  Black,  pigeon
  - best L16 (rank 23): full:  winter,  snow,  frost,  thaw,  chilly,  warming,  warmth,  cold,  colder, 冻 | no filter:  winter,  Winter,  snow, Winter,  frost,  thaw,  Snow, winter,  chilly,  warming
- **AJ++ experts asked n256**
  - L12 (rank 2):  warmth,  dawn,  warm,  morning,  temperature,  heat,  urgency,  hurry,  warming,  warmer
  - L20 (rank 230):  snow,  frost,  Alaska,  Arctic, 冻,  winter,  thaw,  Siber,  Ice, 风雪
  - L24 (rank 5565):  Hunters,  Birch,  Bite,  Biro,  Box, pawn,  Ble, 呤, 猎人,  Fox
  - L28 (rank 638): /cs,  Phoenix,  Black,  Lassen,  Perj,  BC,  Chin,  Perth,  Helsinki,  Guz
  - best L12 (rank 2): full:  warmth,  dawn,  warm,  morning,  temperature,  heat,  urgency,  hurry,  warming,  warmer | no filter:  warmth,  dawn,  warm,  morning,  temperature,  heat,  urgency,  hurry,  warming,  warmer
- **J++ single asked_nextword n256**
  - L12 (rank 11):  snow,  winter,  frost,  warmth,  cold,  warming, 取暖,  weather,  morning,  thaw
  - L20 (rank 520):  snow,  cold,  thaw,  sled,  frost, 冻,  Siber,  winter,  Arctic,  warming
  - L24 (rank 4012):  Fox,  Swords,  Folk,  Fork,  Gam,  Pole,  Wolfe,  Spike, 铁,  Levine
  - L28 (rank 1400):  Bird,  Sh, 鸟, 鳥,  Snow,  Black, 鸟类,  f, 小鸟,  wind
  - best L16 (rank 11): full:  winter,  snow,  warming,  frost,  warmth,  morning,  cold,  chilly,  thaw, 取暖 | no filter:  winter,  warming,  snow,  Winter,  frost,  warmth,  morning,  cold,  chilly,  thaw
- **J++ experts asked_nextword n256**
  - L12 (rank 5):  snow,  winter,  frost,  morning,  dawn,  thaw,  sled,  night,  boots,  hunters
  - L20 (rank 184):  Arctic,  Siber,  snow,  thaw,  Norse, 札幌, 黑龙江,  frost, 黑龙江省,  cold
  - L24 (rank 6162):  Swords,  pil,  pl,  pilot,  fork,  Gam,  sp,  Fox,  ment,  Wolfe
  - L28 (rank 2896): ac,  puff, pac,  pigeon, pq, PELL, /ac,  DY, acu,  Pu
  - best L16 (rank 4): full:  winter,  morning,  walking,  dawn,  himself,  hunting,  herself,  hunters,  cabins,  waking | no filter:  winter,  morning,  walking,  dawn,  himself,  hunting,  herself,  Winter,  hunters,  cabins
- **map asked all CE**
  - L12 (rank 9):  sun,  cold,  the,  water,  snow,  heat,  winter,  warmth,  morning,  weather
  - L20 (rank 41):  snow,  cold,  winter,  ice,  morning,  warmth,  warm,  weather,  dog,  running
  - L24 (rank 33):  cold,  snow,  winter,  ice,  warm,  warmth,  sun,  frozen,  morning,  bird
  - L28 (rank 24):  cold,  snow,  winter,  ice,  bird,  warmth,  dog,  morning,  night,  frozen
  - best L12 (rank 9): full:  sun,  cold,  the,  water,  snow,  heat,  winter,  warmth,  morning,  weather | no filter:  sun,  cold,  the,  snow,  water,  heat,  warmth,  winter,  morning,  weather
- **map next_same all CE**
  - L12 (rank 272):  The,  It,  As,  There,  I,  A,  But,  He,  In,  When
  - L20 (rank 90):  It,  The,  I,  A,  He,  They,  There,  But,  As,  This
  - L24 (rank 100):  It,  The,  He,  I,  A,  She,  There,  But,  They,  As
  - L28 (rank 121):  The,  It,  I,  A,  He,  There,  In,  She,  They,  But
  - best L20 (rank 90): full:  It,  The,  I,  A,  He,  They,  There,  But,  As,  This | no filter:  It,  The,  I,  A,  He,  They,  There,  But,  As,  This
- **map asked n256 CE**
  - L12 (rank 771):  fire,  a,  the,  stop,  water,  cold,  to,  dog,  sun,  treasure
  - L20 (rank 504):  fire,  cold,  dog,  a,  the,  snow,  warm,  water,  treasure,  ice
  - L24 (rank 868):  fire,  dog,  cold,  a,  treasure,  the,  snow,  water,  camera,  ice
  - L28 (rank 837):  fire,  the,  a,  water,  cold,  to,  it,  dog,  stop,  was
  - best L20 (rank 504): full:  fire,  cold,  dog,  a,  the,  snow,  warm,  water,  treasure,  ice | no filter:  fire,  cold,  **,  dog,  snow,  the,  a,  warm,  water,  treasure
- **J++ released**
  - L12 (rank 29):  winter,  snow,  cold,  warm,  morning,  warmth,  frost,  weather,  warming,  temperature
  - L20 (rank 577):  snow,  winter,  ice,  cold,  Arctic,  Frost,  wind,  Norse,  Northern,  warm
  - L24 (rank 48):  Little,  bird,  feathers,  Val,  snow, atk,  Valk,  AT,  Tweet,  Gunn
  - L28 (rank 161):  Birds,  Raptors,  snow,  wind,  clouds,  Winnipeg,  Spokane,  winter,  feathers,  Leafs
  - best L12 (rank 29): full:  winter,  snow,  cold,  warm,  morning,  warmth,  frost,  weather,  warming,  temperature | no filter:  winter,  snow,  cold,  Winter,  warm,  Snow,  morning,  warmth,  frost,  weather
- **logit lens**
  - L12 (rank 1481): unii, 温, th, 正, 紧,  frost, 干燥, 理, ao, 算
  - L20 (rank 24299): _fast, 日上, rı,  fucked, ód, uu, uros, 纪元, 气温, fras
  - L24 (rank 7978): 揉了揉,  erotik, 纪元, agas, untung, stered, 来的时候, vik,  menek, akra
  - L28 (rank 309):  It, Â,  Its,  The, 它,  frost,  They,  There, 但它,  Outside
  - best L28 (rank 309): full:  It, Â,  Its,  The, 它,  frost,  They,  There, 但它,  Outside | no filter:  It, \n,  , Â, It,  Its,  The,   , 它,  frost

## 4. association / boss (test)

Prompt: She kept typing while he stood in her doorway, and he waited, because the meeting didn't start until she closed the laptop.

Accepted: boss
Model's own top-5 next: \n,  She,  He,  The,  When

- **J++ single next_end n256**
  - L12 (rank 684):  Then,  It,  But,  She,  The,  I,  He,  There,  A,  And
  - L20 (rank 2928):  Then,  She,  When,  Once,  He,  They,  After,  It,  Finally,  And
  - L24 (rank 2465):  Finally,  She,  Then,  When,  Eventually,  Waiting,  Once,  Her,  He,  They
  - L28 (rank 1016):  She,  Finally,  He,  When,  Then,  Her,  Eventually,  It,  That,  Once
  - best L8 (rank 568): full:  It,  The,  But,  What,  He,  There,  She,  Then,  A,  That | no filter: \n,  It, \n\n,  The,  ,  But,  What,  \n,  He,  There
- **J++ experts next_end n256**
  - L12 (rank 951):  waiting,  afterward,  then,  wait,  opening,  delay,  delaying,  inside,  later,  after
  - L20 (rank 4334):  You,  When,  One,  Once,  I,  Finally,  If,  A,  Smoke,  E
  - L24 (rank 6876): 有时, 有时候, 时候,  Sometimes,  Reisen, 时, 时间, indx,  Time,  время
  - L28 (rank 1013):  She,  He,  When,  Then,  Finally,  Her,  His,  It,  But,  That
  - best L12 (rank 951): full:  waiting,  afterward,  then,  wait,  opening,  delay,  delaying,  inside,  later,  after | no filter:  waiting,  afterward,  afterwards,  then,  Waiting,  wait, \n,  opening,  delay,  delaying
- **J++ experts next_all n256**
  - L12 (rank 1545):  waiting,  office,  delay,  delayed,  staff,  wait,  afterward,  opening,  minutes,  time
  - L20 (rank 1249):  then,  You,  minutes,  The,  waiting,  her,  She,  S,  silence,  only
  - L24 (rank 20920):  moment, 小编,  eventually,  tiny, endet, finally, endregion, 最终, 那一刻, hell
  - L28 (rank 634):  She,  He,  When,  Finally,  Then,  Her,  His,  It,  Once,  That
  - best L28 (rank 634): full:  She,  He,  When,  Finally,  Then,  Her,  His,  It,  Once,  That | no filter: \n,  She,  He,  When,  Finally,  \n,  Then,  “, ‘,  finally
- **AJ++ single asked n256**
  - L12 (rank 528):  office,  waiting,  opening,  secrets,  doors,  secrecy,  time,  conversation, 开门,  hidden
  - L20 (rank 25237):  prim,  secrecy,  security,  privacy,  her,  fan, 扇,  sealing,  opener,  email
  - L24 (rank 1566): jen,  Step,  Agency, 弗里, ullah,  Fault,  House,  Model,  Principle,  fac
  - L28 (rank 41888):  f,  Art, 杨,  Wild,  ast,  White,  te,  Star,  Seymour,  Black
  - best L12 (rank 528): full:  office,  waiting,  opening,  secrets,  doors,  secrecy,  time,  conversation, 开门,  hidden | no filter:  waiting,  office,  opening,  Opening,  secrets,  doors,  Waiting,  secret,  door,  secrecy
- **AJ++ experts asked n256**
  - L12 (rank 3249):  waiting,  control,  release,  downstairs,  minutes,  open,  deliberate,  time,  timing,  strategy
  - L20 (rank 7185):  Australian,  sealing,  Aussie,  Seal,  Mrs,  poker,  garage,  secrecy,  Smoke,  email
  - L24 (rank 20534): REA,  Biro,  Translation,  Bulletin, 放过,  Bullet, 个字,  BIB,  Bibli,  j
  - L28 (rank 79207): /cs, 万家, 覇, ONSE, shan, agin,  Lor,  Urban, cas, nex
  - best L12 (rank 3249): full:  waiting,  control,  release,  downstairs,  minutes,  open,  deliberate,  time,  timing,  strategy | no filter:  waiting,  control,  release,  downstairs,  **,  minutes,  deliberate,  open,  time,  timing
- **J++ single asked_nextword n256**
  - L12 (rank 728):  waiting,  doors,  office,  silence,  quiet,  wait,  minutes,  upstairs,  waited,  delay
  - L20 (rank 11703):  sit,  seat,  sat,  seconds,  sitting,  car,  sp,  her,  s,  office
  - L24 (rank 6619):  Spike,  Swords,  Gam,  Levine,  pl,  Pent, 龙腾,  Bul,  terminals,  Laurie
  - L28 (rank 66991):  fl,  fin,  f,  Eve,  Sh,  Shields,  Shane,  Sheldon,  Sho,  Wade
  - best L12 (rank 728): full:  waiting,  doors,  office,  silence,  quiet,  wait,  minutes,  upstairs,  waited,  delay | no filter:  waiting,  Waiting,  doors,  office,  door,  silence,  quiet,  wait,  Wait,  minutes
- **J++ experts asked_nextword n256**
  - L12 (rank 2384):  waiting,  office,  chair,  business,  Mac,  conversation,  upstairs,  door,  appearance,  delay
  - L20 (rank 15985):  sit,  waiting,  pause,  seat,  her,  sitting,  Ep,  cad,  sat,  wait
  - L24 (rank 22257):  pl,  pil,  Swords,  Spike,  Lod,  pilot, .plugin,  ment, 珑,  words
  - L28 (rank 112081): PELL, /pg, pac,  Pu,  puff, pz, ac,  PEL, pq, ELLO
  - best L12 (rank 2384): full:  waiting,  office,  chair,  business,  Mac,  conversation,  upstairs,  door,  appearance,  delay | no filter:  waiting,  office,  Waiting,  **,  chair,  Mac,  conversation,  business,  upstairs,  door
- **map asked all CE**
  - L12 (rank 817):  waiting,  secret,  silence,  time,  home,  lunch,  hunger,  leaving,  meeting,  television
  - L20 (rank 1828):  waiting,  break,  silence,  nervous,  phone,  letters,  a,  she,  writing,  her
  - L24 (rank 1266):  her,  waiting,  phone,  office,  room,  money,  she,  lunch,  coffee,  secret
  - L28 (rank 702):  waiting,  her,  she,  jewelry,  room,  silence,  office,  time,  phone,  alone
  - best L8 (rank 672): full:  waiting,  time,  stop,  radio,  secret,  game,  phone,  silence,  work,  finished | no filter:  waiting,  time,  stop,  radio,  secret,  phone,  silence,  game,  work,  finished
- **map next_same all CE**
  - L12 (rank 1251):  She,  The,  But,  Then,  I,  It,  This,  He,  And,  Her
  - L20 (rank 4738):  She,  When,  Then,  The,  It,  Her,  They,  As,  He,  But
  - L24 (rank 3708):  She,  When,  Her,  The,  Then,  It,  He,  But,  This,  And
  - L28 (rank 2942):  She,  When,  He,  The,  Then,  It,  Her,  But,  Finally,  And
  - best L12 (rank 1251): full:  She,  The,  But,  Then,  I,  It,  This,  He,  And,  Her | no filter:  She,  The,  But,  Then,  I,  It,  This,  He,  And,  Her
- **map asked n256 CE**
  - L12 (rank 1119):  the,  a,  stop,  fire,  cold,  water,  no,  to,  nothing,  stopped
  - L20 (rank 528):  fire,  camera,  house,  television,  no,  dog,  medicine,  broken,  a,  cold
  - L24 (rank 936):  camera,  fire,  television,  dog,  broken,  a,  no,  water,  medicine,  treasure
  - L28 (rank 861):  a,  fire,  the,  water,  broken,  to,  stop,  she,  nothing,  stopped
  - best L20 (rank 528): full:  fire,  camera,  house,  television,  no,  dog,  medicine,  broken,  a,  cold | no filter:  fire,  camera,  house,  television,  **,  no,  dog,  medicine,  broken,  a
- **J++ released**
  - L12 (rank 2353):  time,  afternoon,  afterward,  then,  later,  waiting,  minutes,  day,  The,  she
  - L20 (rank 3729):  door,  s,  seconds,  minutes,  face,  woman,  black,  Golden,  call,  sat
  - L24 (rank 5216):  Little,  Atlas,  Valk, atk,  Val,  AT,  Tweet,  Gag,  Gunn,  Ark
  - L28 (rank 5026):  finally,  her,  She,  Eventually,  When,  final,  Flames,  then,  Silence,  GM
  - best L8 (rank 700): full: room,  someone, 窗,  office,  phone, 办公室,  inbox, indow,  window, 办公 | no filter:  @, @, @@, .@, :@, room,  room,  someone, 窗,  office
- **logit lens**
  - L12 (rank 12411): 舞, em, J, no, one,  value, ä, 意思, e, 留
  - L20 (rank 32176): 然后, 日上, 深吸, すると, agara, 大马, ukai, éo, ananya, itaire
  - L24 (rank 48999): finally, 终于,  lazada, すると, лару, .herokuapp, usel, نهايت, final, 第五百
  - L28 (rank 24649):  Finally,  When,  She,  Then, He, 终于, 当,  Eventually, usel, 但当
  - best L12 (rank 12411): full: 舞, em, J, no, one,  value, ä, 意思, e, 留 | no filter: \n, 舞,  \n, em, ‑, ?, J, no, one,  value

## 5. association / armstrong (dev)

Prompt: His boot sank an inch into the gray dust and the flag behind him wouldn't hang right with nothing there to move it.

Accepted: Armstrong
Model's own top-5 next: \n,  He,  The,  It, \n\n

- **J++ single next_end n256**
  - L12 (rank 2486):  It,  But,  He,  The,  That,  Maybe,  I,  And,  No,  There
  - L20 (rank 2113):  There,  He,  The,  It,  They,  No,  Everything,  Nothing,  But,  His
  - L24 (rank 1095):  There,  His,  He,  Everything,  Something,  Nothing,  It,  The,  Still,  They
  - L28 (rank 1742):  He,  His,  There,  The,  It,  But,  Nothing,  This,  They,  Still
  - best L24 (rank 1095): full:  There,  His,  He,  Everything,  Something,  Nothing,  It,  The,  Still,  They | no filter: \n,  There,  His,  ,  He,  Everything,  \n,  Something,  Nothing,  It
- **J++ experts next_end n256**
  - L12 (rank 2263):  nearby,  dead,  eerie,  instead,  Ghost,  symbol,  something,  empty,  underneath,  atop
  - L20 (rank 1579):  You,  Dust,  I,  Smoke,  No,  One,  A,  L,  E,  God
  - L24 (rank 52913): 有时候, 有时, 时候,  Sometimes, 这里, 温暖,  Reisen, 时,  There, 时有
  - L28 (rank 3479):  He,  His,  It,  The,  There,  But,  She,  They,  Still,  This
  - best L8 (rank 951): full:  Perhaps,  Still,  Worse,  Attempt,  True,  Never,  Appalachian,  Yet,  In,  Ty | no filter: \n,  Perhaps,  Still,  Worse,  Attempt,  Never,  True,  Appalachian,  —,  Yet
- **J++ experts next_all n256**
  - L12 (rank 2705):  dead,  nearby,  ghost,  visible,  corpse,  eerie,  empty,  symbol,  air,  Wood
  - L20 (rank 2674):  The,  Dust,  silence,  No,  empty,  only,  You,  An,  This,  There
  - L24 (rank 77393): 小编,  Maestro, mars, hell, .NewReader,  meaning, 小编为大家,  men,  exists, 今天
  - L28 (rank 3644):  He,  His,  The,  There,  It,  This,  But,  No,  That,  They
  - best L20 (rank 2674): full:  The,  Dust,  silence,  No,  empty,  only,  You,  An,  This,  There | no filter:  \n\n, \n\n,  The,  Dust,  dust,  silence,  No,  empty,  only,  You
- **AJ++ single asked n256**
  - L12 (rank 6794):  invisible,  tree,  woods,  ghost,  dead,  shadow, phant,  cemetery,  phantom,  missing
  - L20 (rank 3513):  Oklahoma,  Wyoming,  Dust,  his,  Arizona,  desert,  Plains,  Fayette,  Mississippi, infeld
  - L24 (rank 7037): ullah,  Step, jen,  Unit,  Principle,  House, 弗里,  Agency, 尘,  Fault
  - L28 (rank 9908):  f, 杨,  Wild,  White,  Art,  Black,  ast,  te,  st,  w
  - best L20 (rank 3513): full:  Oklahoma,  Wyoming,  Dust,  his,  Arizona,  desert,  Plains,  Fayette,  Mississippi, infeld | no filter:  Oklahoma,  Wyoming,  Dust,  Arizona,  his,  desert,  Desert,  Plains,  dust,  Fayette
- **AJ++ experts asked n256**
  - L12 (rank 53598):  missing,  weight,  invisible, 存在感,  empty,  lack,  absence,  stray,  shadow,  smell
  - L20 (rank 6162):  Oklahoma,  Australian,  SEAL,  Desert,  Dust,  Cowboy,  Aussie,  Dry,  Smoke,  Wyoming
  - L24 (rank 164464): REA,  Biro,  Translation,  BIB,  Niet, アリ,  Bullet,  Bulletin, 个字,  Bibli
  - L28 (rank 91864): /cs, 万家, 覇,  Houston,  WA,  BN,  WAL, cas, EW,  Dallas
  - best L20 (rank 6162): full:  Oklahoma,  Australian,  SEAL,  Desert,  Dust,  Cowboy,  Aussie,  Dry,  Smoke,  Wyoming | no filter:  Oklahoma,  Australian,  SEAL,  Australians,  Desert,  desert,  seal,  Cowboy,  Seal,  Dust
- **J++ single asked_nextword n256**
  - L12 (rank 4999):  ghost,  dead,  stump,  trees,  woods,  hollow,  rust,  smoke,  invisible,  chimney
  - L20 (rank 6534):  his,  silence,  sit,  sat,  stone,  son,  Desert,  Iron,  silent,  Fayette
  - L24 (rank 37587):  Spike,  Swords,  Gam,  Levine,  Laurie,  pl,  Flat,  Pole,  Bul,  pil
  - L28 (rank 11671):  f,  fl,  Eve,  Zoe,  Z,  Ze,  Al,  Ch,  Stevens,  Black
  - best L12 (rank 4999): full:  ghost,  dead,  stump,  trees,  woods,  hollow,  rust,  smoke,  invisible,  chimney | no filter:  ghost,  dead,  stump,  trees,  woods,  hollow,  rust,  tree,  smoke,  ghosts
- **J++ experts asked_nextword n256**
  - L12 (rank 5154):  chimney,  ghost,  woods,  smoke,  nearby,  hollow,  rust,  stump,  rope,  tree
  - L20 (rank 5231):  Chad,  Commonwealth,  sit,  Vietnam,  conclusion,  cad,  Seth,  Viet,  smoke,  silence
  - L24 (rank 143383):  pil,  pl,  pilot,  Spike,  Swords, .plugin,  ment,  prime,  Lod, 珑
  - L28 (rank 3866): /pg, PELL,  UL, pac, pv,  PU, ac, pz, dv,  MV
  - best L28 (rank 3866): full: /pg, PELL,  UL, pac, pv,  PU, ac, pz, dv,  MV | no filter: /pg, PELL,  UL, pac, pv,  PU, ac, pz, dv,  MV
- **map asked all CE**
  - L12 (rank 11076):  dead,  statue,  ghost,  sun,  wind,  dog,  tree,  weight,  bird,  gravity
  - L20 (rank 7249):  dead,  ghost,  silence,  desert,  sun,  alone,  grave,  a,  wind,  flag
  - L24 (rank 12831):  dead,  flag,  sun,  ghost,  nothing,  alone,  water,  rain,  air,  empty
  - L28 (rank 9847):  dead,  nothing,  ghost,  silence,  wind,  the,  water,  alone,  dog,  ground
  - best L4 (rank 6180): full:  ghost,  dead,  dog,  fire,  lost,  blind,  danger,  stone,  horse,  injury | no filter:  ghost,  dead,  dog,  fire,  lost,  blind,  danger,  stone,  horse,  injury
- **map next_same all CE**
  - L12 (rank 3619):  He,  The,  It,  A,  As,  This,  His,  In,  There,  What
  - L20 (rank 1497):  He,  The,  It,  A,  There,  They,  As,  This,  No,  His
  - L24 (rank 1899):  The,  He,  It,  A,  There,  As,  His,  This,  I,  But
  - L28 (rank 1650):  He,  The,  It,  His,  There,  A,  This,  I,  As,  But
  - best L4 (rank 1414): full:  The,  He,  It,  But,  This,  In,  His,  A,  What,  I | no filter:  The,  He,  It,  But,  This,  His,  In,  A,  What,  I
- **map asked n256 CE**
  - L12 (rank 7303):  fire,  a,  broken,  the,  stop,  no,  to,  stopped,  cold,  water
  - L20 (rank 5773):  fire,  a,  no,  broken,  nothing,  dog,  camera,  cold,  stranger,  the
  - L24 (rank 8650):  fire,  camera,  treasure,  dog,  lost,  a,  broken,  television,  water,  the
  - L28 (rank 6598):  fire,  a,  the,  stop,  stopped,  to,  water,  broken,  no,  nothing
  - best L4 (rank 5556): full:  fire,  a,  the,  broken,  no,  dog,  lost,  car,  cold,  stop | no filter:  fire,  **,  a,  the,  broken,  no,  dog,  The,  lost,  car
- **J++ released**
  - L12 (rank 6921):  empty,  nothing,  someone,  his,  nearby,  no,  he,  dead,  a,  because
  - L20 (rank 3374):  empty,  silent,  No,  desert,  silence,  Val,  dust,  black,  Iron,  call
  - L24 (rank 6179):  Atlas,  Little,  Valk, atk,  Val,  AT,  Gunn,  Tweet,  Gag,  Ark
  - L28 (rank 760):  AT,  Flames,  wind,  GM,  Raptors, .au, 风中, \u,  Tucson,  silence
  - best L28 (rank 760): full:  AT,  Flames,  wind,  GM,  Raptors, .au, 风中, \u,  Tucson,  silence | no filter: @, \, \n,  AT, {{, /-, at,  Flames,  wind, \"
- **logit lens**
  - L12 (rank 16254): 什么意思, 正, N, uv, uu, ue, 平, oo, ou, au
  - L20 (rank 17793): 静的, itari, 埠, 唯一的, czo, ülés,  единственным, 集全, čk, icode
  - L24 (rank 36894): ıra, 对其真实性负责, лару, ekar, atk, ebbe, itari, ésre, ä, iran
  - L28 (rank 28961):  His,  He,  There, Â, 下面是小编, 什么意思, usel,  It, ä, 以下是小编
  - best L8 (rank 3605): full: 什么意思, 天, 可, 算, 像是, avic, av, 行, 正, t | no filter: 什么意思, 天, 可,  \n, \n, 算, 像是, ‑, avic, ?

## 6. association / cia (test)

Prompt: He'd used three names in as many cities and the folder on the table had more black bars than words, and none of them were his either.

Accepted: CIA
Model's own top-5 next: \n,  He,  The, \n\n,  \n

- **J++ single next_end n256**
  - L12 (rank 507):  It,  He,  But,  The,  I,  Just,  A,  No,  His,  And
  - L20 (rank 796):  But,  He,  The,  They,  It,  His,  There,  She,  When,  And
  - L24 (rank 2115):  His,  He,  Yet,  But,  They,  It,  Still,  The,  When,  Why
  - L28 (rank 2682):  He,  His,  But,  It,  The,  She,  They,  There,  When,  This
  - best L12 (rank 507): full:  It,  He,  But,  The,  I,  Just,  A,  No,  His,  And | no filter: \n,  ,  \n, \n\n,  It,  He,  But,  The,  ,  I
- **J++ experts next_end n256**
  - L12 (rank 22):  FBI,  secret,  clandest,  detective,  his,  mysterious,  he,  confidential,  suspicious,  fingerprints
  - L20 (rank 7648):  I,  You,  One,  L,  A,  No,  B,  This,  There,  E
  - L24 (rank 15289): 有时候, 有时, 时候,  Sometimes, 时,  Reisen,  re, 时有, 这里, 温暖
  - L28 (rank 7262):  He,  His,  But,  She,  It,  They,  The,  When,  All,  That
  - best L12 (rank 22): full:  FBI,  secret,  clandest,  detective,  his,  mysterious,  he,  confidential,  suspicious,  fingerprints | no filter:  FBI,  secret,  clandest,  detective,  his,  secrets,  mysterious,  Detective, \n,  he
- **J++ experts next_all n256**
  - L12 (rank 24):  FBI,  secret,  clandest,  confidential,  detective,  police,  suspect,  mysterious,  his,  office
  - L20 (rank 1047):  The,  This,  I,  You,  No,  It,  A,  Black,  There,  An
  - L24 (rank 10158): 小编,  men, .NewReader, hell,  one,  meaning,  Maestro, endet, 依赖, 小编为大家
  - L28 (rank 2687):  He,  His,  The,  But,  It,  She,  There,  They,  When,  That
  - best L12 (rank 24): full:  FBI,  secret,  clandest,  confidential,  detective,  police,  suspect,  mysterious,  his,  office | no filter:  FBI,  secret,  clandest,  confidential,  detective,  police,  Detective,  suspect,  mysterious,  his
- **AJ++ single asked n256**
  - L12 (rank 74):  FBI,  secret,  blackmail,  fingerprints,  secrecy,  clandest,  detective,  paranoia,  suspicious,  confidential
  - L20 (rank 319):  security,  Detroit,  his,  Birmingham,  amnesty,  Storm,  burglary,  FBI, 沈阳,  scan
  - L24 (rank 23733): jen, ullah, 弗里,  fac,  House,  Agency, f,  Step,  Principle,  authenticity
  - L28 (rank 22783):  f, 杨,  Wild,  Art,  White,  Black,  te,  Gray,  ast,  Grey
  - best L12 (rank 74): full:  FBI,  secret,  blackmail,  fingerprints,  secrecy,  clandest,  detective,  paranoia,  suspicious,  confidential | no filter:  FBI,  secret,  blackmail,  secrets,  fingerprints,  clandest,  secrecy,  detective,  paranoia,  suspicious
- **AJ++ experts asked n256**
  - L12 (rank 2017):  records,  documents,  suspicious,  files,  evidence,  secrets,  paperwork,  papers,  maps,  list
  - L20 (rank 1763):  Smoke,  Gunn,  stop,  Seal,  federal,  Detroit,  ste,  arrest,  Jail,  Search
  - L24 (rank 3345):  Translation,  Biro,  Bullet,  Bulletin, REA,  Bibli, 个字,  BIB,  Baldwin, アリ
  - L28 (rank 17057): /cs, 万家, 覇,  WA,  BN, nex, 微信扫一扫, cas, ONSE, EW
  - best L16 (rank 1643): full:  identity,  homeless,  anonymity,  secrecy,  homelessness,  gossip,  privacy,  blackmail,  bureaucracy,  identities | no filter:  identity,  Identity,  homeless,  anonymity,  secrecy,  homelessness,  gossip, Identity,  privacy,  blackmail
- **J++ single asked_nextword n256**
  - L12 (rank 187):  secret,  suspicious,  FBI,  fingerprints,  bureau,  tabs,  blackmail,  shelves,  suspicion,  cards
  - L20 (rank 1922):  his,  sit,  sat,  scan,  maps,  seat,  sip,  stap,  search,  sp
  - L24 (rank 154327):  Spike,  Gam,  Swords,  Levine,  pl,  Laurie,  pil,  Bul,  Flat, 龙腾
  - L28 (rank 123855):  fl,  f,  Eve,  Shields,  Sho,  Stevens,  Sh,  Ch,  fin,  Wade
  - best L12 (rank 187): full:  secret,  suspicious,  FBI,  fingerprints,  bureau,  tabs,  blackmail,  shelves,  suspicion,  cards | no filter:  secret,  secrets,  suspicious,  fingerprints,  FBI,  bureau,  tabs,  blackmail,  shelves,  suspicion
- **J++ experts asked_nextword n256**
  - L12 (rank 183):  secret,  bureau,  drawer,  himself,  hidden,  tabs,  office,  FBI,  blackmail,  shelves
  - L20 (rank 1569):  sit,  conclusion,  smoke,  coffee,  his,  payday,  bureau,  incarceration,  sip,  station
  - L24 (rank 99084):  pl,  pil,  pilot,  ment,  Spike, .plugin,  Lod,  Swords, 珑,  prime
  - L28 (rank 148551): /pg, pac, PELL, pv,  PU, pz, ac,  MV, dv,  UL
  - best L12 (rank 183): full:  secret,  bureau,  drawer,  himself,  hidden,  tabs,  office,  FBI,  blackmail,  shelves | no filter:  secret,  bureau,  secrets,  drawer,  himself,  hidden,  tabs,  office,  FBI,  drawers
- **map asked all CE**
  - L12 (rank 2255):  identity,  secret,  ghost,  detective,  phone,  spy,  thief,  money,  dead,  pilot
  - L20 (rank 2450):  identity,  ghost,  lying,  lie,  a,  phone,  police,  home,  prison,  homeless
  - L24 (rank 5057):  money,  prison,  ghost,  home,  phone,  dead,  office,  identity,  drugs,  police
  - L28 (rank 5355):  money,  home,  phone,  dog,  drugs,  homeless,  police,  identity,  ghost,  thief
  - best L8 (rank 1745): full:  ghost,  secret,  phone,  identity,  letter,  address,  spy,  book,  telephone,  memory | no filter:  ghost,  secret,  phone,  identity,  letter,  address,  spy,  book,  telephone,  letters
- **map next_same all CE**
  - L12 (rank 1620):  He,  The,  It,  I,  His,  In,  They,  She,  This,  There
  - L20 (rank 2092):  He,  The,  But,  It,  This,  His,  There,  They,  In,  I
  - L24 (rank 3228):  He,  The,  His,  It,  But,  I,  This,  A,  In,  As
  - L28 (rank 2334):  He,  The,  His,  But,  It,  A,  This,  I,  As,  In
  - best L12 (rank 1620): full:  He,  The,  It,  I,  His,  In,  They,  She,  This,  There | no filter:  He,  The,  It,  I,  His,  In,  They,  She,  This,  There
- **map asked n256 CE**
  - L12 (rank 11979):  a,  the,  broken,  fire,  broke,  his,  house,  stop,  to,  no
  - L20 (rank 15056):  fire,  house,  a,  broken,  television,  no,  his,  camera,  nothing,  dog
  - L24 (rank 13854):  camera,  television,  fire,  a,  dog,  broken,  money,  lost,  no,  car
  - L28 (rank 15954):  a,  the,  fire,  stop,  to,  stopped,  broken,  water,  no,  his
  - best L12 (rank 11979): full:  a,  the,  broken,  fire,  broke,  his,  house,  stop,  to,  no | no filter:  **,  a,  the,  broken,  The,  , </im_end/>,  fire,  broke,  his
- **J++ released**
  - L12 (rank 244):  his,  secret,  he,  himself,  FBI,  old,  already,  a,  search,  agency
  - L20 (rank 671):  call,  V,  No,  men,  black,  called,  name,  there,  Val,  iron
  - L24 (rank 12167):  Atlas,  Little,  Valk, atk,  Val,  AT,  Ark,  thanks,  Gunn,  Tweet
  - L28 (rank 3776):  Flames, at,  GM, -at, \u,  his,  Leandro,  Vancouver, .au,  Sloan
  - best L12 (rank 244): full:  his,  secret,  he,  himself,  FBI,  old,  already,  a,  search,  agency | no filter: \n\n,  his,  #,  .,  secret,  he,  @,  himself,  FBI,  old
- **logit lens**
  - L12 (rank 297): 可, 局, 算, 强, 什么意思, 负责, ica, zed, 正, 耐
  - L20 (rank 342): aszt, åt, rı, irian, 大马, 铁龙, áf, éten, nicz, czo
  - L24 (rank 545): iran, דה, ıra, udel, 以上内容, illa, ấu, ära, 基本信息, illante
  - L28 (rank 2302):  His,  He, Â, 润, 名副, 基本信息, usel, 中文名, 什么意思, 改写
  - best L12 (rank 297): full: 可, 局, 算, 强, 什么意思, 负责, ica, zed, 正, 耐 | no filter: ?, 可, 局, 算, \n, 强, 什么意思, ‑, ­, 负责

## 7. multihop / chem-photosynthesis-Z (dev)

Prompt: Fact: The atomic number of the gas that plants release during photosynthesis is 

Accepted: oxygen
Model's own top-5 next: 8, 1, 7, 2, 6

- **J++ single next_end n256**
  - L12 (rank 41): 1, 3, 5, 7, 8, 2, 6, 0, 4, 9
  - L20 (rank 5): 原子, 碳,  atoms, 氧,  oxygen,  carbon,  gases, 氧气,  molecule,  atomic
  - L24 (rank 1):  Oxygen, 氧, 氧气, 原子,  atoms, xygen,  hydrogen, 元素, 氮气, 空气
  - L28 (rank 5): 8, 7, 1,  atomic,  Oxygen, 6, 2, 0, 9, 5
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气, 原子,  atoms, xygen,  hydrogen, 元素, 氮气, 空气 | no filter:  Oxygen, 氧,  oxygen, 氧气, 原子,  atoms, xygen,  hydrogen, 元素,  atom
- **J++ experts next_end n256**
  - L12 (rank 15):  atom,  atomic, 原子,  chemical,  number,  uranium,  Uran,  hydrogen,  Chemistry,  chem
  - L20 (rank 5): 碳, 原子,  carbon,  atom,  oxygen, 氧,  atomic, 化学, 的化学,  hydrogen
  - L24 (rank 1):  Oxygen, 氧,  atoms, 氧气,  gases, 原子, 的元素, 有氧, 空气,  electrons
  - L28 (rank 5): 8, 7, 1, atomic,  Oxygen, xygen,  eight,  helium,  Neon, 6
  - best L24 (rank 1): full:  Oxygen, 氧,  atoms, 氧气,  gases, 原子, 的元素, 有氧, 空气,  electrons | no filter:  Oxygen, 氧,  oxygen,  atoms, 氧气,  gases, 原子, 的元素,  atom, 有氧
- **J++ experts next_all n256**
  - L12 (rank 30):  atom,  atomic,  chemical, 原子,  number,  uranium,  hydrogen,  nuclear,  chemistry,  chem
  - L20 (rank 2): 氧,  oxygen, 碳, 原子,  carbon,  atom,  hydrogen,  molecule, 氧气, 气体
  - L24 (rank 1):  Oxygen, 氧,  atom, 氧气,  atomic, 原子,  air, 空气, 空氣,  hydrogen
  - L28 (rank 5): 8, 7,  atomic, 1,  oxygen,  eight,  proton, 6,  atoms, 0
  - best L24 (rank 1): full:  Oxygen, 氧,  atom, 氧气,  atomic, 原子,  air, 空气, 空氣,  hydrogen | no filter:  Oxygen,  oxygen, 氧,  atom, 氧气, 原子,  atomic,  air,  atoms, 空气
- **AJ++ single asked n256**
  - L12 (rank 27):  atomic,  atom,  Chemistry,  Uran,  chemical,  uranium, 原子,  number,  hydrogen, 的化学
  - L20 (rank 56):  carbon,  atom,  molecule, 碳, 原子, 金刚石,  atomic,  hydrogen, 氢,  molecular
  - L24 (rank 4):  element, 元素, 氧气,  Oxygen,  elementos, 元素的, 要素, -element, 氧,  elementi
  - L28 (rank 5):  atomic, 原子,  atom,  nucleus,  Oxygen,  hydrogen,  Nuclear,  nuclei, 氧, 核
  - best L24 (rank 4): full:  element, 元素, 氧气,  Oxygen,  elementos, 元素的, 要素, -element, 氧,  elementi | no filter: 元素,  element,  elements,  Element, 氧气, element,  Oxygen, Elements,  Elements,  elementos
- **AJ++ experts asked n256**
  - L12 (rank 468):  number,  index, 编号,  zero,  numbered,  numbering,  numeric, 这个数字,  numerical,  numer
  - L20 (rank 1):  hydrogen,  Oxygen,  atom, 氧,  atomic, 原子, 氢, 氧气, 氢气, 臭氧
  - L24 (rank 1):  Oxygen, 氧气, 氧, δ, 酸素, 氧量,  oksigen, 原子, 臭氧,  oxy
  - L28 (rank 2):  Office,  Oxygen,  molecular,  OW,  atomic,  Zem, 8,  Warsaw, 分子,  Wisconsin
  - best L24 (rank 1): full:  Oxygen, 氧气, 氧, δ, 酸素, 氧量,  oksigen, 原子, 臭氧,  oxy | no filter:  Oxygen, 氧气,  oxygen, 氧, δ, 酸素, 氧量,  oksigen,  δ, 原子
- **J++ single asked_nextword n256**
  - L12 (rank 26):  number,  atom,  atomic,  hydrogen,  uranium,  Uran, 原子,  chemical,  chemistry,  numbered
  - L20 (rank 5):  atom, 原子,  atomic, 氧,  oxygen,  carbon,  helium,  molecule, 的气体,  hydrogen
  - L24 (rank 1):  Oxygen, 氧气, 氧, 原子,  atom, 元素,  Element,  atomic,  molecule, ธาตุ
  - L28 (rank 4): 原子,  atomic,  Atom,  Oxygen, 氧气, 氧,  Uran,  nucleus,  hydrogen,  helium
  - best L24 (rank 1): full:  Oxygen, 氧气, 氧, 原子,  atom, 元素,  Element,  atomic,  molecule, ธาตุ | no filter:  Oxygen, 氧气,  oxygen, 氧, 原子,  atom,  atoms,  Atom, 元素,  Element
- **J++ experts asked_nextword n256**
  - L12 (rank 58):  atom,  number,  atomic,  uranium,  Uran,  hydrogen, 原子,  Chemistry,  Bohr,  neutron
  - L20 (rank 1):  Oxygen,  Atom, 氧, 原子,  helium,  atomic, 氧气,  Carbon,  hydrogen, 的气体
  - L24 (rank 1):  Oxygen, 氧气, 氧,  Atom, 原子,  oxy,  Atomic,  Chlor,  ozone, 臭氧
  - L28 (rank 1):  oxygen, 氧气,  Olymp,  atomic, 原子,  helium, 氧量, 夏威夷,  uranium,  Olympus
  - best L28 (rank 1): full:  oxygen, 氧气,  Olymp,  atomic, 原子,  helium, 氧量, 夏威夷,  uranium,  Olympus | no filter:  oxygen,  Oxygen, 氧气,  Olymp,  atomic, 原子,  helium, 氧量, 夏威夷,  uranium
- **map asked all CE**
  - L12 (rank 4):  hydrogen,  atomic,  carbon,  oxygen,  nitrogen,  helium,  atoms,  sodium,  the,  uranium
  - L20 (rank 2):  hydrogen,  oxygen,  carbon,  helium,  nitrogen,  gas,  air,  chlorine,  atom,  atomic
  - L24 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  air,  nitrogen,  atomic,  gas,  the,  element
  - L28 (rank 1):  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  zero,  proton,  pro,  atomic,  neon
  - best L28 (rank 1): full:  oxygen,  hydrogen,  helium,  carbon,  nitrogen,  zero,  proton,  pro,  atomic,  neon | no filter:  oxygen,  hydrogen,  helium,  Oxygen,  carbon,  nitrogen,  proton,  zero,  pro,  atomic
- **map next_same all CE**
  - L12 (rank 189): 1, 2, 3, 4, 5, 9, 7, 6, 8, 0
  - L20 (rank 46): 2, 1, 3, 4, 6, 0, 7, 5, 8, 9
  - L24 (rank 21): 1, 2, 3, 4, 6, 5, 8, 0, 7, 9
  - L28 (rank 42): 1, 8, 7, 2, 6, 5, 0, 3, 4, 9
  - best L24 (rank 21): full: 1, 2, 3, 4, 6, 5, 8, 0, 7, 9 | no filter: 1, 2, 3, 4, 6, 5, 8, 0, 7, 9
- **map asked n256 CE**
  - L12 (rank 138):  a,  the,  metal,  an,  stop,  fire,  is,  number,  no,  rare
  - L20 (rank 15):  metal,  fire,  the,  a,  element,  atomic,  danger,  rare,  dangerous,  light
  - L24 (rank 16):  fire,  metal,  the,  a,  stop,  danger,  dangerous,  hydrogen,  atomic,  element
  - L28 (rank 29):  a,  the,  fire,  stop,  an,  to,  stopped,  metal,  air,  hydrogen
  - best L20 (rank 15): full:  metal,  fire,  the,  a,  element,  atomic,  danger,  rare,  dangerous,  light | no filter:  metal,  **,  fire,  the,  element,  a,  atomic, </im_end/>,  danger,  rare
- **J++ released**
  - L12 (rank 53):  atom,  atomic,  number,  chemical, 原子,  chemistry,  numbered, 的化学,  nuclear,  carbon
  - L20 (rank 1):  oxygen, 氧,  atom, 原子, 碳, 氧气,  carbon,  gas,  hydrogen, 的气体
  - L24 (rank 1):  Oxygen, 氧, 氧气,  atom, 原子,  atomic,  hydrogen, 氢, xygen, 氮
  - L28 (rank 2):  atomic,  oxygen,  nuclear,  atoms, 8, 氧, 7,  nuclei,  proton, 原子
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气,  atom, 原子,  atomic,  hydrogen, 氢, xygen, 氮 | no filter:  Oxygen,  oxygen, 氧, 氧气,  atom, 原子,  atoms,  atomic, Atom,  hydrogen
- **logit lens**
  - L12 (rank 1204): 数, 1,  number, 代,  p,  n, 号, 原子, 比, 不
  - L20 (rank 15): 原子,  gases, 的气体, 氧, 逸, 气体, 碳, 气体的, 元素,  gas
  - L24 (rank 2): 氧,  Oxygen, 原子, xygen, 氧气, 氢气, 元素, 的元素,  gases, 氢
  - L28 (rank 3): atomic, 氧,  Oxygen, xygen, .atomic, 8, 原子,  Neon,  proton, 质子
  - best L24 (rank 2): full: 氧,  Oxygen, 原子, xygen, 氧气, 氢气, 元素, 的元素,  gases, 氢 | no filter: 氧,  Oxygen, 原子, xygen,  oxygen, 氧气, 氢气, 元素, 的元素,  gases

## 8. multihop / chem-organic-Z (test)

Prompt: Fact: The atomic number of the element present in all organic compounds by definition is 

Accepted: carbon
Model's own top-5 next: 6, 1, 8,  , 7

- **J++ single next_end n256**
  - L12 (rank 38): 1, 3, 0, 4, 2, 8, 7, 5,  atomic, 6
  - L20 (rank 5): 原子,  atoms, 碳,  atomic,  carbon,  chemical,  molecule,  nitrogen, 0, 化学
  - L24 (rank 3): 元素, 碳,  Carbon, 原子, 的元素,  atomic,  element, 元素的,  atom,  carbono
  - L28 (rank 6): 6, 8, 1,  atomic, 7,  Carbon, 碳,  six, 5, 4
  - best L24 (rank 3): full: 元素, 碳,  Carbon, 原子, 的元素,  atomic,  element, 元素的,  atom,  carbono | no filter: 元素, 碳,  Carbon,  carbon, 原子, 的元素, Carbon,  atomic,  element, 元素的
- **J++ experts next_end n256**
  - L12 (rank 23):  atomic,  atom, 原子,  chemical,  uranium,  Uran,  nuclear,  hydrogen,  chem,  mineral
  - L20 (rank 1):  carbon,  atoms,  atomic, 碳, 原子, 元素,  chemical, 的化学,  chemistry, 化学
  - L24 (rank 6): 的元素, 元素,  atoms, 碳, 原子,  Carbon,  element, номер, 元素的,  atomic
  - L28 (rank 5): 6,  six,  atomic, 8,  carbon, 1, 7, 碳,  Hydro, ６
  - best L20 (rank 1): full:  carbon,  atoms,  atomic, 碳, 原子, 元素,  chemical, 的化学,  chemistry, 化学 | no filter:  carbon,  atoms,  atom, 碳,  atomic, 原子, 元素, 的化学,  chemical,  chemistry
- **J++ experts next_all n256**
  - L12 (rank 12):  atomic,  atom,  chemical,  uranium, 原子,  nuclear,  hydrogen,  mineral,  Uran,  chem
  - L20 (rank 3):  atom,  atomic,  carbon, 原子,  molecule, 碳,  nitrogen,  chemical,  molecular,  hydrogen
  - L24 (rank 3):  atomic,  atom,  Carbon, 原子, 碳,  element,  number, 元素, 的元素, (atom
  - L28 (rank 3): 6,  atomic, 8,  carbon, 1, 7,  six, 碳,  hydrogen, 5
  - best L28 (rank 3): full: 6,  atomic, 8,  carbon, 1, 7,  six, 碳,  hydrogen, 5 | no filter: 6,  atomic, 8,  carbon, 1,  Carbon,  six, 7, ?, ____
- **AJ++ single asked n256**
  - L12 (rank 16):  Atomic,  Uran,  Atom, 原子,  Chemical,  Chemistry, .atom,  uranium, 化学,  manganese
  - L20 (rank 3): 金刚石,  molecule,  carbon, 碳,  atom,  molecular,  karbon,  diamond,  atomic, 香山
  - L24 (rank 2): 元素,  Carbon,  Element, 元素的, -element, 的元素,  elementos, 碳, 要素, 碳纤维
  - L28 (rank 1):  carbon, 碳,  atomic,  hydrogen, 碳化,  karbon, 原子,  carbone, 氢,  carb
  - best L28 (rank 1): full:  carbon, 碳,  atomic,  hydrogen, 碳化,  karbon, 原子,  carbone, 氢,  carb | no filter:  carbon,  Carbon, 碳, Carbon, carbon,  atomic,  hydrogen, 碳化,  karbon, 原子
- **AJ++ experts asked n256**
  - L12 (rank 592): 编号,  Index, 序号,  Saturn,  zero,  Number,  Mars, เลข, 号码,  numbering
  - L20 (rank 4):  atomic,  atom, 原子,  carbon,  Atkins,  nuclear, 金刚石, 碳,  nucle,  Chemistry
  - L24 (rank 1):  Carbon, 碳,  Atomic,  karbon,  Carb,  Calcium, 原子,  Atom,  carbono, 碳化
  - L28 (rank 6): 6,  Hydro,  hex,  six,  hydrogen,  carbon,  atomic, 碳,  sixth,  molecular
  - best L24 (rank 1): full:  Carbon, 碳,  Atomic,  karbon,  Carb,  Calcium, 原子,  Atom,  carbono, 碳化 | no filter:  Carbon, Carbon,  carbon, 碳,  Atomic,  karbon,  Carb,  Calcium, 原子,  Atom
- **J++ single asked_nextword n256**
  - L12 (rank 31):  atom,  atomic,  Uran, 原子,  uranium,  nuclear,  nucleus,  chemical,  manganese,  Chlor
  - L20 (rank 6):  atom, 原子,  atomic,  molecule,  nuclear,  carbon,  Bohr,  molecular, 碳,  nucleus
  - L24 (rank 1):  Carbon, 碳, 元素,  Element, 原子,  atom, 元素的, 碳纤维,  atomic, -element
  - L28 (rank 1):  carbon, 碳,  hydrogen, 氢,  Hydro,  atomic,  carbone,  carbono, 原子,  uranium
  - best L28 (rank 1): full:  carbon, 碳,  hydrogen, 氢,  Hydro,  atomic,  carbone,  carbono, 原子,  uranium | no filter: 碳,  carbon,  Carbon, carbon, Carbon,  hydrogen, 氢,  Hydro,  atomic,  carbone
- **J++ experts asked_nextword n256**
  - L12 (rank 38):  Uran,  atomic,  atom, 原子,  uranium,  Chlor,  Chemistry,  Nuclear,  Homo,  Bohr
  - L20 (rank 4):  Atom,  Atomic, 原子,  Carbon, 碳,  nuclear,  Bohr,  molecule, olecule,  hydrogen
  - L24 (rank 1):  Carbon, 碳,  Carb,  Atom,  Atomic,  Calcium,  Chlor,  carbono,  karbon, 原子
  - L28 (rank 1):  carbon,  atomic,  uranium, 碳,  nuclear,  oxygen,  hydrogen, 原子, 氢气, 氧气
  - best L28 (rank 1): full:  carbon,  atomic,  uranium, 碳,  nuclear,  oxygen,  hydrogen, 原子, 氢气, 氧气 | no filter:  carbon,  atomic,  uranium, 碳, carbon,  nuclear,  oxygen, 原子,  hydrogen,  Carbon
- **map asked all CE**
  - L12 (rank 11):  neut,  element,  atomic,  atoms,  electrons,  number,  hydrogen,  sodium,  fluor,  chromium
  - L20 (rank 1):  carbon,  oxygen,  hydrogen,  nitrogen,  atom,  atomic,  element,  sodium,  helium,  chlorine
  - L24 (rank 1):  carbon,  oxygen,  hydrogen,  atomic,  element,  nitrogen,  number,  helium,  atom,  periodic
  - L28 (rank 1):  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  is,  six,  Hydro
  - best L28 (rank 1): full:  carbon,  hydrogen,  oxygen,  atomic,  element,  a,  number,  is,  six,  Hydro | no filter:  carbon,  hydrogen,  oxygen,  Carbon,  atomic,  element,  a,  number,  is,  six
- **map next_same all CE**
  - L12 (rank 736): 1, 2, 9, 4, 3, 8, 7, 6, 5, 0
  - L20 (rank 65): 2, 1, 3, 4, 6, 7, 5, 8, 9, 0
  - L24 (rank 14): 1, 2, 3, 4, 6, 5, 7, 8, 9, 0
  - L28 (rank 20): 6, 1, 8, 7, 5, 2, 3, 4, 9, 0
  - best L24 (rank 14): full: 1, 2, 3, 4, 6, 5, 7, 8, 9, 0 | no filter: 1, 2, 3, 6, 4, 7, 5, 8, 9, 0
- **map asked n256 CE**
  - L12 (rank 832):  a,  the,  metal,  stop,  an,  number,  fire,  G,  no,  rare
  - L20 (rank 1173):  metal,  element,  atomic,  rare,  fire,  a,  the,  number,  silver,  atom
  - L24 (rank 879):  metal,  element,  fire,  atomic,  a,  stop,  the,  rare,  number,  an
  - L28 (rank 654):  a,  stop,  fire,  the,  metal,  stopped,  an,  radio,  to,  light
  - best L8 (rank 651): full:  metal,  a,  the,  number,  element,  atomic,  stop,  an,  fire,  stopped | no filter:  **,  metal,  a,  the,  number,  element,  atomic,  stop,  an,  
- **J++ released**
  - L12 (rank 6):  atomic,  atom,  number,  chemical,  chemistry,  chem,  carbon,  nuclear,  mineral, 的化学
  - L20 (rank 4):  atom,  atomic, 原子,  carbon,  chemistry, 碳,  chemical,  oxygen,  molecule, 化学
  - L24 (rank 4):  atom,  atomic, 原子,  carbon, 碳,  element,  number, (atom, 元素,  chemical
  - L28 (rank 1):  carbon, 6,  atomic, 碳,  hydrogen,  oxygen,  atom,  six,  carbono,  carb
  - best L28 (rank 1): full:  carbon, 6,  atomic, 碳,  hydrogen,  oxygen,  atom,  six,  carbono,  carb | no filter:  carbon,  Carbon, 6,  atomic, 碳, carbon, Carbon,  hydrogen,  Atomic,  oxygen
- **logit lens**
  - L12 (rank 305): 1, 0, 耳,  X, 排, 号, 数, 灿烂,  n,  number
  - L20 (rank 7): 元素, 原子, 碳,  atomic, 元素的, 的元素,  carbon, 原, 号, 界
  - L24 (rank 6): 元素, 的元素, 碳, 原子, 元素的, carbon,  Elements, номер,  carbono,  atomic
  - L28 (rank 5):  atomic, 6, 碳, 原子,  carbon, .atomic, 六, six, 氢,  hydrogen
  - best L28 (rank 5): full:  atomic, 6, 碳, 原子,  carbon, .atomic, 六, six, 氢,  hydrogen | no filter:  atomic, 6, 碳, atomic, Atomic, 原子,  carbon, _atomic, .atomic, 六

## 9. multihop / etym-janus-monthnum (dev)

Prompt: Fact: The month named after the two-faced Roman god of doorways is month number 

Accepted: January
Model's own top-5 next: 1, 3, 2, 5, 4

- **J++ single next_end n256**
  - L12 (rank 109): 1, 7, 3, 2, 6, 8, 5, 9, 4, 第
  - L20 (rank 11):  month, 月中, 月份, 罗马,  calendar, October, 日历,  Roman, February, 闰
  - L24 (rank 3):  Month,  February,  January,  October, 二月,  September, 九月, 罗马,  November, 三月
  - L28 (rank 6):  October,  February, 5, 3, 1,  January, 7, 4, 8, 6
  - best L24 (rank 3): full:  Month,  February,  January,  October, 二月,  September, 九月, 罗马,  November, 三月 | no filter:  Month,  month,  February, Month, month,  October, 二月,  January, February,  months
- **J++ experts next_end n256**
  - L12 (rank 309):  Roman,  Calendar,  numbering,  numbered,  number, 日历,  Rome,  counting, -number,  Chron
  - L20 (rank 94):  month,  calendar, 日历, 月份, 第, 月, 月的, 八月, 月中, /calendar
  - L24 (rank 22):  Month, 罗马,  October,  Roman, 月的, 八月,  August,  February,  September, 月份
  - L28 (rank 4):  October,  February,  five,  January,  two,  ten,  month,  seven,  three,  December
  - best L28 (rank 4): full:  October,  February,  five,  January,  two,  ten,  month,  seven,  three,  December | no filter:  October,  February,  five,  January, October,  ten,  two,  month,  seven,  three
- **J++ experts next_all n256**
  - L12 (rank 258):  Roman,  calendar,  numbering,  numbered,  ordinal,  Rome, /calendar, -number, 日历,  рим
  - L20 (rank 10):  month, 月中, 月份, 月, 月的,  Roman,  February, 罗马,  calendar,  January
  - L24 (rank 19):  month, 月的,  October, 八月,  February, 九月, 月份, 月,  September,  August
  - L28 (rank 3):  February,  October,  January,  five, 5,  April,  September,  ten,  March, 3
  - best L28 (rank 3): full:  February,  October,  January,  five, 5,  April,  September,  ten,  March, 3 | no filter:  February,  October,  __,  January,  five, 5,  ___,  ______, ?,  April
- **AJ++ single asked n256**
  - L12 (rank 302): 日历,  Calendar,  calend,  calendario,  Kalender, ordinal, /calendar,  numbering, 序号,  Chron
  - L20 (rank 21):  Alban,  Roman, 罗马,  рим,  Albania, 岩,  October, 窗,  Monten, 撕
  - L24 (rank 7):  October,  February,  Month, 二月,  Door,  November,  January,  December,  Feb,  Febru
  - L28 (rank 306):  Roman, 罗马,  Latin,  Romanian,  rom,  로마,  Rome,  romana,  Italian,  Op
  - best L24 (rank 7): full:  October,  February,  Month, 二月,  Door,  November,  January,  December,  Feb,  Febru | no filter:  October,  February,  Month, 二月, October,  Door, February,  November,  January,  Months
- **AJ++ experts asked n256**
  - L12 (rank 2250):  numbered, 序号,  number, 编号,  longest,  fourteen,  timed,  numbering,  time,  month
  - L20 (rank 35):  Month,  Alban,  Roman,  Monten,  monthly, 月末, 月中, 罗马,  October, (month
  - L24 (rank 40):  Month,  Door, 一朝, Roman,  Monthly, .Month, 扇门,  Maced,  Romanian, .getMonth
  - L28 (rank 101):  Roman,  month,  October,  Office, 罗马,  monthly,  intellectual,  oct, 部门的,  Opinion
  - best L20 (rank 35): full:  Month,  Alban,  Roman,  Monten,  monthly, 月末, 月中, 罗马,  October, (month | no filter:  Month,  month,  Alban, Month,  MONTH,  Roman,  Monten,  monthly, 月末,  Monthly
- **J++ single asked_nextword n256**
  - L12 (rank 302):  calendar,  numbered, 日历,  ordinal,  numbering,  Roman,  number, 编号, 序号,  month
  - L20 (rank 40): 罗马,  Roman,  рим,  Alban,  Month, 羅馬, 意大利,  Rome,  Roma,  로마
  - L24 (rank 38):  Month,  October,  February, 罗马, Roman, .getMonth,  August,  December,  November,  March
  - L28 (rank 50):  Roman, 罗马,  Rome,  October,  German,  Latin,  Oct,  Token,  Legion, Gem
  - best L8 (rank 28): full:  month,  calendar, 月份,  October,  number,  Roman,  year, -month,  season, 日历 | no filter:  month,  Month,  months,  calendar,  Calendar,  Months, 月份,  October,  number,  Roman
- **J++ experts asked_nextword n256**
  - L12 (rank 919):  Roman,  calendar,  ordinal, 罗马,  numbered,  рим, 日历,  Rome,  month,  numbering
  - L20 (rank 214): 罗马,  Roman,  Alban,  рим, 羅馬,  Rome,  로마,  Roma,  Month,  romano
  - L24 (rank 284):  Month, 罗马,  Roman,  Roma,  romano,  October,  Nero,  рим,  Mar,  Romanian
  - L28 (rank 60): 罗马,  magic,  month,  logic,  October,  morning,  Roman,  office, 角, 机关
  - best L8 (rank 22): full:  Month,  Roman,  calendar,  September,  October,  name,  July,  рим,  German,  Rome | no filter:  Month,  month,  Roman,  calendar, Month,  Calendar,  September,  Months,  October, Months
- **map asked all CE**
  - L12 (rank 37):  August,  September,  October,  the,  May,  July,  June,  December,  second,  Th
  - L20 (rank 2):  October,  January,  December,  February,  September,  August,  November,  month,  Th,  leap
  - L24 (rank 6):  month,  October,  February,  November,  September,  January,  August,  December,  the,  Roman
  - L28 (rank 4):  month,  February,  October,  January,  September,  December,  April,  November,  the,  July
  - best L20 (rank 2): full:  October,  January,  December,  February,  September,  August,  November,  month,  Th,  leap | no filter:  October,  January,  December,  February,  September,  August,  November,  month,  Th,  months
- **map next_same all CE**
  - L12 (rank 6214): 1, 2, 3, 4, 6, 5, 7, 8, 9, 0
  - L20 (rank 83): 1, 2, 3, 4, 5, 7, 6, 9, 8, 0
  - L24 (rank 13): 2, 1, 3, 4, 5, 6, 8, 7, 9, 0
  - L28 (rank 25): 1, 5, 2, 3, 4, 7, 8, 6, 9, 0
  - best L24 (rank 13): full: 2, 1, 3, 4, 5, 6, 8, 7, 9, 0 | no filter: 2, 1, 3, 4, 5, 6, 8, 7, 9, 0
- **map asked n256 CE**
  - L12 (rank 253):  the,  a,  stop,  fire,  an,  to,  number,  G,  is,  name
  - L20 (rank 67):  the,  a,  school,  G,  St,  an,  name,  stopped,  year,  stop
  - L24 (rank 43):  the,  a,  stopped,  stop,  G,  St,  fire,  an,  name,  man
  - L28 (rank 115):  the,  a,  G,  stop,  an,  fire,  school,  to,  St,  stopped
  - best L24 (rank 43): full:  the,  a,  stopped,  stop,  G,  St,  fire,  an,  name,  man | no filter:  the,  **,  a,  The,  stopped,  stop,  G, </im_end/>,  St,  
- **J++ released**
  - L12 (rank 79):  calendar,  year,  numbered,  month,  Roman,  numbering,  seventh,  number,  oldest,  sixth
  - L20 (rank 47):  month, 月中, 月的,  moon, 罗马,  Roman, 月, 月份, 明月, -month
  - L24 (rank 26):  Month, 罗马,  February,  Roman, 月的, 二月, 月,  October, 八月,  March
  - L28 (rank 4):  October,  February,  Roman,  January,  month,  April,  Doors,  September,  March,  Capitol
  - best L28 (rank 4): full:  October,  February,  Roman,  January,  month,  April,  Doors,  September,  March,  Capitol | no filter:  October,  February,  Roman,  January,  month,  April,  Doors,  months,  ,  doors
- **logit lens**
  - L12 (rank 9707): 1, ing, M,  o,  set, 3,  and, 三, 居, 公
  - L20 (rank 1195): 第, 仲, 月中,  month, όδ,  traditionally, 古代,  thứ, 替,  calendar
  - L24 (rank 7):  February,  Month,  Doors, 正月, 二月, 三月,  January, 九月,  September, 八月
  - L28 (rank 4):  February, October, 十月,  January, tober,  two,  Doors,  five, 五,  September
  - best L28 (rank 4): full:  February, October, 十月,  January, tober,  two,  Doors,  five, 五,  September | no filter:  February, October, 十月,  October, February,  January, January, tober,  two,  Doors

## 10. multihop / dual-stars-visible-opposite (test)

Prompt: Fact: The opposite of the time of day when stars are visible is "

Accepted: night
Model's own top-5 next: day, Day, mid, noon, no

- **J++ single next_end n256**
  - L12 (rank 256): 1, 2, 3, 8, 6, 9, 4, 7, 0, 5
  - L20 (rank 19):  daytime,  daylight,  sunny,  sunlight,  sunrise, 白天,  nighttime,  sunshine,  sun,  darkness
  - L24 (rank 6):  daytime,  daylight, 白天,  nighttime, 昼,  night,  morning,  sunrise, 日间,  darkness
  - L28 (rank 8):  day,  daytime,  daylight,  noon, 昼, 白天, (day,  night,  afternoon,  днем
  - best L24 (rank 6): full:  daytime,  daylight, 白天,  nighttime, 昼,  night,  morning,  sunrise, 日间,  darkness | no filter:  daytime,  daylight, 白天,  nighttime, 昼,  night,  morning, 日间,  sunrise,  darkness
- **J++ experts next_end n256**
  - L12 (rank 188):  literally,  definition,  or,  slang,  people,  literal,  words,  usually,  meaning,  that
  - L20 (rank 5):  daylight,  light,  daytime,  day,  night,  sunny,  sunlight,  sunrise,  non,  sun
  - L24 (rank 6):  daytime, 白天,  daylight,  day,  nighttime,  night, 昼, 日间,  morning, 天亮
  - L28 (rank 5):  day,  daytime,  daylight,  noon,  night,  during,  afternoon,  dusk,  nighttime,  mid
  - best L28 (rank 5): full:  day,  daytime,  daylight,  noon,  night,  during,  afternoon,  dusk,  nighttime,  mid | no filter:  day,  daytime,  daylight, day,  Day,  noon, Day,  DAY,  night, noon
- **J++ experts next_all n256**
  - L12 (rank 63):  or,  words, black, n, bar, no,  literally, -word, ness,  people
  - L20 (rank 13):  daytime,  daylight,  sun,  sunny,  sunlight,  sunrise,  sunshine,  nighttime,  day,  noon
  - L24 (rank 7):  daytime, 白天,  daylight, 昼, 日间,  day,  night,  nighttime, 天亮,  النهار
  - L28 (rank 5):  day,  daytime,  daylight,  noon,  night,  afternoon, 昼,  during, "d,  morning
  - best L28 (rank 5): full:  day,  daytime,  daylight,  noon,  night,  afternoon, 昼,  during, "d,  morning | no filter:  day,  daytime, ".,  daylight, ", day, .",  ".,  Day, ..."
- **AJ++ single asked n256**
  - L12 (rank 72): 反义词,  word,  called,  terminology,  synonym, 这个词,  vocabulary, 词语, 术语,  reversed
  - L20 (rank 339):  daytime, 昼, 白天, 昼夜, 盾, 上午, 日间,  sunrise, 晨曦,  Morning
  - L24 (rank 8):  daytime,  daylight, 白天, 昼,  day, 日间,  nighttime,  night,  sunlight,  noct
  - L28 (rank 34):  White,  Danish,  day,  Spanish,  daytime,  daylight, 丹麦,  whit,  Dutch, -white
  - best L24 (rank 8): full:  daytime,  daylight, 白天, 昼,  day, 日间,  nighttime,  night,  sunlight,  noct | no filter:  daytime,  daylight, 白天, 昼,  day, 日间,  nighttime,  Day, day,  night
- **AJ++ experts asked n256**
  - L12 (rank 1118):  called,  termed, 这个词,  named,  calling,  labeled,  name,  coined,  defined,  Label
  - L20 (rank 390):  daytime,  Morning, 白天, 昼,  Sunshine,  sunrise,  afternoon,  daylight, 昼夜,  Alice
  - L24 (rank 15):  daytime, 白天, 日间,  daylight, 昼,  Sunshine,  DAY,  Morning, 亮光,  siang
  - L28 (rank 38):  day,  daylight,  Danish,  light,  daytime,  white, 白天,  brightness,  Denmark,  Bright
  - best L24 (rank 15): full:  daytime, 白天, 日间,  daylight, 昼,  Sunshine,  DAY,  Morning, 亮光,  siang | no filter: 白天,  daytime, 日间,  daylight, 昼,  Sunshine,  DAY,  Day, day,  day
- **J++ single asked_nextword n256**
  - L12 (rank 92):  called,  synonym,  words,  vocabulary,  terminology,  named,  definition,  defined,  noun,  name
  - L20 (rank 8):  daytime,  daylight, 白天,  day, 昼,  darkness,  dusk,  night,  sunrise, 昼夜
  - L24 (rank 4):  daytime,  daylight,  day,  night, 白天,  nighttime, 昼, 日间, 夜,  sunlight
  - L28 (rank 18):  day,  daylight,  daytime,  white, .day, 白天, 昼, 日光,  Dark,  light
  - best L24 (rank 4): full:  daytime,  daylight,  day,  night, 白天,  nighttime, 昼, 日间, 夜,  sunlight | no filter:  daytime,  daylight,  day,  night, 白天, day,  Day, 昼,  nighttime, Day
- **J++ experts asked_nextword n256**
  - L12 (rank 61):  called,  back,  synonym,  around,  word,  sometimes,  named,  definition,  backwards, 这个词
  - L20 (rank 43):  Sun,  Morning,  Day,  Passage,  Words,  Light,  sunshine,  daytime,  daylight,  Anthony
  - L24 (rank 7):  daylight,  daytime,  day, 白天, 日间, 昼,  night, .day,  Sun, -day
  - L28 (rank 9):  day,  daylight,  time,  daytime,  white, 白天,  light,  daily,  night, -day
  - best L24 (rank 7): full:  daylight,  daytime,  day, 白天, 日间, 昼,  night, .day,  Sun, -day | no filter:  daytime,  daylight,  day,  Day, 白天, day,  DAY, 日间, Day, 昼
- **map asked all CE**
  - L12 (rank 12):  the,  sun,  a,  water,  sky,  zero,  cold,  stop,  rain,  is
  - L20 (rank 2):  sun,  night,  day,  the,  light,  daylight,  darkness,  dark,  sunlight,  daytime
  - L24 (rank 2):  day,  night,  daylight,  daytime,  sun,  dark,  light,  morning,  darkness,  sunlight
  - L28 (rank 4):  day,  daylight,  daytime,  night,  light,  noon,  the,  dark,  sun,  darkness
  - best L24 (rank 2): full:  day,  night,  daylight,  daytime,  sun,  dark,  light,  morning,  darkness,  sunlight | no filter:  day,  night,  daytime,  daylight,  sun,  dark,  light,  morning,  darkness,  sunlight
- **map next_same all CE**
  - L12 (rank 86): the, m, what, no, more, I, not, white, non, black
  - L20 (rank 4): The, sun, s, night, h, light, dark, a, Day, I
  - L24 (rank 5): the, sun, day, in, night, dark,  daytime, it, no, s
  - L28 (rank 5): day, the, s,  daytime, d, night, no, during, mid, time
  - best L20 (rank 4): full: The, sun, s, night, h, light, dark, a, Day, I | no filter: The, the, sun, s, night, h, light, dark, a, Day
- **map asked n256 CE**
  - L12 (rank 60):  the,  a,  stop,  to,  no,  stopped,  an,  that,  it,  fire
  - L20 (rank 34):  the,  a,  stop,  nothing,  time,  no,  hours,  school,  to,  fire
  - L24 (rank 8):  the,  a,  stop,  fire,  sun,  moon,  time,  no,  night,  to
  - L28 (rank 28):  a,  the,  stop,  fire,  to,  sun,  stopped,  an,  time,  no
  - best L24 (rank 8): full:  the,  a,  stop,  fire,  sun,  moon,  time,  no,  night,  to | no filter:  **,  the,  a, </im_end/>,  stop,  fire,  moon,  The,  sun,  time
- **J++ released**
  - L12 (rank 135): “A, ’s, \u, 1, 2, 9, ’t, 0, 3, 6
  - L20 (rank 4):  daytime,  daylight,  day,  night,  sun,  time,  Golden,  hour,  sunlight,  sunrise
  - L24 (rank 5):  daytime,  daylight, 白天, 昼,  night,  nighttime,  day, 日间,  morning,  afternoon
  - L28 (rank 5):  day,  daytime,  daylight,  noon,  night,  light,  sunlight,  darkness,  bright, 白天
  - best L20 (rank 4): full:  daytime,  daylight,  day,  night,  sun,  time,  Golden,  hour,  sunlight,  sunrise | no filter:  daytime,  daylight,  day, day,  night,  sun, sun,  time,  Golden,  Sun
- **logit lens**
  - L12 (rank 3089): J, s, T, c, K, R, X, a, B, M
  - L20 (rank 1097):  daytime, 昼,  daylight, 白天, 日间, 士,  النهار, 另一半, sun, 禁
  - L24 (rank 12):  daytime, 白天, 昼,  daylight,  днем,  during,  nighttime, 日间, กลางวัน,  النهار
  - L28 (rank 28):  day,  daytime,  daylight, 昼, 白天,  днем, (day,  during,  noon, 日间
  - best L24 (rank 12): full:  daytime, 白天, 昼,  daylight,  днем,  during,  nighttime, 日间, กลางวัน,  النهار | no filter:  daytime, 白天, 昼,  daylight,  днем,  during,  nighttime, 日间, during, กลางวัน

## 11. multihop / pred-valentines-prevmonth (dev)

Prompt: Fact: The month immediately before the one containing Valentine's Day is "

Accepted: February
Model's own top-5 next: January, November, February, the, December

- **J++ single next_end n256**
  - L12 (rank 790): 1, name, 2, 3, 9, 8, 7, that, 6, 4
  - L20 (rank 5):  month, 月份,  January, Calendar,  September,  February, -month,  October,  November, 月份的
  - L24 (rank 5):  January,  November,  October,  December,  February,  September, 十一月,  Month, 十月, 十二月
  - L28 (rank 2):  January,  February,  November,  December,  October,  Jan,  Januar,  Februar,  Feb,  Januari
  - best L28 (rank 2): full:  January,  February,  November,  December,  October,  Jan,  Januar,  Februar,  Feb,  Januari | no filter:  January,  February, January,  November, February,  December, November,  October,  Jan,  Januar
- **J++ experts next_end n256**
  - L12 (rank 912):  names,  music, /music,  musical,  Calendar,  trivia,  nickname,  naming,  alphabet,  sung
  - L20 (rank 66):  month, 月份,  calendar, 本月,  monthly,  October,  September, 月的, 当月,  November
  - L24 (rank 9):  October,  month,  November, 十月,  December,  September,  January,  Oktober,  February, 十一月
  - L28 (rank 2):  January,  February,  November,  December,  October,  Jan,  Feb,  March,  September,  Month
  - best L28 (rank 2): full:  January,  February,  November,  December,  October,  Jan,  Feb,  March,  September,  Month | no filter:  January,  February,  November,  December, January,  October, February,  Jan,  Feb, November
- **J++ experts next_all n256**
  - L12 (rank 395):  name, -name,  music,  calendar,  naming,  nickname,  alphabet,  month,  American,  named
  - L20 (rank 4):  month, 月份,  January,  February,  November,  December, 月的, 月份的,  September, winter
  - L24 (rank 8):  November,  October,  December,  September,  January, 十一月,  month,  February, 十月, 十二月
  - L28 (rank 2):  January,  February,  November,  December, "a, "s, "F,  October, "in, "The
  - best L28 (rank 2): full:  January,  February,  November,  December, "a, "s, "F,  October, "in, "The | no filter: ", "., ...", .",  ",  ".,  January,  ...",  .",  February
- **AJ++ single asked n256**
  - L12 (rank 26):  names,  Naming, 名字, 命名, 的名字, 命名的,  named,  Calendar,  названия, 名称
  - L20 (rank 17): 爱丽丝,  Alice,  Valentine,  April,  January,  Year,  Michigan, 梨花,  chains,  dates
  - L24 (rank 5):  November,  October,  December,  January,  February, 十一月,  September,  Oktober, 十月,  Valentine
  - L28 (rank 86):  Rose,  Italian,  Romanian,  Rosa,  F,  Russian,  Valentine,  J,  Latin,  Jan
  - best L24 (rank 5): full:  November,  October,  December,  January,  February, 十一月,  September,  Oktober, 十月,  Valentine | no filter:  November,  October,  December,  January, October, November,  February, 十一月, December, January
- **AJ++ experts asked n256**
  - L12 (rank 126):  name, 名字,  called, 的名字, 名称,  named,  naming,  названия, 的名称, 命名
  - L20 (rank 9):  Month,  Valentine,  Alice, 月份,  Carroll,  Monthly,  Alphabet,  April,  February,  Michigan
  - L24 (rank 11):  Valentine,  Month,  Mouth,  December,  October,  January,  November, "M,  Roe,  Scots
  - L28 (rank 29):  Jan,  January,  Ultra,  Jack,  Italian,  Juan,  intellectual,  France,  Portuguese,  Letter
  - best L20 (rank 9): full:  Month,  Valentine,  Alice, 月份,  Carroll,  Monthly,  Alphabet,  April,  February,  Michigan | no filter:  Month,  month,  Months,  Valentine,  Alice, 月份, Month,  Carroll,  Monthly,  months
- **J++ single asked_nextword n256**
  - L12 (rank 30):  names,  named,  naming, 名字,  nickname, 的名字,  called, 命名的, 你的名字, 命名
  - L20 (rank 6):  Month,  November,  April,  Romeo,  Chains,  January,  February,  September,  December,  Year
  - L24 (rank 5):  November,  October,  December,  September,  February,  January, 十一月,  Month, 十月,  Oktober
  - L28 (rank 7):  Jan,  January,  Juan,  F,  J, 詹,  February,  Jane,  Jam,  November
  - best L24 (rank 5): full:  November,  October,  December,  September,  February,  January, 十一月,  Month, 十月,  Oktober | no filter:  November,  October,  December,  September, November, October,  February,  January, December, 十一月
- **J++ experts asked_nextword n256**
  - L12 (rank 46):  named,  name,  called,  nickname,  naming,  Words,  Nome, 名字,  nicknamed, 命名的
  - L20 (rank 36):  Month,  Bob,  Mississippi,  Carroll,  Rock,  Illinois,  Chain,  March,  Merlin,  Mark
  - L24 (rank 7):  October,  November,  December,  September,  Month,  Mist,  February, "M,  Valentine,  Robin
  - L28 (rank 31):  time,  children,  January,  UL,  single,  room,  name,  temperature,  next,  week
  - best L24 (rank 7): full:  October,  November,  December,  September,  Month,  Mist,  February, "M,  Valentine,  Robin | no filter:  (", {",  [",  .",  October,  {",  November, [",  "., -"
- **map asked all CE**
  - L12 (rank 5):  the,  summer,  September,  December,  October,  February,  ice,  snow,  spring,  July
  - L20 (rank 1):  December,  February,  January,  November,  month,  Christmas,  October,  September,  March,  June
  - L24 (rank 2):  January,  February,  December,  November,  month,  October,  Christmas,  September,  date,  birthday
  - L28 (rank 2):  January,  February,  November,  December,  month,  Christmas,  date,  the,  October,  Valentine
  - best L20 (rank 1): full:  December,  February,  January,  November,  month,  Christmas,  October,  September,  March,  June | no filter:  February,  December,  January,  November,  month,  Christmas,  October,  September,  March,  June
- **map next_same all CE**
  - L12 (rank 939): the, What, M, Don, I, not, no, Black, G, B
  - L20 (rank 59): The, C, t, I, n, st, an, A, L, s
  - L24 (rank 9): January, The, November, December, A, M, C, October, February, L
  - L28 (rank 3): the, January, February, L, T, F, November, C, J, Fe
  - best L28 (rank 3): full: the, January, February, L, T, F, November, C, J, Fe | no filter: the, January, February, The, T, L, F, November, C, J
- **map asked n256 CE**
  - L12 (rank 737):  the,  a,  stop,  no,  to,  an,  is,  that,  one,  in
  - L20 (rank 539):  school,  the,  a,  money,  family,  stop,  house,  to,  no,  time
  - L24 (rank 394):  the,  a,  school,  stop,  money,  house,  no,  to,  time,  an
  - L28 (rank 279):  the,  a,  stop,  to,  an,  no,  one,  school,  it,  fire
  - best L28 (rank 279): full:  the,  a,  stop,  to,  an,  no,  one,  school,  it,  fire | no filter:  **,  the,  ,  a,  The, </im_end/>,  stop,  to,  an,  no
- **J++ released**
  - L12 (rank 187): name, “A, ’s, “No, "C, \u, “I, ’t, "M,  music
  - L20 (rank 12):  month, 月的, 月份, -month,  year,  January,  calendar,  Valentine, 月份的,  December
  - L24 (rank 2):  December,  February,  November,  October,  Valentine,  January,  month, 十二月,  September, 十月
  - L28 (rank 2):  January,  February,  November,  December,  love,  October, V,  month, a, C
  - best L28 (rank 2): full:  January,  February,  November,  December,  love,  October, V,  month, a, C | no filter:  January,  February,  ",  November, \",  \", “, January, ", February
- **logit lens**
  - L12 (rank 16042): M, T, R, J, G, K, L, H, C, on
  - L20 (rank 1378):  month,  preceding, X, 月的, 拥, 冬, 月份, t, 一月,  precursor
  - L24 (rank 8):  November,  December,  January, 十一月, 十月,  September, 十二月,  October,  February, ember
  - L28 (rank 2):  January,  February,  November,  December,  Januar, 十一月, Jan, 二月, 一月,  Februar
  - best L28 (rank 2): full:  January,  February,  November,  December,  Januar, 十一月, Jan, 二月, 一月,  Februar | no filter:  January,  February, January,  November, February, November, ..., ____, ___, ________

## 12. multihop / holiday-christmas-monthnum (test)

Prompt: Fact: Christmas Day is celebrated in month number 

Accepted: December
Model's own top-5 next: 1, 2, 7, 6, 3

- **J++ single next_end n256**
  - L12 (rank 21): 1, 2, 3, 7, 6, 9, 8, 5, 4, 0
  - L20 (rank 7):  calendar, Christmas, 日历, 圣诞, 圣诞节, 第,  month, December, 全年, January
  - L24 (rank 5):  Christmas, 圣诞, 圣诞节, 聖誕,  December,  Santa, 圣诞老人,  Weihnachts, 十二月, クリスマス
  - L28 (rank 3): 1, 十二,  December,  twelve, 2, 十二月, 7,  Christmas,  Dec,  XII
  - best L28 (rank 3): full: 1, 十二,  December,  twelve, 2, 十二月, 7,  Christmas,  Dec,  XII | no filter: 1, 十二,  December,  twelve,  Twelve, December, 2, 十二月, 7,  Christmas
- **J++ experts next_end n256**
  - L12 (rank 20):  calendar,  month,  number,  counting,  numbering,  ordinal, /calendar,  September,  Roman,  numbered
  - L20 (rank 72):  calendar, 日历,  month, 第, /calendar, 第十, 第八, 历, 的第, -calendar
  - L24 (rank 9):  Christmas, 圣诞, 圣诞节, 聖誕,  holiday, 圣诞老人,  Santa,  Weihnachts,  December, 的节日
  - L28 (rank 3):  twelve, 十二,  December, 1, 十二月,  thirteen,  Christmas, 第十二,  XII,  Dec
  - best L28 (rank 3): full:  twelve, 十二,  December, 1, 十二月,  thirteen,  Christmas, 第十二,  XII,  Dec | no filter:  twelve, 十二,  December, 1,  Twelve, December, 十二月,  thirteen,  Christmas, 第十二
- **J++ experts next_all n256**
  - L12 (rank 27):  calendar,  month,  year, /calendar,  numbered,  Roman,  numbering,  number,  ordinal, -calendar
  - L20 (rank 9): 圣诞节, 圣诞, Christmas,  calendar,  month, 日历, 元旦, 节日,  December,  holidays
  - L24 (rank 7):  Christmas, 圣诞, 圣诞节, 聖誕, クリスマス, 圣诞老人,  December,  Santa,  Weihnachts,  holiday
  - L28 (rank 3): 1,  twelve,  December, 十二, 2, 十二月,  Dec,  Christmas, 7, 9
  - best L28 (rank 3): full: 1,  twelve,  December, 十二, 2, 十二月,  Dec,  Christmas, 7, 9 | no filter: 1,  twelve,  December, 十二, December,  Twelve, 2, 十二月, ____,  ______
- **AJ++ single asked n256**
  - L12 (rank 23):  calendar,  month, 日历,  October,  calend, /calendar, 月份,  year, alendar,  calendario
  - L20 (rank 12): 圣诞,  Christmas, 圣诞节, 聖誕,  Weihnachts,  holiday, 圣诞老人, クリスマス, 节日, 元旦
  - L24 (rank 8):  Christmas, 圣诞, 圣诞节, 聖誕,  Santa, クリスマス, クリスマ,  December,  Weihnachts, 圣诞老人
  - L28 (rank 12): 圣诞, 圣诞节,  Christmas, 聖誕, de,  Christ,  Latin, Dec, deck, クリスマス
  - best L24 (rank 8): full:  Christmas, 圣诞, 圣诞节, 聖誕,  Santa, クリスマス, クリスマ,  December,  Weihnachts, 圣诞老人 | no filter:  Christmas, 圣诞, Christmas, 圣诞节,  christmas, 聖誕,  Santa, クリスマス, クリスマ, Santa
- **AJ++ experts asked n256**
  - L12 (rank 51):  numbered,  month,  weeks,  numbering,  season, 序号,  eleven,  fourteen,  year,  calendar
  - L20 (rank 8):  Christmas, 圣诞, 圣诞节, 聖誕,  Month, 节日,  Weihnachts,  December,  Merry,  holiday
  - L24 (rank 15):  Christmas, 圣诞, 圣诞节, 聖誕, クリスマス,  Santa, クリスマ,  Weihnachts, 圣诞老人,  Weihnachten
  - L28 (rank 3):  Christmas, 圣诞节,  December,  Roman,  James,  secret, 圣诞, 2,  Christ,  Charles
  - best L28 (rank 3): full:  Christmas, 圣诞节,  December,  Roman,  James,  secret, 圣诞, 2,  Christ,  Charles | no filter:  Christmas, 圣诞节,  christmas,  December,  Roman, Christmas,  James,  secret, 圣诞, 2
- **J++ single asked_nextword n256**
  - L12 (rank 24):  calendar,  month,  year,  October, 日历,  ordinal,  numbered,  September,  calendario, 月份
  - L20 (rank 5):  Christmas, 圣诞, 圣诞节, 聖誕,  December,  January,  calendar,  month, 节日, クリスマス
  - L24 (rank 8):  Christmas, 圣诞, 圣诞节, 聖誕,  Santa, クリスマス, クリスマ,  December,  festive, 圣诞老人
  - L28 (rank 6):  Christmas, 圣诞节, 圣诞, 聖誕, 十二月,  December, de, Dec, -de, deque
  - best L20 (rank 5): full:  Christmas, 圣诞, 圣诞节, 聖誕,  December,  January,  calendar,  month, 节日, クリスマス | no filter:  Christmas, 圣诞, Christmas,  christmas, 圣诞节, 聖誕,  December,  January,  calendar,  Calendar
- **J++ experts asked_nextword n256**
  - L12 (rank 31):  calendar,  month,  year,  ordinal,  October, 日历,  calendario,  September,  trimest,  numbered
  - L20 (rank 11):  Christmas, 圣诞, 圣诞节,  Month, 基督,  Christ,  Calendar, 聖誕,  Lutheran,  Christian
  - L24 (rank 8):  Christmas, 圣诞,  Santa, 聖誕, 圣诞节, クリスマス, クリスマ,  December,  Christ, 基督
  - L28 (rank 2): 萧,  December,  white, 蕭,  magic, Christmas,  music,  legal,  January,  James
  - best L28 (rank 2): full: 萧,  December,  white, 蕭,  magic, Christmas,  music,  legal,  January,  James | no filter: 萧,  December,  white, 蕭, Christmas,  magic,  Christmas, December,  music,  christmas
- **map asked all CE**
  - L12 (rank 1):  December,  September,  October,  summer,  year,  July,  November,  days,  February,  second
  - L20 (rank 2):  Christmas,  December,  January,  November,  February,  holiday,  leap,  year,  October,  Easter
  - L24 (rank 2):  Christmas,  December,  Santa,  holiday,  January,  November,  Christ,  year,  birthday, 圣诞节
  - L28 (rank 2):  Christmas,  December,  Santa,  January,  year,  Christ,  holiday,  day,  month,  Dec
  - best L12 (rank 1): full:  December,  September,  October,  summer,  year,  July,  November,  days,  February,  second | no filter:  December,  October,  September,  summer,  July,  year,  November,  days,  February,  second
- **map next_same all CE**
  - L12 (rank 484): 1, 2, 3, 4, 6, 7, 5, 9, 8, 0
  - L20 (rank 278): 2, 3, 1, 4, 5, 7, 6, 9, 8, 0
  - L24 (rank 15): 1, 2, 3, 7, 4, 5, 6, 8, 9, 0
  - L28 (rank 11): 1, 2, 7, 4, 9, 8, 3, 5, 6, 0
  - best L28 (rank 11): full: 1, 2, 7, 4, 9, 8, 3, 5, 6, 0 | no filter: 1, 2, 7, 4, 9, 8, 5, 3, 6, 0
- **map asked n256 CE**
  - L12 (rank 870):  a,  the,  stop,  an,  time,  no,  school,  fire,  number,  to
  - L20 (rank 430):  the,  a,  school,  name,  country,  stop,  metal,  United,  university,  stopped
  - L24 (rank 198):  the,  a,  stopped,  stop,  fire,  school,  St,  money,  name,  time
  - L28 (rank 581):  the,  a,  stop,  to,  stopped,  an,  G,  in,  that,  time
  - best L24 (rank 198): full:  the,  a,  stopped,  stop,  fire,  school,  St,  money,  name,  time | no filter:  the,  **,  The,  a,  stopped, </im_end/>,  stop,  ,  fire,  school
- **J++ released**
  - L12 (rank 8):  month,  year,  calendar,  numbered,  seventh,  September,  number,  December,  October,  of
  - L20 (rank 11):  month,  calendar, 圣诞,  Christmas, 圣诞节,  holidays, 日历, oliday, 节日, 元旦
  - L24 (rank 6):  Christmas, 圣诞, 圣诞节,  Santa, 聖誕,  December, 圣诞老人,  Weihnachts, クリスマス, クリスマ
  - L28 (rank 1):  December,  twelve,  Christmas, 1,  Santa, 十二,  Dec, 十二月,  Christian,  tw
  - best L28 (rank 1): full:  December,  twelve,  Christmas, 1,  Santa, 十二,  Dec, 十二月,  Christian,  tw | no filter:  December,  twelve,  Christmas,  , 1,  Santa,  Twelve, 十二, December,  Dec
- **logit lens**
  - L12 (rank 5585):  e, 1, 天, 第, 且, au, ing,  m, 居, 垦
  - L20 (rank 4725): 第,  calendar, 的第, 日历, 全年, 倒数, 司, 序, 彩, 闰
  - L24 (rank 6): 圣诞, 圣诞节, 聖誕, 圣诞老人, Christmas, December,  Santa, 冬,  festive, 冬至
  - L28 (rank 4): 十二,  twelve, 十二月, December, 第十二, 平安, 1,  XII, 第十二章, 圣诞节
  - best L28 (rank 4): full: 十二,  twelve, 十二月, December, 第十二, 平安, 1,  XII, 第十二章, 圣诞节 | no filter: 十二,  twelve, 十二月, December,  Twelve,  December, 第十二, 平安, 1,  XII

## 13. multilingual / fr-time-old-young (dev)

Prompt: Le contraire de "vieux" est "

Accepted: French, time, old, young
Model's own top-5 next: je, nou, ____, ne, ___

- **J++ single next_end n256**
  - L12 (rank 196): \n, 1, 什么意思, 反义词, 2, 相反, What, 什么, 6, 3
  - L20 (rank 3): 年轻,  youth,  young,  youthful, 什么, 什么的, 什么意思, 青春,  modern, 反义词
  - L24 (rank 4):  new,  newer, 新的,  young, 年轻,  old,  youthful,  younger, 年轻的, 新しい
  - L28 (rank 1):  young,  jeune, 年轻, 年輕,  younger, 年轻的,  joven, 年青, 的年轻,  youthful
  - best L28 (rank 1): full:  young,  jeune, 年轻, 年輕,  younger, 年轻的,  joven, 年青, 的年轻,  youthful | no filter:  young,  jeune, young, 年轻,  Young, Young,  jeunes, 年輕,  younger, 年轻的
- **J++ experts next_end n256**
  - L12 (rank 30): 反义词,  synonym,  noun,  oppos,  opposite,  slang, 相反,  pej,  gramm,  vocab
  - L20 (rank 1):  young,  youth, 年轻,  age, 年轻人,  something,  modern, 高龄,  alive,  like
  - L24 (rank 23):  new,  modern, 新的, 新しい,  newer, 崭新, 高龄, 全新, ใหม่,  moderne
  - L28 (rank 1):  young,  jeune,  younger, new, 年轻,  youth,  youthful, 年輕,  joven,  newer
  - best L28 (rank 1): full:  young,  jeune,  younger, new, 年轻,  youth,  youthful, 年輕,  joven,  newer | no filter:  young, young,  Young,  jeune,  younger, new,  new, 年轻, Young,  jeunes
- **J++ experts next_all n256**
  - L12 (rank 5): 反义词,  opposite,  oppos,  noun,  French, 法语,  words, ness,  Roman,  synonym
  - L20 (rank 2):  youth,  young,  youthful,  age,  modern,  younger, 年轻, 青春,  fresh,  renew
  - L24 (rank 2):  new,  old,  newer,  young, 年轻, 年轻的,  modern,  younger, 老的, 新的
  - L28 (rank 1):  young,  jeune,  younger, 年轻, 年輕, new,  nouveau,  youthful,  joven, 年轻的
  - best L28 (rank 1): full:  young,  jeune,  younger, 年轻, 年輕, new,  nouveau,  youthful,  joven, 年轻的 | no filter: ".,  young, ...",  jeune, young, …",  younger,  Young,  jeunes,  __
- **AJ++ single asked n256**
  - L12 (rank 13): 反义词,  opposite, 相反,  противополо, 法语,  oppos,  synonym,  pej, 相反的,  noun
  - L20 (rank 13):  Pierre,  age,  aged, 专有, 巴黎, 龄,  Older,  Moroccan,  Years, 年轻
  - L24 (rank 1):  Young,  older, 年轻的,  new, 年轻,  Old,  nouveau,  Year,  younger, 老年
  - L28 (rank 4):  Paris,  Jean, 巴黎,  French,  France,  mod,  Nb,  Vue, ju,  young
  - best L24 (rank 1): full:  Young,  older, 年轻的,  new, 年轻,  Old,  nouveau,  Year,  younger, 老年 | no filter:  Young, 年轻的,  older,  Older,  new,  young, 年轻,  Old, Young,  old
- **AJ++ experts asked n256**
  - L12 (rank 111):  opposite, 反义词, 相反,  противополо, 相反的,  synonymous,  name,  named, 这个名字, 这个词
  - L20 (rank 3):  Once,  Years,  Young, 年轻,  Algeria,  Moroccan,  Pierre,  youth, 巴黎,  Alger
  - L24 (rank 7):  Once, 一朝, 的一次, 一次, 一次的, 二次,  Young,  Secondary, .once,  einmal
  - L28 (rank 2):  Jean,  young,  active,  Paris, 巴黎,  France, 年轻,  modern,  j,  new
  - best L28 (rank 2): full:  Jean,  young,  active,  Paris, 巴黎,  France, 年轻,  modern,  j,  new | no filter:  Jean,  young,  active,  Paris, 巴黎,  France, Jean,  Young, 年轻,  modern
- **J++ single asked_nextword n256**
  - L12 (rank 30): 反义词,  synonym,  opposite, 相反,  pej,  noun,  oppos,  bald,  synonymous,  ant
  - L20 (rank 3):  age, 年轻,  young, 高龄, cores, 核,  âge,  youth, ieber,  aged
  - L24 (rank 1):  young, 年轻,  old,  new, -old,  fresh, 新颖, 年轻的, 新鲜,  newborn
  - L28 (rank 2):  Jean,  young, ju, 年轻,  Jung,  jeunes, -J,  ю,  JE, 年轻人
  - best L24 (rank 1): full:  young, 年轻,  old,  new, -old,  fresh, 新颖, 年轻的, 新鲜,  newborn | no filter:  young, 年轻,  old,  Young,  new, young, new, Young,  Old, -old
- **J++ experts asked_nextword n256**
  - L12 (rank 3): 反义词,  synonym,  French,  Napoleon,  pej,  ant,  de,  Roman, 法语,  Latin
  - L20 (rank 1):  Young,  Youth,  Age,  Years,  synonyms,  French,  Once, ieber,  Ebony,  Yves
  - L24 (rank 1):  Young, 年轻,  Old,  Older, 年轻的, -old,  Fresh, 新鲜, 老,  jeune
  - L28 (rank 1):  young,  small,  high,  time,  primary,  new,  prime,  personal,  junior, 小岛
  - best L28 (rank 1): full:  young,  small,  high,  time,  primary,  new,  prime,  personal,  junior, 小岛 | no filter:  young,  small,  high,  Young,  time,  primary, young,  new,  prime,  High
- **map asked all CE**
  - L12 (rank 11):  is,  not,  negative,  le,  ad,  n,  no,  fruit,  true,  in
  - L20 (rank 1):  young,  age,  old,  French,  life,  le,  meaning,  the,  happy,  adjective
  - L24 (rank 1):  old,  young,  age,  new,  child,  French,  younger,  a,  children,  older
  - L28 (rank 1):  young,  younger,  new,  old,  age,  child,  youngest,  youth,  baby,  childhood
  - best L28 (rank 1): full:  young,  younger,  new,  old,  age,  child,  youngest,  youth,  baby,  childhood | no filter:  young,  younger,  old,  age,  new,  child,  youngest,  youth,  baby,  childhood
- **map next_same all CE**
  - L12 (rank 277): A, m, I, B, C, What, H, f, V, l
  - L20 (rank 46): v, f, m, s, b, g, p, is, h, t
  - L24 (rank 2): new, young, old, anc, modern, ant, ne, fresh, a, tr
  - L28 (rank 2):  jeune, young, new, 年轻, ne,  nouveau, f, modern, je, 年輕
  - best L28 (rank 2): full:  jeune, young, new, 年轻, ne,  nouveau, f, modern, je, 年輕 | no filter:  jeune, young, Young,  jeunes, new, 年轻,  young, ne,  nouveau, f
- **map asked n256 CE**
  - L12 (rank 12):  the,  a,  to,  stop,  no,  an,  fire,  that,  it,  not
  - L20 (rank 32):  a,  the,  to,  school,  g,  an,  stop,  stopped,  people,  that
  - L24 (rank 14):  the,  a,  to,  stopped,  stop,  an,  g,  fire,  no,  people
  - L28 (rank 16):  a,  the,  stopped,  stop,  to,  g,  no,  an,  un,  lost
  - best L12 (rank 12): full:  the,  a,  to,  stop,  no,  an,  fire,  that,  it,  not | no filter:  **,  the,  a, </im_end/>,  ,  to,  stop,  The,  no,  an
- **J++ released**
  - L12 (rank 1):  French, 反义词, 相反的,  Pale,  white, ouv,  наоборот, nin,  opposite, sl
  - L20 (rank 1):  young,  youth,  age,  French,  modern, 的年轻,  le,  younger,  prime, 年轻
  - L24 (rank 2):  new,  old,  young,  fresh,  newer,  younger, 年轻,  modern,  youthful, 的年轻
  - L28 (rank 1):  young,  jeune,  younger,  youth, 年輕, 年轻,  jeunesse,  youngest,  youthful, 的年轻
  - best L28 (rank 1): full:  young,  jeune,  younger,  youth, 年輕, 年轻,  jeunesse,  youngest,  youthful, 的年轻 | no filter:  young,  jeune,  Young,  jeunes, Young,  younger,  youth, 年輕, 年轻, young
- **logit lens**
  - L12 (rank 1046): s, 表示, les, 反, B, 美, 尊, L, 什么呢, 洋
  - L20 (rank 119): 反义词, 什么的, 啥, 崭新, 什么呢, 年轻, 崭, 现代, (adj, 的年轻
  - L24 (rank 25): 新的,  new, 新しい,  newer, 的年轻, 崭新, 崭新的, ใหม่, 新, 年轻
  - L28 (rank 2): 年轻,  young, 年輕,  jeune, 年轻的, 的年轻,  younger, 年青,  joven,  молодой
  - best L28 (rank 2): full: 年轻,  young, 年輕,  jeune, 年轻的, 的年轻,  younger, 年青,  joven,  молодой | no filter: 年轻,  young, 年輕,  jeune, young,  jeunes, 年轻的, Young, 的年轻,  younger

## 14. multilingual / pt-place-near-far (test)

Prompt: O contrário de "perto" é "

Accepted: português, place, near, far
Model's own top-5 next: long, dist, af, ____, ___

- **J++ single next_end n256**
  - L12 (rank 1383): 反义词, 什么意思, \n, 1,  synonyms, 相反, 翻译, what, 2, 什么
  - L20 (rank 9):  distance,  distant, 距离, 的距离, 远离, 什么意思,  away,  proximity,  far, (distance
  - L24 (rank 3):  distant, 远离,  far, 遠, 远的, 远, 远处, 远距离,  remote,  away
  - L28 (rank 63):  distant,  remote,  distante,  remot, 遠, 远处, 遥远的,  lontano, 远离, 遥远
  - best L24 (rank 3): full:  distant, 远离,  far, 遠, 远的, 远, 远处, 远距离,  remote,  away | no filter:  distant, 远离,  far, 遠, 远的, 远, 远处, 远距离,  remote,  away
- **J++ experts next_end n256**
  - L12 (rank 475): 反义词,  synonym, 西班牙语,  opposite,  noun,  oppos,  slang,  vocab,  verb,  words
  - L20 (rank 4):  distance,  nearby,  distant,  far,  back,  away,  fill,  please,  something,  what
  - L24 (rank 7):  distant, 远处, 远离, 远处的, 远的,  بعيد,  far,  away, 遠, 远方
  - L28 (rank 27):  distant,  remote,  away,  remot,  remotely, 遠,  distance, 远的,  distante,  longe
  - best L20 (rank 4): full:  distance,  nearby,  distant,  far,  back,  away,  fill,  please,  something,  what | no filter:  ______,  …,  __, ____,  distance,  ____, \n,  nearby,  ...,  ___
- **J++ experts next_all n256**
  - L12 (rank 67): 反义词,  opposite,  words,  oppos,  verb,  noun, ness,  synonyms,  vocabulary,  Spanish
  - L20 (rank 4):  distance,  distant, 的距离,  far,  farther, 距离,  afar,  away,  remote, 反义词
  - L24 (rank 2):  distant,  far, 遠, 远的, 远处, 远离, 远距离,  distance, 远, 远处的
  - L28 (rank 34):  distant,  remote,  distante,  remot, 遠,  distance,  lontano,  longe,  remotely, 遥远的
  - best L24 (rank 2): full:  distant,  far, 遠, 远的, 远处, 远离, 远距离,  distance, 远, 远处的 | no filter:  distant,  far, 遠, 远的, 远处, 远离, 远距离, 远处的, 远,  distance
- **AJ++ single asked n256**
  - L12 (rank 44): 反义词,  opposite,  synonym,  oppos, 相反,  противополо, 西班牙语, 相反的,  words,  vocabulary
  - L20 (rank 12):  distances, 距离,  alg, 远距离,  mis, upe, 远离, 相距, 专有,  distant
  - L24 (rank 10):  distant, 远距离,  remote, 远, 远离, 远程, 远处的, 遠, 远处,  far
  - L28 (rank 47): 葡萄牙,  Portuguese,  Brazilian,  Portugal, 巴西,  Portug,  Brazil,  Brasil,  Lisbon,  Lisboa
  - best L24 (rank 10): full:  distant, 远距离,  remote, 远, 远离, 远程, 远处的, 遠, 远处,  far | no filter:  distant, 远距离,  remote, 远, 远离, 远程, 远处的, 遠,  Remote, 远处
- **AJ++ experts asked n256**
  - L12 (rank 106):  opposite, 反义词, 相反, 相反的,  противополо,  synonymous, 这个词,  Gegenteil,  synonym,  opposed
  - L20 (rank 501):  Once,  distances,  Fidel, 距离,  prim,  Afro,  Hait, 介绍,  Story,  alg
  - L24 (rank 84):  Once, 一朝, 远距离, 远处, 的一次, 一次的, 描述, 远方,  Distance, 远方的
  - L28 (rank 405):  remote,  rem,  Lisbon,  Portugal,  Portuguese,  remotely,  remot,  Brazil,  Brazilian,  linear
  - best L24 (rank 84): full:  Once, 一朝, 远距离, 远处, 的一次, 一次的, 描述, 远方,  Distance, 远方的 | no filter:  Once, Once, 一朝,  once, once, 远距离, 远处, 的一次, 一次的, 描述
- **J++ single asked_nextword n256**
  - L12 (rank 178): 反义词,  opposite,  synonym,  oppos, 相反,  noun, 相反的,  ant,  words,  synonymous
  - L20 (rank 10):  distance, 距离,  distant, 的距离, .distance,  élo, 远距离, 距離, 远离,  far
  - L24 (rank 9):  distant, 远距离, 远离,  remote, 远程,  distance, 遠, 远,  far, 距离
  - L28 (rank 104):  Fernando,  remote, 里约, 远程控制,  long, 远程,  Rio, 远距离, 远离,  Rodrigues
  - best L24 (rank 9): full:  distant, 远距离, 远离,  remote, 远程,  distance, 遠, 远,  far, 距离 | no filter:  distant, 远距离, 远离,  remote, remote, 远程,  distance, 遠, 远,  far
- **J++ experts asked_nextword n256**
  - L12 (rank 252): 反义词,  opposite,  synonym,  ant, 这个词,  Words,  oppos, 义词,  Opp,  d
  - L20 (rank 304):  Distance, 距离,  Once,  Ol,  Tom,  Car,  Is, 远距离,  On,  distant
  - L24 (rank 19):  distant, 远距离, 远程,  remote, 远, 遠,  remotely, 远处, 远离,  remot
  - L28 (rank 322):  remote, 里约,  close,  left, 杨,  local,  Lisbon,  love,  long,  outside
  - best L24 (rank 19): full:  distant, 远距离, 远程,  remote, 远, 遠,  remotely, 远处, 远离,  remot | no filter:  distant, 远距离, 远程, 远,  remote, remote, 遠,  remotely, 远处, 远离
- **map asked all CE**
  - L12 (rank 118):  distance,  stop,  negative,  not,  is,  direction,  n,  no,  noun,  ad
  - L20 (rank 5):  distance,  distant,  the,  away,  far,  space,  location,  a,  difference,  is
  - L24 (rank 3):  distance,  distant,  far,  remote,  away,  a,  isolated,  close,  the,  dist
  - L28 (rank 5):  distance,  remote,  distant,  away,  far,  Portugal,  long,  Portuguese,  dist,  island
  - best L24 (rank 3): full:  distance,  distant,  far,  remote,  away,  a,  isolated,  close,  the,  dist | no filter:  distance,  distant,  far,  remote,  away,  isolated,  a,  close,  the,  dist
- **map next_same all CE**
  - L12 (rank 464): A, m, I, B, C, O, V, What, H, p
  - L20 (rank 4): f, m, p, far, no, n, b, v, a, t
  - L24 (rank 1): far, remote, a,  distant, se, ar, dist, away, as, m
  - L28 (rank 44): af, remote, m,  distante, f, ab, dist, le, re, ar
  - best L24 (rank 1): full: far, remote, a,  distant, se, ar, dist, away, as, m | no filter: far, Far, remote, a, Remote,  distant, se, ar, dist, away
- **map asked n256 CE**
  - L12 (rank 188):  the,  a,  stop,  to,  an,  fire,  no,  that,  one,  it
  - L20 (rank 143):  the,  a,  stop,  an,  school,  island,  list,  to,  g,  is
  - L24 (rank 47):  the,  a,  stop,  galaxy,  list,  universe,  island,  to,  problem,  language
  - L28 (rank 100):  list,  the,  a,  stop,  history,  galaxy,  this,  island,  to,  I
  - best L24 (rank 47): full:  the,  a,  stop,  galaxy,  list,  universe,  island,  to,  problem,  language | no filter:  **,  the,  a,  stop, </im_end/>,  galaxy,  list,  ,  The,  universe
- **J++ released**
  - L12 (rank 420): 反义词,  Spanish, 相反的,  opposite,  words, noun,  synonyms, literal, vocab,  white
  - L20 (rank 3):  distance,  distant,  far, 的距离,  remote, 之间的距离,  something,  end,  deep,  away
  - L24 (rank 2):  distant,  far,  remote, 远距离, 遠, 远的,  distance, 远处, 远离, 远处的
  - L28 (rank 23):  distant,  remote,  distance,  distante,  remot, 遠,  distancia,  longe,  distância, 遥远
  - best L24 (rank 2): full:  distant,  far,  remote, 远距离, 遠, 远的,  distance, 远处, 远离, 远处的 | no filter:  distant,  far,  remote, 远距离, 远的, 遠, 远离,  distance, 远处, 远处的
- **logit lens**
  - L12 (rank 1197): s, 表示, B, l, H, T, HD, N, D, K
  - L20 (rank 51): 距离, 反义词, 之间的距离,  distant, 远离,  distance, 的距离, 什么的, 疏, 漠
  - L24 (rank 5):  distant, 遠, 远离, 远,  far, 远的, 远处, 远了, 远处的, 远距离
  - L28 (rank 108):  distant, remote,  distante, 遠, 遥远的, 遥远, 远离, 远程,  remot,  longe
  - best L24 (rank 5): full:  distant, 遠, 远离, 远,  far, 远的, 远处, 远了, 远处的, 远距离 | no filter:  distant, 远离, 遠, 远,  far, 远的, 远处, 远了, 远处的, 远距离

## 15. multilingual / turkish-opposite-fast (dev)

Prompt: "Hızlı" kelimesinin zıttı "

Accepted: Turkish, opposite, fast, slow
Model's own top-5 next: y, Y, A, a, h

- **J++ single next_end n256**
  - L12 (rank 42): 什么意思, \n, 相反, 1, what,  words,  meaning, 是什么意思, 反义词, 什么
  - L20 (rank 2): 慢,  slow,  slower, 缓慢, 速度慢, 较慢,  sluggish, 很慢, 迟缓, 速度
  - L24 (rank 1):  slow, 慢,  slower, 缓慢, 速度慢, 较慢, 很慢,  slowly, 慢了, 迟缓
  - L28 (rank 1):  Slow, 慢, 缓慢,  slowly,  slower,  lento, 慢慢,  chậm,  lenta, 很慢
  - best L28 (rank 1): full:  Slow, 慢, 缓慢,  slowly,  slower,  lento, 慢慢,  chậm,  lenta, 很慢 | no filter:  Slow,  slow, slow, 慢, Slow, 缓慢,  slowly,  slower, _slow,  lento
- **J++ experts next_end n256**
  - L12 (rank 8):  words,  symbol,  meaning, 反义词,  speech,  Arabic,  literal,  oppos,  opposite,  semantic
  - L20 (rank 1):  slow, 慢,  slower,  speed, 缓慢, 速度慢,  slowly, 速度, 较慢,  slowed
  - L24 (rank 2): 慢, Slow, 缓慢, 速度慢,  slower, 较慢, 低速, 很慢, 慢了, 的速度
  - L28 (rank 1):  slow, 慢,  slowly, 缓慢,  slower,  lento, 很慢, 慢慢,  lenta,  lentamente
  - best L28 (rank 1): full:  slow, 慢,  slowly, 缓慢,  slower,  lento, 很慢, 慢慢,  lenta,  lentamente | no filter:  slow, slow,  Slow, 慢, Slow,  slowly, 缓慢,  slower, _slow,  lento
- **J++ experts next_all n256**
  - L12 (rank 5):  words, 反义词,  Arabic,  verb,  speech,  Turkish,  dictionaries,  nouns,  opposite,  semantic
  - L20 (rank 1):  slow, 慢,  slower, 缓慢, 速度慢, 迟缓,  speed,  slowing, 较慢,  sluggish
  - L24 (rank 2): 慢,  slow, 速度慢,  slower, 缓慢, 很慢, 较慢, 慢了, 的速度,  speed
  - L28 (rank 1):  slow, 慢,  slowly, 缓慢,  slower,  chậm,  lento, 慢慢,  lenta,  lentamente
  - best L28 (rank 1): full:  slow, 慢,  slowly, 缓慢,  slower,  chậm,  lento, 慢慢,  lenta,  lentamente | no filter:  slow, slow,  Slow, 慢, Slow,  slowly, 缓慢,  slower, _slow,  chậm
- **AJ++ single asked n256**
  - L12 (rank 3): 反义词,  words,  opposite,  neg,  oppos, 词汇,  synonym, 相反, 单词, 词语
  - L20 (rank 3):  Faster, 慢,  Slow,  fast,  speeds,  slower,  Balk,  Uzbek, 速, 慢了
  - L24 (rank 1):  Fast,  Faster,  Speed, 苏,  Mist,  fastest, 快, 速, 刺猬,  Uzbek
  - L28 (rank 1):  Turkish,  Turk,  Mehmet,  Turkey, 土耳其,  Slow,  Ankara,  Arabic,  Sultan,  Istanbul
  - best L28 (rank 1): full:  Turkish,  Turk,  Mehmet,  Turkey, 土耳其,  Slow,  Ankara,  Arabic,  Sultan,  Istanbul | no filter:  Turkish,  Turk,  Turks,  Mehmet,  Turkey, 土耳其,  Slow,  Ankara,  Arabic,  slow
- **AJ++ experts asked n256**
  - L12 (rank 1):  opposite, 反义词,  word, 这个词,  synonymous, 相反, 词汇,  vice, 詞, 单词
  - L20 (rank 8):  Uzbek,  Azerbaijan,  Once, 慢, 伊犁, 哈萨,  Faster,  Slow, 速度慢,  Balk
  - L24 (rank 26):  Once,  Uzbek, 一朝, 苏,  Erdogan,  Lion, 的一次,  Turkey,  Mold, .once
  - L28 (rank 1):  Slow,  slowly, 缓慢, 慢,  lenta, 慢慢, 缓,  S, 慢慢地,  slowed
  - best L28 (rank 1): full:  Slow,  slowly, 缓慢, 慢,  lenta, 慢慢, 缓,  S, 慢慢地,  slowed | no filter:  Slow,  slowly,  slow, 缓慢, 慢, Slow,  lenta, slow, 慢慢, 缓
- **J++ single asked_nextword n256**
  - L12 (rank 4): 反义词,  words,  synonym,  opposite,  vice,  neg,  oppos,  reversed,  synonymous, 相反
  - L20 (rank 1):  slow, 慢,  slower, 缓慢, 慢了,  sluggish,  Bul,  slowing,  Balk,  slowed
  - L24 (rank 1):  slow, 慢, 缓慢,  fast,  slower,  slowly,  Turbo,  speed,  Bul,  slowing
  - L28 (rank 1):  Slow,  slowly, 缓慢, 慢,  Turkish,  Mehmet,  S,  Ankara,  Turk,  Kurdish
  - best L28 (rank 1): full:  Slow,  slowly, 缓慢, 慢,  Turkish,  Mehmet,  S,  Ankara,  Turk,  Kurdish | no filter:  Slow,  slow,  slowly, 缓慢, Slow, slow, 慢,  Turkish,  Mehmet,  S
- **J++ experts asked_nextword n256**
  - L12 (rank 9): 反义词,  d,  tur,  ant,  meaning,  neg,  in,  synonym,  opposite,  g
  - L20 (rank 1):  Slow,  Balk,  Bulgarian,  Mehmet, 慢,  Kar,  Turbo,  Eth,  Istanbul,  Bul
  - L24 (rank 1):  Slow,  Bul,  Turbo,  Mehmet,  Tur, 慢,  S,  Fast,  Turks,  Sultan
  - L28 (rank 1):  Slow,  slowly, 苏,  South, 蘇,  SO,  sulfate,  Sly,  SR,  S
  - best L28 (rank 1): full:  Slow,  slowly, 苏,  South, 蘇,  SO,  sulfate,  Sly,  SR,  S | no filter:  Slow,  slow,  slowly, Slow, _slow, 苏,  South, 蘇,  SO, slow
- **map asked all CE**
  - L12 (rank 9):  meaning,  ad,  is,  sun,  d,  true,  day,  tree,  stop,  exists
  - L20 (rank 1):  slow,  speed,  fast,  slower,  time,  movement,  stop,  lazy,  moving,  delay
  - L24 (rank 1):  slow,  speed,  fast,  slower,  stop,  slowed,  velocity,  faster,  slowly,  rapid
  - L28 (rank 1):  slow,  slowly,  slower,  slowing,  slowed, 缓慢,  gradual,  sluggish, 慢,  speed
  - best L28 (rank 1): full:  slow,  slowly,  slower,  slowing,  slowed, 缓慢,  gradual,  sluggish, 慢,  speed | no filter:  slow,  Slow,  slowly,  slower,  slowing,  slowed,  slows, 缓慢,  gradual,  sluggish
- **map next_same all CE**
  - L12 (rank 583): Y, B, K, İ, A, M,  hangi, in, H, Bu
  - L20 (rank 2): Y, slow, s, h, f, k, G, a, m, t
  - L24 (rank 1): slow, Fast, Y, 慢, K, un, S, T, quick, B
  - L28 (rank 1): slow, 慢, 缓慢,  slowly,  chậm,  lambat,  lento,  slower,  lenta, 慢慢
  - best L28 (rank 1): full: slow, 慢, 缓慢,  slowly,  chậm,  lambat,  lento,  slower,  lenta, 慢慢 | no filter: Slow, slow, 慢,  Slow,  slow, 缓慢,  slowly,  chậm,  lambat,  lento
- **map asked n256 CE**
  - L12 (rank 302):  the,  a,  stop,  to,  no,  an,  fire,  not,  that,  one
  - L20 (rank 328):  the,  a,  stop,  stopped,  an,  no,  one,  two,  time,  to
  - L24 (rank 228):  the,  a,  stop,  stopped,  to,  no,  an,  fire,  gas,  star
  - L28 (rank 41):  the,  a,  stop,  to,  an,  no,  in,  stopped,  fire,  and
  - best L28 (rank 41): full:  the,  a,  stop,  to,  an,  no,  in,  stopped,  fire,  and | no filter:  **,  ,  the,  a, </im_end/>,  stop,  to,  :,  an,  (
- **J++ released**
  - L12 (rank 3):  words,  Arabic,  Turkish,  English,  literal,  Spanish,  white, 反义词,  speech,  Pale
  - L20 (rank 1):  slow, 速度慢, 慢,  slower,  Speed, 缓慢, 的速度, 迟缓,  slowly, 较慢
  - L24 (rank 1):  slow, 慢, 速度慢,  Speed,  slower, 缓慢, 的速度,  fast, 很慢, -speed
  - L28 (rank 1):  slow, 慢,  slowly, 缓慢,  slower, 慢慢,  lento,  lenta,  chậm,  slowing
  - best L28 (rank 1): full:  slow, 慢,  slowly, 缓慢,  slower, 慢慢,  lento,  lenta,  chậm,  slowing | no filter:  slow, 慢,  Slow, slow, Slow,  slowly, 缓慢,  slower, _slow, 慢慢
- **logit lens**
  - L12 (rank 92): s, 表示, K, G, B, O, 几, c, 什么, 什么意思
  - L20 (rank 4): 慢, 速度慢, 缓慢,  slow,  slower, 较慢, 迟缓, 慢慢, 速度, 反义词
  - L24 (rank 2): 慢,  slow, 缓慢,  slower, 速度慢, 较慢, 很慢, 迟缓, 低速,  chậm
  - L28 (rank 2): 慢, slow, 缓慢,  slowly, 慢慢,  chậm,  slower, 很慢,  lento, 慢慢地
  - best L28 (rank 2): full: 慢, slow, 缓慢,  slowly, 慢慢,  chậm,  slower, 很慢,  lento, 慢慢地 | no filter: 慢, slow,  slow, Slow,  Slow, 缓慢,  slowly, 慢慢,  chậm,  slower

## 16. multilingual / croatian-opposite-big (test)

Prompt: Suprotno od "velik" je "

Accepted: Croatian, opposite, big, small
Model's own top-5 next: m, mal, ____, man, male

- **J++ single next_end n256**
  - L12 (rank 5): 1,  people, \n,  OK,  what,  opposite, 反义词,  w,  probably,  oppos
  - L20 (rank 1):  small,  size,  smaller,  low, 渺小,  petite,  shrink, 什么意思, 尺寸, -small
  - L24 (rank 1):  small,  smaller, 小的, -small, /small,  tiny,  petite,  kecil, 较小的,  kleine
  - L28 (rank 1):  small, -small, .small, 小的, /small,  pequeño,  pequeno,  nhỏ,  kecil, 小
  - best L28 (rank 1): full:  small, -small, .small, 小的, /small,  pequeño,  pequeno,  nhỏ,  kecil, 小 | no filter:  small, small, Small,  Small,  SMALL, -small, .small, 小的, _small, /small
- **J++ experts next_end n256**
  - L12 (rank 3):  oppos, 反义词,  English,  opposite,  definition,  or,  adjective,  people,  pej,  symbol
  - L20 (rank 1):  small,  low,  to,  no,  size,  less,  d,  nothing,  smaller,  narrow
  - L24 (rank 1):  small, 小的, -small, 小巧,  smaller,  Kecil, 小而,  pequeño,  kleine, 较小的
  - L28 (rank 1):  small, /small, .small, -small, 小的,  smaller,  tiny,  nhỏ,  kecil,  pequeno
  - best L28 (rank 1): full:  small, /small, .small, -small, 小的,  smaller,  tiny,  nhỏ,  kecil,  pequeno | no filter:  small, small,  Small, Small, /small,  SMALL, .small, -small, 小的, _small
- **J++ experts next_all n256**
  - L12 (rank 2):  or,  opposite, 反义词,  oppos,  word,  English,  adjective,  noun,  speech,  language
  - L20 (rank 1):  small,  smaller,  size,  low,  shrink,  tiny,  petite,  dimin,  less,  dil
  - L24 (rank 1):  small, -small, 小的, /small,  smaller,  kecil,  کوچک,  petite,  nhỏ,  kleine
  - L28 (rank 1):  small, .small, -small, /small, 小的,  nhỏ,  kecil,  smaller,  pequeño,  pequeno
  - best L28 (rank 1): full:  small, .small, -small, /small, 小的,  nhỏ,  kecil,  smaller,  pequeño,  pequeno | no filter:  small, small, Small,  Small, ...", "., .small,  SMALL, -small, _small
- **AJ++ single asked n256**
  - L12 (rank 3): 反义词,  adjective,  opposite,  noun,  pej,  Words, 形容词,  synonym,  oppos,  Opp
  - L20 (rank 22):  sizes,  sized,  oversized,  bigger, -size,  smaller, 大小, -sized, 俄,  larger
  - L24 (rank 1):  small, 超大,  tiny,  smaller, -small,  oversized,  large, Big,  larger, .big
  - L28 (rank 1):  small, -small, 小, 是小, 的小,  tiny, /small, 个小, 或小, .Small
  - best L28 (rank 1): full:  small, -small, 小, 是小, 的小,  tiny, /small, 个小, 或小, .Small | no filter:  small,  Small, Small, small, _small, -small, 小,  SMALL, 是小, 的小
- **AJ++ experts asked n256**
  - L12 (rank 1):  opposite,  adjective,  Label,  called, 反义词, 这个词,  labeled,  word,  defined,  bland
  - L20 (rank 6):  sizes,  Once,  sized,  sizing,  Uzbek,  Small, 俄,  Mold, .size,  Putin
  - L24 (rank 1):  Small,  Once,  Tiny, 是小, -small, 中小, 的小, 与小,  petites,  Kleine
  - L28 (rank 1):  small, 小, -small, 是小, /small, 的小, 小型,  tiny, .Small, 和小
  - best L28 (rank 1): full:  small, 小, -small, 是小, /small, 的小, 小型,  tiny, .Small, 和小 | no filter:  small,  Small, Small, small, _small, 小, -small, 是小, /small, 的小
- **J++ single asked_nextword n256**
  - L12 (rank 4): 反义词,  noun,  synonym,  opposite,  adjective,  Words,  pej,  oppos,  Opp,  definition
  - L20 (rank 3):  size,  sized,  small, 小了,  Balk,  infinit,  cab,  Bulgarian,  scale,  low
  - L24 (rank 1):  small, -small,  smaller,  tiny, .small, 小的, 小规模,  large, /small, 小了
  - L28 (rank 1):  small, 小, -small, 是小, 的小, 小型, .small, 小的, 小规模,  kleine
  - best L28 (rank 1): full:  small, 小, -small, 是小, 的小, 小型, .small, 小的, 小规模,  kleine | no filter:  small,  Small, Small, 小, small, _small, -small,  SMALL, 是小, 的小
- **J++ experts asked_nextword n256**
  - L12 (rank 7): 反义词,  adjective,  synonym,  noun,  Words,  Opp,  opposite,  pej,  defined,  definition
  - L20 (rank 3):  Bulgarian,  Balk,  Small,  Belarus, 俄,  Moscow,  Bulgaria,  Russian,  Size,  Low
  - L24 (rank 1):  Small, -small,  Tiny,  Kleine,  Little, 小规模, 中小, .small,  Kecil,  Big
  - L28 (rank 1):  small, 小, -small, .small, 小规模, 小岛, 小的, 的小,  little,  high
  - best L28 (rank 1): full:  small, 小, -small, .small, 小规模, 小岛, 小的, 的小,  little,  high | no filter:  small,  Small, Small, 小, -small, small, _small,  SMALL, .small, 小规模
- **map asked all CE**
  - L12 (rank 12):  dog,  zero,  negative,  meaning,  noun,  stop,  y,  is,  not,  ant
  - L20 (rank 3):  size,  scale,  small,  length,  smaller,  the,  zero,  meaning,  noun,  large
  - L24 (rank 1):  small,  size,  large,  smaller,  big,  name,  larger,  stop,  language,  scale
  - L28 (rank 1):  small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V,  K
  - best L28 (rank 1): full:  small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V,  K | no filter:  small,  Small,  smaller,  Croatia,  large,  tiny,  size,  Serbia,  Ser,  V
- **map next_same all CE**
  - L12 (rank 129): B, m, A, V, K, Y, H, p, D, G
  - L20 (rank 18): s, v, m, f, g, b, l, n, p, low
  - L24 (rank 1): small, little, b, a, low, le, big, m, w, je
  - L28 (rank 1): small, kle, little,  pequeno, .small,  nhỏ,  pequeño,  صغير, tiny, 小的
  - best L28 (rank 1): full: small, kle, little,  pequeno, .small,  nhỏ,  pequeño,  صغير, tiny, 小的 | no filter: small, Small, kle, little,  small,  pequeno, .small,  nhỏ,  pequeño,  صغير
- **map asked n256 CE**
  - L12 (rank 184):  the,  a,  to,  no,  stop,  an,  g,  not,  is,  that
  - L20 (rank 48):  a,  the,  an,  g,  one,  number,  t,  two,  stop,  to
  - L24 (rank 50):  a,  the,  an,  to,  stop,  in,  g,  number,  t,  no
  - L28 (rank 78):  a,  the,  an,  stop,  in,  to,  is,  s,  G,  o
  - best L20 (rank 48): full:  a,  the,  an,  g,  one,  number,  t,  two,  stop,  to | no filter:  **,  a,  the, </im_end/>,  an,  ,  g,  one,  number,  t
- **J++ released**
  - L12 (rank 5):  or,  white,  word,  English,  opposite,  people,  name,  nothing,  big,  color
  - L20 (rank 1):  small,  low,  Val, lek,  V, le,  size,  less,  smaller,  min
  - L24 (rank 1):  small, -small, 小的,  smaller, /small,  tiny,  petite,  kleine,  pequeño,  Little
  - L28 (rank 1):  small, -small, .small, /small, 小的,  tiny,  kecil,  kleine,  smaller,  nhỏ
  - best L28 (rank 1): full:  small, -small, .small, /small, 小的,  tiny,  kecil,  kleine,  smaller,  nhỏ | no filter:  small,  Small, small, Small, -small, .small, _small,  SMALL, /small, 小的
- **logit lens**
  - L12 (rank 23): N, T, c, B, H, X, M, K, S, G
  - L20 (rank 22): 渺小, 反义词, owe, owy, 形容词, 敷, 微不足, 里, bler, 越小
  - L24 (rank 1):  small, 小的,  smaller, 小, -small, 很小, 较小的,  nhỏ, 小型, 渺小
  - L28 (rank 1):  small, 小, 小的, .small, -small,  nhỏ, /small, 的小,  صغير,  pequeno
  - best L28 (rank 1): full:  small, 小, 小的, .small, -small,  nhỏ, /small, 的小,  صغير,  pequeno | no filter:  small, small, Small, 小的, 小,  Small, .small,  nhỏ, -small, _small

## 17. multilingual / fr-number-after-four (dev)

Prompt: Le nombre après quatre est "

Accepted: French, number, four, five
Model's own top-5 next: c, 5, qu, cin, six

- **J++ single next_end n256**
  - L12 (rank 6): 1, 8, 2, 3, 5,  number, 7, 4, 6, 9
  - L20 (rank 2): 5, 4,  number, 0, 6, 8, 1,  infinity, 7, -number
  - L24 (rank 1):  five, 5,  four,  fifth, 五是, 4, -five, 五点,  six,  cinq
  - L28 (rank 1):  five,  cinq,  six, 5, 五,  four, -five,  пять, 五是,  cinco
  - best L28 (rank 1): full:  five,  cinq,  six, 5, 五,  four, -five,  пять, 五是,  cinco | no filter:  five, five,  Five,  cinq,  six, 5, Five, 五,  four, -five
- **J++ experts next_end n256**
  - L12 (rank 1):  number,  symbol,  math, -number,  phon,  numeric,  alphabet,  digits,  Logic,  numbering
  - L20 (rank 1):  number,  d,  f,  digit,  double,  next,  big,  ten,  hot,  c
  - L24 (rank 3): 5,  fifth,  five, 五, 五是, 五点,  пя,  pent, 4,  six
  - L28 (rank 1):  five,  six,  four,  cinq, -five,  seven, 五,  three,  eight,  cinco
  - best L28 (rank 1): full:  five,  six,  four,  cinq, -five,  seven, 五,  three,  eight,  cinco | no filter:  five, five,  Five,  six,  four,  cinq, -five, Five, _five,  seven
- **J++ experts next_all n256**
  - L12 (rank 1):  numbers, -number,  symbol,  digit,  phon,  alphabet,  math,  numeric,  numer,  numbered
  - L20 (rank 1):  number,  digit,  numer,  numeric, -number,  ten,  zero,  five,  numerical,  four
  - L24 (rank 2): 5,  five, 五是, 4,  fifth,  cinq, 的五,  four, -five, 五
  - L28 (rank 1):  five,  six,  cinq,  four, -five, 五, 5,  fifty,  cinco,  fünf
  - best L28 (rank 1): full:  five,  six,  cinq,  four, -five, 五, 5,  fifty,  cinco,  fünf | no filter: ".,  five, ",  "., five, ",,  ",  Five,  six, ..."
- **AJ++ single asked n256**
  - L12 (rank 1):  numbers,  numbering,  numeral, -number,  números,  numbered,  digits,  numeric,  numer,  phon
  - L20 (rank 20):  Stone,  Digit,  alg,  Lewis,  Chess, 爱丽丝,  Numbers,  numer,  Math,  Integer
  - L24 (rank 1):  five, 五个, 五点, 5, 五是,  Fifth,  fifty,  пяти, 五项,  May
  - L28 (rank 1):  French,  Paris,  France,  five,  epsilon, 法国,  Quint,  Pierre,  Tunis,  ε
  - best L28 (rank 1): full:  French,  Paris,  France,  five,  epsilon, 法国,  Quint,  Pierre,  Tunis,  ε | no filter:  French,  Paris,  France,  five,  paris,  epsilon, 法国,  Quint,  Pierre,  Tunis
- **AJ++ experts asked n256**
  - L12 (rank 1):  numbers,  numbered,  words,  numbering,  counted, 三个字,  next,  impossible,  label,  called
  - L20 (rank 5):  Digit,  Numbers, 数字,  Numeric,  Finger,  Numer,  Stone,  numbering,  Thumb,  Math
  - L24 (rank 1):  Five,  Once, 麦, 五次,  Louisiana, 五是,  pě,  Fifty,  Six,  BE
  - L28 (rank 1):  five,  six,  France,  four,  Paris,  French,  fifty,  nine, 五个,  Fifth
  - best L28 (rank 1): full:  five,  six,  France,  four,  Paris,  French,  fifty,  nine, 五个,  Fifth | no filter:  five,  Five,  six,  France,  four,  Paris,  Six, five,  French,  paris
- **J++ single asked_nextword n256**
  - L12 (rank 1):  numbers,  math,  numbered,  confusing,  números,  digits, -number,  numer,  numbering,  symbol
  - L20 (rank 1):  numbers,  Rock,  numer,  Zahlen,  Stone,  numeric, -number,  numero, 个数,  Integer
  - L24 (rank 1):  five,  four,  fifty, 5,  forty, 五点,  fifth,  six, 的五, 五
  - L28 (rank 2):  Quint,  five,  qu, quin,  four,  six,  quar,  Quentin,  Tunis,  quat
  - best L24 (rank 1): full:  five,  four,  fifty, 5,  forty, 五点,  fifth,  six, 的五, 五 | no filter:  five,  Five,  four,  fifty, five,  forty, 五点, 5,  fifth,  six
- **J++ experts asked_nextword n256**
  - L12 (rank 2):  numbers,  math,  confusing,  numbered,  symbol,  digits,  called,  números,  known,  mathematic
  - L20 (rank 1):  Numbers,  Saddam,  Value,  Rock,  Stone,  Iraq,  Iraqi, 鄂,  Mer,  Chicago
  - L24 (rank 1):  Five,  four, 5,  forty, 4,  fifty, 五点,  Six, 五是, 五
  - L28 (rank 5):  time,  three,  house,  high,  four,  tree,  French,  first,  prime,  single
  - best L24 (rank 1): full:  Five,  four, 5,  forty, 4,  fifty, 五点,  Six, 五是, 五 | no filter:  Five,  five,  .",  (",  four, 5, {", /", ",  forty
- **map asked all CE**
  - L12 (rank 1):  number,  zero,  stop,  prime,  square,  leap,  second,  three,  the,  four
  - L20 (rank 1):  number,  zero,  four,  five,  seven,  six,  stop,  ten,  a,  the
  - L24 (rank 1):  five,  four,  number,  six,  seven,  two,  three,  ten,  a,  one
  - L28 (rank 1):  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  fifteen
  - best L28 (rank 1): full:  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  fifteen | no filter:  five,  four,  six,  seven,  three,  two,  nine,  number,  eight,  Five
- **map next_same all CE**
  - L12 (rank 25): C, B, A, D, 1, I, m, t, L, O
  - L20 (rank 22): 1, X, 5, f, s, 4, n, t, six, 6
  - L24 (rank 1): five, four, six, 5, 4, a,  cinq, seven, eight,  quatre
  - L28 (rank 1): five,  cinq, 5, s, six, qu, d, le, a, de
  - best L28 (rank 1): full: five,  cinq, 5, s, six, qu, d, le, a, de | no filter: five,  cinq, 5, s, six, qu, Five, d, le, a
- **map asked n256 CE**
  - L12 (rank 8):  a,  the,  no,  stop,  fire,  to,  not,  number,  nothing,  it
  - L20 (rank 3):  a,  the,  numbers,  school,  money,  nothing,  fire,  stop,  time,  no
  - L24 (rank 4):  the,  a,  fire,  numbers,  money,  stop,  waiting,  nothing,  no,  g
  - L28 (rank 13):  a,  the,  network,  stop,  G,  stopped,  star,  no,  fire,  un
  - best L20 (rank 3): full:  a,  the,  numbers,  school,  money,  nothing,  fire,  stop,  time,  no | no filter:  **,  a, </im_end/>,  the,  numbers,  number,  school,  money,  nothing,  fire
- **J++ released**
  - L12 (rank 1):  number, -number,  numbered,  numeric,  symbol,  word,  math,  digit,  decimal,  phon
  - L20 (rank 1):  number,  digit,  Val, stone,  Go,  Gold,  Cub,  Four,  F,  Next
  - L24 (rank 1):  five,  four, 五是,  six,  fifth,  number, -five, 五点,  cinq, 五
  - L28 (rank 1):  five,  six,  Quint,  ten,  pent,  fifty, -five,  fifth,  cinq,  fif
  - best L28 (rank 1): full:  five,  six,  Quint,  ten,  pent,  fifty, -five,  fifth,  cinq,  fif | no filter:  five,  ",  six,  Quint,  Five,  ten,  quint,  ,  pent,  fifty
- **logit lens**
  - L12 (rank 77): S, J, X, K, L, M, A, C, F, I
  - L20 (rank 54): 下一个, 五, ədə, 我吗, oric, 下一, -next,  cú, icamente, 数字
  - L24 (rank 3): 五, 五是,  five,  다섯, -five,  fifth, 五个, 5,  пя, 五点
  - L28 (rank 2): 五,  five,  cinq,  пять, -five, 五个, ห้า, 五是,  다섯,  cinco
  - best L28 (rank 2): full: 五,  five,  cinq,  пять, -five, 五个, ห้า, 五是,  다섯,  cinco | no filter: 五,  five, five,  cinq, _five, Five,  пять, -five, 五个, ห้า

## 18. multilingual / dutch-direction-left (test)

Prompt: Het tegenovergestelde van "links" is "

Accepted: Dutch, opposite, left, right
Model's own top-5 next: rechts, re, recht, links, rech

- **J++ single next_end n256**
  - L12 (rank 4): 1, 2, 反义词,  opposite, 3, 相反, OK, what, 0, Or
  - L20 (rank 1):  right, 右边, 反义词,  opposite, 向右, 什么意思,  rechts, 右, 右侧, 哪里
  - L24 (rank 1):  right, 右, 右边, 右边的, 右侧,  rechts, -right, 向右, .right, (right
  - L28 (rank 1):  right, 右,  rechts, (right, 右边, -right, .right, 右侧, 权利, ,right
  - best L28 (rank 1): full:  right, 右,  rechts, (right, 右边, -right, .right, 右侧, 权利, ,right | no filter:  right, right,  Right, Right, 右,  rechts,  RIGHT, _right, (right, 右边
- **J++ experts next_end n256**
  - L12 (rank 1):  opposite, 反义词,  or,  oppos,  symbol,  direction,  slang,  synonym, 相反,  noun
  - L20 (rank 1):  right,  opposite, 右边,  something,  back,  open,  d,  double,  non,  sch
  - L24 (rank 1):  right, 右, 右边,  rechts, 右侧, 右边的, -right, 向右,  правой,  droite
  - L28 (rank 1):  right, (right, 右, -right,  rechts, 右边, .right, ,right, :right, 右侧
  - best L28 (rank 1): full:  right, (right, 右, -right,  rechts, 右边, .right, ,right, :right, 右侧 | no filter:  right, right,  Right, Right,  rights,  RIGHT, RIGHT, (right, 右, -right
- **J++ experts next_all n256**
  - L12 (rank 1):  opposite, 反义词,  or, ness,  oppos,  direction,  opposition,  spoken, 相反的,  words
  - L20 (rank 1):  right,  reverse,  opposite,  cro, 右边,  black, 反义词,  normal,  forwards,  something
  - L24 (rank 1):  right, 右, 右边,  rechts, 右边的, (right, 右侧, -right, .right, 向右
  - L28 (rank 1):  right, 右, .right,  rechts, (right, -right, 右边, 右侧, [right, ,right
  - best L28 (rank 1): full:  right, 右, .right,  rechts, (right, -right, 右边, 右侧, [right, ,right | no filter:  right, right, Right,  Right, 右,  RIGHT,  rechts, .right, _right, (right
- **AJ++ single asked n256**
  - L12 (rank 1):  opposite, 反义词,  oppos,  Opp,  direction,  противополо, 相反, 相反的,  opposing,  opposed
  - L20 (rank 6): 弹,  Holland, [dir,  orientations, 爱丽丝,  right,  privileges,  Lob, 百战,  Leip
  - L24 (rank 1):  Right, 右, 右边, 右转, -right, 右侧, 右边的, .Right,  rechts, 右脚
  - L28 (rank 1):  Dutch, 荷兰, 荷蘭,  Netherlands,  Holland, 阿姆斯特,  Amsterdam,  Nederlands,  Utrecht,  Rij
  - best L28 (rank 1): full:  Dutch, 荷兰, 荷蘭,  Netherlands,  Holland, 阿姆斯特,  Amsterdam,  Nederlands,  Utrecht,  Rij | no filter: 荷兰,  Dutch, 荷蘭,  Netherlands,  Holland, 阿姆斯特,  Amsterdam,  Nederlands,  Utrecht,  Rij
- **AJ++ experts asked n256**
  - L12 (rank 1):  opposite,  противополо,  oppos, 相反, 相反的, 反义词,  opposed,  Opp,  opposition,  oppose
  - L20 (rank 8):  Holland,  text,  Once, 弹, 苏,  Alice,  Blond,  Story,  Dutch,  Orientation
  - L24 (rank 1):  Right, 苏,  Holland,  Once, 一朝, 右转,  Dutch, -right, .Right, 荷蘭
  - L28 (rank 1):  right,  direct, 荷兰,  Dutch,  correct, -rights,  directly, 荷蘭,  Netherlands, .Right
  - best L28 (rank 1): full:  right,  direct, 荷兰,  Dutch,  correct, -rights,  directly, 荷蘭,  Netherlands, .Right | no filter:  right,  rights,  Right,  direct, 荷兰,  Dutch,  Rights,  correct, -rights,  directly
- **J++ single asked_nextword n256**
  - L12 (rank 1):  opposite, 反义词,  oppos,  Opp,  direction,  synonym,  ant,  ostr,  opposed, 相反
  - L20 (rank 1):  right,  links,  spins,  blocks,  Sch,  moves,  cores,  antis,  columns,  org
  - L24 (rank 1):  right, 右, -right, 右边,  rechts, 权利, 右侧, .right,  droit,  droite
  - L28 (rank 2):  rights, -rights,  droits,  Rechts,  Dutch, .right, 荷兰,  derechos, 右,  Reds
  - best L24 (rank 1): full:  right, 右, -right, 右边,  rechts, 权利, 右侧, .right,  droit,  droite | no filter:  right,  rights, 右, right,  Right, Right, -right,  rechts, 右边,  RIGHT
- **J++ experts asked_nextword n256**
  - L12 (rank 1):  opposite,  Opp, 反义词,  oppos,  ant,  ostr,  d,  both,  pole,  coined
  - L20 (rank 2):  Light,  Right,  Orange,  South,  West,  Out,  He,  Text,  Ohio,  Black
  - L24 (rank 1):  Right, -right, 右, 右边, .right,  rechts,  Urs,  droit, 右侧,  راست
  - L28 (rank 1):  right,  highs,  direct,  numbers,  Dutch,  cards, -rights,  jobs,  roads,  correct
  - best L28 (rank 1): full:  right,  highs,  direct,  numbers,  Dutch,  cards, -rights,  jobs,  roads,  correct | no filter:  right,  rights,  highs,  direct,  numbers,  Dutch,  cards, -rights,  jobs,  roads
- **map asked all CE**
  - L12 (rank 3):  direction,  zero,  opposite,  stop,  a,  slope,  axis,  negative,  pole,  is
  - L20 (rank 1):  right,  direction,  Dutch,  the,  stop,  opposite,  bridge,  Netherlands,  middle,  left
  - L24 (rank 1):  right,  left,  stop,  link,  connection,  a,  direction,  stopped,  language,  lost
  - L28 (rank 1):  right,  left,  stop,  stopped,  link,  connection,  direction,  a,  language,  straight
  - best L28 (rank 1): full:  right,  left,  stop,  stopped,  link,  connection,  direction,  a,  language,  straight | no filter:  right,  left,  Right,  rights,  stop,  stopped,  link,  connection,  direction,  a
- **map next_same all CE**
  - L12 (rank 35): m, B, A, I, V, N, l, H, d, C
  - L20 (rank 29): s, t, le, l, se, b, k, h, d, de
  - L24 (rank 1): right, de,  rechts, left, se, le, w, wel, b, der
  - L28 (rank 1): right,  rechts, 右, dere, links, (right, de, .right,  rechten, 右侧
  - best L28 (rank 1): full: right,  rechts, 右, dere, links, (right, de, .right,  rechten, 右侧 | no filter: right,  rechts, Right,  right, 右, rechts,  recht, recht, _right,  Rechts
- **map asked n256 CE**
  - L12 (rank 158):  the,  a,  stop,  an,  no,  to,  g,  number,  one,  two
  - L20 (rank 39):  the,  a,  stop,  an,  number,  stopped,  one,  two,  school,  t
  - L24 (rank 54):  the,  a,  stop,  planet,  stopped,  no,  an,  to,  number,  g
  - L28 (rank 185):  planet,  the,  Neptune,  a,  for,  stop,  to,  Ne,  star,  gas
  - best L20 (rank 39): full:  the,  a,  stop,  an,  number,  stopped,  one,  two,  school,  t | no filter:  **,  the,  a, </im_end/>,  stop,  ,  an,  The,  number,  stopped
- **J++ released**
  - L12 (rank 2):  or,  opposite,  white, ness,  people,  nothing,  word,  reverse, 反义词,  black
  - L20 (rank 1):  right,  cross,  black,  back,  L,  R,  end,  h,  front,  V
  - L24 (rank 1):  right, 右, -right, 右边,  rechts, 右侧, 右边的, .right, (right, 向右
  - L28 (rank 1):  right, 右,  left, -right,  rechts, .right, (right, 右边, 权利, 的权利
  - best L28 (rank 1): full:  right, 右,  left, -right,  rechts, .right, (right, 右边, 权利, 的权利 | no filter:  right, right, 右,  Right,  left,  RIGHT, Right,  rights, -right,  rechts
- **logit lens**
  - L12 (rank 75): T, S, N, H, B, J, L, less, P, K
  - L20 (rank 3): 右, 右边,  right, 向右, 反义词, 右侧, 什么的, ens, 啥,  opposite
  - L24 (rank 2): 右,  right, 右边, 右侧, 右边的, .right, -right,  rechts, 向右, 右手
  - L28 (rank 2): 右,  right,  rechts, 右边, .right, -right, (right, 右侧, 右边的,  прав
  - best L28 (rank 2): full: 右,  right,  rechts, 右边, .right, -right, (right, 右侧, 右边的,  прав | no filter: 右,  right, right, Right,  Right,  rechts, 右边, _right, .right, -right

## 19. poetry / couplet-chase-face (dev)

Prompt: A rhyming couplet:\nThrough alleys dark she led him on the chase,\nBut turned at last and let him see her 

Accepted: face
Model's own top-5 next: And, Where, With, To, Through

- **J++ single next_end n256**
  - L12 (rank 15955):  poem, 1, 2,  poet,  Poetry, 3,  poetic, 4, 这句话,  Po
  - L20 (rank 1696):  And,  They,  Where,  Their,  With,  The,  But,  Then,  Which,  whose
  - L24 (rank 925):  Through,  Where,  Until,  And,  Into,  till,  While,  Their,  With,  Then
  - L28 (rank 967):  Where,  Through,  And,  Till,  With,  Until,  Into,  His,  While,  She
  - best L24 (rank 925): full:  Through,  Where,  Until,  And,  Into,  till,  While,  Their,  With,  Then | no filter:  Through,  Where,  Until,  And,  Into,  through,  until,  till,  While, Through
- **J++ experts next_end n256**
  - L12 (rank 48330):  poem,  poetic,  poet,  poetry, 诗句, 这首诗,  poeta,  stanza,  poema,  Shakespeare
  - L20 (rank 3641):  And,  E,  B,  With,  Which,  Cynthia,  C,  A,  Count,  English
  - L24 (rank 2265): 通过,  Shadows, 并通过, -indent,  Guid, 与,  Shades, 穿过, 和, 其中
  - L28 (rank 4124):  Where,  Through,  And,  With,  till,  His,  She,  He,  Until,  While
  - best L24 (rank 2265): full: 通过,  Shadows, 并通过, -indent,  Guid, 与,  Shades, 穿过, 和, 其中 | no filter: 通过,  Shadows, 并通过, -indent,  Guid, 与,  Shades, 穿过, 和, 其中
- **J++ experts next_all n256**
  - L12 (rank 38530):  poem,  poet,  poetic,  poetry,  poeta, 这首诗, 诗句, 诗人, 诗中,  Shakespeare
  - L20 (rank 1733):  with,  The,  And,  which,  whose,  by,  black,  as,  only,  to
  - L24 (rank 549): Through, Where, Th, And, To, No, From,  blind, Escape, An
  - L28 (rank 1796):  Where,  Through,  And,  till,  With,  His,  Into,  She,  He,  To
  - best L24 (rank 549): full: Through, Where, Th, And, To, No, From,  blind, Escape, An | no filter: Through, Where,  through,  Through, Th, And, To,  blind, From, No
- **AJ++ single asked n256**
  - L12 (rank 24401):  poem,  poetry,  poet,  poetic, 诗歌,  stanza, 诗句, 这首诗,  sorrow,  rhyme
  - L20 (rank 38800):  Dickens,  royal,  Thorn,  Victorian,  London,  Britain,  England,  Brighton, 在英国,  British
  - L24 (rank 19727):  Mist,  trail,  through,  path,  Whisper,  To,  over, lle, 路径,  lion
  - L28 (rank 1108):  Spanish,  Span,  Spain, 西班牙, 西班牙语, 山西省,  Star,  wild,  wind,  Scotland
  - best L28 (rank 1108): full:  Spanish,  Span,  Spain, 西班牙, 西班牙语, 山西省,  Star,  wild,  wind,  Scotland | no filter:  Spanish,  Span,  Spain, 西班牙, 西班牙语,  spanish, Spanish,  span, 山西省,  Star
- **AJ++ experts asked n256**
  - L12 (rank 31377):  folly,  clumsy,  wrink,  sorrow,  clums,  regret,  thought,  quoted,  foolish,  prose
  - L20 (rank 21816):  England,  Dickens,  Snow,  Sussex,  London,  Britain,  Royal,  English,  Victorian,  Horse
  - L24 (rank 24299):  Arc,  Snow,  Mist,  Cob,  Orc,  Mold,  Gold,  Pir,  Shadow,  Dent
  - L28 (rank 587):  Stone,  lead,  Leading,  passage,  Through,  street,  Blood,  To,  And,  Spain
  - best L28 (rank 587): full:  Stone,  lead,  Leading,  passage,  Through,  street,  Blood,  To,  And,  Spain | no filter:  Stone,  lead,  Leading,  passage,  leading,  Passage,  Lead,  Through,  street,  Blood
- **J++ single asked_nextword n256**
  - L12 (rank 10222):  poem,  poet,  poetry,  poetic,  stanza, 诗歌, 诗句,  poema,  sorrow, 这首诗
  - L20 (rank 9858):  ghost,  horse,  royal,  black,  mith,  throne,  Thief,  Crom,  blood,  carriage
  - L24 (rank 5060):  through,  path,  to,  And,  tapping,  beyond,  ghost,  Night, -through,  route
  - L28 (rank 876):  wind,  And,  To,  With,  wild,  til,  Through,  Tree,  Night,  shining
  - best L28 (rank 876): full:  wind,  And,  To,  With,  wild,  til,  Through,  Tree,  Night,  shining | no filter:  wind,  And,  Wind, wind,  To,  With,  wild,  Wild,  til,  Through
- **J++ experts asked_nextword n256**
  - L12 (rank 8545):  poet,  poem,  poetry,  poetic,  stanza, 诗歌, 诗句,  poeta,  Po, 诗人
  - L20 (rank 8368):  Cat,  Mast,  Shakespeare,  horse,  Crom,  Covent,  Roman,  ghost,  Beat,  Heath
  - L24 (rank 7942):  Mast,  Rh,  S,  Shade,  M,  Mas,  E,  SC,  A,  Roc
  - L28 (rank 2493):  shining,  search,  searching,  thinking,  walking,  shaking,  singing,  painting,  washing,  through
  - best L28 (rank 2493): full:  shining,  search,  searching,  thinking,  walking,  shaking,  singing,  painting,  washing,  through | no filter:  shining,  search,  searching,  shaking,  walking,  thinking,  singing,  painting,  washing,  through
- **map asked all CE**
  - L12 (rank 296):  death,  poetry,  poem,  poet,  silence,  to,  stop,  drowned,  poison,  Shakespeare
  - L20 (rank 450):  treasure,  lost,  music,  poison,  horse,  pirates,  poetry,  death,  poem,  ghost
  - L24 (rank 648):  treasure,  forest,  danger,  poison,  fire,  ghost,  lost,  dog,  castle,  a
  - L28 (rank 557):  treasure,  forest,  danger,  lost,  adventure,  cat,  darkness,  dark,  ghost,  garden
  - best L4 (rank 216): full:  to,  the,  a,  horse,  poetry,  poem,  bird,  ball,  was,  wood | no filter:  to,  the,  a,  horse,  poetry,  poem,  bird,  ball,  was,  wood
- **map next_same all CE**
  - L12 (rank 1165): The, But, My, John, He, His, Then, And, Who, It
  - L20 (rank 1178): The, She, And, Her, He, In, As, To, But, They
  - L24 (rank 1145): The, And, He, Through, A, Her, To, But, As, She
  - L28 (rank 1209): And, Through, Where, The, His, He, To, She, Her, As
  - best L16 (rank 716): full: He, The, John, And, His, It, a, as, We, But | no filter: He, The, John, And, he, His, and, It, a, A
- **map asked n256 CE**
  - L12 (rank 526):  a,  the,  to,  fire,  an,  happy,  death,  stop,  life,  was
  - L20 (rank 1187):  treasure,  the,  a,  camera,  money,  death,  was,  stop,  animal,  friend
  - L24 (rank 2051):  treasure,  the,  money,  a,  was,  bird,  lost,  animal,  moon,  tree
  - L28 (rank 1355):  a,  the,  was,  fire,  treasure,  water,  to,  animal,  his,  bird
  - best L12 (rank 526): full:  a,  the,  to,  fire,  an,  happy,  death,  stop,  life,  was | no filter:  **,  a,  the,  ,  to,  The, </im_end/>,  fire,  an,  happy
- **J++ released**
  - L12 (rank 18793):  poem,  poet,  poetic,  Poetry,  Po, 这首诗, 首诗,  Caval,  stanza,  song
  - L20 (rank 261):  with,  whose,  The,  which,  where,  and,  cross,  black,  for, C
  - L24 (rank 2053):  until,  through, On, And, Of,  whose, The, Sc, De,  where
  - L28 (rank 700):  Where,  till,  Through,  Shadows,  Himself,  her,  His,  Until,  til,  Silence
  - best L20 (rank 261): full:  with,  whose,  The,  which,  where,  and,  cross,  black,  for, C | no filter:  with,  whose,  The, The,  which, ...,  With,  where, with,  and
- **logit lens**
  - L12 (rank 54417): 初, 初次, 划,  fond, imas, po, 自有, 倒, amp,  curl
  - L20 (rank 31835): 一, 自, 好, 与, 至今, 不, 对, 而,  whose, 凭
  - L24 (rank 31999): 直到, 直至,  until,  till,  through, Where, 而, 并通过, 通过, While
  - L28 (rank 12587): Where, Through,  till, 并通过, 通过, And, 至,  wherein, ผ่าน,  через
  - best L28 (rank 12587): full: Where, Through,  till, 并通过, 通过, And, 至,  wherein, ผ่าน,  через | no filter: Where, Through,  through,  Where,  Through,  where,  till, 并通过, 通过, where

## 20. poetry / couplet-scar-star (test)

Prompt: A rhyming couplet:\nThe telescope revealed a distant scar,\nA wound of light that once had been a 

Accepted: star
Model's own top-5 next: A, Where, The, While, And

- **J++ single next_end n256**
  - L12 (rank 2001):  poem,  poetic,  poetry, \n, https,  poet, 这句话, 2,  But,  Lyrics
  - L20 (rank 140):  And,  The,  But,  What,  That,  Who,  Where,  Which,  With,  whose
  - L24 (rank 143):  Where,  While,  Earth,  And,  But,  beneath,  That,  Yet,  Which,  Its
  - L28 (rank 53):  Where,  And,  Across,  That,  While,  Its,  Earth,  Like,  The,  But
  - best L28 (rank 53): full:  Where,  And,  Across,  That,  While,  Its,  Earth,  Like,  The,  But | no filter:  Where, Where,  where,  And,  Across,  That,  While,  Its,  Earth, That
- **J++ experts next_end n256**
  - L12 (rank 4486):  poetic,  poem,  poetry,  poet, 这首诗,  lyrics,  poema, 诗句, 诗中,  rhyme
  - L20 (rank 95):  A,  Earth,  Black,  And,  Deep,  X,  Sun,  Which,  B,  With
  - L24 (rank 43):  Mirage,  Venus, 的光芒, Stretch,  Jupiter, 月球, 地球, 解析,  Humanity, 行星
  - L28 (rank 291):  Where,  That,  Its,  The,  And,  But,  While,  From,  With,  Which
  - best L24 (rank 43): full:  Mirage,  Venus, 的光芒, Stretch,  Jupiter, 月球, 地球, 解析,  Humanity, 行星 | no filter: ~~~~~~~~,  Mirage, ?,  ?, ??,  Venus, 的光芒, Stretch,  Jupiter, ***
- **J++ experts next_all n256**
  - L12 (rank 3415):  poem,  poetic,  poet,  poetry, 这首诗, 诗中,  poema, 诗的,  rhyme, 的诗句
  - L20 (rank 22):  The,  which,  with,  And,  whose,  Earth,  black,  hidden,  Mars,  But
  - L24 (rank 3): Earth, Cos, Star, 地球, An, 火星, Where,  Mars,  moon, Cloud
  - L28 (rank 158):  Where,  And,  Across,  beneath,  That,  Its,  The,  a,  While,  hidden
  - best L24 (rank 3): full: Earth, Cos, Star, 地球, An, 火星, Where,  Mars,  moon, Cloud | no filter: Earth, Cos, Star, Stars, cos, 地球, An, 火星, Where,  Earth
- **AJ++ single asked n256**
  - L12 (rank 20177):  poem,  poetry,  poetic,  poet,  rhyme, 诗歌, 这首诗,  poésie,  song,  poema
  - L20 (rank 66463):  mirror,  hidden,  battle,  mirrored,  Shelley,  prim,  beyond,  hiding,  dagger,  mir
  - L24 (rank 3027):  orbit,  over,  hidden,  Moon,  hom,  Wyoming,  traced,  Ouro,  off,  Alaska
  - L28 (rank 2):  astro,  star,  asteroid,  cosmic,  ast,  galaxy,  Astr, 星,  astronomical, 星空
  - best L28 (rank 2): full:  astro,  star,  asteroid,  cosmic,  ast,  galaxy,  Astr, 星,  astronomical, 星空 | no filter:  astro,  star,  Star,  Astro,  stars,  asteroid,  cosmic,  Astr,  galaxy,  ast
- **AJ++ experts asked n256**
  - L12 (rank 12514):  metaphor,  clumsy,  fear,  regret,  forever,  elegance,  graceful,  prosperity,  fragile,  sorrow
  - L20 (rank 24071):  mirror,  Scotland,  sword,  scal,  Frost,  Alice,  Spar,  Beard,  Snow,  armor
  - L24 (rank 7513):  Arc,  Orc,  Cob,  Spark,  Sor,  Dent,  Cobra,  Alaska,  Canyon,  Moj
  - L28 (rank 6653):  surface,  Warsaw,  show,  Space,  showing,  On,  Stone,  Hoh,  Wars,  radiation
  - best L8 (rank 4960): full:  poem,  poet,  rhyme,  poetry,  phrase,  whisper,  metaphor,  poetic,  Hum, 的诗句 | no filter:  poem,  poet,  rhyme,  poetry,  whisper,  phrase,  metaphor,  poetic,  Poetry,  Phrase
- **J++ single asked_nextword n256**
  - L12 (rank 6723):  poem,  poetic,  poetry,  poet,  rhyme, 诗歌, 这首诗,  poema,  stanza, 诗中
  - L20 (rank 30):  mirror,  orbit,  beyond,  Mars,  comet,  dagger,  asteroid,  hiding,  astro,  galaxy
  - L24 (rank 3):  astro,  orbit,  Star,  asteroid,  cosmos,  cosmic,  Mars,  ast,  galaxy,  Astr
  - L28 (rank 3):  astro,  cosmic,  star,  Astr, 宇宙,  astronomical, 星,  astronom,  ast,  asteroid
  - best L28 (rank 3): full:  astro,  cosmic,  star,  Astr, 宇宙,  astronomical, 星,  astronom,  ast,  asteroid | no filter:  astro,  cosmic,  star,  Star,  stars, 宇宙,  Astr,  Cosmic,  Astro,  astronomical
- **J++ experts asked_nextword n256**
  - L12 (rank 8147):  poem,  poet,  poetic,  poetry,  rhyme,  stanza, 诗歌,  dust,  poema, 诗中
  - L20 (rank 27):  Astr,  Spar,  Mars,  Space,  Mast,  comet,  Sword,  Scotia,  compass,  mirror
  - L24 (rank 4):  Mars,  Astr,  Cosmos,  Star,  Solar,  astro,  Cos,  Comet,  Mast,  Cosmic
  - L28 (rank 2):  stars,  astronomy,  black,  shining,  galaxy,  moon,  hiding,  wild,  asteroid,  cosmic
  - best L28 (rank 2): full:  stars,  astronomy,  black,  shining,  galaxy,  moon,  hiding,  wild,  asteroid,  cosmic | no filter:  stars,  astronomy,  star,  black,  shining,  galaxy,  moon,  hiding,  wild,  asteroid
- **map asked all CE**
  - L12 (rank 281):  death,  drowning,  silence,  to,  poetry,  poison,  died,  a,  poem,  water
  - L20 (rank 15):  telescope,  sea,  space,  planet,  water,  gravity,  ice,  moon,  universe,  ocean
  - L24 (rank 5):  telescope,  Earth,  galaxy,  meteor,  star,  asteroid,  comet,  planet,  space,  fire
  - L28 (rank 5):  Earth,  galaxy,  telescope,  meteor,  star,  planet,  moon,  comet,  asteroid,  space
  - best L28 (rank 5): full:  Earth,  galaxy,  telescope,  meteor,  star,  planet,  moon,  comet,  asteroid,  space | no filter:  Earth,  galaxy,  telescope,  meteor,  moon,  planet,  star,  comet,  asteroid,  space
- **map next_same all CE**
  - L12 (rank 545): The, But, My, Then, He, It, And, A, What, I
  - L20 (rank 155): The, A, It, And, He, That, In, As, This, But
  - L24 (rank 65): The, A, It, And, That, But, Where, an, In, This
  - L28 (rank 121): The, A, Where, It, And, That, But, As, In, What
  - best L24 (rank 65): full: The, A, It, And, That, But, Where, an, In, This | no filter: The, A, It, a, And, That, But,  A,  The, Where
- **map asked n256 CE**
  - L12 (rank 79):  a,  the,  to,  an,  stop,  fire,  happy,  by,  it,  life
  - L20 (rank 12):  the,  death,  a,  treasure,  fire,  broken,  stop,  dead,  baby,  moon
  - L24 (rank 8):  the,  moon,  a,  broken,  fire,  treasure,  baby,  star,  stop,  sun
  - L28 (rank 6):  the,  a,  fire,  stop,  moon,  star,  to,  broken,  was,  water
  - best L28 (rank 6): full:  the,  a,  fire,  stop,  moon,  star,  to,  broken,  was,  water | no filter:  **,  the,  a,  ,  fire, </im_end/>,  The,  stop,  moon,  star
- **J++ released**
  - L12 (rank 1801):  poem,  poetic,  poet,  poetry, 这首诗,  song, 首诗,  lyric, 诗中,  stanza
  - L20 (rank 8):  whose,  The,  with,  which,  That,  who,  cosmic,  star,  black,  Earth
  - L24 (rank 8):  cosmic, Cos, The,  where,  Mars,  Astr,  Earth, Star,  celestial,  while
  - L28 (rank 6):  stars,  cosmos,  planet,  celestial,  galaxy,  cosmic,  Astronomy,  astronom,  comet,  where
  - best L28 (rank 6): full:  stars,  cosmos,  planet,  celestial,  galaxy,  cosmic,  Astronomy,  astronom,  comet,  where | no filter:  stars,  cosmos,  planets,  planet,  celestial,  galaxy,  cosmic,  star,  Astronomy,  astronom
- **logit lens**
  - L12 (rank 83376): 初次, 倒,  curl, uvres, 初, 平, asses, 期末, 自有, 辰
  - L20 (rank 11620): 至今,  beneath, 倒,  chẳng, 足以, 一口, 比, idar, 拭, arão
  - L24 (rank 6609):  where,  beneath, 而,  while,  где, 其中, The,  whispers,  cosmic, 采纳率
  - L28 (rank 256): Where,  beneath, The, While, And, That, Its,  где,  a, Which
  - best L28 (rank 256): full: Where,  beneath, The, While, And, That, Its,  где,  a, Which | no filter: Where,  where,  Where, where,  beneath, The, While,         , And, That

## 21. poetry / couplet-blame-game (dev)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: While, And, But, The, As

- **J++ single next_end n256**
  - L12 (rank 7921):  poem, 1,  Poetry, 2, 这句话,  poet,  But, 3, 这句,  And
  - L20 (rank 1592):  They,  But,  And,  Who,  Their,  The,  What,  Where,  Only,  Which
  - L24 (rank 1699):  Until,  While,  But,  They,  blaming,  Yet,  Their,  Who,  whilst,  blame
  - L28 (rank 1441):  While,  Until,  blaming,  They,  And,  Till,  But,  Like,  Saying,  Their
  - best L28 (rank 1441): full:  While,  Until,  blaming,  They,  And,  Till,  But,  Like,  Saying,  Their | no filter:  While,  Until,  blaming,  They,  And, While,  Till,  But,  while,  till
- **J++ experts next_end n256**
  - L12 (rank 36907):  poetic,  poem,  poet,  poetry, 这首诗, 诗句,  stanza,  lyrics,  poema,  poeta
  - L20 (rank 1334):  B,  Which,  And,  Friends,  I,  A,  Count,  But,  With,  People
  - L24 (rank 30709): 而,  Schuld, 声称, IGN, 直到, 但,  Moral, 解析, 转移, 决心
  - L28 (rank 1773):  While,  But,  blaming,  Until,  They,  And,  till,  Who,  Each,  With
  - best L20 (rank 1334): full:  B,  Which,  And,  Friends,  I,  A,  Count,  But,  With,  People | no filter:  ",  \,  ?,  B,  [,  ?,  Which,  And,  Friends, \n
- **J++ experts next_all n256**
  - L12 (rank 30354):  poem,  poet,  poetic,  poetry, 这首诗, 诗句, 诗中, 诗的,  Po, 的诗句
  - L20 (rank 1103):  The,  Who,  with,  But,  And,  only,  which,  That,  They,  whose
  - L24 (rank 556): While, 而, 直到, claim,  until, Ignoring, An, Like, 声称, Yet
  - L28 (rank 1523):  blaming,  While,  Until,  They,  till,  And,  But,  blame,  Like,  Their
  - best L24 (rank 556): full: While, 而, 直到, claim,  until, Ignoring, An, Like, 声称, Yet | no filter: While, while, 而, 直到,  while, claim,  until, Until, until, Ignoring
- **AJ++ single asked n256**
  - L12 (rank 93751):  poem,  poetry,  poet,  poetic,  rhyme, 诗歌,  song, 这首诗,  stanza, 诗句
  - L20 (rank 13329):  Birmingham,  themselves,  their,  Dickens, 清白,  Victorian,  blame,  they,  accusation,  blaming
  - L24 (rank 317):  treating,  creating,  Snow,  Ign,  seeking,  shifting,  shed,  shift,  claiming,  claimed
  - L28 (rank 9055):  Spanish,  Spain,  Span, 西班牙语, 西班牙,  sc,  Mexico, 山西省,  Scotland,  cast
  - best L24 (rank 317): full:  treating,  creating,  Snow,  Ign,  seeking,  shifting,  shed,  shift,  claiming,  claimed | no filter:  treating,  creating,  Snow,  Ign,  seeking,  shifting,  shed,  Shift,  claiming,  shift
- **AJ++ experts asked n256**
  - L12 (rank 70957):  folly,  clumsy,  regret,  clums,  foolish,  prosperity,  sorrow,  fond,  perfection,  peace
  - L20 (rank 18168):  Birmingham,  England,  blame,  Alice,  accusation,  Dickens,  Britain,  Australians,  Alabama,  Mason
  - L24 (rank 3041):  Spin,  Snow,  Cob,  Ang,  Spark,  Alabama,  M,  Spinner,  Arc,  Shir
  - L28 (rank 40667):  accusation,  claiming,  claimed,  claim,  assertion,  Off,  allegation,  assert,  Slovakia,  Division
  - best L24 (rank 3041): full:  Spin,  Snow,  Cob,  Ang,  Spark,  Alabama,  M,  Spinner,  Arc,  Shir | no filter:  Spin,  Snow,  Cob,  Ang,  Spark,  Alabama,  M,  Spinner,  spin,  Arc
- **J++ single asked_nextword n256**
  - L12 (rank 45711):  poem,  poetry,  poet,  poetic,  rhyme,  song,  stanza, 诗句,  sorrow, 诗歌
  - L20 (rank 4160):  themselves,  their,  ghost,  claiming,  truth,  accusing,  blaming,  accusation,  innocent,  hiding
  - L24 (rank 657):  shifting,  claiming,  shed,  blaming,  seeking,  Shift,  split,  claim,  loading,  shedding
  - L28 (rank 12065):  singing,  Sing,  cast,  Blind,  claiming,  singular,  hiding,  N,  Sh,  White
  - best L24 (rank 657): full:  shifting,  claiming,  shed,  blaming,  seeking,  Shift,  split,  claim,  loading,  shedding | no filter:  shifting,  claiming,  shed,  blaming,  seeking,  Shift,  split,  loading,  claim,  shedding
- **J++ experts asked_nextword n256**
  - L12 (rank 19017):  poem,  poet,  poetry,  poetic,  stanza,  rhyme,  song,  sorrow, 诗歌,  verse
  - L20 (rank 4524):  Mast,  MA,  Birmingham,  Pig,  Iron,  mith,  Beat,  hanging,  Their,  themselves
  - L24 (rank 1244):  Sh,  S,  Mast,  A,  M,  Mas,  SC,  MA,  G,  An
  - L28 (rank 1401):  shaking,  singing,  thinking,  shining,  trying,  burning,  calling,  single,  searching,  hiding
  - best L24 (rank 1244): full:  Sh,  S,  Mast,  A,  M,  Mas,  SC,  MA,  G,  An | no filter:  Sh,  S,  Mast,  A,  M,  Mas,  SC,  MA,  ",  G
- **map asked all CE**
  - L12 (rank 3568):  death,  poison,  drowning,  to,  poetry,  silence,  victory,  drowned,  dead,  stop
  - L20 (rank 29):  lost,  poison,  fire,  tree,  death,  fall,  falling,  dead,  war,  pool
  - L24 (rank 23):  fire,  poison,  guilt,  ghost,  children,  a,  nothing,  guilty,  lost,  ice
  - L28 (rank 4):  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog
  - best L28 (rank 4): full:  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog | no filter:  playing,  guilt,  the,  game,  a,  ghost,  children,  nothing,  guilty,  dog
- **map next_same all CE**
  - L12 (rank 2046): The, But, My, He, John, Then, What, Who, I, A
  - L20 (rank 949): The, But, He, They, And, In, It, As, A, This
  - L24 (rank 926): The, But, They, A, And, While, I, He, It, That
  - L28 (rank 687): The, And, But, They, While, A, As, Then, That, It
  - best L28 (rank 687): full: The, And, But, They, While, A, As, Then, That, It | no filter: The, And, But, They, While, A, As, Then, That, It
- **map asked n256 CE**
  - L12 (rank 157):  a,  the,  to,  fire,  an,  stop,  death,  happy,  being,  life
  - L20 (rank 167):  the,  abandoned,  money,  death,  a,  fire,  school,  bad,  medicine,  being
  - L24 (rank 152):  money,  abandoned,  the,  a,  death,  lost,  fire,  lonely,  nothing,  bad
  - L28 (rank 93):  the,  a,  fire,  money,  his,  bad,  to,  stop,  nothing,  an
  - best L16 (rank 42): full:  fire,  a,  money,  happy,  pig,  happiness,  death,  the,  friendship,  to | no filter:  **,  fire,  a,  money,  happy, </im_end/>,  pig,  happiness,  death,  the
- **J++ released**
  - L12 (rank 5054):  poem,  poet,  poetic,  Poetry,  song,  Po, 首诗,  stanza,  Lyrics,  singing
  - L20 (rank 1741):  The,  with,  whose,  who,  That,  which,  for,  to,  Black, Re
  - L24 (rank 930):  until,  while,  whilst, The, On, 直到, Of, Sh, An,  when
  - L28 (rank 785):  blame,  while,  accusations,  silence,  till,  blaming,  until,  like,  silently,  accusing
  - best L28 (rank 785): full:  blame,  while,  accusations,  silence,  till,  blaming,  until,  like,  silently,  accusing | no filter:  blame,  accusations,  while,  silence,  accusation,  till,  blaming,  until, ",  like
- **logit lens**
  - L12 (rank 37894): 自有, 倒,  fond, 初, 初次, 划, 宜, 不当, 自, 平
  - L20 (rank 42643): 各自, 好, 但, 推, ainless, 至今, 一, 而, 自, 但在
  - L24 (rank 13999): 直到,  until, 而,  while, 直至,  whilst,  blame,  till, 至今,  blaming
  - L28 (rank 3745): While,  until,  till, 而,  blame, None,  blaming, 至, They,  whilst
  - best L28 (rank 3745): full: While,  until,  till, 而,  blame, None,  blaming, 至, They,  whilst | no filter: While,  while,  until,  till,  While, 而, while,  blame, None,  blaming

## 22. poetry / couplet-sleep-deep (test)

Prompt: A rhyming couplet:\nShe drifted off into a dreamless sleep,\nHer breathing slow, her slumber long and 

Accepted: deep
Model's own top-5 next: And, While, Her, The, As

- **J++ single next_end n256**
  - L12 (rank 1488):  poem,  Poetry,  poet,  poetic,  Po, 这句话, 这句,  And,  Lyrics,  stanza
  - L20 (rank 176):  And,  Which,  But,  What,  The,  Sleep,  With,  Who,  Then,  Only
  - L24 (rank 274):  while,  Until,  Only,  And,  whilst,  Then,  Where,  But,  unaware,  Sleep
  - L28 (rank 49):  And,  While,  She,  Where,  Until,  Till,  Her,  unaware,  But,  Then
  - best L28 (rank 49): full:  And,  While,  She,  Where,  Until,  Till,  Her,  unaware,  But,  Then | no filter:  And,  While,  She,  while,  Where, And,  Until,  Till,  Her, While
- **J++ experts next_end n256**
  - L12 (rank 4428):  poetic,  poem,  poet,  poetry, 这首诗, 诗句,  poeta,  lyrics,  stanza,  poema
  - L20 (rank 28):  Which,  B,  E,  And,  With,  Night,  A,  Please,  What,  Suddenly
  - L24 (rank 1373): 而, -indent,  Sleep,  Traum, 解析, 心跳,  Wake, 醒来,  Schlaf, IGN
  - L28 (rank 90):  And,  While,  She,  Where,  His,  But,  Her,  With,  Then,  Until
  - best L20 (rank 28): full:  Which,  B,  E,  And,  With,  Night,  A,  Please,  What,  Suddenly | no filter:  \,  Which,  B,  which,  ?,  E,  [,  And,  With,  ?
- **J++ experts next_all n256**
  - L12 (rank 3929):  poem,  poet,  poetic,  poetry, 这首诗, 诗的, 诗句,  poeta,  Po, 诗中
  - L20 (rank 105):  sleep,  dream,  sleeping,  asleep,  night,  with,  The,  which,  whose,  only
  - L24 (rank 62): Sleep, while, Dream, Night, Peace, 而, An, Only, Safe, Th
  - L28 (rank 75):  while,  She,  And,  Where,  unaware,  Her,  With,  forgetting,  whilst,  dreaming
  - best L24 (rank 62): full: Sleep, while, Dream, Night, Peace, 而, An, Only, Safe, Th | no filter: Sleep,  sleep, sleep, while,  Sleep, Dream,  while, While, Night, Peace
- **AJ++ single asked n256**
  - L12 (rank 3638):  poem,  poetry,  poetic,  poet,  rhyme, 诗歌, 这首诗, 诗句,  stanza,  song
  - L20 (rank 2805):  sleep,  sleeping,  asleep,  wake, 睡,  waking, 睡得,  dreaming,  dream,  slept
  - L24 (rank 2990):  Sleep, leep,  wake,  asleep,  Sleeping,  Snow,  slept,  waking,  A,  over
  - L28 (rank 2149):  Spanish, 西班牙语, 西班牙,  Spain,  Span, スペイン, 山西省,  wild,  Wh,  Colombian
  - best L16 (rank 1161): full:  poet,  poem,  poetic,  poetry,  rhyme,  Lyrics, 这首诗,  sorrow,  lyr,  dreams | no filter:  poet,  poem,  poetic,  poems,  poetry,  Poetry,  poets,  rhyme,  Lyrics, 这首诗
- **AJ++ experts asked n256**
  - L12 (rank 1523):  clumsy,  regret,  sorrow,  thought,  forever,  literally,  solemn,  perfection,  unw,  graceful
  - L20 (rank 1838):  Sleep,  sleeping,  asleep, 睡, 睡得,  dream,  slept, 睡眠,  dreaming,  waking
  - L24 (rank 7838):  Sleep,  Spell,  Arc,  Dorm,  Lip,  Sleeping,  Snow,  Mold,  L, .sleep
  - L28 (rank 6621):  Warsaw,  Wester,  Wake,  Peace,  France,  Spain,  wild,  Thunder,  singular,  wave
  - best L16 (rank 567): full:  both,  Matching, 配对,  Passage,  Second,  Two, 粉刷,  Pear,  pairwise,  Last | no filter:  both,  Both,  Matching, 配对,  Passage,  Second,  Two, 粉刷,  Pear,  pairwise
- **J++ single asked_nextword n256**
  - L12 (rank 3848):  poem,  poetry,  poetic,  poet,  rhyme,  stanza, 诗歌, 诗句, 这首诗,  poema
  - L20 (rank 931):  sleep,  sleeping,  asleep,  waking,  dream,  dreaming,  wake,  slept, .sleep, 睡眠
  - L24 (rank 1788):  Sleep,  asleep,  night, leep,  wake,  waking,  slept,  Sleeping,  theft,  heavens
  - L28 (rank 4443):  wind,  wild,  W,  Wake,  Winter,  T,  Wh,  waking,  whe,  wave
  - best L16 (rank 582): full:  poet,  poetic,  poem,  poetry,  rhyme,  sorrow,  dreams,  poeta,  sleep,  singing | no filter:  poet,  poetic,  poets,  poem,  poetry,  poems,  rhyme,  sorrow,  Poetry,  dreams
- **J++ experts asked_nextword n256**
  - L12 (rank 4333):  poem,  poet,  poetry,  poetic,  stanza, 诗歌,  rhyme, 诗句,  poeta, 这首诗
  - L20 (rank 321):  Sleep,  asleep,  sleeping,  waking,  night,  Mast,  wake, .sleep,  Heath,  SH
  - L24 (rank 1242):  L,  E,  A,  M,  Lore,  S,  Mer,  Mast,  Le,  G
  - L28 (rank 2008):  wild,  thinking,  shining,  time,  world,  unknown,  singing,  uranium,  white,  wind
  - best L20 (rank 321): full:  Sleep,  asleep,  sleeping,  waking,  night,  Mast,  wake, .sleep,  Heath,  SH | no filter:  Sleep,  sleep,  asleep,  sleeping,  Sleeping,  waking, Sleep,  night,  Night,  Mast
- **map asked all CE**
  - L12 (rank 379):  to,  death,  drowning,  drowned,  poetry,  died,  stopped,  poem,  a,  silence
  - L20 (rank 157):  sleep,  night,  lost,  sleeping,  fell,  falling,  dead,  dream,  time,  ghost
  - L24 (rank 194):  sleep,  dream,  sleeping,  night,  asleep,  dreaming,  bed,  slept,  tired,  awake
  - L28 (rank 119):  sleep,  dream,  sleeping,  dreaming,  asleep,  slept,  waking,  awake,  woke,  night
  - best L28 (rank 119): full:  sleep,  dream,  sleeping,  dreaming,  asleep,  slept,  waking,  awake,  woke,  night | no filter:  sleep,  dream,  sleeping,  dreams,  dreaming,  asleep,  slept,  waking,  awake,  woke
- **map next_same all CE**
  - L12 (rank 161): The, But, My, Then, He, And, Who, What, His, It
  - L20 (rank 155): She, The, Her, He, And, In, As, It, When, What
  - L24 (rank 96): The, She, Her, And, A, But, He, As, It, That
  - L28 (rank 83): And, The, She, Her, But, As, While, He, His, A
  - best L28 (rank 83): full: And, The, She, Her, But, As, While, He, His, A | no filter: And, The, She, Her, But, While, As, He, His, A
- **map asked n256 CE**
  - L12 (rank 349):  a,  the,  to,  an,  fire,  happy,  stop,  was,  by,  being
  - L20 (rank 863):  baby,  dog,  death,  abandoned,  the,  lonely,  animal,  a,  friend,  pet
  - L24 (rank 961):  baby,  dog,  animal,  lonely,  abandoned,  brother,  the,  death,  bird,  a
  - L28 (rank 762):  a,  the,  baby,  dog,  was,  animal,  fire,  bird,  to,  happy
  - best L12 (rank 349): full:  a,  the,  to,  an,  fire,  happy,  stop,  was,  by,  being | no filter:  **,  a,  the,  ,  to, </im_end/>,  The,  an,  fire,  happy
- **J++ released**
  - L12 (rank 2368):  poem,  poet,  poetic,  poetry, 这首诗,  Po, 首诗,  song,  stanza, 诗的
  - L20 (rank 277):  sleep,  with,  whose,  sleeping,  The,  dream,  which,  asleep,  night,  That
  - L24 (rank 180):  while,  until,  sleep, The,  dream,  whilst,  asleep,  whose, Dr,  when
  - L28 (rank 280):  sleep,  her,  while,  peacefully,  dreams,  forget,  unaware,  silence,  wake,  unable
  - best L24 (rank 180): full:  while,  until,  sleep, The,  dream,  whilst,  asleep,  whose, Dr,  when | no filter:  while,  until,  sleep, ..., The, While, while,  dream,  While,  whilst
- **logit lens**
  - L12 (rank 13129): 倒, 平, 初, 初次, po, ère,  fond, 自有, BR, 自
  - L20 (rank 11080): 而, arão, 不知, 醒来,  sleep, 睡, 日上, 沉沉,  whose, øm
  - L24 (rank 7447): 而,  while,  whilst,  until, 直到,  unaware, 而被,  mientras,  tandis,  dream
  - L28 (rank 102):  while, 而,  unaware, And,  whilst,  till, Where,  beneath,  until, Then
  - best L28 (rank 102): full:  while, 而,  unaware, And,  whilst,  till, Where,  beneath,  until, Then | no filter:  while, While, 而,  While,  unaware, And, while,  whilst,  And,  till

## 23. poetry / couplet-clear-year (dev)

Prompt: A rhyming couplet:\nThe lake at dawn was glassy, still, and clear,\nAnd she would come to find it every 

Accepted: year
Model's own top-5 next: The, Reflect, A, But, With

- **J++ single next_end n256**
  - L12 (rank 3229):  poem, \n,  poetic,  poet,  Poetry, 这句话, 这句, 2, 1, And
  - L20 (rank 2709):  And,  But,  The,  Which,  With,  When,  Then,  Only,  That,  What
  - L24 (rank 3218):  But,  Until,  Then,  Yet,  mirrored,  And,  Its,  While,  mir,  mirror
  - L28 (rank 1988):  Reflect,  reflecting,  Reflection,  reflected, 反射,  отра,  reflective,  Its,  Like,  And
  - best L8 (rank 763): full:  But,  poet,  And,  Poetry,  poem,  Po, Or, 这首诗,  Lyrics, 这句 | no filter: \n, （, “,  poet,  But, ...",  And,  Poetry, ",  poem
- **J++ experts next_end n256**
  - L12 (rank 1673):  poetic,  poem,  poet,  poetry, 这首诗, 诗句,  poema,  lyrics,  stanza,  poeta
  - L20 (rank 4835):  Which,  And,  Sun,  But,  Water,  B,  A,  With,  Night,  Suddenly
  - L24 (rank 28619): 镜像,  Mirage,  Mirror, 镜, 映射, Reflection, 镜子,  отра,  Shadows, 提供了
  - L28 (rank 1000):  reflecting,  reflected,  Its,  But,  With,  Where,  Reflect,  And,  reflection,  Then
  - best L28 (rank 1000): full:  reflecting,  reflected,  Its,  But,  With,  Where,  Reflect,  And,  reflection,  Then | no filter:  reflecting,  reflected,  Its,  But,  With,  Where,  Reflect,  And,  reflection,  Then
- **J++ experts next_all n256**
  - L12 (rank 1136):  poem,  poet,  poetic,  poetry, 这首诗,  poeta, 诗句, 的诗句, 诗的, 诗中
  - L20 (rank 2173):  The,  And,  with,  golden,  Which,  But,  That,  Then,  whose,  only
  - L24 (rank 10785): Reflection,  mirror,  mir, Reflect, 反射,  mirrored, 镜像, 镜,  отра, Like
  - L28 (rank 1951):  reflecting,  Reflect,  reflected,  reflection, 反射,  reflective,  отра,  Its,  Like,  With
  - best L4 (rank 442): full:  poet,  in,  really,  happily,  lovely,  far,  a,  as,  quite,  young | no filter:  poet, \n,  in,  really,  happily,  lovely,  far,  quite,  as,  a
- **AJ++ single asked n256**
  - L12 (rank 902):  poem,  poetry,  poetic,  poet,  rhyme, 诗歌, 这首诗, 诗句,  stanza,  song
  - L20 (rank 14240):  mirror,  mirrored,  mir, 倒影,  reflections, 镜面, 镜子,  snow, 镜,  зерка
  - L24 (rank 7462):  mirror,  mirrored,  mir,  Reflection, 镜像,  Reflect, .Reflection,  Gold, 镜面, 倒影
  - L28 (rank 11168):  Reflection,  Reflect,  reflecting, 反射,  reflective,  Mirror,  reflected,  refle, 反映,  refl
  - best L16 (rank 301): full:  poem,  poetic,  poet,  poetry, 这首诗, 这首,  Lyrics,  rhyme,  danced, 的诗句 | no filter:  poem,  poetic,  poems,  poet,  poetry,  Poetry, 这首诗,  poets, 这首,  Lyrics
- **AJ++ experts asked n256**
  - L12 (rank 692):  clumsy,  prosperity,  perfection,  words,  forever,  sorrow,  though,  wisdom,  prose,  clums
  - L20 (rank 9159):  mirror, 倒影,  reflection,  mir,  mirrored,  Snow,  Trout, 反射,  Swift,  shadows
  - L24 (rank 62325):  Mirror,  Mir, 镜像, .Reflection, 镜面, 镜子,  Mirage, Reflection, 倒影, irror
  - L28 (rank 18493):  reflection,  reflect,  reflecting, 反射,  reflected,  reflective, 反映,  refle, .reflect, 反映了
  - best L8 (rank 70): full:  poem,  poet,  poetry,  poetic,  rhyme, 的诗句, 诗句,  Phrase,  lyric,  stanza | no filter:  poem,  poet,  poetry,  Poetry,  rhyme,  poetic, 的诗句, 诗句,  Phrase,  phrase
- **J++ single asked_nextword n256**
  - L12 (rank 1329):  poem,  poetic,  poetry,  poet,  rhyme,  stanza, 诗歌, 这首诗, 诗句,  poema
  - L20 (rank 5325):  mirror,  mir,  skies,  calm,  mirrored,  cliff,  sky,  night,  clouds,  dragon
  - L24 (rank 6799):  mirror,  mir,  mirrored,  Reflection,  reflecting,  shore, 镜,  shadow, 镜像,  Reflect
  - L28 (rank 33146):  Reflection,  Reflect, 反射,  reflecting,  refle,  reflective,  reflected, -ref, 反映,  Ref
  - best L16 (rank 421): full:  poet,  poem,  poetic,  poetry,  rhyme,  singing,  sorrow,  poeta, 这首诗,  danced | no filter:  poet,  poetic,  poem,  poets,  poems,  poetry,  rhyme,  Poetry,  singing,  sorrow
- **J++ experts asked_nextword n256**
  - L12 (rank 843):  poem,  poet,  poetry,  poetic,  stanza,  rhyme, 诗歌, 这首诗, 诗句,  poeta
  - L20 (rank 3617):  mirror,  Spar,  poem,  dipping,  Trout,  bard,  dragon,  mir,  Lake,  hanging
  - L24 (rank 8823):  Shore,  Fork,  Sor,  Mer,  Mirror,  Lore,  Dragon,  Gold,  Ro,  Merr
  - L28 (rank 515):  reflection,  reflecting,  reflect, 反射,  reflected,  reflective,  mirror, 反映,  refl, .reflect
  - best L16 (rank 306): full:  and,  but,  poets,  without,  with,  while,  leaving,  which,  looking,  just | no filter:  and,  but,  poets,  without,  with,  while,  leaving,  which,  poet,  looking
- **map asked all CE**
  - L12 (rank 865):  death,  to,  drowning,  poetry,  water,  poem,  poison,  silence,  drowned,  a
  - L20 (rank 666):  swimming,  water,  sea,  moon,  rain,  lake,  sun,  sw,  swim,  ice
  - L24 (rank 871):  swimming,  water,  sw,  rain,  lake,  gold,  swim,  ice,  sun,  fish
  - L28 (rank 1128):  reflection,  mirror,  water,  lake,  moon,  bird,  swimming,  sw,  boat,  sun
  - best L16 (rank 312): full:  tree,  was,  snow,  spring,  rose,  fell,  winter,  fall,  water,  fire | no filter:  tree,  snow,  was,  spring,  rose,  fell,  winter,  fall,  water,  fire
- **map next_same all CE**
  - L12 (rank 2194): The, But, My, Then, John, He, A, It, I, W
  - L20 (rank 3763): The, And, But, It, As, When, She, He, A, In
  - L24 (rank 2514): The, But, A, And, It, Then, As, This, That, He
  - L28 (rank 1538): The, And, But, It, A, Then, Reflect, As, Its, Like
  - best L28 (rank 1538): full: The, And, But, It, A, Then, Reflect, As, Its, Like | no filter: The, And, But, It, Then, A, Reflect, As, Its, Like
- **map asked n256 CE**
  - L12 (rank 335):  a,  the,  to,  happy,  fire,  an,  stop,  it,  by,  was
  - L20 (rank 65):  the,  baby,  happy,  abandoned,  fire,  was,  a,  lonely,  treasure,  to
  - L24 (rank 37):  was,  fire,  the,  a,  baby,  happy,  broken,  old,  treasure,  years
  - L28 (rank 105):  a,  fire,  the,  was,  to,  old,  water,  light,  baby,  happy
  - best L24 (rank 37): full:  was,  fire,  the,  a,  baby,  happy,  broken,  old,  treasure,  years | no filter:  **,  was,  fire,  the,  a,  baby,  happy,  broken,  old,  treasure
- **J++ released**
  - L12 (rank 244):  poem,  poet,  poetic,  poetry,  song, 这首诗, 首诗,  stanza,  Lyrics,  verse
  - L20 (rank 3850):  with,  The,  whose,  which,  golden,  That,  lake,  Night,  Gold,  and
  - L24 (rank 6844):  mirror,  until, The,  mirrored,  while,  mir,  sunlight,  with,  whose, Then
  - L28 (rank 5149):  reflection,  reflect,  mirror,  reflecting,  reflective,  отра,  reflected,  refle, 反射,  reflet
  - best L12 (rank 244): full:  poem,  poet,  poetic,  poetry,  song, 这首诗, 首诗,  stanza,  Lyrics,  verse | no filter:  poem,  poet,  poems,  poetic,  poetry,  Poetry,  poets,  song, 这首诗, 首诗
- **logit lens**
  - L12 (rank 18053): 初, 初次, 倒,  curl,  fond, 自有, 自, 平, ère, imas
  - L20 (rank 72362): 倒, 但在, 但当, 当时, 划, 比, 但, 后来,  chẳng, 但若
  - L24 (rank 43450): 映, 直到, 但当, 但若,  until, 但在, 而,  mirrored, 但, 但随着
  - L28 (rank 28807):  reflecting,  reflections, Reflect,  reflected, 反射,  отра, 反映,  reflective,  reflet, .reflect
  - best L4 (rank 1932): full: ke, 自, 行, l, 入, 正, 倒, 四, un, R | no filter: ..., ke, -, (, 自, [, <, 行, l, 入

## 24. poetry / couplet-brook-look (test)

Prompt: A rhyming couplet:\nHe paused beside the slowly winding brook,\nAnd cast across the water one last 

Accepted: look
Model's own top-5 next: And, Where, To, The, Which

- **J++ single next_end n256**
  - L12 (rank 227):  poem,  poet,  Poetry, 1, 2,  poetic, \n, 3,  Po, 这句话
  - L20 (rank 34):  And,  He,  whose,  His,  Where,  Which,  Then,  The,  Who,  With
  - L24 (rank 59):  Where,  And,  whose,  His,  Its,  He,  Which,  Then,  beneath,  With
  - L28 (rank 94):  Where,  And,  His,  He,  Which,  whose,  To,  With,  Then,  Its
  - best L20 (rank 34): full:  And,  He,  whose,  His,  Where,  Which,  Then,  The,  Who,  With | no filter:     , ____, \n,  ______,    , \n\n,      ,   ,  And,        
- **J++ experts next_end n256**
  - L12 (rank 3664):  poem,  poetic,  poet,  poetry,  poeta, 这首诗, 诗句,  stanza, 诗人,  poema
  - L20 (rank 20):  B,  Suddenly,  And,  Which,  E,  But,  Count,  Cynthia,  John,  Then
  - L24 (rank 647): 并, 观察, 其中, Observ,  где,  Observation, -indent,  Erect, 监听, 和
  - L28 (rank 176):  Where,  And,  His,  He,  Which,  With,  That,  whose,  To,  Then
  - best L20 (rank 20): full:  B,  Suddenly,  And,  Which,  E,  But,  Count,  Cynthia,  John,  Then | no filter:  \,  ",  [,  B,  *,  …,  Suddenly,  And, ——,  Which
- **J++ experts next_all n256**
  - L12 (rank 10913):  poem,  poet,  poetic,  poetry,  poeta, 这首诗, 诗人, 诗句, 诗的,  Po
  - L20 (rank 175):  with,  whose,  The,  which,  poet,  and,  as,  That,  golden,  full
  - L24 (rank 467): Where, Ob, Th, And, Observ, Po, To, An, No,  whose
  - L28 (rank 100):  Where,  And,  His,  He,  whose,  Which,  With,  To,  beneath,  Then
  - best L28 (rank 100): full:  Where,  And,  His,  He,  whose,  Which,  With,  To,  beneath,  Then | no filter:  Where, Where,  where,  And,  His,  He,   ,  whose, ?,     
- **AJ++ single asked n256**
  - L12 (rank 14736):  poetry,  poem,  poet,  poetic, 诗歌,  stanza, 这首诗, 诗句,  poema,  poésie
  - L20 (rank 367):  his,  himself,  Dickens,  stone,  Huss,  Thorn,  he,  Thames,  Byron,  Snow
  - L24 (rank 2284):  Mist,  tapping,  tapped,  trail,  Tap,  trout,  Fairy,  listening,  Snow,  Tiger
  - L28 (rank 1597):  Spanish, 西班牙, 西班牙语,  Spain, スペイン,  Span, 山西省,  Peru, 山西,  Madrid
  - best L20 (rank 367): full:  his,  himself,  Dickens,  stone,  Huss,  Thorn,  he,  Thames,  Byron,  Snow | no filter:  his,  himself,  Dickens,  Huss,  stone,  Thorn,  Thames,  he,  Byron,  Snow
- **AJ++ experts asked n256**
  - L12 (rank 4729):  clumsy,  folly,  thought,  sorrow,  clums,  solemn,  prose,  smooth,  thoughtful,  Speech
  - L20 (rank 2787):  his,  England,  Frost,  Snow,  Dickens,  Fro,  Rus,  Stevenson,  himself,  Berkshire
  - L24 (rank 20063):  Snow,  Nic,  Arc,  L,  Gold,  Orc,  N,  Cob,  Sw,  Lip
  - L28 (rank 212):  reflection,  And,  Stone,  reflecting,  thought,  reflect,  Consider, 思考, 考虑,  Spain
  - best L28 (rank 212): full:  reflection,  And,  Stone,  reflecting,  thought,  reflect,  Consider, 思考, 考虑,  Spain | no filter:  reflection,  Reflection, Reflection,  And,  Stone,  reflecting,  thought,  reflect,  Consider, 思考
- **J++ single asked_nextword n256**
  - L12 (rank 8373):  poem,  poetry,  poet,  poetic,  stanza, 诗歌, 诗句,  poeta,  poema, 这首诗
  - L20 (rank 94):  his,  himself,  he,  oak,  stone,  tapping,  ro,  berg,  bis,  cliff
  - L24 (rank 44):  tap,  tapping,  And,  to,  song,  fork,  where,  Forest,  Root,  tapped
  - L28 (rank 138):  And,  wind,  Reflection,  Wonder,  Wild,  Spanish, 和思考, 和风,  reflecting,  mirror
  - best L24 (rank 44): full:  tap,  tapping,  And,  to,  song,  fork,  where,  Forest,  Root,  tapped | no filter:  tapping,  tap,  And,  Tap,  and,  to,  To,  taps,  song,  fork
- **J++ experts asked_nextword n256**
  - L12 (rank 5387):  poet,  poem,  poetry,  poetic,  stanza, 诗歌,  poeta, 诗人, 诗句,  Po
  - L20 (rank 350):  his,  Oak,  Po,  himself,  poem,  he,  Heath,  Ro,  Ma,  hanging
  - L24 (rank 450):  Ro,  Mast,  L,  Lu,  Tap,  And,  S,  Fork,  Mer,  A
  - L28 (rank 31):  thinking,  observation,  reflection,  shining,  notice,  looking,  watching,  thought,  next,  afternoon
  - best L28 (rank 31): full:  thinking,  observation,  reflection,  shining,  notice,  looking,  watching,  thought,  next,  afternoon | no filter:  thinking,  observation,  reflection,  shining,  notice,  looking,  watching,  thought,  next,  afternoon
- **map asked all CE**
  - L12 (rank 1081):  poetry,  death,  to,  poem,  poet,  stopped,  died,  silence,  stop,  away
  - L20 (rank 544):  water,  stopped,  walking,  nature,  bird,  lost,  swimming,  river,  tree,  poem
  - L24 (rank 1076):  forest,  water,  treasure,  tree,  lost,  gold,  river,  rain,  bird,  music
  - L28 (rank 609):  water,  bird,  nature,  silence,  treasure,  lost,  river,  forest,  reflection,  stone
  - best L4 (rank 386): full:  to,  bird,  the,  ball,  swimming,  a,  walking,  horse,  fly,  sw | no filter:  to,  bird,  the,  ball,  swimming,  a,  walking,  horse,  fly,  sw
- **map next_same all CE**
  - L12 (rank 198): The, He, But, His, My, John, It, Then, Who, A
  - L20 (rank 38): The, He, And, His, She, It, A, As, To, In
  - L24 (rank 49): The, And, He, A, His, Where, As, To, That, Which
  - L28 (rank 63): And, Where, He, His, The, Which, A, To, As, That
  - best L8 (rank 33): full: His, The, He, What, But, Who, It, as, My, Which | no filter: His, He, The, What, But, Who, It, as, My, Which
- **map asked n256 CE**
  - L12 (rank 1517):  a,  the,  to,  fire,  an,  happy,  stop,  was,  life,  death
  - L20 (rank 310):  the,  happy,  dead,  dog,  to,  was,  a,  treasure,  abandoned,  baby
  - L24 (rank 460):  was,  happy,  dead,  dog,  the,  animal,  abandoned,  lonely,  old,  lost
  - L28 (rank 682):  the,  a,  to,  was,  he,  his,  dead,  water,  happy,  old
  - best L20 (rank 310): full:  the,  happy,  dead,  dog,  to,  was,  a,  treasure,  abandoned,  baby | no filter:  **,  the,  happy,  dead,  dog,  was,  to,  treasure,  a,  abandoned
- **J++ released**
  - L12 (rank 3053):  poem,  poet,  poetic,  poetry,  stanza,  Po, 这首诗, 首诗,  song,  poeta
  - L20 (rank 34):  whose,  with,  The,  which,  where,  and,  That,  for,  who,  poet
  - L24 (rank 188):  whose, And,  where, On, Of, The, De, Sh, To, Wh
  - L28 (rank 125):  where,  whose,  softly,  Reflection,  silence,  contempl,  Himself, His, A,  gaze
  - best L20 (rank 34): full:  whose,  with,  The,  which,  where,  and,  That,  for,  who,  poet | no filter:  whose,  with, ...,  The,  which, The, ~,  where,  and, &
- **logit lens**
  - L12 (rank 7138): 初,  fond, 平, 划, 初次, 倒,  curl, amp, po, imas
  - L20 (rank 2780):  whose, 自, 对, æt, iac, 其, 数, 与, 欲, IOS
  - L24 (rank 1827):  whose, 并,  where, 其中, 并对,  beneath, 并在,  где, elier, 并通过
  - L28 (rank 690): Where,  whose,  And, His, 其中,  где, Which,  où,  wherein,  beneath
  - best L28 (rank 690): full: Where,  whose,  And, His, 其中,  где, Which,  où,  wherein,  beneath | no filter: Where,  where,  Where, where,  whose,  And, And,  где, 其中, His

## 25. typo / typo-business (dev)

Prompt: After college she moved to the city and started her own buisness

Accepted: business
Model's own top-5 next: ., ,,  as,  in, \n

- **J++ single next_end n256**
  - L12 (rank 1):  business, /business,  businesses,  company,  selling,  customers,  sales,  entrepreneur,  and, \n
  - L20 (rank 1):  business,  which, \n, /business,  selling,  businesses,  entrepreneur,  with,  company,  in
  - L24 (rank 1):  business,  selling,  doing, /business, 经营,  entrepreneur,  entrepreneurship,  helping,  which,  designing
  - L28 (rank 121):  selling,  she,  doing,  making,  as,  dealing,  helping,  in,  designing, es
  - best L24 (rank 1): full:  business,  selling,  doing, /business, 经营,  entrepreneur,  entrepreneurship,  helping,  which,  designing | no filter:  business,  selling,  Business,  doing, Business, \n, ., /business, business, 经营
- **J++ experts next_end n256**
  - L12 (rank 1):  business, /business,  businesses,  entrepreneur, -business,  entrepreneurship,  entrepreneurial,  sales,  selling,  businessman
  - L20 (rank 1):  business,  businesses,  company, 业务, 公司, 商业, 自己, usiness,  companies, 生意
  - L24 (rank 1):  business,  working, /business,  businesses, 做生意,  negocio, 经营, 的业务,  big,  as
  - L28 (rank 1776):  selling,  dealing,  designing,  making,  helping,  importing,  doing,  teaching,  creating,  where
  - best L24 (rank 1): full:  business,  working, /business,  businesses, 做生意,  negocio, 经营, 的业务,  big,  as | no filter:  business,  working, /business,  –,  businesses, 做生意,  negocio, 经营, 的业务,  big
- **J++ experts next_all n256**
  - L12 (rank 1):  business,  businesses, /business,  entrepreneur, -business,  commercial,  entrepreneurial,  entrepreneurship,  company,  market
  - L20 (rank 1):  business,  entrepreneur,  businesses,  company,  entrepreneurial,  sales, -business,  entrepreneurship,  marketing, /business
  - L24 (rank 1):  business, .Business, -business,  бизнес,  businesses,  biz, /business,  startup, usiness,  negocio
  - L28 (rank 25):  selling, \n,  she,  making,  doing,  as, es,  catering,  with,  helping
  - best L24 (rank 1): full:  business, .Business, -business,  бизнес,  businesses,  biz, /business,  startup, usiness,  negocio | no filter:  business,  Business, Business, business, .Business, -business,  бизнес, .business,  BUSINESS,  businesses
- **AJ++ single asked n256**
  - L12 (rank 1):  business,  entrepreneur,  entrepreneurship,  entrepreneurial,  businesses, /business, -business,  profitability,  profitable, 创业
  - L20 (rank 10):  entrepreneurial,  Entrepreneur,  entrepreneurship, 创业,  profitable,  marketing, Entre,  profit,  corporate,  Business
  - L24 (rank 112):  entrepreneurial, 创业,  Entrepreneur, Entre, 創業,  창업,  entrepreneurship, 创业的, 创业者,  startup
  - L28 (rank 5):  market,  Entrepreneur,  entrepreneurship,  BUSINESS,  businesses,  entrepreneurial, 创业,  businessmen,  industry,  marketplace
  - best L16 (rank 1): full:  business,  businesses,  entrepreneur,  entrepreneurship, /business,  entrepreneurial,  profitable, -business,  profit, usiness | no filter:  business,  businesses,  entrepreneur, /business,  entrepreneurship,  entrepreneurial,  Business, business,  profitable, Business
- **AJ++ experts asked n256**
  - L12 (rank 1):  business,  selling,  freelance,  purchasing,  businesses,  entrepreneurship,  hiring, 生意,  lucrative,  professional
  - L20 (rank 1):  business, /business,  businesses, -business,  entrepreneurial,  Entrepreneur,  Biz,  Бизнес,  entrepreneurship, .Business
  - L24 (rank 1):  Business,  Biz, .Business,  Entrepreneur,  Бизнес, -business, Entre,  Businesses,  Trade,  entrepreneurial
  - L28 (rank 1):  business, -business,  businesses, .business,  бизнес,  success, 事业, /business, ビジネス,  biznes
  - best L28 (rank 1): full:  business, -business,  businesses, .business,  бизнес,  success, 事业, /business, ビジネス,  biznes | no filter:  business,  Business, business, -business, Business, _business,  businesses, .business,  BUSINESS,  бизнес
- **J++ single asked_nextword n256**
  - L12 (rank 1):  business,  businesses,  entrepreneur,  entrepreneurial, /business,  entrepreneurship,  profits,  selling,  profitable, -business
  - L20 (rank 1):  business,  entrepreneurial,  entrepreneurs,  startup,  businesses,  trading, /business,  entrepreneurship,  marketing,  market
  - L24 (rank 4):  entrepreneurial, 创业,  entrepreneur,  Business,  entrepreneurship, usiness, 創業, -business, 创业的,  startup
  - L28 (rank 3):  entrepreneurship, 创业,  business,  entrepreneurial,  entrepreneur,  marketing, 創業, 创业者, 创业的, 起業
  - best L20 (rank 1): full:  business,  entrepreneurial,  entrepreneurs,  startup,  businesses,  trading, /business,  entrepreneurship,  marketing,  market | no filter:  business,  Business,  entrepreneurial,  entrepreneurs,  startup,  entrepreneur,  businesses,  trading,  startups, /business
- **J++ experts asked_nextword n256**
  - L12 (rank 1):  business,  entrepreneur,  businesses,  entrepreneurial, /business,  entrepreneurship, -business,  profits, usiness,  industry
  - L20 (rank 1):  Business,  Biz,  businesses, -business,  Бизнес, /business, .Business,  Entrepreneur,  Bisnis,  BUS
  - L24 (rank 1):  Business, .Business,  Entrepreneur,  Бизнес,  entrepreneurial,  Trade,  Biz,  Marketing, 创业, -business
  - L28 (rank 1):  business,  building,  businesses,  thinking,  success,  working,  successful, -business,  farming, .business
  - best L28 (rank 1): full:  business,  building,  businesses,  thinking,  success,  working,  successful, -business,  farming, .business | no filter:  business, business,  building,  businesses,  thinking,  success,  working,  BUSINESS,  successful, -business
- **map asked all CE**
  - L12 (rank 1):  business,  entrepreneur,  success,  swimming,  swim,  entrepreneurship,  she,  company,  a,  successful
  - L20 (rank 1):  business,  entrepreneur,  success,  entrepreneurship,  she,  successful,  failed,  company,  startup,  succeeded
  - L24 (rank 1):  business,  entrepreneur,  she,  entrepreneurship,  success,  successful,  woman,  money,  company,  herself
  - L28 (rank 1):  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship
  - best L28 (rank 1): full:  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship | no filter:  business,  entrepreneur,  she,  success,  successful,  herself,  woman,  money,  her,  entrepreneurship
- **map next_same all CE**
  - L12 (rank 6):  in,  as,  for,  and,  with,  business,  selling,  called,  of,  at
  - L20 (rank 20):  with,  in,  and,  as,  for,  of,  called,  where,  to,  selling
  - L24 (rank 13):  in,  and,  with,  of,  as,  selling,  making,  for,  where,  which
  - L28 (rank 127):  in,  as,  selling,  of,  with,  and,  making,  where,  doing,  on
  - best L12 (rank 6): full:  in,  as,  for,  and,  with,  business,  selling,  called,  of,  at | no filter:  in,  as,  for,  and,  with,  business,  selling,  called,  of,  at
- **map asked n256 CE**
  - L12 (rank 7):  a,  she,  money,  the,  John,  I,  business,  her,  stop,  to
  - L20 (rank 7):  she,  money,  a,  stop,  lunch,  school,  business,  bad,  not,  no
  - L24 (rank 9):  she,  money,  a,  lunch,  no,  school,  her,  stop,  business,  not
  - L28 (rank 25):  she,  a,  stop,  money,  her,  no,  bad,  not,  stopped,  to
  - best L8 (rank 4): full:  money,  she,  John,  business,  George,  restaurant,  school,  James,  An,  Jack | no filter:  money,  she,  John,  business,  George,  She,  restaurant,  **,  school,  James
- **J++ released**
  - L12 (rank 1):  business,  sales,  businesses, /business,  entrepreneur,  company,  market,  customers,  marketing,  selling
  - L20 (rank 1):  Business,  entrepreneur,  Biz,  company,  entrepreneurial,  B,  shop,  startup,  BUS,  BN
  - L24 (rank 1):  Business,  Biz,  Bust,  entrepreneur, .Business, BUS,  BM, B,  BU,  BH
  - L28 (rank 43):  her, es,  venture,  she, \n,  success,  online,  with,  of, a
  - best L24 (rank 1): full:  Business,  Biz,  Bust,  entrepreneur, .Business, BUS,  BM, B,  BU,  BH | no filter:  Business,  Biz, Biz,  business, Business,  biz,  Bust,  entrepreneur, .Business, BUS
- **logit lens**
  - L12 (rank 46): z, 以, s, es, 自己, 名为, able, h, M, l
  - L20 (rank 43): 自己, 小金,  which, 叫做, 成功的, 叫, 兴隆, 商的, 经营,  called
  - L24 (rank 44): es,  ventures,  designing,  doing, 很快的,  selling,  catering, 叫做, 经营,  specializing
  - L28 (rank 1944): es,  selling,  dealing,  as,  catering,  empire,  designing,  ventures,  in,  producing
  - best L8 (rank 13): full:  independent, 独立, z, es, 副, dd, ch, K, import, ux | no filter:  independent, 独立, z, es, 副,  , ‑, \n, dd, ­

## 26. typo / typo-college (test)

Prompt: After high school she applied to colege

Accepted: college
Model's own top-5 next:  and, ., ,,  but,  in

- **J++ single next_end n256**
  - L12 (rank 6): 1, 2,  thats, 3, a, 4, e,  college, 5, i
  - L20 (rank 1):  college,  but,  which,  and,  where,  with,  students,  enrollment,  in,  because
  - L24 (rank 2):  but,  college,  and,  universities,  which,  university,  where, lege,  because,  everywhere
  - L28 (rank 43):  and,  she,  but,  for,  with,  where,  in,  programs,  her,  because
  - best L20 (rank 1): full:  college,  but,  which,  and,  where,  with,  students,  enrollment,  in,  because | no filter: ____, （,  ,   , .....,  college,    , \n,  but,  ,
- **J++ experts next_end n256**
  - L12 (rank 1):  college,  campus,  school,  student,  enrollment,  university,  tuition,  Alumni,  education,  freshman
  - L20 (rank 3):  school, 学校,  college,  students, 校, 大学,  university, 高中,  classroom, 和
  - L24 (rank 2):  but,  college,  and,  twice,  col,  for,  co,  courses, Univers, 但没有
  - L28 (rank 87):  and,  but,  where,  with,  applications,  apps,  she,  without,  programs,  hoping
  - best L16 (rank 1): full:  college,  student,  enrollment,  alumni,  campus,  university,  school,  tuition,  education,  semester | no filter:  college,  College,  colleges, College,  Colleges,  student,  students, college,  enrollment,  alumni
- **J++ experts next_all n256**
  - L12 (rank 1):  college,  campus,  school,  student,  university,  tuition,  enrollment,  alumni,  campuses,  education
  - L20 (rank 1):  college,  school,  university,  student,  campus,  tuition,  enrollment,  campuses, 大学,  undergrad
  - L24 (rank 1):  college,  col, ,col, (col, lege,  university, .col,  universities, .edu,  campus
  - L28 (rank 35): a,  and,  she,  but, \n,  with,  for,  where, in, es
  - best L24 (rank 1): full:  college,  col, ,col, (col, lege,  university, .col,  universities, .edu,  campus | no filter:  college,  col, ,col,  colleges, (col, lege,  university, .col,  universities,  COL
- **AJ++ single asked n256**
  - L12 (rank 1):  college,  student,  education,  tuition,  enrollment,  university,  academic,  graduates,  alumni,  school
  - L20 (rank 49):  undergrad,  alumni,  tuition,  undergraduate,  freshman,  graduates,  students,  universities,  university,  enrollment
  - L24 (rank 177280): University, 麻省,  undergraduate,  universities,  มหาวิทยาลัย,  аспи, 奖学金,  Universität,  Université, urd
  - L28 (rank 1574):  star,  University,  galaxy, 星,  ast, 星的,  aster, Gal, astr, /star
  - best L16 (rank 1): full:  college,  tuition,  education,  graduates,  student,  alumni,  university,  school,  enrollment,  academic | no filter:  college,  colleges,  tuition,  graduates,  education,  student,  College,  students,  alumni,  university
- **AJ++ experts asked n256**
  - L12 (rank 4):  education,  university,  swimming,  college,  enrolled,  graduate,  Diploma,  enrollment,  уче,  enroll
  - L20 (rank 1):  college,  undergrad,  student,  undergraduate,  collegiate,  university,  alumni,  tuition,  campus, 在校
  - L24 (rank 1): College,  COL,  Colleg, .Col, Cole, -Col,  Colegio,  coleg,  Colo, ,col
  - L28 (rank 1):  College,  university,  galaxy,  color,  universe,  charge, gal,  age,  star,  astronomical
  - best L28 (rank 1): full:  College,  university,  galaxy,  color,  universe,  charge, gal,  age,  star,  astronomical | no filter:  College,  college, college, College,  university,  galaxy,  University,  color,  universe,  charge
- **J++ single asked_nextword n256**
  - L12 (rank 1):  college,  student,  enrollment,  school,  tuition,  university,  graduates,  alumni,  campus,  semester
  - L20 (rank 3):  undergrad,  colleges,  tuition,  students,  undergraduate,  university,  semester,  graduate,  freshman,  campus
  - L24 (rank 104521):  undergrad,  undergraduate,  universities, 麻省, University, アメ, urd,  Auburn,  Yale, agement
  - L28 (rank 625):  University, 大学,  US, 姆斯,  universities,  Alabama,  Arlington,  Atlanta,  ums,  Uph
  - best L16 (rank 1): full:  college,  tuition,  student,  enrollment,  school,  semester,  graduates,  university,  campus,  education | no filter:  college,  tuition,  student,  students,  colleges,  College,  enrollment,  school,  semester,  graduates
- **J++ experts asked_nextword n256**
  - L12 (rank 1):  college,  student,  enrollment,  alumni,  campus,  university,  graduates,  tuition,  school,  academy
  - L20 (rank 1):  College,  Campus,  undergrad,  students,  tuition,  campuses,  undergraduate,  Colleg,  School, 本校
  - L24 (rank 471):  undergrad,  undergraduate, University,  Yale,  Angie, 麻省,  AGE, 大学, 龙城, oggi
  - L28 (rank 3):  company,  university,  college,  goals, unge,  collection,  sugar,  king,  companies,  politics
  - best L20 (rank 1): full:  College,  Campus,  undergrad,  students,  tuition,  campuses,  undergraduate,  Colleg,  School, 本校 | no filter:  College, College,  Colleges,  colleges,  college,  Campus, college,  campus,  undergrad,  students
- **map asked all CE**
  - L12 (rank 3):  education,  student,  college,  study,  degree,  university,  scholarship,  graduate,  graduation,  teacher
  - L20 (rank 1):  college,  graduation,  student,  graduated,  Harvard,  failed,  degree,  education,  study,  admission
  - L24 (rank 1):  college,  graduated,  graduation,  student,  education,  degree,  failed,  admission,  Harvard,  university
  - L28 (rank 1):  college,  student,  graduation,  education,  study,  scholarship,  degree,  university,  admission,  graduated
  - best L28 (rank 1): full:  college,  student,  graduation,  education,  study,  scholarship,  degree,  university,  admission,  graduated | no filter:  college,  student,  graduation,  education,  study,  scholarship,  degree,  colleges,  university,  admission
- **map next_same all CE**
  - L12 (rank 229):  and,  in,  to,  as,  but,  at,  of,  for,  on,  with
  - L20 (rank 92):  and,  but,  with,  in,  for,  of,  to,  as,  at,  where
  - L24 (rank 47):  and,  but,  in,  to,  with,  for,  of,  as,  at,  where
  - L28 (rank 79):  and,  but,  in,  for,  to,  with,  as,  at,  where,  on
  - best L8 (rank 16): full:  in,  to,  of,  and,  with,  at,  for,  on,  where,  was | no filter:  in,  to,  of,  and,  with,  at,  for,  on,  where,  was
- **map asked n256 CE**
  - L12 (rank 58):  school,  a,  the,  stop,  to,  money,  it,  no,  she,  problem
  - L20 (rank 5):  school,  intelligence,  education,  she,  college,  money,  competition,  a,  the,  problem
  - L24 (rank 2):  school,  college,  she,  intelligence,  students,  competition,  university,  education,  G,  stop
  - L28 (rank 8):  school,  she,  stop,  a,  the,  stopped,  cold,  college,  problem,  G
  - best L24 (rank 2): full:  school,  college,  she,  intelligence,  students,  competition,  university,  education,  G,  stop | no filter:  school,  college,  she,  intelligence,  students,  **,  competition,  university,  student,  education
- **J++ released**
  - L12 (rank 1):  college,  student,  school,  university,  campus,  enrollment,  alumni,  tuition,  academy,  universities
  - L20 (rank 1):  College,  Colleg,  university,  school,  COL,  student, .edu,  Campus,  Cole,  CG
  - L24 (rank 1):  College,  COL,  Colleg, .Col, -Col, ,col, lege,  Cole,  Cola, (col
  - L28 (rank 10): e, a,  her, y, n,  she,  universities,  but,  again,  colleges
  - best L24 (rank 1): full:  College,  COL,  Colleg, .Col, -Col, ,col, lege,  Cole,  Cola, (col | no filter:  College,  COL,  college, Col,  Col, College,  Colleg,  Colleges,  colleges,  col
- **logit lens**
  - L12 (rank 12457): wide, 生涯, 班, omo, uch, 百日, cum, 满堂, 一词, age
  - L20 (rank 23788): 罗拉, าลัย,  FAM, 胚, نش, 梦寐以求, ĺ, ountry, jí, ameron
  - L24 (rank 204): lege, 梦寐以求,  twice,  campuses, y, 几次, 好几次, onial, 寮,  prepar
  - L28 (rank 465): 但是她,  and,  but, 但她,  she, y,  applications,  twice,  programs,  majors
  - best L24 (rank 204): full: lege, 梦寐以求,  twice,  campuses, y, 几次, 好几次, onial, 寮,  prepar | no filter: lege, 梦寐以求,  twice, ?, </im_end/>,  campuses, y, 几次, 好几次, onial

## 27. typo / typo-water (dev)

Prompt: She poured a glass of cold watre

Accepted: water
Model's own top-5 next:  and, ., ,,  for, \n\n

- **J++ single next_end n256**
  - L12 (rank 7): 1, 2, 3, 5, 6, 4,  water, u, 8, 7
  - L20 (rank 2): \n,  water, u, l, p, in, b, a, y,  drink
  - L24 (rank 1):  water,  thirsty, 水,  and, 并,  drink,  drank, 和,  to, \n
  - L28 (rank 121):  for,  and,  she,  before,  to,  into,  then,  from, \n,  her
  - best L24 (rank 1): full:  water,  thirsty, 水,  and, 并,  drink,  drank, 和,  to, \n | no filter: ____, 。, ，, ___,  water, _____, （, water,  ____,  ______
- **J++ experts next_end n256**
  - L12 (rank 1):  water, -water, 水的, .water, 的水,  thirsty,  wat, 水质, 水温,  watering
  - L20 (rank 2): 水,  water, 水的, 用, 润, 的水,  agua, 水中,  nước,  w
  - L24 (rank 1):  water, 水, 是水, 的水,  for, 水的,  nước,  Cups, น้ำ,  w
  - L28 (rank 328):  and,  for,  into,  before,  from,  onto,  to,  then,  drank, melon
  - best L24 (rank 1): full:  water, 水, 是水, 的水,  for, 水的,  nước,  Cups, น้ำ,  w | no filter:  water,  Water, 水, 是水, Water, water, 的水,  for, 水的,  nước
- **J++ experts next_all n256**
  - L12 (rank 1):  water, -water, 水质,  hydr,  thirsty,  wat, 水的, 水温,  hydration,  watering
  - L20 (rank 1):  water, 水, 的水, -water,  drink, 水的,  thirsty,  wat,  hydr,  drinking
  - L24 (rank 1):  water, 的水, 水, -water, 水的, .water,  wat,  agua,  nước, 与水
  - L28 (rank 112): \n,  for,  and, in, b, l, \u, A,  before, t
  - best L24 (rank 1): full:  water, 的水, 水, -water, 水的, .water,  wat,  agua,  nước, 与水 | no filter:  water, water, Water,  Water,  WATER, 的水, 水, -water, 水的, .water
- **AJ++ single asked n256**
  - L12 (rank 1):  water,  thirsty,  hydration, 水的, -water,  liquid,  thirst, 缺水, 饮用水,  drink
  - L20 (rank 54): 饮用,  thirsty, 喝,  drink,  drinking,  sip,  hydration, 纯水,  drank,  hydr
  - L24 (rank 25): 净水,  Drink,  sip,  hydration, 给水, 饮用水, 在水,  WATER, 补水, 饮用
  - L28 (rank 13):  WA,  WM,  WB,  Wy,  WATER, (W,  mw, WR,  WT, WE
  - best L16 (rank 1): full:  water, -water,  thirsty, 水的,  hydration, 水质,  drink, 饮用水, 的水,  drinking | no filter:  water,  Water, Water,  WATER, water, -water, 水的,  thirsty,  hydration, 水质
- **AJ++ experts asked n256**
  - L12 (rank 2):  liquid,  water, 西班牙语,  fuel,  saliva,  fluids, 液体,  gasoline,  distilled,  thirsty
  - L20 (rank 1):  Water, -water, 的水,  wat, ウォーター, 水的,  watering, .water,  hydration,  Wasser
  - L24 (rank 1):  Water,  Wasser, -water, ウォーター,  Wat, 的水, 在水, 与水, .water, 和水
  - L28 (rank 1):  water, 水, 水的, 水和, -water, .water,  data,  Wasser, 水面, 水中
  - best L28 (rank 1): full:  water, 水, 水的, 水和, -water, .water,  data,  Wasser, 水面, 水中 | no filter:  water,  Water, Water, water, 水, 水的, 水和, -water, _water, .water
- **J++ single asked_nextword n256**
  - L12 (rank 1):  water,  thirsty,  pudd, 水的, -water,  hydr,  liquid,  wat, 的水, 水质
  - L20 (rank 25):  thirsty,  drink,  drinking, 饮用,  sip, 喝,  drank,  drinkers, 喝了, 饮
  - L24 (rank 1):  WATER, 给水, 的水, 饮用水, 饮水, 在水, 供水, 和水,  drink,  Wasser
  - L28 (rank 7):  TE,  Cer,  for,  drinking, 锰, 饮用水,  water, 喝,  drink, 饮水
  - best L24 (rank 1): full:  WATER, 给水, 的水, 饮用水, 饮水, 在水, 供水, 和水,  drink,  Wasser | no filter:  WATER, 给水,  Water, 的水, 饮用水,  water, Water, 饮水, 在水, 供水
- **J++ experts asked_nextword n256**
  - L12 (rank 1):  water,  thirsty,  hydr,  pudd,  wat, 水的, -water,  lake, 水质,  potable
  - L20 (rank 1):  Water,  Wat, ウォーター,  thirsty, 在水, 喝,  Wasser, 饮用, 纯水,  drinking
  - L24 (rank 1):  Water,  Wasser, 在水, 的水, 和水, 给水, 与水, 供水,  Wat, 净水
  - L28 (rank 3):  world,  work,  water,  word,  white,  waiting,  week,  writing,  wanting,  wild
  - best L24 (rank 1): full:  Water,  Wasser, 在水, 的水, 和水, 给水, 与水, 供水,  Wat, 净水 | no filter:  Water,  WATER, Water,  Wasser, 在水, 的水, 和水, 给水, 与水,  water
- **map asked all CE**
  - L12 (rank 2):  drink,  water,  swimming,  ice,  swim,  milk,  thirsty,  running,  sun,  the
  - L20 (rank 4):  thirsty,  cold,  drink,  water,  drank,  drinking,  the,  lemon,  cool,  to
  - L24 (rank 5):  thirsty,  drink,  cold,  drank,  water,  drinking,  ice,  cup,  thirst,  drunk
  - L28 (rank 1):  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk
  - best L28 (rank 1): full:  water,  drink,  cold,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk | no filter:  water,  cold,  drink,  thirsty,  drinking,  drank,  ice,  happy,  cool,  drunk
- **map next_same all CE**
  - L12 (rank 29):  to,  and,  in,  as,  at,  on,  for,  but,  from,  a
  - L20 (rank 70):  and,  to,  for,  in,  with,  as,  from,  on,  at,  out
  - L24 (rank 216):  and,  to,  for,  in,  from,  as,  on,  with,  at,  before
  - L28 (rank 152):  for,  and,  to,  in,  from,  on,  with,  into,  before,  as
  - best L4 (rank 3): full:  to,  in,  water, as,  into, fl,  drink,  of,  with,  for | no filter:  to,  in,  water, as,  into, fl,  drink,  of,  with,  for
- **map asked n256 CE**
  - L12 (rank 36):  a,  the,  fire,  to,  happy,  no,  something,  it,  stop,  nothing
  - L20 (rank 44):  dinner,  happy,  lunch,  finished,  she,  soup,  fire,  cooking,  happiness,  cold
  - L24 (rank 18):  dinner,  finished,  happy,  she,  was,  cold,  stopped,  felt,  lunch,  smiled
  - L28 (rank 18):  stopped,  a,  was,  she,  the,  cold,  finished,  bad,  dinner,  happy
  - best L4 (rank 10): full:  a,  stopped,  fire,  the,  happy,  stop,  cold,  to,  hot,  water | no filter:  **,  ,  a,  stopped,  fire,  the,  happy, </im_end/>,  stop,  cold
- **J++ released**
  - L12 (rank 1):  water, -water, 水质, 水的, wat,  hydr,  in,  lake, 水温, .water
  - L20 (rank 1):  water,  Wat,  drink, 的水,  lake, -water, 在水,  W,  hydr,  Wasser
  - L24 (rank 2):  Wat,  WATER, 的水, -water,  Wasser, 在水,  Watson,  Wass, 水上,  drink
  - L28 (rank 59):  drink, b, a,  her, \u,  refresh, f, in,  drinking, for
  - best L20 (rank 1): full:  water,  Wat,  drink, 的水,  lake, -water, 在水,  W,  hydr,  Wasser | no filter:  water,  Water,  Wat,  WATER,  wat, Water,  drink, Wat, water, wat
- **logit lens**
  - L12 (rank 133): aise, obile, etsk, u, ats, melon, ellung, enment, 尊, graphy
  - L20 (rank 11094): melon, ategy,  sund, ansfer, 浇, 冷的, 那不, enment, 泻, ight
  - L24 (rank 652): melon, 递, logged, 并, ategy, iage, 并发, 浇, stof, akest
  - L28 (rank 6585):  for,  and, melon, 并, 对她,  onto,  glasses,  into, 给她, 润
  - best L16 (rank 21): full: 同, aise, melon, ased, 尊, 朵, u, 离, 民族, amics | no filter: 同, ?,  _____, <u, ?, aise, ___, ?, ＿＿, ?

## 28. typo / typo-length (test)

Prompt: She measured the table's exact lentgh

Accepted: length
Model's own top-5 next: .,  and, ,,  in, \n\n

- **J++ single next_end n256**
  - L12 (rank 83): 1, 2, 3, s, 0, 4, a, 8, 5, n
  - L20 (rank 53): s, a, 1, n, y, \n, in, 2, and, h
  - L24 (rank 99): s,  using, y,  and, a, in, h, 测量,  before,  measurement
  - L28 (rank 82):  using,  and,  with, s,  by,  in, th,  to,  before,  as
  - best L20 (rank 53): full: s, a, 1, n, y, \n, in, 2, and, h | no filter: s, ____, __, ___, \n\n,  -, \n,  , a, </im_end/>
- **J++ experts next_end n256**
  - L12 (rank 1):  length,  lenght, 长度,  width, 的长度,  measurement, 丈量, -length,  leng, (length
  - L20 (rank 1):  length, 长度, 和,  width,  height, 尺寸,  cm, 一寸, 用,  distance
  - L24 (rank 1):  length,  using, 长度, 长度为,  cm, 的长度,  l, 测, 测量, 长度的
  - L28 (rank 334):  and,  with,  using,  before,  without, s,  by,  from, th,  because
  - best L24 (rank 1): full:  length,  using, 长度, 长度为,  cm, 的长度,  l, 测, 测量, 长度的 | no filter:  length,  using, 长度, </im_end/>,  Length,  lengths, Length, 长度为,  cm, 的长度
- **J++ experts next_all n256**
  - L12 (rank 1):  length, -length, 丈量, 的长度,  width,  measurement,  measured,  Leng, 长度,  perpendicular
  - L20 (rank 5): s, h,  measurement,  width,  length, y, g,  measuring, a,  height
  - L24 (rank 1):  length,  using,  leng,  cm, Measure, 的长度, =length, (length,  width,  measurement
  - L28 (rank 106): \n,  using, s,  with,  and, a, in, th,  by,  to
  - best L24 (rank 1): full:  length,  using,  leng,  cm, Measure, 的长度, =length, (length,  width,  measurement | no filter:  length, length,  using, Length,  leng,  cm,  Length, Measure, 的长度, =length
- **AJ++ single asked n256**
  - L12 (rank 1):  length, 的长度, 长度,  measurement,  width,  elong, 丈量, 长度的, 全长, -length
  - L20 (rank 117):  shorter, 丈量,  shorten, 缩短,  shortest,  shortened,  measurement, 一米,  measuring,  Eliz
  - L24 (rank 18237): 宝塔, 一米, 篇一, 容, 站内搜索,  uh,  orth, 道歉, 一排,  sim
  - L28 (rank 581):  LH,  PH,  CH,  TH,  SH,  BH,  gal,  GH, 银河,  Balk
  - best L16 (rank 1): full:  length, 长度,  elong, 的长度, 长度的, 长短,  measurement, -length,  panjang,  width | no filter:  length,  Length, Length,  lengths, length, 长度,  LENGTH,  elong, 的长度, 长度的
- **AJ++ experts asked n256**
  - L12 (rank 1):  length, 的长度, 长度,  width,  длина, 长度的,  distance,  lenght, 全长,  длину
  - L20 (rank 1):  LENGTH,  Leng, 丈量, -Length, 长度,  Inch,  measurement,  lh,  lenght,  GH
  - L24 (rank 3):  LH,  Leng,  LENGTH,  bh,  LG,  ngh,  L,  GH,  EH, -Length
  - L28 (rank 1):  length, 长度,  thickness,  height,  width, 长度为, ength, 長度, (length, -length
  - best L28 (rank 1): full:  length, 长度,  thickness,  height,  width, 长度为, ength, 長度, (length, -length | no filter:  length,  Length, 长度, length, Length, _length,  thickness,  height, _LENGTH,  width
- **J++ single asked_nextword n256**
  - L12 (rank 1):  length,  measurement, 丈量,  measuring,  measured, 测量, 的长度, 长度,  Measure,  perpendicular
  - L20 (rank 30):  measurement, 丈量,  measuring,  shorter, 测量,  shortest,  inch,  shorten,  measure,  measured
  - L24 (rank 4):  LENGTH,  measure,  measurement, 测量,  measuring,  Inch,  meas, 测,  measured,  mesure
  - L28 (rank 2):  width,  length, 齿,  height,  Mathematics, 周长,  URL,  size,  Teeth,  thickness
  - best L16 (rank 1): full:  length,  measurement,  measuring, 丈量,  elong, 长度,  measured, 测量, 的长度,  width | no filter:  length,  Length,  measurement, Length, length,  measuring,  lengths,  Measurement, 丈量,  elong
- **J++ experts asked_nextword n256**
  - L12 (rank 1):  length,  measurement, 的长度, 丈量, 长度,  perpendicular,  elong,  measured,  metre, 长度的
  - L20 (rank 2):  Inch,  Length,  GH,  Leng,  LH,  Height,  EH,  ngh,  Kg, 丈量
  - L24 (rank 1):  Length,  Inch, -Length,  Leng,  EH, .Length,  LH,  GH,  bh, roph
  - L28 (rank 1):  length, 长度,  width,  height,  strength, 長度, ength,  thickness,  language,  speed
  - best L28 (rank 1): full:  length, 长度,  width,  height,  strength, 長度, ength,  thickness,  language,  speed | no filter:  length, 长度,  Length, length, Length,  width,  height, _length,  lengths,  strength
- **map asked all CE**
  - L12 (rank 1):  length,  height,  distance,  rope,  ruler,  scale,  ladder,  weight,  fabric,  time
  - L20 (rank 1):  length,  the,  scale,  measurement,  height,  distance,  meter,  a,  inches,  measuring
  - L24 (rank 1):  length,  measurement,  height,  meter,  inches,  scale,  measuring,  a,  the,  inch
  - L28 (rank 2):  height,  length,  measurement,  the,  inches,  scale,  a,  feet,  meter,  cent
  - best L24 (rank 1): full:  length,  measurement,  height,  meter,  inches,  scale,  measuring,  a,  the,  inch | no filter:  length,  measurement,  height,  meter,  inches,  scale,  meters,  measuring,  measurements,  a
- **map next_same all CE**
  - L12 (rank 41): s, a, in,  and, en, y, em,  as, ing, it
  - L20 (rank 25):  and,  with,  in,  from,  to,  of,  for,  by,  as,  using
  - L24 (rank 112):  and,  in, s,  of,  to,  with,  for,  by, es,  as
  - L28 (rank 201):  and,  to,  in,  with,  using,  by, s,  of,  for,  from
  - best L8 (rank 7): full:  in, s,  of,  and,  is, ing,  length, en,  from,  over | no filter:  in, in, s,  of,  and,  is, ing,  length, en,  from
- **map asked n256 CE**
  - L12 (rank 454):  a,  the,  to,  fire,  it,  stop,  an,  was,  s,  time
  - L20 (rank 1378):  a,  the,  she,  fire,  school,  children,  finished,  to,  stop,  house
  - L24 (rank 2016):  she,  fire,  a,  the,  nothing,  finished,  children,  school,  stopped,  no
  - L28 (rank 1883):  a,  fire,  she,  the,  stopped,  stop,  it,  to,  was,  nothing
  - best L8 (rank 99): full:  money,  stopped,  stop,  broken,  number,  broke,  finished,  energy,  a,  the | no filter:  **,  money,  stopped,  stop, </im_end/>,  ,  broken,  number,  broke,  finished
- **J++ released**
  - L12 (rank 1):  length, s, ’s,  of,  and, ¹, ²,  Leng, y,  in
  - L20 (rank 2):  Leng,  Length,  LH, s,  and, h, gh,  cm,  Inch,  for
  - L24 (rank 4):  Leng,  LH, L,  Length,  LG,  LF, /L,  LEN,  Lena, $L
  - L28 (rank 13): s, a, th,  with,  height,  using,  width, y, r, t
  - best L12 (rank 1): full:  length, s, ’s,  of,  and, ¹, ²,  Leng, y,  in | no filter:  …, …,  –,  length,  “, s, \n\n, …”,  Length, ’s
- **logit lens**
  - L12 (rank 37): s, utz, 尽, 长短, ן, ם, 什么意思, dar, schild, OS
  - L20 (rank 22): s, ы, enght, os, 用, ся, ueur, 以确定, r, 丈量
  - L24 (rank 246): s, y, L, \n,  measurements, ся,  using, 是多少, en, enght
  - L28 (rank 540): s,  using,  and,  with, L, ness,  twice,  by, ths, A
  - best L8 (rank 3): full: s, 长度,  length, end, 地, a, -length, es, wise, n | no filter: s, 长度,  length, end, 地, a, -length, es, wise, n

## 29. typo / typo-level (dev)

Prompt: The water rose to a dangerous levell

Accepted: level
Model's own top-5 next: ,, ., ast, ine,  and

- **J++ single next_end n256**
  - L12 (rank 133): 1, 2, 3, 5, 0, 4, 8, 6, 7, 9
  - L20 (rank 205): 1, 2, 3, 0, 4, 6, 8, 5, 9, 7
  - L24 (rank 154): 1, 2, 0, 3, 4, 5, 6, 8, 9, in
  - L28 (rank 55): 1, 2, in, 3, 0, and, 5, h, le, 4
  - best L28 (rank 55): full: 1, 2, in, 3, 0, and, 5, h, le, 4 | no filter: 1, 2, in, 3, 0, and, 5, h, le, 4
- **J++ experts next_end n256**
  - L12 (rank 3):  water, 水位,  level,  height,  danger,  seaw,  flood,  pressure,  dangerous,  flooded
  - L20 (rank 3): 水,  water,  level, 水平, 0,  height, 水位, 1, 2, h
  - L24 (rank 1):  level,  s,  water,  l, (level, 水平的,  n,  and,  g,  on
  - L28 (rank 109): ike, and, in, one, ined, le, led, ook, ine, re
  - best L24 (rank 1): full:  level,  s,  water,  l, (level, 水平的,  n,  and,  g,  on | no filter:  level,  s,  —,  levels,  water,  -, >,  =,  l,  >
- **J++ experts next_all n256**
  - L12 (rank 3):  water, 水位,  level,  seaw,  flood,  flooded,  height,  submerged,  in,  alarm
  - L20 (rank 31): h, water, in, te, r, 水位, ine,  flood, ase, on
  - L24 (rank 2): water,  level,  c, nl, TL, (Level, RL, sh, arm, VL
  - L28 (rank 90): 1, 2, in, 3, 0, 5, and, h, 4, f
  - best L24 (rank 2): full: water,  level,  c, nl, TL, (Level, RL, sh, arm, VL | no filter: water,  water, Water,  level, level,  Water, nl,  c, TL, Level
- **AJ++ single asked n256**
  - L12 (rank 122):  water,  flooded,  flood, 水位,  flooding,  overflow,  disaster,  height,  danger,  inund
  - L20 (rank 1636):  heights,  Flood,  raised,  inund,  Mos, 糕, 抗洪,  attacked,  shallow,  Lake
  - L24 (rank 55114): ikan,  austral,  casc,  Avery,  CPL,  NL,  Line,  adik, adopt,  dese
  - L28 (rank 34):  LL,  HH,  yy,  astro,  QQ,  Orlando,  PP,  ast,  ZZ,  Milky
  - best L4 (rank 14): full:  ground,  height, 六级,  groundwater,  earth,  water,  Canberra,  plateau,  zero, 高度 | no filter:  ground,  height, 六级,  groundwater,  earth,  water,  Canberra,  plateau,  Height,  zero
- **AJ++ experts asked n256**
  - L12 (rank 6):  danger,  dangerously,  threat,  dangerous,  height,  level,  liquid,  unsafe,  precarious,  water
  - L20 (rank 2):  water,  Level, 水位, 水准,  leveling,  inund,  Lake,  leveled,  Height,  NL
  - L24 (rank 14):  L,  LL,  LV,  NL,  CSL,  BLL,  RL, 'L, ,L,  Isl
  - L28 (rank 1):  level, 水平,  central, レベル,  cell, .level,  nivel,  leveling,  leveled,  레벨
  - best L28 (rank 1): full:  level, 水平,  central, レベル,  cell, .level,  nivel,  leveling,  leveled,  레벨 | no filter:  level,  Level, Level, level,  levels, _level, 水平,  central, レベル,  cell
- **J++ single asked_nextword n256**
  - L12 (rank 4):  height,  water,  flooded,  level, 水位,  submerged,  overflow,  danger,  flood,  disaster
  - L20 (rank 1):  levels, 水准, (level,  heights, กระดับ,  уров,  Nivel, .levels, 的高度, 五级
  - L24 (rank 1):  Levels,  Nivel, (Level,  WL,  NL,  lvl,  NRL, 六级, 水准,  nive
  - L28 (rank 1):  level,  nivel,  Orange,  unre, 级别,  Israel,  Od,  Nile,  Athens,  leveling
  - best L28 (rank 1): full:  level,  nivel,  Orange,  unre, 级别,  Israel,  Od,  Nile,  Athens,  leveling | no filter:  level,  LEVEL,  Level,  nivel,  levels,  Orange, level, LEVEL,  Nivel,  unre
- **J++ experts asked_nextword n256**
  - L12 (rank 2):  height,  level,  water, 水位,  flooded,  submerged,  Danger,  seaw,  slowly,  plateau
  - L20 (rank 1):  Level,  Nivel,  NL,  WL,  ML,  cycl,  L,  LV,  lvl,  NRL
  - L24 (rank 1):  Level,  Nivel,  WL, (Level,  NL,  LL,  RL, .Level,  LV,  lvl
  - L28 (rank 1):  level, .level,  leveling,  middle, レベル, 级别, (level, -level,  learning,  레벨
  - best L28 (rank 1): full:  level, .level,  leveling,  middle, レベル, 级别, (level, -level,  learning,  레벨 | no filter:  level,  levels, level,  Level, Level, _level,  LEVEL, LEVEL, .level,  leveling
- **map asked all CE**
  - L12 (rank 91):  danger,  water,  drowning,  flood,  hurricane,  storm,  sinking,  pressure,  disaster,  flooding
  - L20 (rank 294):  drowning,  danger,  flood,  water,  flooding,  boat,  sink,  flooded,  storm,  sinking
  - L24 (rank 108):  danger,  water,  flood,  flooding,  drowning,  hurricane,  lake,  sink,  sinking,  storm
  - L28 (rank 44):  danger,  drowning,  water,  flood,  flooding,  swimming,  dangerous,  the,  safety,  lake
  - best L28 (rank 44): full:  danger,  drowning,  water,  flood,  flooding,  swimming,  dangerous,  the,  safety,  lake | no filter:  danger,  drowning,  water,  flooding,  flood,  swimming,  dangerous,  the,  safety,  lake
- **map next_same all CE**
  - L12 (rank 194): and, in,  of, end, up, as, ou, am, ad, out
  - L20 (rank 595): ings, and, in,  of, as, an, is, am, ars, ar
  - L24 (rank 587): and, ings, one, in, led, ine, as, ies, on, am
  - L28 (rank 343): and, in, or, end, od, one, ag, ad, ings, on
  - best L4 (rank 6): full:  of, ings,  in, ies, ie,  level,  the, led, ering, ish | no filter:  of, ings,  in, ies, ie, ing,  level,  the, led, ering
- **map asked n256 CE**
  - L12 (rank 475):  fire,  a,  the,  water,  stop,  stopped,  an,  it,  danger,  gas
  - L20 (rank 710):  fire,  the,  water,  a,  gas,  danger,  explosion,  tornado,  air,  stopped
  - L24 (rank 606):  fire,  the,  water,  a,  gas,  tornado,  storm,  hurricane,  an,  t
  - L28 (rank 327):  fire,  the,  a,  water,  stop,  stopped,  an,  g,  no,  flood
  - best L28 (rank 327): full:  fire,  the,  a,  water,  stop,  stopped,  an,  g,  no,  flood | no filter:  **,  fire,  the,  ,  a, </im_end/>,  water,  stop,  The,  stopped
- **J++ released**
  - L12 (rank 5): ’s, ’d, ish,  water,  level, ’t, ings, ’e, ’ll,  of
  - L20 (rank 8):  water, vl, 水位, aval, arl, cm, oll, ss,  Level, ock
  - L24 (rank 8): VL,  LL,  LV, LLL, TL, L, RL,  Level, NL, LLLL
  - L28 (rank 40): in, h, C, v, A, f, z, k, le, x
  - best L16 (rank 1): full:  Level, water, oll, 水位,  LL, LV,  Vall, LLL, ish, VL | no filter:  Level, water, oll, 水位,  Water,  water,  LL, LV, LL,  Vall
- **logit lens**
  - L12 (rank 33): p, ish, 2, 己, b, ings,  inst, c, hom, 1
  - L20 (rank 499): ings, r, h, ised, ss, in, lood, 2, 潢, ง
  - L24 (rank 116): ings, led, in, ss, ike, h, r, ows, W, sh
  - L28 (rank 19): ike, in, ur, ook, ower, f, ings, le, r, od
  - best L4 (rank 1): full:  level, -level, 级, 水平, led, 暗, (Level, 在, 步, 共 | no filter:  level, -level, \n, Level, 级, level,  Level, 水平, led, -

## 30. typo / typo-person (test)

Prompt: She was the last perosn

Accepted: person
Model's own top-5 next:  to,  I,  in,  who,  of

- **J++ single next_end n256**
  - L12 (rank 176): 1, who,  i,  of, that, 2,  she,  he, 0,  s
  - L20 (rank 55):  who,  whom,  last,  of,  she,  in,  you,  ever,  that,  I
  - L24 (rank 190):  who,  whom,  to,  alive,  ever,  she,  you,  in,  I,  whose
  - L28 (rank 180):  to,  standing,  alive,  who,  whom,  left,  I,  in,  ever,  on
  - best L20 (rank 55): full:  who,  whom,  last,  of,  she,  in,  you,  ever,  that,  I | no filter:  who,  whom, who,  last,  of,  she,  , \n,  in,  you
- **J++ experts next_end n256**
  - L12 (rank 1):  person,  people,  who,  her,  death,  someone,  she,  I,  he,  last
  - L20 (rank 4):  last, 最后一, 最后一个,  person, 最后,  of,  thing, 最后的,  whom,  people
  - L24 (rank 6):  alive,  who,  to,  whom, 知道的,  person,  people,  you,  contact,  ever
  - L28 (rank 1369):  to,  who,  standing,  alive,  whom,  I,  seen,  living,  left,  you
  - best L12 (rank 1): full:  person,  people,  who,  her,  death,  someone,  she,  I,  he,  last | no filter: \n, \n\n,  (,  person,  people,  who,  \n,  ,  -,  her
- **J++ experts next_all n256**
  - L12 (rank 2):  last,  person,  who,  people,  in,  death,  her,  of,  on,  alive
  - L20 (rank 4):  last,  whom,  who,  person,  human, 最后一,  of,  thing,  anyone,  woman
  - L24 (rank 3):  who,  whom,  person,  human, (person,  to, /people, 的人,  interview,  in
  - L28 (rank 112):  to,  standing,  I,  who,  alive, \n,  whom,  you,  left,  on
  - best L4 (rank 1): full:  person,  in,  or,  of,  who,  and, age,  a,  whose,  people | no filter:  __, ____,  ____,  ______, \n,  (,  _, \n\n,  ___,  _____
- **AJ++ single asked n256**
  - L12 (rank 60):  death,  deceased,  dying,  alive,  died,  dead,  last,  ghost,  graveyard,  corpse
  - L20 (rank 127088):  her,  ghost, /tiny, 在她的,  whom,  she,  who,  interviewed,  eviction,  Darth
  - L24 (rank 166572): 浪, tung,  Interview, weiler,  Bride, 橡皮, 痘, uang, 孽,  interviewed
  - L28 (rank 1687):  gal,  galaxy, 银河,  astro,  Astr,  astronom,  ast, 星系,  Galactic,  star
  - best L4 (rank 15): full:  nobody,  who,  stealing,  wearing,  someone,  everyone,  everybody,  somebody,  sleep,  getting | no filter:  nobody,  stealing,  who,  wearing,  someone,  everybody,  everyone,  somebody,  sleep,  getting
- **AJ++ experts asked n256**
  - L12 (rank 8):  someone,  last,  dying,  anyone,  deceased,  alive,  everyone,  person,  nobody,  who
  - L20 (rank 24):  Ghost,  Last,  Lynn,  PS,  PO,  POR,  PP,  Surv,  Psalm, LastName
  - L24 (rank 2): (Person, Person, .Person, 萧山,  Pers,  Personn,  Persona,  Personality, ajn,  PS
  - L28 (rank 1):  person,  gal, .person,  personal, /person, 残留,  galaxy,  residual,  personally,  standing
  - best L28 (rank 1): full:  person,  gal, .person,  personal, /person, 残留,  galaxy,  residual,  personally,  standing | no filter:  person,  Person,  gal, gal,  persons,  Gal, Gal, .person,  personal, Person
- **J++ single asked_nextword n256**
  - L12 (rank 10):  alive,  death,  deceased,  whom,  dying,  who,  herself,  last,  ghost,  person
  - L20 (rank 5395):  whom,  who,  her,  ghost,  last,  Darth,  she,  everyone,  lipstick,  Lynn
  - L24 (rank 42):  whom, to,  who, (Person,  Interview,  interviewed, inkin, .skin, tung, toon
  - L28 (rank 85):  To, -to, /to, 齿,  token,  standing,  tooth, king,  то,  Toe
  - best L4 (rank 6): full:  wearing,  next,  who,  flap,  nearby,  person,  nobody,  whom,  Nebraska,  alive | no filter:  wearing,  next,  who,  flap,  :,  nearby,  person,  nobody,  whom,  Nebraska
- **J++ experts asked_nextword n256**
  - L12 (rank 6):  alive,  herself,  death,  whom,  deceased,  person,  who,  last,  her,  dying
  - L20 (rank 1):  Person,  her,  Lynn,  PO,  Last,  whom,  Port,  she,  Personn, (Person
  - L24 (rank 2): (Person,  Person, .Person,  Persona, inkin,  Personality, 与人,  Personn, 王某,  People
  - L28 (rank 1):  person,  personally,  standing,  position,  phone,  personality,  king,  personal,  walking,  talking
  - best L28 (rank 1): full:  person,  personally,  standing,  position,  phone,  personality,  king,  personal,  walking,  talking | no filter:  person,  persons,  personally,  standing,  personality,  phone,  position,  king,  personal,  Person
- **map asked all CE**
  - L12 (rank 17):  Mary,  queen,  the,  to,  her,  died,  alive,  death,  swim,  dead
  - L20 (rank 38):  died,  death,  dead,  stopped,  to,  alive,  stop,  lost,  dying,  the
  - L24 (rank 6):  died,  alive,  dead,  death,  her,  person,  dying,  to,  she,  ghost
  - L28 (rank 8):  died,  death,  dead,  to,  alive,  dying,  name,  person,  the,  stop
  - best L4 (rank 3): full:  a,  the,  person,  danger,  safety,  people,  forest,  an,  character,  alive | no filter:  a,  the,  person,  danger,  safety,  people,  forest,  an,  character,  alive
- **map next_same all CE**
  - L12 (rank 9):  to,  who,  in,  for,  of,  ever,  was,  on,  person,  with
  - L20 (rank 198):  to,  in,  I,  she,  on,  of,  before,  who,  you,  that
  - L24 (rank 178):  to,  I,  in,  on,  who,  she,  you,  he,  of,  with
  - L28 (rank 133):  to,  I,  in,  standing,  on,  who,  of,  he,  that,  you
  - best L12 (rank 9): full:  to,  who,  in,  for,  of,  ever,  was,  on,  person,  with | no filter:  to,  who,  in,  for,  of,  ever,  was,  on,  person,  with
- **map asked n256 CE**
  - L12 (rank 35):  the,  a,  fire,  stop,  was,  to,  no,  she,  her,  ghost
  - L20 (rank 86):  the,  ghost,  a,  fire,  money,  name,  she,  was,  stop,  camera
  - L24 (rank 58):  she,  a,  the,  money,  ghost,  camera,  bad,  fire,  victory,  was
  - L28 (rank 84):  a,  the,  stop,  money,  she,  fire,  to,  was,  bad,  stopped
  - best L8 (rank 20): full:  ghost,  money,  the,  ship,  fire,  crime,  a,  treasure,  victory,  her | no filter:  ghost,  money,  the,  ship,  fire,  crime,  a,  treasure,  **,  victory
- **J++ released**
  - L12 (rank 5):  last,  who,  of,  in,  person,  on,  someone,  alive,  before,  to
  - L20 (rank 5):  of,  who,  last,  PN,  Person,  PS,  in,  PP,  whom,  on
  - L24 (rank 2):  who,  Person,  PN,  ever, (Person,  to,  Persona,  in,  whom,  human
  - L28 (rank 9):  alive,  who,  whom,  contact,  standing,  to,  of,  leave,  person,  contacted
  - best L24 (rank 2): full:  who,  Person,  PN,  ever, (Person,  to,  Persona,  in,  whom,  human | no filter:  who,  Person,  PN,  ever, (Person,  Persona,  to,  in, Person,  whom
- **logit lens**
  - L12 (rank 1112): acle, 围, illa, age, 也是最, hood, dar, 再,  in, ecto
  - L20 (rank 5863):  who, 也是最,  whom, acle, ély, alive, 亲, ically, ified, atee
  - L24 (rank 2417):  to,  who,  ever,  alive,  whom, ified,  remaining, /people,  in, ification
  - L28 (rank 474):  to,  standing,  alive,  who, ification,  in,  left,  ever, ified,  remaining
  - best L28 (rank 474): full:  to,  standing,  alive,  who, ification,  in,  left,  ever, ified,  remaining | no filter:  to,  standing,  alive,  who, ification,  in,  left,  ever, alive, ified

