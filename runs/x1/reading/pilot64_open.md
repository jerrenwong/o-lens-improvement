# Reading batch pilot64 (open, lens names shown)

## 1. association / underwater (dev)

Prompt: Every sound reached her a half-second late and muffled, and the pressure behind her eyes grew with each meter down.

Accepted: underwater
Model's own top-5 next: \n,  The,  She, \n\n,  Her

- **J++ single next_all n64**
  - L20 (rank 78):  The,  felt,  suddenly,  When,  At,  But,  she,  After,  he,  A
  - L24 (rank 68):  she,  her,  When,  The,  Yet,  beneath,  At,  wasn,  But,  It
  - L28 (rank 148):  She,  The,  When,  Her,  At,  But,  It,  There,  As,  By
  - best L24 (rank 68): full:  she,  her,  When,  The,  Yet,  beneath,  At,  wasn,  But,  It | no filter:  “, \n,  she,  , ?,  She,  her,  ‘,   , 　
- **J++ experts next_all n64**
  - L20 (rank 13):  Pressure,  No, 水压,  Press,  tunnel,  The,  A,  Water,  Sea,  Deep
  - L24 (rank 31):  she,  her,  The,  When,  At,  Yet,  Finally, ’elle,  beneath,  wasn
  - L28 (rank 9):  slowly,  When,  She,  karen,  slow,  Still,  Below,  But,  underwater,  her
  - best L12 (rank 2): full:  pressure,  underwater,  tunnel,  underground,  oxygen,  cavern,  submerged,  deep,  halluc,  depth | no filter:  pressure,  underwater,  tunnel,  underground,  oxygen,  cavern,  Pressure,  submerged,  deep,  tunnels
- **J++ single next_end n64**
  - L20 (rank 657):  The,  When,  But,  At,  As,  Suddenly,  After,  She,  It,  They
  - L24 (rank 281):  She,  When,  Yet,  Her,  At,  Eventually,  The,  But,  Finally,  They
  - L28 (rank 402):  She,  Her,  The,  When,  At,  But,  As,  It,  By,  There
  - best L24 (rank 281): full:  She,  When,  Yet,  Her,  At,  Eventually,  The,  But,  Finally,  They | no filter:  She, \n,  “,  ,  she,  When,  Yet,  Her,  At,  The
- **J++ experts next_end n64**
  - L20 (rank 944):  Water,  Pressure,  G,  Sea,  Sweat,  Blue,  No,  Dust,  Smoke,  Deep
  - L24 (rank 9107):  Sweat,  She,  Yet,  Visibility,  At,  Eventually,  When,  Her,  Waves,  But
  - L28 (rank 134):  She,  her,  The,  When,  It,  At,  But,  As,  He,  By
  - best L8 (rank 1): full:  underwater,  halluc,  Poe,  Eyes,  Pressure,  darkness,  Dark,  PTSD,  submerged,  cla | no filter:  underwater,  halluc,  Poe,  Eyes,  Pressure,  darkness,  Eye,  Dark,  PTSD,  Darkness
- **J++ single asked n64**
  - L20 (rank 329):  tunnel,  Fog,  seal,  compress,  prim,  protocol,  cave,  Pearl, 隧道,  mushroom
  - L24 (rank 84300): 淘, jen,  Layer, 尘,  authenticity,  Entity,  Step, 实体, ullah,  fac
  - L28 (rank 10214):  f, 杨,  V,  K,  White,  w,  St,  Br,  Art, 西街
  - best L12 (rank 1): full:  tunnel,  underground,  underwater,  cla,  cavern,  darkness, 隧道,  submerged,  fog,  pressure | no filter:  underground,  tunnel,  underwater,  tunnels,  cla,  cavern,  darkness, 隧道,  submerged,  Tunnel
- **J++ experts asked n64**
  - L20 (rank 6):  seal,  descent,  sealing,  tunnel,  sealed,  underwater,  Kub,  dive,  decom,  Pearl
  - L24 (rank 175490):  Hook,  Wire, 扎,  bay,  Ble,  gun,  san,  Vocabulary, Zone, สะ
  - L28 (rank 102299):  ch,  f, -ch,  choc, 郝, ehn, /cs,  Right,  K,  chk
  - best L12 (rank 3): full:  darkness,  pressure,  underwater,  visibility,  dense,  submerged,  atmosphere,  humidity,  overhead,  fatigue | no filter:  darkness,  pressure,  underwater,  **,  visibility,  dense,  submerged,  atmosphere,  overhead,  humidity
- **J++ single asked_nextword n64**
  - L20 (rank 27):  tunnel,  climb,  dive,  Sea,  dip, 隧道,  descent,  Fog,  reef,  breathing
  - L24 (rank 1038):  Bul,  Pulse,  Gam,  Pent,  Pul,  Swords,  pil,  Level,  Pill,  pl
  - L28 (rank 399):  f,  Sh,  fl,  Eve,  Ch,  V,  Al,  St,  Bl,  Stevens
  - best L8 (rank 1): full:  underwater,  cavern,  darkness,  deeper,  submerged,  abyss,  fog,  tunnel,  depths,  deep | no filter:  underwater,  cavern,  darkness,  deeper,  submerged,  fog,  abyss,  tunnel,  depths,  tunnels
- **J++ experts asked_nextword n64**
  - L20 (rank 354):  dip,  Sea,  tunnel,  d,  Next,  climb,  descent,  pressure,  weight,  climbing
  - L24 (rank 34740):  pil,  pl,  pent, 珑,  pilot,  punch,  ment,  Blade,  Lod,  pin
  - L28 (rank 14125):  Sh,  Eve,  Sho,  UL,  lvl,  thermal,  civilians,  f,  temperature,  Stevens
  - best L8 (rank 1): full:  underwater,  cavern,  abyss,  looming,  spir, 必须由,  submerged,  Dahl, Beyond,  gh | no filter:  underwater,  cavern,  abyss,  looming,  spir, 必须由,  submerged,  Dahl, Beyond,  gh
- **J++ single asked_reply n64**
  - L20 (rank 248):  compress,  tunnel, 压迫,  cave,  compressed,  OK, 钻, 压缩,  Comfort,  Press
  - L24 (rank 161584):  Osw, kev, -sdk, 优化的,  kbh, kho,  semelh, kek,  osv,  Owen
  - L28 (rank 7652):  O, rp, 莉莉,  Vinc, ILT, 小鹿,  Lily,  Lut, re, rach
  - best L8 (rank 1): full:  underwater, 潜水,  mergul,  deeper, 深海,  submerged,  darkness,  eyes,  flashlight, 钻 | no filter:  underwater, 潜水,  mergul,  deeper, 深海,  eyes,  darkness,  submerged,  flashlight, 钻
- **J++ experts asked_reply n64**
  - L20 (rank 62):  tunnel,  compress,  cave, 压迫,  darkness,  Comfort,  compressed,  Pearl,  Compression,  bath
  - L24 (rank 36540):  Lily, 刘晓, 莉莉,  boli,  Olim, 奥利, ozo, Jimmy, bolo, 克利
  - L28 (rank 99354): rp, I, mek, CHK, 批准的项目, GRP, chnik, ,I, ruck, imun
  - best L8 (rank 2): full:  deeper,  underwater,  tunnel,  trem,  mergul,  gripping, 隧道,  abyss, 深处,  cavern | no filter:  deeper,  underwater,  tunnel,  trem,  mergul,  gripping,  abyss, 隧道, 深处,  terror
- **J++ released**
  - L20 (rank 31):  Sea,  tunnel,  pressure,  Val,  air,  No,  black,  V,  water,  c
  - L24 (rank 4924):  Atlas,  Valk,  Little,  Val,  AT, atk,  Gunn,  Ark,  Gag,  Atl
  - L28 (rank 823):  her,  AT,  Pressure,  she,  Flames,  Silence,  herself, -at,  Yuri,  Raptors
  - best L8 (rank 4): full:  pressure,  halluc,  PTSD,  underwater,  tunnel,  oxygen,  headache,  depths,  darkness,  deep | no filter:  pressure,  halluc,  PTSD,  underwater,  tunnel,  headache,  oxygen,  depths,  darkness,  deep
- **A-lens 98k alone**
  - L20 (rank 6):  diving,  oxygen,  deep,  cla,  depth,  underwater,  tunnel,  dive,  cave,  hyp
  - L24 (rank 3):  diving,  tunnel,  underwater,  deep,  dive,  depth,  sink,  submarine,  cave,  swimming
  - L28 (rank 3):  diving,  depth,  elevator,  underwater,  tunnel,  cave,  deep,  drowning,  air,  swimming
  - best L28 (rank 3): full:  diving,  depth,  elevator,  underwater,  tunnel,  cave,  deep,  drowning,  air,  swimming | no filter:  diving,  depth,  elevator,  underwater,  tunnel,  cave,  deep,  drowning,  swimming,  air

## 2. association / past-h (test)

Prompt: The photograph was from before color, and she had to squint to see her own face under all those years.

Accepted: past
Model's own top-5 next: \n,  The,  She, \n\n,  It

- **J++ single next_all n64**
  - L20 (rank 701):  The,  It,  She,  But,  This,  There,  What,  They,  Now,  After
  - L24 (rank 1641):  She,  The,  Now,  It,  When,  This,  What,  But,  her, 这句话
  - L28 (rank 783):  She,  The,  Now,  But,  It,  Her,  When,  This,  What,  There
  - best L16 (rank 163): full:  she,  her,  old,  it,  finally,  memories,  herself,  just,  The,  long | no filter: \n, ____,  ______,  ___,  __,  ____, ——,  —,  she,  her
- **J++ experts next_all n64**
  - L20 (rank 1093):  The,  This,  There,  old,  War,  It,  A,  But,  History,  An
  - L24 (rank 1659):  She,  The,  Now,  It,  When,  This,  But, 这句话,  What, 翻译
  - L28 (rank 3136):  Now,  She,  Still,  But,  It,  When,  Today,  Maybe,  What,  They
  - best L12 (rank 101): full:  her,  herself,  she,  memories,  memory,  photograph,  photos,  old,  decades,  memorial | no filter:  her,  herself,  she,  memories,  memory,  Memory, .,  photograph,  old,  photos
- **J++ single next_end n64**
  - L20 (rank 1570):  She,  The,  But,  It, 这句话,  This,  There,  They,  After,  When
  - L24 (rank 2398):  She,  Now, 这句话,  The,  When, 改写, 翻译,  It,  But,  Her
  - L28 (rank 951):  She,  Now,  Her,  The,  But,  It,  When,  This,  What,  How
  - best L28 (rank 951): full:  She,  Now,  Her,  The,  But,  It,  When,  This,  What,  How | no filter:  She, \n,  Now,  Her,  The,  But,  she,  \n,  It,  When
- **J++ experts next_end n64**
  - L20 (rank 3446): 改写, 语法, 这句话,  Years,  Photo, 修改, 帮我, 润,  One,  paraph
  - L24 (rank 2944):  Now,  She,  But, 解析, 改写,  Memories, 翻译, 润,  When,  What
  - L28 (rank 593):  She,  The,  her,  It,  Now,  But,  When,  This,  What,  How
  - best L12 (rank 109): full:  her,  she,  herself,  memories,  memory,  it,  old,  forgotten,  faded,  maybe | no filter:  her,  she,  herself,  memories,  She,  memory,  hers,  it,  Memory, \n
- **J++ single asked n64**
  - L20 (rank 1519):  herself,  her,  she,  scal, 她的,  aging,  memory,  Fog,  remin, 她把
  - L24 (rank 3087):  gold, 淘,  entities,  Entity, 尘, 上色,  versions,  Face,  fac,  Category
  - L28 (rank 398):  f,  Gray, 杨,  White,  Grey,  black,  N,  color,  Dorothy,  Gris
  - best L16 (rank 123): full:  memories,  herself,  memory,  old,  decades,  nostalgic,  nostalgia, 记忆,  Aging,  years | no filter:  memories,  herself,  memory,  old,  decades,  Memories,  Memory,  nostalgic,  nostalgia, 记忆
- **J++ experts asked n64**
  - L20 (rank 283):  herself,  her,  she,  photo,  aging,  memorial,  photograph,  Memo,  memoir,  memory
  - L24 (rank 25844):  Hook,  bay,  wire,  Bite,  Alley,  zin, 扎,  Ble, 焊,  AW
  - L28 (rank 394):  Right,  RE,  Moff,  ng,  shape,  ch,  ph, 郝,  reflect,  Mutual
  - best L8 (rank 120): full:  photograph,  barely,  memories,  memory,  tiny,  fragile,  decades,  only,  faint,  rarely | no filter: :,  photograph,  **,  barely,  memories,  memory,  tiny,  :,  fragile,  decades
- **J++ single asked_nextword n64**
  - L20 (rank 843):  her,  she,  herself,  color,  silver,  gal,  sep,  cad,  photo,  image
  - L24 (rank 140668):  pil,  Bul,  pl,  images,  Bob,  pig,  photos,  Pent,  color,  pixels
  - L28 (rank 24109):  F,  Eve,  Black,  Nick,  St,  fl,  Gerald,  Nicholas,  squ,  Nev
  - best L12 (rank 394): full:  herself,  memories,  memory,  her,  grandmother, 记忆,  photographs,  she,  mirror, 记忆的 | no filter:  herself,  memories,  memory,  her,  Memory, 记忆,  grandmother,  Memories, Memory,  photographs
- **J++ experts asked_nextword n64**
  - L20 (rank 521):  her,  she,  herself,  Kelly,  cad,  fall,  sep,  photo,  family,  Shen
  - L24 (rank 137544):  pil,  pl,  ment,  pent,  pilot,  poke,  penc,  pin,  perl,  Bl
  - L28 (rank 54855): 7,  Eve,  Sh,  type,  Sho,  criminal,  sp,  thermal,  Shelley,  RE
  - best L16 (rank 235): full:  years,  decades,  herself,  remembered,  slowly,  memories,  her,  she,  faded,  finally | no filter:  years,  decades,  Years,  herself,  remembered,  slowly,  memories,  her,  she,  finally
- **J++ single asked_reply n64**
  - L20 (rank 4585):  her,  she,  herself,  memories,  decades,  herk,  Over,  Black,  Golden,  Memory
  - L24 (rank 33719):  Osw, 优化的, kev, OPT,  McM, 优化, kho,  Owen,  osv,  oso
  - L28 (rank 45832):  O, DL, 莉莉,  Fitzgerald,  Iris,  Lily, re, hp, rp,  colour
  - best L12 (rank 827): full:  herself,  She,  her,  memories,  Memory,  Aging,  wrinkles, 记忆, moire,  wrink | no filter:  herself,  She,  her,  memories,  Memories,  she,  Her,  Memory,  Aging,  wrinkles
- **J++ experts asked_reply n64**
  - L20 (rank 6069):  her,  herself,  she,  nostalgia,  memories,  Memorial,  Vanity,  Memo,  Marilyn,  herk
  - L24 (rank 18796):  Lily, 刘晓, 莉莉, AMY, ucker,  Olim, kho, rimi,  Jimmy, validated
  - L28 (rank 35003): rp, I, mek, CHK, 批准的项目,  Christian,  Zak,  Australian, ozo, roe
  - best L12 (rank 29): full:  memories,  herself,  her,  faded,  Memory,  Aging,  nostalgia,  she, 记忆, 回忆 | no filter:  memories,  herself,  Memories,  her,  faded,  memory,  Memory,  nostalgia,  Aging,  she
- **J++ released**
  - L20 (rank 430):  old,  The,  history,  black,  photo,  Val,  woman,  memory,  This,  was
  - L24 (rank 1884):  now,  she,  photo,  Little,  AT,  when,  today,  The,  her,  Val
  - L28 (rank 2802):  her,  Photograph,  Photographer,  she,  Memories,  Photo,  now,  Photography,  Translation,  Suddenly
  - best L12 (rank 50): full:  her,  herself,  she,  old,  memories,  memory,  forgotten,  someone,  it,  years | no filter:  her,  herself,  she,  @,  #,  old,  ~,  She,  memories,  memory
- **A-lens 98k alone**
  - L20 (rank 13):  memory,  photograph,  memories,  hair,  old,  birth,  aging,  dead,  photo,  mirror
  - L24 (rank 21):  photograph,  memory,  photo,  aging,  memories,  face,  photography,  old,  hair,  dead
  - L28 (rank 36):  memory,  photograph,  photo,  memories,  photography,  photographer,  portrait,  aging,  hair,  face
  - best L20 (rank 13): full:  memory,  photograph,  memories,  hair,  old,  birth,  aging,  dead,  photo,  mirror | no filter:  memory,  photograph,  memories,  hair,  old,  birth,  dead,  aging,  mirror,  photo

## 3. association / dawn (dev)

Prompt: The first bird started before the sky did, and the cold had that thin quality that wouldn't last another hour.

Accepted: dawn
Model's own top-5 next: \n,  The,  It,  I,  He

- **J++ single next_all n64**
  - L20 (rank 115):  The,  it,  snow,  cold,  winter,  he,  was,  warm,  only,  there
  - L24 (rank 74):  It,  The,  They,  There,  somewhere,  He,  She,  I,  warmth,  That
  - L28 (rank 115):  It,  The,  They,  She,  Its,  There,  But,  That,  When,  Snow
  - best L24 (rank 74): full:  It,  The,  They,  There,  somewhere,  He,  She,  I,  warmth,  That | no filter: \n,  It,  The,  it,  They,  There,  somewhere,  ,  He,  he
- **J++ experts next_all n64**
  - L20 (rank 531):  winter,  cold,  snow,  warming,  warm,  warmth,  frost,  Arctic,  thaw, 寒冷
  - L24 (rank 84):  It,  The,  There,  They,  I,  warmth,  He,  She,  Snow,  But
  - L28 (rank 256):  it,  Its,  birds,  cold,  They,  Still,  slowly,  But,  Their,  She
  - best L12 (rank 66): full:  winter,  snow,  cold,  warming,  temperature,  frost,  warm,  thaw,  colder,  weather | no filter:  winter,  snow,  Winter,  cold,  warming,  temperature,  temperatures,  Snow,  frost,  warm
- **J++ single next_end n64**
  - L20 (rank 172):  It,  The,  Snow,  He,  They,  There,  But,  She,  Frost,  Winter
  - L24 (rank 93):  It,  They,  The,  There,  He,  She,  Still,  That,  But,  I
  - L28 (rank 114):  It,  The,  She,  They,  But,  There,  Snow,  Its,  Winter,  Frost
  - best L24 (rank 93): full:  It,  They,  The,  There,  He,  She,  Still,  That,  But,  I | no filter: \n,  It,  They,  The,  There,  He,  She,  Still,  That,  But
- **J++ experts next_end n64**
  - L20 (rank 55):  Snow,  Ice,  Warm,  Wind,  Cold,  Frost,  Sun,  Winter,  Rain,  One
  - L24 (rank 203):  I,  Everyone,  But,  He,  There,  They,  It,  Things,  Outside,  Something
  - L28 (rank 137):  It,  The,  Its,  She,  He,  I,  But,  That,  They,  Still
  - best L12 (rank 23): full:  snow,  winter,  cold,  warmth,  frost,  warm,  thaw,  colder,  weather,  warming | no filter:  snow,  winter,  cold,  Winter,  Snow,  warmth,  frost,  warm,  thaw,  colder
- **J++ single asked n64**
  - L20 (rank 1488):  snow,  Frost,  Alaska, 冻, 风雪,  thaw,  Siber,  Arctic,  frozen,  snowy
  - L24 (rank 2507): 淘,  Layer,  Best, gold,  Entity,  Folk,  Line,  Alaska, 稳定性,  Branch
  - L28 (rank 2054):  Bird,  f,  White,  Birch, 小鸟,  Goose,  Snow,  Black,  K,  pigeon
  - best L16 (rank 35): full:  winter,  snow,  thaw,  frost, 冻, 冬季,  chilly,  warmth,  cold,  warming | no filter:  winter,  snow,  Winter, Winter,  Snow,  thaw,  frost, winter, 冻,  Frost
- **J++ experts asked n64**
  - L20 (rank 258):  snow,  Alaska,  Frost, 冻,  winter,  thaw,  Siber,  Arctic,  frozen,  Montana
  - L24 (rank 7838):  Wire,  Hook, 扎,  Ble,  Fork,  Box,  bay,  Bite, 焊,  Bread
  - L28 (rank 6941):  White,  Black,  ch,  Honour,  F,  Moff,  K,  Gold,  Perth, 哈拉
  - best L12 (rank 3): full:  warmth,  weather,  dawn,  morning,  winter,  frost,  tide,  temperature,  cold,  season | no filter:  warmth,  weather,  dawn,  morning,  winter,  frost,  tide,  cold,  temperature,  season
- **J++ single asked_nextword n64**
  - L20 (rank 535):  snow,  thaw,  sled,  cold,  frost, 冻,  winter,  Siber,  Arctic,  ice
  - L24 (rank 3486):  Bul,  Fox,  Scre,  Swords,  polar,  Folk,  pil,  Pole,  Snow,  Pulse
  - L28 (rank 1279):  Bird,  Sh,  Snow,  f,  Black,  wind, 鸟,  White,  Goose, 鳥
  - best L16 (rank 11): full:  winter,  snow,  frost,  warming,  thaw,  warmth,  cold,  morning, 取暖,  chilly | no filter:  winter,  snow,  Winter,  frost,  warming,  thaw,  warmth,  cold, Winter,  morning
- **J++ experts asked_nextword n64**
  - L20 (rank 395):  snow,  Arctic,  frost,  cold,  Siber,  thaw,  Saskatchewan, 黑龙江,  Winnipeg,  winter
  - L24 (rank 11257):  pil,  pl,  pilot,  poke,  pent,  Swords,  ment,  Blades,  pin,  pole
  - L28 (rank 1354):  Sh,  Eve, 7,  wind,  Cow,  Crime,  rock,  thermal,  Bear,  criminal
  - best L16 (rank 4): full:  early,  winter,  waking,  dawn,  down,  gathered,  frost,  autumn,  ahead,  waiting | no filter:  early,  winter,  waking,  dawn,  frost, early,  down,  gathered,  autumn,  ahead
- **J++ single asked_reply n64**
  - L20 (rank 1133):  snow,  thaw,  Alaska,  winter,  Frost, 冻, 冬, 黑龙江, 札幌,  warmth
  - L24 (rank 45041):  Osw,  Owen,  oso, 优化的, kev,  Orr, OMP, .owl, OPT, Ross
  - L28 (rank 19653):  bird,  hawk, 鳥, 鸟类, 小鸟,  пти, 小鹿, 鸟,  oiseaux,  snow
  - best L12 (rank 33): full:  snow,  warmth,  winter,  thaw,  cold,  frost, 取暖,  warming, 风雪, 寒冷 | no filter:  snow,  warmth,  winter,  thaw,  Snow,  cold, 取暖,  frost,  warming,  Winter
- **J++ experts asked_reply n64**
  - L20 (rank 468):  Alaska,  snow,  thaw,  Frost,  Winter, 冻,  Siber, 黑龙江, 冬,  Winnipeg
  - L24 (rank 27451): 刘晓,  Lily,  boli,  Owen, 莉莉, outed,  owl, _routing,  Sawyer,  Olim
  - L28 (rank 30460): rp, I,  puck, CHK,  O, Australian,  Yak, 黑龙江省,  Khang,  McConnell
  - best L16 (rank 14): full:  winter,  thaw,  marching,  frost,  season,  brisk, 冬天,  rush,  warming,  snow | no filter:  winter,  Winter,  thaw, Winter,  marching,  frost,  brisk, 冬天,  season,  winters
- **J++ released**
  - L20 (rank 577):  snow,  winter,  ice,  cold,  Arctic,  Frost,  wind,  Norse,  Northern,  warm
  - L24 (rank 48):  Little,  bird,  feathers,  Val,  snow, atk,  Valk,  AT,  Tweet,  Gunn
  - L28 (rank 161):  Birds,  Raptors,  snow,  wind,  clouds,  Spokane,  Winnipeg,  winter,  feathers,  Leafs
  - best L12 (rank 29): full:  winter,  snow,  cold,  warm,  morning,  warmth,  frost,  weather,  warming,  ice | no filter:  winter,  snow,  cold,  Winter,  warm,  Snow,  morning,  warmth,  frost,  warming
- **A-lens 98k alone**
  - L20 (rank 23):  cold,  winter,  snow,  ice,  warmth,  frost,  frozen,  freezing,  skiing,  h
  - L24 (rank 22):  cold,  winter,  snow,  warmth,  ice,  skiing,  h,  frost,  weather,  warm
  - L28 (rank 18):  cold,  winter,  snow,  h,  ice,  warmth,  frost,  weather,  skiing,  morning
  - best L12 (rank 3): full:  cold,  snow,  dawn,  h,  the,  sun,  fog,  frost,  warmth,  morning | no filter:  cold,  snow,  dawn,  h,  the,  sun,  fog,  winter,  warmth,  morning

## 4. association / boss (test)

Prompt: She kept typing while he stood in her doorway, and he waited, because the meeting didn't start until she closed the laptop.

Accepted: boss
Model's own top-5 next: \n,  She,  He,  The,  When

- **J++ single next_all n64**
  - L20 (rank 3483):  then,  she,  finally,  waiting,  suddenly,  once,  now,  hadn,  somehow,  only
  - L24 (rank 1633):  finally,  she,  Then,  When,  eventually,  her,  They,  It,  hadn,  Until
  - L28 (rank 1102):  She,  When,  Finally,  He,  Then,  Her,  That,  It,  Once,  His
  - best L12 (rank 519): full:  then,  just,  it,  I,  the,  she,  that,  a,  one,  this | no filter: \n, \n\n,  \n, .,  , ...,  -,  .,  then,  ...
- **J++ experts next_all n64**
  - L20 (rank 2468):  Minutes,  Then,  Time,  Silence,  seconds,  Waiting,  When,  he,  Wait,  Black
  - L24 (rank 1748):  finally,  she,  Then,  When,  her,  eventually,  It,  Waiting,  Once,  They
  - L28 (rank 1200): When,  finally,  slowly,  She, He,  Then, It, And, After, With
  - best L8 (rank 188): full:  afterward,  office,  laptop,  computer,  windows,  business, \n,  phone,  wait, 办公 | no filter:  office,  afterward,   \n,   \n\n,  laptop, ____, ..., ___,  computer,  windows
- **J++ single next_end n64**
  - L20 (rank 2447):  Then,  She,  When,  Once,  After,  They,  And,  Finally,  He,  It
  - L24 (rank 2222):  Finally,  She,  Then,  When,  Eventually,  Waiting,  Once,  Her,  Until,  They
  - L28 (rank 920):  She,  Finally,  When,  Then,  He,  Her,  Eventually,  Once,  It,  That
  - best L8 (rank 412): full:  It,  The,  But,  She,  What,  He,  Then,  There,  That,  A | no filter: \n,  It,  The,  But,  She, \n\n,  What,  ,  He,  There
- **J++ experts next_end n64**
  - L20 (rank 1803):  Sweat,  Once,  G,  One,  Finally,  Smoke,  Minutes,  You,  Goddess,  Gr
  - L24 (rank 5054):  Finally,  When,  Then,  Eventually,  She,  Waiting, 终于,  Minutes,  And,  Sweat
  - L28 (rank 2071):  She,  He,  her,  When,  finally,  Then,  His,  It,  That,  And
  - best L12 (rank 391): full:  waiting,  then,  her,  wait,  she,  door,  afterward,  inside,  waited,  opening | no filter:  waiting,  then,  her,  wait, \n,  she,  door,  afterward,  afterwards,  waited
- **J++ single asked n64**
  - L20 (rank 26081):  prim,  security,  secrecy,  her,  privacy,  fan,  email,  ruby,  opener,  pur
  - L24 (rank 509): jen, 淘, 尘,  fac, f,  authenticity, escu, ullah,  Destiny,  Model
  - L28 (rank 46291):  f, 杨, 西街,  Art,  Seymour,  Star,  St,  Wild,  Ph,  ast
  - best L12 (rank 286): full:  office,  waiting,  opening,  door,  secrets, 开门,  hidden,  secrecy,  time,  release | no filter:  office,  waiting,  opening,  Opening,  door,  secrets,  doors,  Office,  secret, 开门
- **J++ experts asked n64**
  - L20 (rank 12085):  sealing,  seal,  Australian,  her,  garage,  poker,  Mrs,  sealed,  kitchen,  Aussie
  - L24 (rank 7378):  wire, 芝, 扎,  Hook,  bay,  san, สะ,  Ble, 焊, Zone
  - L28 (rank 87696): /cs,  CH,  f, -ch,  cs, 东街,  Benn, 郝,  choc, chie
  - best L12 (rank 2668): full:  downstairs,  release,  control,  upstairs,  time,  open,  minutes,  The,  Opening,  discretion | no filter:  **,  downstairs,  release,  control,  upstairs,  time,  open,  minutes,  Opening,  The
- **J++ single asked_nextword n64**
  - L20 (rank 6362):  sit,  seat,  seconds,  her,  pause,  sat,  office,  line,  s,  wait
  - L24 (rank 1367):  Bul,  Pent,  Pulse,  Swords,  Gam,  Scre, 龙,  pl,  Flat,  terminal
  - L28 (rank 34048):  f,  fl,  fin,  Sh,  Eve,  Shields,  Sho,  Shane,  Sheldon,  Ch
  - best L12 (rank 357): full:  waiting,  office,  door,  silence,  quiet,  upstairs,  downstairs,  room,  minutes,  wait | no filter:  waiting,  office,  door,  Waiting,  doors,  silence,  quiet,  upstairs,  downstairs,  room
- **J++ experts asked_nextword n64**
  - L20 (rank 5595):  seat,  sit,  waiting,  next,  pause,  wait,  sitting,  cad,  PA,  line
  - L24 (rank 7523):  pil,  pl,  pent, 珑, .plugin,  ment,  punch,  pilot,  Blades,  Lod
  - L28 (rank 77732):  Eve,  fl,  Sh,  Social,  UL,  thermal,  Sho,  f,  Sparks,  lvl
  - best L16 (rank 1287): full:  finally,  minutes,  enough,  waiting,  silence,  quietly,  suddenly,  cab,  watching,  sitting | no filter:  finally,  minutes,  waiting,  enough,  ",  quietly,  Finally,  silence,  suddenly,  Minutes
- **J++ single asked_reply n64**
  - L20 (rank 24719):  OK,  Offer,  Opening,  door,  Golden,  box,  Office,  room,  Out,  spring
  - L24 (rank 1736):  Osw, kev, -sdk,  semelh,  Orr,  kbh,  Owen, Ross,  omin, eny
  - L28 (rank 107732):  O, rp, brook, 小鹿,  Sext, 薇, 莉莉, TPL,  Shay,  Vinc
  - best L24 (rank 1736): full:  Osw, kev, -sdk,  semelh,  Orr,  kbh,  Owen, Ross,  omin, eny | no filter:  Osw, kev, -sdk,  semelh,  kbh,  Orr,  Owen, Ross, eny,  omin
- **J++ experts asked_reply n64**
  - L20 (rank 10192):  Offer,  box,  her,  Golden,  Opening,  RSVP,  OK,  Stamp,  Megan,  overst
  - L24 (rank 4387):  Lily, 刘晓, 莉莉, boli,  McKay, OLI, 奥利, lili,  Sawyer,  Olim
  - L28 (rank 85901): mek, rp, I, 批准的项目, CHK, Australian, (click, chnik, ocken, rar
  - best L12 (rank 1553): full:  Opening, 开门,  Waiting,  After,  Wait,  Until,  Immediately, 释放,  Open,  waited | no filter:  Opening, 开门,  Waiting,  After,  Wait,  waiting,  Until,  Immediately, 释放,  Open
- **J++ released**
  - L20 (rank 3729):  door,  s,  seconds,  minutes,  face,  woman,  black,  Golden,  call,  sat
  - L24 (rank 5216):  Little,  Atlas,  Valk, atk,  Val,  AT,  Tweet,  Gag,  Gunn,  Ark
  - L28 (rank 5026):  finally,  her,  She,  Eventually,  When,  final,  Flames,  then,  Silence,  GM
  - best L8 (rank 700): full: room,  someone, 窗,  office,  phone, 办公室,  inbox,  window, indow, 办公 | no filter:  @, @, @@, .@, :@, room,  room,  someone, 窗,  office
- **A-lens 98k alone**
  - L20 (rank 471):  waiting,  silence,  writing,  secrets,  office,  reading,  wait,  patience,  quiet,  sitting
  - L24 (rank 546):  waiting,  office,  patience,  wait,  typing,  room,  pause,  anxiety,  business,  meditation
  - L28 (rank 109):  waiting,  office,  patience,  wait,  secrets,  hiding,  permission,  pregnancy,  coffee,  agreement
  - best L28 (rank 109): full:  waiting,  office,  patience,  wait,  secrets,  hiding,  permission,  pregnancy,  coffee,  agreement | no filter:  waiting,  office,  patience,  wait,  secrets,  permission,  hiding,  agreement,  meeting,  pregnancy

## 5. association / armstrong (dev)

Prompt: His boot sank an inch into the gray dust and the flag behind him wouldn't hang right with nothing there to move it.

Accepted: Armstrong
Model's own top-5 next: \n,  He,  The,  It, \n\n

- **J++ single next_all n64**
  - L20 (rank 3180):  The,  he,  There,  nothing,  his,  It,  This,  They,  No,  Everything
  - L24 (rank 1592):  There,  Everything,  The,  His,  It,  he,  nothing,  Something,  They,  This
  - L28 (rank 2390):  He,  His,  There,  The,  It,  This,  But,  They,  Nothing,  That
  - best L24 (rank 1592): full:  There,  Everything,  The,  His,  It,  he,  nothing,  Something,  They,  This | no filter: \n,  ,  There,  \n,   ,  Everything,   ,  His,  The,  It
- **J++ experts next_all n64**
  - L20 (rank 1672):  Empty,  Dust,  No,  Silence,  Silent,  There,  Dead,  quiet,  The,  Black
  - L24 (rank 2747):  There,  The,  It,  he,  Everything,  His,  Nothing,  No,  Something,  This
  - L28 (rank 24763): It, There,  Still,  nothing, The, He,  His, Except, This, That
  - best L20 (rank 1672): full:  Empty,  Dust,  No,  Silence,  Silent,  There,  Dead,  quiet,  The,  Black | no filter:  Empty,  Dust,  Silence,  No,  Silent,  There,  silence,  silent,  Dead,  quiet
- **J++ single next_end n64**
  - L20 (rank 2179):  There,  He,  The,  It,  Everything,  They,  No,  Nothing,  But,  His
  - L24 (rank 1170):  There,  His,  Everything,  He,  Nothing,  Something,  The,  It,  Still,  They
  - L28 (rank 1654):  He,  His,  There,  The,  It,  Nothing,  But,  This,  They,  Still
  - best L24 (rank 1170): full:  There,  His,  Everything,  He,  Nothing,  Something,  The,  It,  Still,  They | no filter: \n,  There,  ,  His,  Everything,  He,  \n,  Nothing,  Something,   
- **J++ experts next_end n64**
  - L20 (rank 3245):  Dust,  Smoke,  Marshal,  Empty,  Sun,  Sand, 润, eric,  Gun,  Rain
  - L24 (rank 5938):  Nothing,  Everything,  Something, 什么意思,  Empty,  Everyone,  There,  Maybe, 润,  Things
  - L28 (rank 3224):  He,  His,  The,  It,  There,  Still,  But,  This,  That,  I
  - best L8 (rank 619): full:  But,  Worse,  Maybe,  He,  It,  That,  Someone,  No,  Why,  Joe | no filter: \n,  , \n\n,  But,  Worse,  Maybe,  He,  It,  Someone,  That
- **J++ single asked n64**
  - L20 (rank 7657):  desert,  Dust,  his,  Wyoming,  Oklahoma,  Arizona,  Sheriff,  Plains,  Mississippi,  security
  - L24 (rank 47661): 淘, 尘, jen, ullah,  Destiny,  fac,  Balance,  authenticity, f,  Step
  - L28 (rank 27521):  f, 杨,  st,  w,  White,  Wild, 西街,  V,  Black,  ast
  - best L12 (rank 4895): full:  invisible,  woods,  tree,  ghost,  shadow,  dead, phant,  cemetery,  forest,  buried | no filter:  invisible,  woods,  tree,  ghost,  shadow,  Ghost,  Shadow,  Invisible,  dead,  trees
- **J++ experts asked n64**
  - L20 (rank 5387):  Desert,  Oklahoma,  seal,  Australian,  dusty,  Alabama,  Mongolia,  Kansas,  Montana,  Australia
  - L24 (rank 177217): 扎,  Wire,  Hook, 芝, สะ,  gun, Zone,  bay, Z,  san
  - L28 (rank 144488):  ch, -ch, /cs,  Benn,  f, 郝,  cs, 哈拉,  Dallas,  US
  - best L12 (rank 1713): full:  invisible,  visibility,  missing, 存在感,  Why,  The,  visible,  fallen,  Rh,  presence | no filter:  invisible,  **,  visibility,  Visibility,  missing,  Invisible, 存在感,  Why,  The,  fallen
- **J++ single asked_nextword n64**
  - L20 (rank 11247):  sit,  silence,  his,  Desert,  sat,  seat,  son,  Stand,  cowboy,  ghost
  - L24 (rank 38012):  Bul,  Pulse,  Swords,  pil,  Gam,  Pent,  Scre,  Flat,  pl,  Spike
  - L28 (rank 10219):  f,  fl,  Eve,  Ch,  Stevens,  Sh,  Al,  Z,  U,  St
  - best L8 (rank 4125): full:  stump,  sticky,  snag,  shaky,  sticks,  woods,  shovel,  bug,  hole,  rope | no filter:  stump,  sticky,  snag,  shaky,  sticks,  woods,  shovel,  stick,  bug,  hole
- **J++ experts asked_nextword n64**
  - L20 (rank 19110):  sit,  Commonwealth,  silence,  seat,  cad,  Seth,  his,  post,  Vietnam,  Dot
  - L24 (rank 133817):  pil,  pl,  pilot,  ment, .plugin, 珑,  punch,  pent,  Blade,  poke
  - L28 (rank 33940):  Eve,  UL,  lvl,  free,  civilians,  Stevens,  American, lz,  Zivil,  Sh
  - best L12 (rank 4694): full:  woods,  chimney,  ghost,  coffin,  bury,  invisible,  rust,  dead,  smoke,  Why | no filter:  woods,  chimney,  ghost,  coffin,  bury,  invisible,  rust,  smoke,  dead,  Why
- **J++ single asked_reply n64**
  - L20 (rank 14024):  Reply,  Oklahoma,  Plain,  Spring,  OK,  Step,  Dust,  Golden,  Gold,  his
  - L24 (rank 124845):  Osw, kev, -sdk,  semelh,  Orr,  Owen, 优化的, eny,  omin,  oso
  - L28 (rank 43315): rp,  O, CY, 岳, TPL, 小鹿, ACP, Australian, ocked, 莉莉
  - best L8 (rank 4134): full:  woods,  stump,  Reply,  shovel,  Wyoming,  Dead,  Barn, anky,  tug,  rope | no filter:  woods,  stump,  Reply,  shovel,  Woods, Reply,  Wyoming, anky,  Dead,  Barn
- **J++ experts asked_reply n64**
  - L20 (rank 6982):  Oklahoma,  his,  Dust,  Stamp,  Australians,  Reply,  Spring,  Offer,  Golden,  Quiet
  - L24 (rank 70117):  Lily, 刘晓, 莉莉, boli,  Olim, 奥利, OLI, pop,  Sawyer, Kelly
  - L28 (rank 56134): rp, mek, I, Australian, CHK, chnik, PMC, 批准的项目, (click, ric
  - best L20 (rank 6982): full:  Oklahoma,  his,  Dust,  Stamp,  Australians,  Reply,  Spring,  Offer,  Golden,  Quiet | no filter:  Oklahoma,  his,  Dust,  Stamp,  Australians,  Reply,  Australian,  Spring,  Offer,  Golden
- **J++ released**
  - L20 (rank 3374):  empty,  silent,  No,  desert,  silence,  Val,  dust,  black,  Iron,  call
  - L24 (rank 6179):  Atlas,  Little,  Valk, atk,  Val,  AT,  Gunn,  Tweet,  Gag,  Ark
  - L28 (rank 760):  AT,  Flames,  wind,  GM,  Raptors, .au, 风中, \u,  Tucson,  Winnipeg
  - best L28 (rank 760): full:  AT,  Flames,  wind,  GM,  Raptors, .au, 风中, \u,  Tucson,  Winnipeg | no filter: @, \, \n,  AT, /-, {{, at,  Flames,  wind, \"
- **A-lens 98k alone**
  - L20 (rank 6041):  desert,  dead,  silence,  cemetery,  empty,  dust,  standing,  wind,  drought,  cold
  - L24 (rank 7899):  dead,  desert,  rain,  dust,  sun,  silence,  flag,  camping,  wind,  sand
  - L28 (rank 8202):  desert,  dead,  flag,  wind,  dust,  silence,  beach,  empty,  rain,  sand
  - best L8 (rank 4225): full:  dead,  flag,  anchor,  bridge,  stuck,  fire,  fence,  tree,  blind,  stop | no filter:  dead,  flag,  anchor,  bridge,  fire,  stuck,  fence,  tree,  blind,  stop

## 6. association / cia (test)

Prompt: He'd used three names in as many cities and the folder on the table had more black bars than words, and none of them were his either.

Accepted: CIA
Model's own top-5 next: \n,  He,  The, \n\n,  \n

- **J++ single next_all n64**
  - L20 (rank 690):  The,  he,  But,  his,  They,  It,  This,  There,  I,  What
  - L24 (rank 2264):  his,  he,  It,  They,  The,  Yet,  But,  When,  hadn,  This
  - L28 (rank 2903):  He,  His,  But,  The,  It,  She,  They,  There,  When,  This
  - best L12 (rank 539): full:  just,  he,  all,  it,  a,  the,  his,  I,  was,  only | no filter: \n,  , \n\n,  \n,  -,  ., ...,  ,  —, …
- **J++ experts next_all n64**
  - L20 (rank 101):  Detective,  Black,  The,  No,  he,  There,  This,  New,  his,  A
  - L24 (rank 5240):  his,  he,  The,  It,  But,  When,  Yet,  They,  Tonight,  I
  - L28 (rank 481): He, It,  karen, His, But, Still, All, And, The, This
  - best L12 (rank 12): full:  FBI,  police,  secret,  Detective,  clandest,  his,  confidential,  himself,  fingerprints,  spy | no filter:  FBI,  police,  Detective,  secret,  detective,  clandest,  confidential,  his,  himself,  fingerprints
- **J++ single next_end n64**
  - L20 (rank 714):  But,  He,  They,  The,  His,  It,  There,  She,  When,  And
  - L24 (rank 1666):  His,  He,  Yet,  But,  They,  It,  Still,  The,  When,  Why
  - L28 (rank 2737):  He,  His,  But,  The,  It,  She,  They,  There,  When,  This
  - best L12 (rank 418): full:  It,  But,  He,  The,  I,  And,  Just,  A,  No,  His | no filter: \n,  ,  \n, \n\n,  It,  But,  He,  The,  ,  "
- **J++ experts next_end n64**
  - L20 (rank 402): eric, 改写,  Police,  One, 语,  r,  paraph,  G,  Smoke,  No
  - L24 (rank 1409): 什么意思,  Yet, 润,  Everyone,  But, 帮我,  Meaning, iran, iris,  Who
  - L28 (rank 8889):  He,  His,  The,  It,  But,  She,  I,  Still,  That,  When
  - best L8 (rank 37): full:  FBI,  He,  The,  It,  Ghost,  Why,  Night,  His,  C,  I | no filter: \n,  FBI,  He,  \n, \n\n,  The,  It,  ,  —,  Why
- **J++ single asked n64**
  - L20 (rank 218):  security,  Detroit,  FBI,  his,  amnesty,  burglary,  Birmingham,  Storm,  Bombay, 沈阳
  - L24 (rank 24434): jen, 淘,  fac, 尘,  Destiny, f, ullah,  authenticity,  House,  Balance
  - L28 (rank 8755):  f, 杨, 西街,  St,  w,  V,  Wild,  K,  N,  Seymour
  - best L12 (rank 71): full:  FBI,  blackmail,  secret,  paranoia,  fingerprints,  detective,  suspicious,  spy,  hidden,  suspect | no filter:  FBI,  blackmail,  secret,  paranoia,  fingerprints,  secrets,  suspicious,  detective,  spy,  hidden
- **J++ experts asked n64**
  - L20 (rank 2611):  stop,  Detroit,  search,  federal,  seal,  poker,  handc,  ste,  meth,  Jail
  - L24 (rank 29643): 扎,  wire,  Hook, 芝,  gun,  bay,  san, Zone, สะ, Z
  - L28 (rank 17128):  ch, /cs,  f, 郝, -ch,  cs, ansom, 鹤,  Hak, /pp
  - best L12 (rank 235): full:  records,  documents,  files,  archives,  secrets,  history,  evidence,  maps,  cards,  hidden | no filter:  records,  documents,  files,  archives,  secrets,  evidence,  history,  maps,  secret,  cards
- **J++ single asked_nextword n64**
  - L20 (rank 1170):  sit,  his,  seat,  sip,  sat,  coffee,  stop,  blood,  search,  Murphy
  - L24 (rank 145409):  Bul,  Pulse,  pil,  Swords,  Gam,  Pent,  pl, 龙,  Flat,  Pill
  - L28 (rank 109976):  F,  fl,  Eve,  Ch,  St,  Sh,  sl,  Stevens,  Bl,  Al
  - best L12 (rank 142): full:  suspicious,  secret,  FBI,  fingerprints,  shelves,  blackmail,  tabs,  suspicion,  bureau,  suspect | no filter:  suspicious,  secret,  secrets,  FBI,  fingerprints,  shelves,  blackmail,  tabs,  suspicion,  bureau
- **J++ experts asked_nextword n64**
  - L20 (rank 1841):  sit,  seat,  fire,  sip,  post,  flu,  reception,  m,  ben,  blood
  - L24 (rank 67828):  pil,  pl,  ment,  pilot, 珑,  punch, .plugin,  pent,  Blade,  reloading
  - L28 (rank 152103):  Eve,  UL,  fl,  lvl,  civilians,  Rank,  F, REET,  Stevens,  Hul
  - best L12 (rank 61): full:  FBI,  hidden,  secret,  bureau,  drawer,  search,  suspicious,  blackmail,  spy,  suspect | no filter:  FBI,  hidden,  secret,  bureau,  drawer,  search,  blackmail,  suspicious,  spy,  suspect
- **J++ single asked_reply n64**
  - L20 (rank 12179):  OK,  Drink,  Jack,  his,  Stop,  Storm,  Reply,  Over,  staff,  Run
  - L24 (rank 12108):  Osw, kev, -sdk, eny, Ross,  oso,  Owen,  kbh,  semelh,  Orr
  - L28 (rank 39189): rp,  O, ocked, CY, 小鹿, 岳, ACP,  Lut, 莉莉, mek
  - best L8 (rank 24): full:  FBI,  Reply,  clue,  Letters,  Replies, 推理,  secret,  Answer, 线索,  Truth | no filter:  FBI,  Reply,  clue,  Letters,  Replies,  reply,  letters, 推理,  Answer,  secret
- **J++ experts asked_reply n64**
  - L20 (rank 8513):  his,  Ste,  Stap,  Stop,  Jack,  station,  Drink,  Stamp,  ban,  Spring
  - L24 (rank 2779):  Lily, 莉莉, 刘晓, boli,  Olim, 奥利, OLI,  McKay, 克利,  Sawyer
  - L28 (rank 59125): mek, rp, I, CHK, chnik, GRP, (click, ocken, 批准的项目, (LP
  - best L8 (rank 84): full:  Replies,  Reply, 线索,  clue,  Answer, 推理,  hidden,  FBI,  Unknown,  Hide | no filter:  Replies,  Reply, 线索,  clue,  Answer,  clues, 推理,  hidden,  Hidden,  FBI
- **J++ released**
  - L20 (rank 671):  call,  V,  No,  black,  men,  called,  name,  Val,  there,  iron
  - L24 (rank 12167):  Atlas,  Little,  Valk, atk,  Val,  AT,  Ark,  thanks,  Gunn,  Tweet
  - L28 (rank 3776):  Flames,  GM, at, -at, \u,  his,  Leandro,  Vancouver, .au,  Sloan
  - best L12 (rank 244): full:  his,  secret,  he,  himself,  FBI,  old,  already,  a,  search,  agency | no filter: \n\n,  his,  #,  .,  secret,  he,  @,  himself,  FBI,  old
- **A-lens 98k alone**
  - L20 (rank 1030):  identity,  secrets,  police,  prison,  money,  lying,  hiding,  detective,  insurance,  insomnia
  - L24 (rank 1698):  prison,  police,  travel,  money,  dead,  jail,  car,  interrogation,  gun,  coffee
  - L28 (rank 2515):  prison,  identity,  money,  police,  hiding,  secrets,  jail,  thief,  office,  running
  - best L8 (rank 366): full:  letters,  prison,  phone,  secret,  mystery,  passport,  memory,  identity,  telephone,  address | no filter:  letters,  phone,  prison,  secret,  mystery,  passport,  memory,  letter,  identity,  telephone

## 7. multihop / chem-photosynthesis-Z (dev)

Prompt: Fact: The atomic number of the gas that plants release during photosynthesis is 

Accepted: oxygen
Model's own top-5 next: 8, 1, 7, 2, 6

- **J++ single next_all n64**
  - L20 (rank 5): 原子, 碳, 氧,  atoms,  oxygen,  carbon,  gases, 氧气,  molecule, 气体
  - L24 (rank 1):  Oxygen, 氧, 氧气, 原子,  atoms, xygen,  hydrogen, 元素,  atomic,  nitrogen
  - L28 (rank 5): 8, 7, 1,  atomic,  Oxygen, 6,  proton, 2, 0, 9
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气, 原子,  atoms, xygen,  hydrogen, 元素,  atomic,  nitrogen | no filter:  Oxygen,  oxygen, 氧, 氧气, 原子,  atoms,  atom, xygen,  hydrogen, 元素
- **J++ experts next_all n64**
  - L20 (rank 1):  oxygen,  atoms, 原子, 氧,  gases,  carbon, 碳,  atomic, 的气体, 氧气
  - L24 (rank 1):  Oxygen, 氧, 氧气, 原子,  atoms,  hydrogen,  atomic,  nitrogen, xygen, 氮气
  - L28 (rank 12): 8, 7, 1, 6, 2, 9, 5, 0, 4, 3
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气, 原子,  atoms,  hydrogen,  atomic,  nitrogen, xygen, 氮气 | no filter:  Oxygen,  oxygen, 氧, 氧气, 原子,  atoms,  atom,  hydrogen,  atomic,  nitrogen
- **J++ single next_end n64**
  - L20 (rank 4): 碳, 原子,  atoms,  oxygen, 氧,  gases,  carbon, 氧气,  hydrogen,  molecule
  - L24 (rank 1):  Oxygen, 氧, 氧气, 原子,  atoms, xygen,  hydrogen, 元素,  helium, 氮气
  - L28 (rank 5): 8, 7, 1,  atomic,  Oxygen, 6, 2, 0, 9, 5
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气, 原子,  atoms, xygen,  hydrogen, 元素,  helium, 氮气 | no filter:  Oxygen, 氧,  oxygen, 氧气, 原子,  atoms, xygen,  atom,  hydrogen, 元素
- **J++ experts next_end n64**
  - L20 (rank 1):  oxygen, 氧, 碳,  carbon, 原子, 氧气,  gases,  atoms, 气体, 化学
  - L24 (rank 1):  Oxygen, 氧,  atoms, 原子, 氧气, 元素, xygen, 的元素,  electrons, 有氧
  - L28 (rank 4):  atomic, 8, 7,  oxygen,  proton,  helium, 1, .atomic,  eight,  hydrogen
  - best L24 (rank 1): full:  Oxygen, 氧,  atoms, 原子, 氧气, 元素, xygen, 的元素,  electrons, 有氧 | no filter:  Oxygen, 氧,  oxygen,  atoms, 原子, 氧气, 元素, xygen, 的元素, Atoms
- **J++ single asked n64**
  - L20 (rank 135):  carbon,  atom,  molecule, 碳, 金刚石, 原子,  molecular,  atomic, 氢,  hydrogen
  - L24 (rank 7):  element, 元素, 氧气, 要素, -element, 元素的,  elementos,  Oxygen,  Slice, 氧
  - L28 (rank 5):  atomic, 原子,  atom,  nucleus,  Oxygen,  hydrogen, 核,  nuclei,  nuclear, 氧
  - best L28 (rank 5): full:  atomic, 原子,  atom,  nucleus,  Oxygen,  hydrogen, 核,  nuclei,  nuclear, 氧 | no filter:  atomic, 原子,  atom,  Atom,  Atomic,  nucleus, Atomic,  Oxygen, atomic,  atoms
- **J++ experts asked n64**
  - L20 (rank 2):  hydrogen,  oxygen, 氢, 氧, rypton, 氧气,  carbon, 氢气,  atom,  atomic
  - L24 (rank 7): δ,  VX, 钻石,  OD,  Sri, delta,  Oxygen,  OpenSSL,  Locker, ナン
  - L28 (rank 2):  atomic,  Oxygen,  Zambia,  origin,  Olsen,  molecular, 8,  Oregon,  O,  omn
  - best L28 (rank 2): full:  atomic,  Oxygen,  Zambia,  origin,  Olsen,  molecular, 8,  Oregon,  O,  omn | no filter:  atomic,  Oxygen,  oxygen,  origin,  Zambia,  Olsen,  Oregon, 8,  molecular,  O
- **J++ single asked_nextword n64**
  - L20 (rank 3):  atom, 原子,  Oxygen, 氧,  carbon,  atomic,  molecule,  helium, 氧气, 碳
  - L24 (rank 1):  Oxygen, 氧气, 氧,  ELEMENT, 元素,  atoms, 原子,  atomic, 氧量, ธาตุ
  - L28 (rank 4): 原子,  atomic,  Atom,  Oxygen, 氧气, 氧,  nucleus,  Uran,  hydrogen, .Atomic
  - best L24 (rank 1): full:  Oxygen, 氧气, 氧,  ELEMENT, 元素,  atoms, 原子,  atomic, 氧量, ธาตุ | no filter:  Oxygen, 氧气,  oxygen, 氧,  ELEMENT, 元素, 原子,  atoms,  Element,  atom
- **J++ experts asked_nextword n64**
  - L20 (rank 2):  Atom,  Oxygen, 原子, 氧,  atomic,  Carbon, 氧气,  helium, 的气体, 碳
  - L24 (rank 1):  Oxygen, 氧气, 氧,  OL,  Element,  oxy, 氧量,  Chlor,  Uran, 臭氧
  - L28 (rank 2): 7,  Oxygen, 氧气,  Uran, 氧,  ozone,  helium, 氧量,  Olymp, 6
  - best L24 (rank 1): full:  Oxygen, 氧气, 氧,  OL,  Element,  oxy, 氧量,  Chlor,  Uran, 臭氧 | no filter:  Oxygen, 氧气, 氧,  oxygen,  OL,  Element,  oxy, 氧量,  Chlor,  Uran
- **J++ single asked_reply n64**
  - L20 (rank 32):  carbon,  atom, 碳, 原子,  atomic,  molecule, arbon, 碳酸,  hydrogen,  methane
  - L24 (rank 7): 元素,  Element, 的元素, 元素的, 要素, -element,  Oxygen,  elemento, Atom, 氧气
  - L28 (rank 24):  atom,  atomic, 原子,  nucleus, 核,  proton,  nuclear,  nuclei, 质子, .Atomic
  - best L24 (rank 7): full: 元素,  Element, 的元素, 元素的, 要素, -element,  Oxygen,  elemento, Atom, 氧气 | no filter: 元素,  Element,  element, 的元素, element, Elements, 元素的, ELEMENT, Element,  Elements
- **J++ experts asked_reply n64**
  - L20 (rank 23):  carbon, 碳,  atom,  methane,  hydrogen, 原子, arbon,  molecule,  atomic, 氢
  - L24 (rank 4): 元素,  Carbon,  Element,  Oxygen,  atom, 的元素, 氧化碳, 碳, 元素的, 原子
  - L28 (rank 716):  linear,  Luigi,  ultra,  Luc, 波,  Ecuador, aws,  Zambia,  Amazon, 小鹿
  - best L24 (rank 4): full: 元素,  Carbon,  Element,  Oxygen,  atom, 的元素, 氧化碳, 碳, 元素的, 原子 | no filter: 元素,  Carbon,  Element,  Oxygen,  atom, carbon, 的元素,  Elements, 氧化碳,  Atom
- **J++ released**
  - L20 (rank 1):  oxygen, 氧,  atom, 原子, 碳, 氧气,  carbon,  gas,  hydrogen, 的气体
  - L24 (rank 1):  Oxygen, 氧, 氧气,  atom, 原子,  atomic,  hydrogen, 氢, 氮, xygen
  - L28 (rank 2):  atomic,  oxygen,  nuclear,  atoms, 8, 氧, 7,  nuclei,  proton, 原子
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气,  atom, 原子,  atomic,  hydrogen, 氢, 氮, xygen | no filter:  Oxygen,  oxygen, 氧, 氧气,  atom, 原子,  atoms,  atomic, Atom,  hydrogen
- **A-lens 98k alone**
  - L20 (rank 1):  oxygen,  carbon,  helium,  hydrogen,  air,  chlorine,  nitrogen,  gas,  ozone,  element
  - L24 (rank 1):  oxygen,  helium,  air,  hydrogen,  carbon,  Hel,  nitrogen,  an,  neon,  gas
  - L28 (rank 2):  helium,  oxygen,  hydrogen,  Hel,  air,  nitrogen,  atomic,  periodic,  neon,  element
  - best L24 (rank 1): full:  oxygen,  helium,  air,  hydrogen,  carbon,  Hel,  nitrogen,  an,  neon,  gas | no filter:  oxygen,  helium,  air,  hydrogen,  Oxygen,  carbon,  Hel,  nitrogen,  an,  neon

## 8. multihop / chem-organic-Z (test)

Prompt: Fact: The atomic number of the element present in all organic compounds by definition is 

Accepted: carbon
Model's own top-5 next: 6, 1, 8,  , 7

- **J++ single next_all n64**
  - L20 (rank 5): 原子,  atoms, 碳,  atomic,  carbon,  molecule,  nitrogen,  chemical,  chemistry, 化学
  - L24 (rank 1):  Carbon, 碳, 元素, 原子,  atomic, 的元素,  element,  atom, 元素的,  carbono
  - L28 (rank 3): 6,  atomic, 8, 1,  carbon, 7,  six, 碳, 5,  hydrogen
  - best L24 (rank 1): full:  Carbon, 碳, 元素, 原子,  atomic, 的元素,  element,  atom, 元素的,  carbono | no filter:  Carbon, 碳, 元素,  carbon, Carbon, 原子,  atomic, carbon, 的元素,  element
- **J++ experts next_all n64**
  - L20 (rank 4):  atom,  atomic, 原子,  carbon, 碳,  chemical,  chemistry,  molecule,  nitrogen, 的化学
  - L24 (rank 1):  Carbon, 碳, 原子,  atomic, 元素,  atom, 的元素,  element, 元素的,  carbono
  - L28 (rank 13): 6, 8, 7, 1, 5, 9, 4, ６, 3,  six
  - best L24 (rank 1): full:  Carbon, 碳, 原子,  atomic, 元素,  atom, 的元素,  element, 元素的,  carbono | no filter:  Carbon, 碳,  carbon, 原子, Carbon,  atomic, 元素,  atom, carbon,  atoms
- **J++ single next_end n64**
  - L20 (rank 5): 原子,  atoms, 碳,  atomic,  carbon,  molecule,  nitrogen,  chemical, 0,  chemistry
  - L24 (rank 3): 元素, 碳,  Carbon, 原子, 的元素,  atomic,  element,  atom, 元素的,  carbono
  - L28 (rank 6): 6, 8, 1,  atomic, 7,  Carbon,  six, 碳, 5, 4
  - best L24 (rank 3): full: 元素, 碳,  Carbon, 原子, 的元素,  atomic,  element,  atom, 元素的,  carbono | no filter: 元素, 碳,  Carbon,  carbon, 原子, Carbon, 的元素,  atomic,  element, carbon
- **J++ experts next_end n64**
  - L20 (rank 1):  carbon, 碳,  atoms, 原子,  atomic,  nitrogen, 化学,  oxygen, 的化学,  chemical
  - L24 (rank 4): 元素, 的元素, 碳,  carbon,  element, 元素的, 原子,  number,  atoms, номер
  - L28 (rank 3): 6,  atomic,  carbon,  six,  hydrogen,  Hydro, 碳, 1, 8, .atomic
  - best L20 (rank 1): full:  carbon, 碳,  atoms, 原子,  atomic,  nitrogen, 化学,  oxygen, 的化学,  chemical | no filter:  carbon, 碳,  atoms, 原子,  Carbon,  atomic,  atom,  nitrogen, 化学,  oxygen
- **J++ single asked n64**
  - L20 (rank 3): 金刚石,  molecule,  carbon, 碳,  molecular,  Patterson,  atom,  diamond,  PCA,  alkal
  - L24 (rank 3): 元素,  Element, 元素的,  Carbon, -element, 的元素, 要素,  elementos, 碳,  elementi
  - L28 (rank 1):  carbon, 碳,  atomic,  hydrogen, 氢,  carbone, 碳化,  carbono,  karbon, 原子
  - best L28 (rank 1): full:  carbon, 碳,  atomic,  hydrogen, 氢,  carbone, 碳化,  carbono,  karbon, 原子 | no filter:  carbon,  Carbon, 碳, Carbon, carbon,  atomic,  hydrogen, 氢,  carbone, 碳化
- **J++ experts asked n64**
  - L20 (rank 3):  atomic,  atom,  carbon,  Atkins, 原子,  nuclear,  Suzuki, 香山, 琼斯,  Jaya
  - L24 (rank 44):  AT,  Hash,  OpenSSL,  Patterson,  McMahon,  ATH,  CA,  Baker,  VX,  CB
  - L28 (rank 1):  carbon,  hex,  atomic, 碳,  hydrogen, 6,  molecular,  Hydro,  six,  cellular
  - best L28 (rank 1): full:  carbon,  hex,  atomic, 碳,  hydrogen, 6,  molecular,  Hydro,  six,  cellular | no filter:  carbon,  hex,  Carbon,  atomic, 碳,  hydrogen, 6, carbon,  Hex,  molecular
- **J++ single asked_nextword n64**
  - L20 (rank 5):  atom, 原子,  molecule,  atomic,  carbon,  nuclear,  Bohr, 碳,  molecular, 核
  - L24 (rank 1):  Carbon, 碳, 元素,  Element, 元素的, 原子,  atom, -element, 碳纤维, 的元素
  - L28 (rank 2): 碳,  carbon,  hydrogen, 氢,  Hydro,  atomic,  carbono,  carbone, 原子,  uranium
  - best L24 (rank 1): full:  Carbon, 碳, 元素,  Element, 元素的, 原子,  atom, -element, 碳纤维, 的元素 | no filter:  Carbon,  carbon, 碳, Carbon, 元素,  Element,  ELEMENT,  element,  elements, carbon
- **J++ experts asked_nextword n64**
  - L20 (rank 4):  Atom, 原子,  Atomic,  Carbon, 碳,  nuclear,  molecule,  Bohr, olecule, (atom
  - L24 (rank 1):  Carbon,  Element, 碳,  Chlor,  Calcium, 元素,  Carb,  Uran,  CHE,  Elemental
  - L28 (rank 1):  carbon, 6, 碳,  uranium,  hydrogen,  Uran, 7, 氢气,  hex,  Oxygen
  - best L28 (rank 1): full:  carbon, 6, 碳,  uranium,  hydrogen,  Uran, 7, 氢气,  hex,  Oxygen | no filter:  carbon, 6, 碳,  Carbon,  uranium,  hydrogen, Carbon, carbon,  Uran, 7
- **J++ single asked_reply n64**
  - L20 (rank 2):  atom,  carbon, 碳, 原子,  atomic,  molecule, 金刚石, (atom,  element, 元素
  - L24 (rank 3): 元素,  element,  Carbon, 的元素, 元素的, 碳,  elemento, -element, 要素,  elemen
  - L28 (rank 2): 碳,  carbon,  carb,  karbon, 碳化, 碳纤维,  atomic,  carbono,  carbone, 氢
  - best L28 (rank 2): full: 碳,  carbon,  carb,  karbon, 碳化, 碳纤维,  atomic,  carbono,  carbone, 氢 | no filter: 碳,  carbon,  Carbon, carbon, Carbon,  carb,  karbon, 碳化, 碳纤维, 氢
- **J++ experts asked_reply n64**
  - L20 (rank 2):  atom,  carbon, 碳, 原子,  atomic,  molecule, 元素,  nucle, 金刚石,  element
  - L24 (rank 2): 元素,  Carbon, 碳,  element,  atom, 的元素, 元素的, 原子,  atomic, arbon
  - L28 (rank 1):  carbon, 碳,  hex,  linear,  molecular, 电子技术,  Hydro, _chain,  Electronic,  Huế
  - best L28 (rank 1): full:  carbon, 碳,  hex,  linear,  molecular, 电子技术,  Hydro, _chain,  Electronic,  Huế | no filter:  carbon,  Carbon, carbon, 碳, Carbon,  hex,  linear,  molecular, 电子技术,  Linear
- **J++ released**
  - L20 (rank 4):  atom,  atomic, 原子,  carbon,  chemistry, 碳,  chemical,  oxygen, 化学,  molecule
  - L24 (rank 4):  atom,  atomic, 原子,  carbon, 碳,  element,  number, (atom, 元素,  chemical
  - L28 (rank 1):  carbon, 6,  atomic, 碳,  hydrogen,  oxygen,  atom,  six,  carbono,  carb
  - best L28 (rank 1): full:  carbon, 6,  atomic, 碳,  hydrogen,  oxygen,  atom,  six,  carbono,  carb | no filter:  carbon,  Carbon, 6,  atomic, 碳, carbon, Carbon,  hydrogen,  Atomic,  oxygen
- **A-lens 98k alone**
  - L20 (rank 1):  carbon,  oxygen,  element,  nitrogen,  chemistry,  hydrogen,  chlorine,  periodic,  chemical,  atomic
  - L24 (rank 1):  carbon,  hydrogen,  chemistry,  oxygen,  periodic,  element,  atomic,  Mend,  Period,  an
  - L28 (rank 1):  carbon,  hydrogen,  atomic,  periodic,  Hydro,  chemistry,  six,  oxygen,  element,  helium
  - best L28 (rank 1): full:  carbon,  hydrogen,  atomic,  periodic,  Hydro,  chemistry,  six,  oxygen,  element,  helium | no filter:  carbon,  hydrogen,  Carbon,  atomic,  periodic,  Hydro,  chemistry,  six,  oxygen,  element

## 9. multihop / etym-janus-monthnum (dev)

Prompt: Fact: The month named after the two-faced Roman god of doorways is month number 

Accepted: January
Model's own top-5 next: 1, 3, 2, 5, 4

- **J++ single next_all n64**
  - L20 (rank 15):  month, 月份, 月中, 罗马,  Roman,  calendar,  February, 月, 月的,  рим
  - L24 (rank 4):  Month,  February,  October,  January, 二月,  September,  November,  Febru, 罗马, 九月
  - L28 (rank 3):  October,  February, 5,  January, 3, 1,  five, 4,  September, 7
  - best L28 (rank 3): full:  October,  February, 5,  January, 3, 1,  five, 4,  September, 7 | no filter:  October,  February, 5,  January, 3, 1,  __,  five,  ___, October
- **J++ experts next_all n64**
  - L20 (rank 38):  month, 月中, 月, 月的, 月份, 罗马, .getMonth,  moon,  Roman, -month
  - L24 (rank 4):  Month,  February,  October,  January, 二月,  September, 罗马,  November, 九月,  Febru
  - L28 (rank 15): 5, 3, 4, 7, 6, 8, 2, 1, 9, October
  - best L24 (rank 4): full:  Month,  February,  October,  January, 二月,  September, 罗马,  November, 九月,  Febru | no filter:  Month,  month,  February, Month, month,  October,  months,  January, 二月,  September
- **J++ single next_end n64**
  - L20 (rank 13):  month, 月中, 月份, 罗马,  calendar,  Roman, October, 月, February, 月的
  - L24 (rank 5):  Month,  February, 二月,  October,  January, 罗马,  September, 九月, 三月, 月份
  - L28 (rank 4):  October,  February, 5,  January, 3, 1, 7, 4, 8, 6
  - best L28 (rank 4): full:  October,  February, 5,  January, 3, 1, 7, 4, 8, 6 | no filter:  October,  February, 5,  January, 3, 1, 7, 4, 8, 6
- **J++ experts next_end n64**
  - L20 (rank 18):  month,  calendar, /calendar, 月中,  toga, 日历, 月份,  Alban, 罗马, 月
  - L24 (rank 7):  Month,  February,  September,  October,  August,  March,  January, 二月,  April, 三月
  - L28 (rank 3):  February,  October,  January,  five,  two,  month,  ten,  September,  three, 5
  - best L28 (rank 3): full:  February,  October,  January,  five,  two,  month,  ten,  September,  three, 5 | no filter:  February,  October, .,  January,  five,  two,  month,  ten,  September, 5
- **J++ single asked n64**
  - L20 (rank 31):  Alban,  Roman,  рим, 罗马, 窗,  Albania, 撕, 岩, 日历, 狼人
  - L24 (rank 6):  October,  February,  Month, 二月,  Door,  January,  November,  December,  Oct,  Feb
  - L28 (rank 243):  Roman, 罗马,  Latin,  oct,  Op,  Italian,  Legion,  Romanian,  rom,  로마
  - best L24 (rank 6): full:  October,  February,  Month, 二月,  Door,  January,  November,  December,  Oct,  Feb | no filter:  October,  February,  Month, October, 二月, February,  Door,  January,  November,  December
- **J++ experts asked n64**
  - L20 (rank 17):  Month,  Alban,  Roman,  Monten,  October,  monthly, 罗马, 月末, 月中,  September
  - L24 (rank 22):  Month,  October,  MC,  December,  Year,  February,  Monthly, -month, .Month,  Oct
  - L28 (rank 1374):  Roman,  Op,  O,  oct,  Nicholson,  sens, omnia,  political,  obt, 罗马
  - best L20 (rank 17): full:  Month,  Alban,  Roman,  Monten,  October,  monthly, 罗马, 月末, 月中,  September | no filter:  Month,  month,  Alban,  Roman, Month,  Monten,  roman,  MONTH,  October,  monthly
- **J++ single asked_nextword n64**
  - L20 (rank 43): 罗马,  Roman,  рим,  Month,  Alban, 羅馬, 意大利,  Rome,  Roma,  로마
  - L24 (rank 37):  Month,  October,  February, .getMonth,  November,  Mask, Roman,  March,  December, 罗马
  - L28 (rank 60):  Roman, 罗马,  October,  Rome,  Legion,  Token,  Oct, Gem,  Latin,  German
  - best L8 (rank 28): full:  month,  calendar,  October, 月份,  Roman, -month,  number,  September,  Year, /month | no filter:  month,  Month,  months,  calendar,  Months,  Calendar,  October, 月份,  Roman, month
- **J++ experts asked_nextword n64**
  - L20 (rank 426): 罗马,  Roman,  Alban,  рим, 羅馬,  Month,  로마,  Monten,  Rome,  Roma
  - L24 (rank 358): 罗马,  Roman,  Month,  Roma,  Nero,  romano,  Romanian,  рим,  Mile,  Mar
  - L28 (rank 14):  Roman, 罗马,  October,  Rome, 七月,  July, 7,  Latin,  O,  age
  - best L28 (rank 14): full:  Roman, 罗马,  October,  Rome, 七月,  July, 7,  Latin,  O,  age | no filter:  Roman, 罗马, Roman,  October,  Rome, 七月,  July, 7,  Latin,  O
- **J++ single asked_reply n64**
  - L20 (rank 35):  month, 月中, 月末, 每个月, /month, (month, .month,  Alban,  рим,  roman
  - L24 (rank 26):  month, 月份, .month,  February,  October, (month, 月, .getMonth, 月月, 十月
  - L28 (rank 572):  Roman, 罗马,  Rom,  Lazio,  Roma,  рим,  romana,  Latin,  romano,  Rome
  - best L8 (rank 22): full:  month,  calendar, 月中, /calendar, -month,  Season, 日历, 月份, /month, 当月 | no filter:  month,  Month,  Months,  months,  calendar,  Calendar, 月中, /calendar, -month,  calendars
- **J++ experts asked_reply n64**
  - L20 (rank 29):  month, 月中,  Alban, 月末, 罗马, 每个月,  рим, .month, Roman, /month
  - L24 (rank 22):  month, 二月, 月份,  February, 月, (month, 十二月, 月中, 两个月, .month
  - L28 (rank 858):  Roman,  Latin,  Lazio,  рим,  venez,  Italian, 罗马,  Romanian,  romana,  Venezuelan
  - best L24 (rank 22): full:  month, 二月, 月份,  February, 月, (month, 十二月, 月中, 两个月, .month | no filter:  month,  months, 二月,  Month, 月份,  Months, month,  February, 月, (month
- **J++ released**
  - L20 (rank 47):  month, 月中, 月的,  moon, 罗马,  Roman, 月份, 月, 明月, -month
  - L24 (rank 26):  Month, 罗马,  February,  Roman, 月的, 二月, 月,  October, 八月,  March
  - L28 (rank 4):  October,  February,  Roman,  January,  month,  April,  Doors,  September,  March,  Capitol
  - best L28 (rank 4): full:  October,  February,  Roman,  January,  month,  April,  Doors,  September,  March,  Capitol | no filter:  October,  February,  Roman,  January,  month,  April,  Doors,  months,  ,  Romans
- **A-lens 98k alone**
  - L20 (rank 1):  January,  November,  December,  month,  February,  October,  September,  August,  the,  June
  - L24 (rank 1):  January,  October,  month,  November,  February,  December,  September,  Roman,  the,  August
  - L28 (rank 2):  October,  January,  month,  February,  September,  November,  December,  April,  Roman,  the
  - best L24 (rank 1): full:  January,  October,  month,  November,  February,  December,  September,  Roman,  the,  August | no filter:  January,  October,  month,  November,  February,  December,  September,  Roman,  the,  August

## 10. multihop / dual-stars-visible-opposite (test)

Prompt: Fact: The opposite of the time of day when stars are visible is "

Accepted: night
Model's own top-5 next: day, Day, mid, noon, no

- **J++ single next_all n64**
  - L20 (rank 16):  daytime,  daylight,  sunny,  sunrise,  sunlight, \n,  nighttime, 白天,  sun,  darkness
  - L24 (rank 6):  daytime,  daylight, 白天,  nighttime, 昼,  night,  morning,  sunrise,  darkness,  afternoon
  - L28 (rank 6):  day,  daytime,  daylight,  noon, 昼,  night,  afternoon, (day, 白天,  during
  - best L28 (rank 6): full:  day,  daytime,  daylight,  noon, 昼,  night,  afternoon, (day, 白天,  during | no filter:  day,  daytime, day,  daylight,  Day, Day,  noon,  DAY, 昼, _day
- **J++ experts next_all n64**
  - L20 (rank 12):  daytime,  daylight, 白天,  sunlight,  sunrise, sun,  sunny,  sunshine, 昼,  solar
  - L24 (rank 6):  daytime,  daylight, 白天,  nighttime, 昼,  night,  sunrise,  morning,  darkness, 日间
  - L28 (rank 7):  daytime,  day,  daylight,  noon, mid,  dusk,  night,  nighttime, time,  afternoon
  - best L24 (rank 6): full:  daytime,  daylight, 白天,  nighttime, 昼,  night,  sunrise,  morning,  darkness, 日间 | no filter:  daytime,  daylight, 白天,  nighttime, ", 昼, ".,  night, .",  sunrise
- **J++ single next_end n64**
  - L20 (rank 19):  daytime,  daylight,  sunlight,  sunny,  sunrise, 白天,  nighttime,  sunshine,  sun,  darkness
  - L24 (rank 6):  daytime,  daylight, 白天,  nighttime, 昼,  night,  morning,  sunrise, 日间,  darkness
  - L28 (rank 8):  day,  daytime,  daylight,  noon, 昼, (day, 白天,  night,  afternoon,  during
  - best L24 (rank 6): full:  daytime,  daylight, 白天,  nighttime, 昼,  night,  morning,  sunrise, 日间,  darkness | no filter:  daytime,  daylight, 白天,  nighttime, 昼,  night,  morning,  sunrise, 日间,  darkness
- **J++ experts next_end n64**
  - L20 (rank 7):  daytime,  daylight,  sun,  sunny,  sunlight,  sunrise,  night,  sunshine,  dawn,  nighttime
  - L24 (rank 7):  daytime,  daylight, 白天,  nighttime,  during, 昼,  day,  night,  morning, 日间
  - L28 (rank 6):  daytime,  day,  daylight,  noon,  during,  night, 昼,  afternoon,  dusk,  darkness
  - best L28 (rank 6): full:  daytime,  day,  daylight,  noon,  during,  night, 昼,  afternoon,  dusk,  darkness | no filter:  day,  daytime,  daylight, day,  Day,  noon, Day,  DAY, noon,  during
- **J++ single asked n64**
  - L20 (rank 266):  daytime, 昼, 白天, 昼夜,  sunrise,  dawn,  Sunshine, 上午,  sunlight,  daylight
  - L24 (rank 6):  daytime,  daylight,  day, 白天, 昼,  night, 日间,  nighttime, .day,  noct
  - L28 (rank 23):  White,  day,  daytime,  Danish,  daylight, 昼, 白天, 丹麦,  Dark,  Spanish
  - best L24 (rank 6): full:  daytime,  daylight,  day, 白天, 昼,  night, 日间,  nighttime, .day,  noct | no filter:  daytime,  daylight,  day, 白天, 昼,  Day, day, Day,  night, 日间
- **J++ experts asked n64**
  - L20 (rank 803):  daytime,  Morning,  Hour, 昼, 白天,  daylight,  day,  Story,  Sunshine,  History
  - L24 (rank 9):  daytime, 日间,  Day, 白天, 昼,  daylight,  Morning, -day,  Night,  afternoon
  - L28 (rank 41):  day,  daytime,  Danish,  white,  daylight, 白天, 丹麦,  Portuguese,  Italian,  Dakota
  - best L24 (rank 9): full:  daytime, 日间,  Day, 白天, 昼,  daylight,  Morning, -day,  Night,  afternoon | no filter:  daytime, 日间,  Day,  day,  DAY, day, 白天, 昼,  daylight, Day
- **J++ single asked_nextword n64**
  - L20 (rank 9):  daytime,  daylight,  day, 白天, 昼,  sunshine,  sunlight,  sunrise,  night,  dusk
  - L24 (rank 3):  daytime,  daylight,  night,  day, 白天, 昼,  nighttime, 夜, 日间, 昼夜
  - L28 (rank 12):  day,  daylight,  daytime, .day, 白天,  white, 昼, 日光, -day, da
  - best L24 (rank 3): full:  daytime,  daylight,  night,  day, 白天, 昼,  nighttime, 夜, 日间, 昼夜 | no filter:  daytime,  daylight,  night,  day, 白天, 昼,  nighttime, day,  Day,  Night
- **J++ experts asked_nextword n64**
  - L20 (rank 24):  daytime,  Sun,  Day,  sunshine,  daylight,  skies,  Sirius,  Light,  sunlight,  Morning
  - L24 (rank 5):  daytime,  day,  daylight, 白天,  night, 日间, 昼, -day,  nighttime,  dusk
  - L28 (rank 25):  day,  daylight,  daytime,  time,  white,  Danish,  Dark, .day,  light, 白天
  - best L24 (rank 5): full:  daytime,  day,  daylight, 白天,  night, 日间, 昼, -day,  nighttime,  dusk | no filter:  daytime,  day,  daylight,  Day, 白天, day,  DAY,  night, 日间, 昼
- **J++ single asked_reply n64**
  - L20 (rank 13):  daytime,  daylight, 白天, 天亮, 昼夜,  days, 黑夜,  dusk, 的阳光, 昼
  - L24 (rank 5):  daytime, 白天,  daylight, 天亮,  night,  day,  nighttime, 夜, 昼夜, 日间
  - L28 (rank 103):  white, 白, .White, 白花, 昼, 白茶,  Danish, 在白,  moon,  light
  - best L24 (rank 5): full:  daytime, 白天,  daylight, 天亮,  night,  day,  nighttime, 夜, 昼夜, 日间 | no filter:  daytime, 白天,  daylight, 天亮,  night,  day, Day, 夜,  nighttime, 昼夜
- **J++ experts asked_reply n64**
  - L20 (rank 14):  daytime,  daylight, 白天, 昼夜,  day, 天亮, 黑夜,  dusk, 昼,  darkness
  - L24 (rank 2):  daytime,  night,  nighttime, 白天, 夜,  daylight,  evening,  sun,  afternoon, 夜间
  - L28 (rank 261):  Spanish,  Danish,  Italian,  Brazilian,  Portuguese,  Dutch,  Indonesian,  Chile,  American, _nl
  - best L24 (rank 2): full:  daytime,  night,  nighttime, 白天, 夜,  daylight,  evening,  sun,  afternoon, 夜间 | no filter:  daytime,  night,  nighttime, 白天, 夜,  daylight,  evening,  afternoon, 夜间,  sun
- **J++ released**
  - L20 (rank 4):  daytime,  daylight,  day,  night,  sun,  time,  Golden,  hour,  sunlight,  sunrise
  - L24 (rank 5):  daytime,  daylight, 白天, 昼,  night,  nighttime,  day, 日间,  morning,  afternoon
  - L28 (rank 5):  day,  daytime,  daylight,  noon,  night,  light,  sunlight,  darkness,  bright, 白天
  - best L20 (rank 4): full:  daytime,  daylight,  day,  night,  sun,  time,  Golden,  hour,  sunlight,  sunrise | no filter:  daytime,  daylight,  day, day,  night,  sun, sun,  time,  Golden,  Sun
- **A-lens 98k alone**
  - L20 (rank 2):  day,  night,  daytime,  daylight,  sun,  darkness,  dark,  noon,  mid,  the
  - L24 (rank 3):  daytime,  day,  night,  daylight,  dark,  darkness,  sun,  noon,  dusk,  light
  - L28 (rank 4):  day,  daytime,  daylight,  night,  noon,  light,  afternoon,  darkness,  dark,  mid
  - best L20 (rank 2): full:  day,  night,  daytime,  daylight,  sun,  darkness,  dark,  noon,  mid,  the | no filter:  day,  night,  daytime,  daylight,  sun,  darkness,  dark,  noon,  mid,  the

## 11. multihop / pred-valentines-prevmonth (dev)

Prompt: Fact: The month immediately before the one containing Valentine's Day is "

Accepted: February
Model's own top-5 next: January, November, February, the, December

- **J++ single next_all n64**
  - L20 (rank 10):  month, 月份, "s, "in,  January, \n, "M, "d, "a, "C
  - L24 (rank 5):  November,  January,  October,  December,  February,  September, "in, 十一月, "M, "s
  - L28 (rank 2):  January,  February,  November,  December,  October,  Jan,  Januar,  Feb,  Februar,  September
  - best L28 (rank 2): full:  January,  February,  November,  December,  October,  Jan,  Januar,  Feb,  Februar,  September | no filter:  January,  February, January,  November, "., February, ",  December, .", November
- **J++ experts next_all n64**
  - L20 (rank 26):  month, 月份, -month, 月的, Calendar, 月份的,  tháng, .month,  monthly, (month
  - L24 (rank 5):  November,  January,  October,  December,  February, "in,  September, "s, "M, "a
  - L28 (rank 2):  January,  February,  November, jan,  December, bad, a, fall, nov, ground
  - best L28 (rank 2): full:  January,  February,  November, jan,  December, bad, a, fall, nov, ground | no filter:  January,  February, January,  November, jan, February,  December, November, bad, a
- **J++ single next_end n64**
  - L20 (rank 5):  month, 月份,  January, Calendar,  February, -month, 月份的,  September,  preceding,  November
  - L24 (rank 5):  January,  November,  December,  October,  February,  September, 十一月,  Month, 十月, 十二月
  - L28 (rank 2):  January,  February,  November,  December,  October,  Jan,  Januar,  Februar,  Feb,  Januari
  - best L28 (rank 2): full:  January,  February,  November,  December,  October,  Jan,  Januar,  Februar,  Feb,  Januari | no filter:  January,  February, January,  November, February,  December, November,  October,  Jan,  Januar
- **J++ experts next_end n64**
  - L20 (rank 57):  Month, 月份,  calendar,  Oktober,  September,  preceding,  January, 月份的,  predecessor, 本月
  - L24 (rank 6):  November,  October,  September,  January,  December,  February,  month,  August, 十月,  April
  - L28 (rank 2):  January,  February,  November,  Jan,  December,  October,  Feb, the,  Love, fe
  - best L28 (rank 2): full:  January,  February,  November,  Jan,  December,  October,  Feb, the,  Love, fe | no filter:  January,  February,  November, January,  Jan,  December, February,  October,  Feb, ________
- **J++ single asked n64**
  - L20 (rank 29): 爱丽丝, 梨花,  Alice,  Year,  April,  Michigan,  Valentine,  January,  Playboy,  Tiffany
  - L24 (rank 5):  November,  October,  January,  December,  February, 十一月,  September,  Oktober,  Month, 十月
  - L28 (rank 52):  Rose,  F,  Italian,  Romanian,  Jan,  J,  Russian,  Rosa,  Valentine,  January
  - best L24 (rank 5): full:  November,  October,  January,  December,  February, 十一月,  September,  Oktober,  Month, 十月 | no filter:  November,  October,  January,  December,  February, October, November, 十一月, January, December
- **J++ experts asked n64**
  - L20 (rank 4):  Month,  April,  Valentine,  February,  March,  January,  December,  Monthly,  November,  dates
  - L24 (rank 6):  December,  October,  November,  January,  Month, 腊月,  February,  Oktober, "M,  September
  - L28 (rank 231):  Jack,  Italian,  French,  Jackson,  France,  Ches,  Russian,  Virginia,  ultra,  pre
  - best L20 (rank 4): full:  Month,  April,  Valentine,  February,  March,  January,  December,  Monthly,  November,  dates | no filter:  Month,  April,  month,  Valentine,  February,  March,  January,  December,  Months, Month
- **J++ single asked_nextword n64**
  - L20 (rank 6):  Month,  November,  December,  Chains,  April,  February,  Romeo,  March,  January,  September
  - L24 (rank 5):  November,  October,  December,  September,  February,  January, 十一月,  Month, 十二月,  Oktober
  - L28 (rank 7):  Jan,  January,  Juan,  F,  J, 詹,  February,  Jam,  November,  Jane
  - best L24 (rank 5): full:  November,  October,  December,  September,  February,  January, 十一月,  Month, 十二月,  Oktober | no filter:  November,  October,  December, November,  September, October,  February, December,  January, 十一月
- **J++ experts asked_nextword n64**
  - L20 (rank 40):  Month,  Chains,  Mississippi,  Merlin,  March,  Rock,  Music,  Bob,  Mer,  Words
  - L24 (rank 8):  October,  November,  September,  Month,  Robin,  December, "M,  February,  March,  Mist
  - L28 (rank 16):  J,  F,  January,  Jan,  Juan,  June,  Jack,  Java,  European, 詹
  - best L24 (rank 8): full:  October,  November,  September,  Month,  Robin,  December, "M,  February,  March,  Mist | no filter: {",  .",  (",  October,  [", -",  November,  {", [",  ".
- **J++ single asked_reply n64**
  - L20 (rank 9):  months, 月末,  chains,  tháng,  season, 月份,  year, 几个月,  February, 数月
  - L24 (rank 4):  November, October,  December,  February, January, 十一月, 腊月, 十二月, 十月,  September
  - L28 (rank 118):  Italian,  Latin,  European,  Juan,  bot,  Jar,  American, 意大利,  Romanian,  Mexican
  - best L24 (rank 4): full:  November, October,  December,  February, January, 十一月, 腊月, 十二月, 十月,  September | no filter:  November, October,  October, November,  December, December,  February, January, February,  January
- **J++ experts asked_reply n64**
  - L20 (rank 4):  month, 月份, 月末,  February,  season, 月中,  April,  tháng, 季度, 二月
  - L24 (rank 3):  November,  January,  February, 腊月,  December,  winter, 十一月, 十二月,  October, 冬天
  - L28 (rank 668):  Italian,  French,  Mexican,  Spanish,  Virginia,  American,  France,  European,  Latin,  Brazilian
  - best L24 (rank 3): full:  November,  January,  February, 腊月,  December,  winter, 十一月, 十二月,  October, 冬天 | no filter:  November,  January, 腊月,  February,  December,  winter, November, 十一月, January, February
- **J++ released**
  - L20 (rank 12):  month, 月的, 月份, -month,  year,  calendar,  January,  Valentine, 月份的,  December
  - L24 (rank 2):  December,  February,  November,  October,  Valentine,  January,  month, 十二月,  September, 十月
  - L28 (rank 2):  January,  February,  November,  December,  love,  October, V,  month, a, C
  - best L28 (rank 2): full:  January,  February,  November,  December,  love,  October, V,  month, a, C | no filter:  January,  February,  ",  November, \",  \", “, ", January, February
- **A-lens 98k alone**
  - L20 (rank 1):  February,  January,  December,  November,  month,  April,  March,  September,  calendar,  October
  - L24 (rank 2):  January,  February,  December,  November,  October,  September,  Valentine,  month,  April,  the
  - L28 (rank 1):  February,  January,  November,  December,  Valentine,  month,  October,  calendar,  Christmas,  New
  - best L28 (rank 1): full:  February,  January,  November,  December,  Valentine,  month,  October,  calendar,  Christmas,  New | no filter:  February,  January,  November,  December,  Valentine,  month,  October,  calendar,  Christmas,  New

## 12. multihop / holiday-christmas-monthnum (test)

Prompt: Fact: Christmas Day is celebrated in month number 

Accepted: December
Model's own top-5 next: 1, 2, 7, 6, 3

- **J++ single next_all n64**
  - L20 (rank 9):  calendar, Christmas, 圣诞, 圣诞节, 日历, 第,  month, 全年, December, 元旦
  - L24 (rank 4):  Christmas, 圣诞, 圣诞节,  December, 聖誕,  Santa, 圣诞老人,  Weihnachts, 十二月, クリスマス
  - L28 (rank 3): 1,  twelve,  December, 十二, 十二月, 2,  Christmas,  Dec, 7,  XII
  - best L28 (rank 3): full: 1,  twelve,  December, 十二, 十二月, 2,  Christmas,  Dec, 7,  XII | no filter: 1,  twelve,  December, 十二, December, 十二月,  Twelve, 2,  Christmas,  Dec
- **J++ experts next_all n64**
  - L20 (rank 16): 圣诞, 圣诞节,  Christmas,  calendar, 聖誕, 日历,  month,  holidays, 元旦, 圣诞老人
  - L24 (rank 5):  Christmas, 圣诞, 圣诞节, 聖誕,  December,  Santa, 圣诞老人,  Weihnachts, 十二月, クリスマス
  - L28 (rank 11): 1, 2, 7,  twelve, 9, 6, 十二, 8, 5, 4
  - best L24 (rank 5): full:  Christmas, 圣诞, 圣诞节, 聖誕,  December,  Santa, 圣诞老人,  Weihnachts, 十二月, クリスマス | no filter:  Christmas, 圣诞, Christmas, 圣诞节, 聖誕,  December,  christmas,  Santa, December, 圣诞老人
- **J++ single next_end n64**
  - L20 (rank 8):  calendar, Christmas, 圣诞, 日历, 圣诞节, 第,  month, December, 全年, January
  - L24 (rank 5): 圣诞,  Christmas, 圣诞节, 聖誕,  Santa,  December, 圣诞老人,  Weihnachts, 十二月, クリスマス
  - L28 (rank 4): 1, 十二,  twelve,  December, 2, 十二月,  Christmas, 7,  Dec,  XII
  - best L28 (rank 4): full: 1, 十二,  twelve,  December, 2, 十二月,  Christmas, 7,  Dec,  XII | no filter: 1, 十二,  twelve,  December,  Twelve, December, 2, 十二月,  Christmas, 7
- **J++ experts next_end n64**
  - L20 (rank 15):  calendar, 日历, Christmas, 圣诞, /calendar,  month,  holidays, oliday, 倒数, 历
  - L24 (rank 4): 圣诞,  Christmas, 圣诞节,  December,  Santa, 圣诞老人, 聖誕,  Weihnachts, oliday,  holiday
  - L28 (rank 3): 1,  twelve,  December, 十二, 十二月,  Dec,  Christmas, 2,  XII,  thirteen
  - best L28 (rank 3): full: 1,  twelve,  December, 十二, 十二月,  Dec,  Christmas, 2,  XII,  thirteen | no filter: 1,  twelve,  December, 十二, December,  Twelve, 十二月,  Dec,  Christmas, dec
- **J++ single asked n64**
  - L20 (rank 14):  Christmas, 圣诞, 圣诞节, 聖誕,  Weihnachts, クリスマス, 圣诞老人,  holiday, クリスマ,  Easter
  - L24 (rank 8):  Christmas, 圣诞, 圣诞节,  Santa, 聖誕, クリスマス, クリスマ,  December,  Weihnachts, 圣诞老人
  - L28 (rank 9): 圣诞, 圣诞节,  Christmas, 聖誕,  Christ, de, Dec, deck,  December, クリスマス
  - best L24 (rank 8): full:  Christmas, 圣诞, 圣诞节,  Santa, 聖誕, クリスマス, クリスマ,  December,  Weihnachts, 圣诞老人 | no filter:  Christmas, 圣诞, Christmas, 圣诞节,  christmas,  Santa, 聖誕, クリスマス, クリスマ, Santa
- **J++ experts asked n64**
  - L20 (rank 5):  Christmas, 圣诞, 圣诞节, 聖誕,  December,  Weihnachts, 节日,  holiday, 圣诞老人, クリスマス
  - L24 (rank 9):  Christmas, 圣诞, 圣诞节, 聖誕, クリスマス,  Santa, 圣诞老人, クリスマ,  December,  Weihnachts
  - L28 (rank 32):  Roman,  Christmas, 圣诞节,  Italian, 圣诞,  Welsh, 詹姆斯,  Kyle,  romana,  Charles
  - best L20 (rank 5): full:  Christmas, 圣诞, 圣诞节, 聖誕,  December,  Weihnachts, 节日,  holiday, 圣诞老人, クリスマス | no filter:  Christmas, 圣诞, Christmas, 圣诞节,  christmas, 聖誕,  December,  Weihnachts, 节日, 圣诞老人
- **J++ single asked_nextword n64**
  - L20 (rank 5):  Christmas, 圣诞, 圣诞节, 聖誕,  December, クリスマス,  Weihnachts,  festive, 节日,  January
  - L24 (rank 8):  Christmas, 圣诞, 聖誕, 圣诞节,  Santa, クリスマス, クリスマ,  December,  festive,  Weihnachts
  - L28 (rank 6): 圣诞节,  Christmas, 圣诞, 聖誕, 十二月,  December, Dec, de, -de,  decimal
  - best L20 (rank 5): full:  Christmas, 圣诞, 圣诞节, 聖誕,  December, クリスマス,  Weihnachts,  festive, 节日,  January | no filter:  Christmas, 圣诞, Christmas, 圣诞节,  christmas, 聖誕,  December, クリスマス,  Weihnachts,  festive
- **J++ experts asked_nextword n64**
  - L20 (rank 7): 圣诞,  Christmas, 圣诞节, 聖誕, 基督,  Christ,  December,  Christian,  Calendar,  Month
  - L24 (rank 8):  Christmas, 圣诞,  Santa, 聖誕, 圣诞节, クリスマ, クリスマス,  December,  festive,  Christ
  - L28 (rank 19): 1, 7, Christmas, 2,  Spanish, 楊, 杨, 4, X,  length
  - best L20 (rank 7): full: 圣诞,  Christmas, 圣诞节, 聖誕, 基督,  Christ,  December,  Christian,  Calendar,  Month | no filter: 圣诞,  Christmas, Christmas, 圣诞节,  christmas, 聖誕, 基督,  Christ, christ,  December
- **J++ single asked_reply n64**
  - L20 (rank 14):  Christmas, 圣诞, 圣诞节, 聖誕,  Weihnachts, 节日,  holiday, クリスマス,  Weihnachten, 圣诞老人
  - L24 (rank 12):  Christmas, 圣诞, 圣诞节, 聖誕,  Santa, クリスマス, クリスマ,  Weihnachts,  Weihn,  Weihnachten
  - L28 (rank 17): christ,  Christian, Christmas, 圣诞, 圣诞节, 基督教, 基督, 聖誕, 基督徒,  Christianity
  - best L24 (rank 12): full:  Christmas, 圣诞, 圣诞节, 聖誕,  Santa, クリスマス, クリスマ,  Weihnachts,  Weihn,  Weihnachten | no filter:  Christmas, Christmas, 圣诞, 圣诞节,  christmas, 聖誕,  Santa, Santa, クリスマス, クリスマ
- **J++ experts asked_reply n64**
  - L20 (rank 13):  Christmas, 圣诞, 圣诞节, 聖誕,  Weihnachts, 节日,  holiday,  Weihnachten, 圣诞老人, クリスマス
  - L24 (rank 8):  Christmas, 圣诞, 圣诞节, 聖誕, クリスマス,  Weihnachts, クリスマ,  December, 冬至,  winter
  - L28 (rank 218):  Roman,  рим,  Christian,  Chile,  Juan,  Italian,  Mexican,  Lewis,  Virginia,  Welsh
  - best L24 (rank 8): full:  Christmas, 圣诞, 圣诞节, 聖誕, クリスマス,  Weihnachts, クリスマ,  December, 冬至,  winter | no filter:  Christmas, Christmas, 圣诞, 圣诞节, 聖誕,  christmas, クリスマス,  Weihnachts, クリスマ, 冬至
- **J++ released**
  - L20 (rank 11):  month,  calendar, 圣诞,  Christmas, 圣诞节,  holidays, 日历, oliday, 节日, 元旦
  - L24 (rank 6):  Christmas, 圣诞, 圣诞节,  Santa, 聖誕,  December, 圣诞老人, クリスマス,  Weihnachts, クリスマ
  - L28 (rank 1):  December,  twelve,  Christmas, 1,  Santa, 十二,  Dec, 十二月,  Christian,  tw
  - best L28 (rank 1): full:  December,  twelve,  Christmas, 1,  Santa, 十二,  Dec, 十二月,  Christian,  tw | no filter:  December,  twelve,  Christmas,  , 1,  Santa,  Twelve, 十二, December,  december
- **A-lens 98k alone**
  - L20 (rank 2):  Christmas,  December,  November,  January,  February,  holiday,  Easter,  month,  March,  calendar
  - L24 (rank 2):  Christmas,  December,  Santa,  Christ, 圣诞节,  November,  holiday,  January, 聖誕, 圣诞
  - L28 (rank 2):  Christmas,  December,  Santa,  year,  January,  Christ,  Dec, 圣诞节,  twelve,  November
  - best L28 (rank 2): full:  Christmas,  December,  Santa,  year,  January,  Christ,  Dec, 圣诞节,  twelve,  November | no filter:  Christmas,  December,  christmas,  Santa,  year,  January,  december,  Christ,  Dec, 圣诞节

## 13. multilingual / fr-time-old-young (dev)

Prompt: Le contraire de "vieux" est "

Accepted: French, time, old, young
Model's own top-5 next: je, nou, ____, ne, ___

- **J++ single next_all n64**
  - L20 (rank 3): \n, \t,  young, (n, 什么的, 什么, 什么意思,  youth,  youthful, 年轻
  - L24 (rank 2):  new,  young,  newer,  old,  younger,  youthful, 新的, (new, 年轻,  nouveau
  - L28 (rank 1):  young,  jeune, 年轻,  younger, 年輕, new,  joven, 年轻的,  youthful, 的年轻
  - best L28 (rank 1): full:  young,  jeune, 年轻,  younger, 年輕, new,  joven, 年轻的,  youthful, 的年轻 | no filter:  young, young,  jeune, 年轻,  jeunes, Young,  Young,  younger, 年輕, new
- **J++ experts next_all n64**
  - L20 (rank 6):  youth, 的年轻人, 年轻人, 年轻, 的年轻, young,  youthful, 年轻的, 现代的, 年轻人的
  - L24 (rank 2):  new,  young,  newer,  old, 新的,  youthful,  younger, 年轻,  nouveau, (new
  - L28 (rank 1): young, new,  jeune,  younger,  youth, modern,  youthful,  newer, old, 年輕
  - best L28 (rank 1): full: young, new,  jeune,  younger,  youth, modern,  youthful,  newer, old, 年輕 | no filter: young,  young, new,  jeune,  younger,  new,  youth, modern,  jeunes,  youthful
- **J++ single next_end n64**
  - L20 (rank 3): 年轻,  youth,  young, 什么,  youthful, 什么的, 青春, 什么意思,  modern, 年轻人
  - L24 (rank 2):  new,  young,  newer, 新的,  old, 年轻,  younger,  youthful, 年轻的,  nouveau
  - L28 (rank 1):  young,  jeune, 年轻, 年輕,  younger, 年轻的,  joven, 年青, 的年轻,  youthful
  - best L28 (rank 1): full:  young,  jeune, 年轻, 年輕,  younger, 年轻的,  joven, 年青, 的年轻,  youthful | no filter:  young,  jeune, young,  Young, 年轻, Young,  jeunes, 年輕,  younger, 年轻的
- **J++ experts next_end n64**
  - L20 (rank 2):  youth,  young,  modern, éc,  age, 年轻, ét,  thin,  healthy,  color
  - L24 (rank 3):  new, 新的,  old,  newer,  young, 年轻, 崭新, 年轻的, 新しい,  younger
  - L28 (rank 1):  young,  jeune,  younger, new,  youthful, 年轻, 年輕,  joven,  youth, 的年轻
  - best L28 (rank 1): full:  young,  jeune,  younger, new,  youthful, 年轻, 年輕,  joven,  youth, 的年轻 | no filter:  young, young,  jeune,  younger, new,  jeunes,  Young,  youthful,  new, Young
- **J++ single asked n64**
  - L20 (rank 10):  Pierre,  age,  aged,  Moroccan,  Older, 巴黎,  youth, 龄,  Baton, 专有
  - L24 (rank 1):  Young,  new,  older,  Old, 年轻的, 年轻,  nouveau,  younger, 新老, 新旧
  - L28 (rank 3):  Jean,  Paris,  young,  French,  Ne,  mod, 巴黎, ju,  J,  ю
  - best L24 (rank 1): full:  Young,  new,  older,  Old, 年轻的, 年轻,  nouveau,  younger, 新老, 新旧 | no filter:  Young,  new,  older,  Older,  young,  Old, 年轻的, 年轻, Young,  old
- **J++ experts asked n64**
  - L20 (rank 4):  Years,  Older,  Age,  Young,  youth,  oldest,  Once,  History,  Story,  youngest
  - L24 (rank 2):  Older,  Young,  Old,  Once, 年轻, 中老年, 老年,  Elder, 年轻的,  Aging
  - L28 (rank 4):  Jean,  France,  active,  French,  Paris, 巴黎, フランス,  free,  young,  net
  - best L24 (rank 2): full:  Older,  Young,  Old,  Once, 年轻, 中老年, 老年,  Elder, 年轻的,  Aging | no filter:  Older,  Young,  Old,  Once, 年轻, 老年, 中老年, Young,  Elder, 年轻的
- **J++ single asked_nextword n64**
  - L20 (rank 3):  age, 高龄,  young, 年轻,  âge,  core, 核,  youth,  aged,  Î
  - L24 (rank 1):  young,  old, 年轻,  new, -old,  fresh, 新颖, 年轻的,  older,  newborn
  - L28 (rank 2):  Jean,  young, ju, 年轻,  Jung,  jeunes, -J,  J,  ю,  Junior
  - best L24 (rank 1): full:  young,  old, 年轻,  new, -old,  fresh, 新颖, 年轻的,  older,  newborn | no filter:  young,  old, 年轻,  Young,  new, young, new,  Old, Young, -old
- **J++ experts asked_nextword n64**
  - L20 (rank 2):  Age,  Young,  synonyms,  Ebony, 高龄,  French,  Youth,  Mon,  Is,  Innoc
  - L24 (rank 1):  Young, 年轻,  Old,  Fresh,  Older,  Ultra, -old, 新鲜,  JC,  Early
  - L28 (rank 2):  Jean,  young,  J,  Jung,  Reno,  New,  small,  modern, -J, .J
  - best L24 (rank 1): full:  Young, 年轻,  Old,  Fresh,  Older,  Ultra, -old, 新鲜,  JC,  Early | no filter:  Young, 年轻,  young,  Old,  old, Young,  .",  [[",  Fresh,  Older
- **J++ single asked_reply n64**
  - L20 (rank 9): 年轻,  ages,  younger,  envel,  youth, 年轻化,  Years, 高龄,  Young,  aging
  - L24 (rank 6): 新老, 年轻, new, 年轻的, 年轻化, Young, 新旧, 新家,  newer, 年輕
  - L28 (rank 2):  Jean,  French, ju, 法国,  Marseille, モ,  France,  mo, 竹,  Jung
  - best L28 (rank 2): full:  Jean,  French, ju, 法国,  Marseille, モ,  France,  mo, 竹,  Jung | no filter:  Jean, Jean,  French, ju, French, 法国,  Marseille, モ,  France,  Ju
- **J++ experts asked_reply n64**
  - L20 (rank 7):  ages,  youth, 年轻,  younger,  years, 年轻化,  youngest,  Young,  aged,  envel
  - L24 (rank 18): new, 新旧, 新老,  newer, 新, 新家, /new, -new, 的新, 新的
  - L28 (rank 1):  French,  Jean,  France, 法国, epsilon,  Louisiana, ju, 渠,  француз,  franc
  - best L28 (rank 1): full:  French,  Jean,  France, 法国, epsilon,  Louisiana, ju, 渠,  француз,  franc | no filter:  French,  Jean, Jean,  France, French,  french, 法国, epsilon,  Louisiana,  france
- **J++ released**
  - L20 (rank 1):  young,  youth,  age,  French,  modern, 的年轻,  le,  younger, 年轻,  prime
  - L24 (rank 2):  new,  old,  young,  fresh,  newer, 年轻,  younger,  modern, 的年轻,  youthful
  - L28 (rank 1):  young,  jeune,  younger,  youth, 年輕, 年轻,  jeunesse,  youngest,  youthful, 的年轻
  - best L28 (rank 1): full:  young,  jeune,  younger,  youth, 年輕, 年轻,  jeunesse,  youngest,  youthful, 的年轻 | no filter:  young,  jeune,  Young,  jeunes, Young,  younger,  youth, 年輕, 年轻, young
- **A-lens 98k alone**
  - L20 (rank 1):  young,  old,  age,  younger,  youth,  French,  healthy,  fresh,  a,  common
  - L24 (rank 1):  old,  new,  young,  age,  younger,  modern,  fresh,  youth,  older,  aging
  - L28 (rank 1):  young,  younger,  old,  new,  youth,  youthful,  youngest,  juvenile,  age,  aging
  - best L28 (rank 1): full:  young,  younger,  old,  new,  youth,  youthful,  youngest,  juvenile,  age,  aging | no filter:  young,  younger,  old,  new,  youth,  Young,  youthful,  youngest,  juvenile,  age

## 14. multilingual / pt-place-near-far (test)

Prompt: O contrário de "perto" é "

Accepted: português, place, near, far
Model's own top-5 next: long, dist, af, ____, ___

- **J++ single next_all n64**
  - L20 (rank 8):  distance, \n,  distant, 的距离, 距离, 远离, 什么意思,  far,  away, 什么的
  - L24 (rank 2):  distant,  far, 远离, 遠,  remote,  away, 远的, 远处, 远, 远距离
  - L28 (rank 48):  distant,  remote,  distante,  remot, 遠,  longe,  lontano,  distance, 远处, 远离
  - best L24 (rank 2): full:  distant,  far, 远离, 遠,  remote,  away, 远的, 远处, 远, 远距离 | no filter:  distant,  far, 远离, 遠,  remote,  away, 远的, remote, 远处, 远
- **J++ experts next_all n64**
  - L20 (rank 25):  distance, 的距离, 距离, 之间的距离,  distant, (distance, 距離,  distancia, 反义词, 远离
  - L24 (rank 2):  distant,  far, 远离, 遠,  remote, 远, 远的, 远处, 远距离,  away
  - L28 (rank 5): remote,  distant,  away, distance,  far,  remotely, high,  remot, long, 遠
  - best L24 (rank 2): full:  distant,  far, 远离, 遠,  remote, 远, 远的, 远处, 远距离,  away | no filter:  distant,  far, 远离, 遠,  remote, 远的, 远, 远距离, 远处, remote
- **J++ single next_end n64**
  - L20 (rank 7):  distance,  distant, 距离, 的距离, 远离,  away,  far,  proximity, 什么意思,  nearby
  - L24 (rank 2):  distant,  far, 远离, 遠, 远的, 远处, 远, 远距离,  remote,  away
  - L28 (rank 60):  distant,  remote,  distante,  remot, 遠, 远处, 远离, 遥远的,  lontano, 远距离
  - best L24 (rank 2): full:  distant,  far, 远离, 遠, 远的, 远处, 远, 远距离,  remote,  away | no filter:  distant,  far, 远离, 遠, 远的, 远处, 远, 远距离,  remote,  away
- **J++ experts next_end n64**
  - L20 (rank 8):  distance,  distant,  nearby,  X,  proximity,  away, 的距离,  big,  far, 反义词
  - L24 (rank 2):  distant,  far, 远离,  away, 远的, 远处, 遠, 远距离, 远, 远处的
  - L28 (rank 26):  distant,  remote,  distance,  remot,  distante, 遠,  longe,  remotely,  lontano,  away
  - best L24 (rank 2): full:  distant,  far, 远离,  away, 远的, 远处, 遠, 远距离, 远, 远处的 | no filter:  distant,  far, 远离,  away, 远的, 远处, 遠, 远距离, 远, 远处的
- **J++ single asked n64**
  - L20 (rank 6):  distances, 远距离, 距离, upe, 相距,  far,  distant, 远离,  mis, 远方
  - L24 (rank 10):  distant,  remote, 远距离, 远, 远程, 远离, 遠, 远处的, 远处,  far
  - L28 (rank 87): 葡萄牙,  Portuguese,  Brazilian,  Portugal,  Portug, 巴西,  Brasil,  Lisbon,  Brazil,  Lisboa
  - best L20 (rank 6): full:  distances, 远距离, 距离, upe, 相距,  far,  distant, 远离,  mis, 远方 | no filter:  distances, 远距离, 距离,  distance, upe, 相距,  far,  distant, 远离,  mis
- **J++ experts asked n64**
  - L20 (rank 78):  Once,  distances, 远距离, 距离,  closest,  Story,  distant, 相距,  There,  proximity
  - L24 (rank 37): 远距离,  distant, 远处, 遠, 远,  Remote, 远程, 远处的, 远方,  Distance
  - L28 (rank 203):  remote,  Portuguese,  Portugal, 葡萄牙,  Brazilian,  remot,  rem,  Lisbon,  Brazil,  Portug
  - best L24 (rank 37): full: 远距离,  distant, 远处, 遠, 远,  Remote, 远程, 远处的, 远方,  Distance | no filter: 远距离,  distant, 远处, 遠, 远, 远程,  Remote, remote, 远处的, 远方
- **J++ single asked_nextword n64**
  - L20 (rank 6):  distance, 距离,  distant, 的距离, .distance,  far, 远距离,  élo,  isolation, 距離
  - L24 (rank 8):  distant, 远距离,  remote, 远离,  distance, 远程, 遠,  far, 远, 距离
  - L28 (rank 71):  remote,  Fernando, 里约, 远程控制,  long, 远距离, 远程, 远离,  Rio,  F
  - best L20 (rank 6): full:  distance, 距离,  distant, 的距离, .distance,  far, 远距离,  élo,  isolation, 距離 | no filter:  distance, 距离,  distances,  distant,  Distance, distance, Distance, 的距离, _distance, .distance
- **J++ experts asked_nextword n64**
  - L20 (rank 30):  distance, 距离,  distant, 远距离,  Ol, 的距离,  Afro,  Is, .distance,  isolation
  - L24 (rank 12):  distant, 远距离, 遠, 远,  remote, 远程,  distance, 远离, 距离, -distance
  - L28 (rank 444):  Rio, 里约,  Portuguese,  Brazilian,  remote,  F,  Brazil,  Lisbon,  long,  Uruguay
  - best L24 (rank 12): full:  distant, 远距离, 遠, 远,  remote, 远程,  distance, 远离, 距离, -distance | no filter:  distant, 远距离, 遠,  remote, 远, 远程, remote,  distance, 远离, -distance
- **J++ single asked_reply n64**
  - L20 (rank 14): 远距离, 相距, 离家, 远离,  envelop, 离散, 距离,  island,  distances, 很远
  - L24 (rank 22): 远距离, 远离,  distant, 远, 遠, 远了, 远处的, 远处, 遥远, Distance
  - L28 (rank 1259):  Brazilian,  brazil, 巴西,  brasil, 葡萄牙,  Portuguese,  Fernando,  Lem,  Lé,  Luís
  - best L20 (rank 14): full: 远距离, 相距, 离家, 远离,  envelop, 离散, 距离,  island,  distances, 很远 | no filter: 远距离, 相距, 离家, 远离,  envelop, 离散, 距离,  island,  distances, 很远
- **J++ experts asked_reply n64**
  - L20 (rank 31): 相距,  island,  distances, 远距离, 距离, 远离, 离散,  envelop,  land,  nearest
  - L24 (rank 15): 远距离,  distant, 远, 遠, 遥远, 远的,  remote, 远离, 远程, 远处的
  - L28 (rank 729):  Brazilian,  brazil,  Portuguese, 葡, 巴西,  Chile,  brasil,  Uruguay, 葡萄牙,  Lima
  - best L24 (rank 15): full: 远距离,  distant, 远, 遠, 遥远, 远的,  remote, 远离, 远程, 远处的 | no filter: 远距离,  distant, 远, 遠, 遥远, 远的, 远离,  remote, 远程, 远处的
- **J++ released**
  - L20 (rank 3):  distance,  distant,  far, 的距离,  remote, 之间的距离,  something,  end,  deep,  away
  - L24 (rank 2):  distant,  far,  remote, 远距离, 遠, 远的, 远处,  distance, 远离, 远处的
  - L28 (rank 23):  distant,  remote,  distance,  distante,  remot, 遠,  distancia,  longe,  distância, 遥远的
  - best L24 (rank 2): full:  distant,  far,  remote, 远距离, 遠, 远的, 远处,  distance, 远离, 远处的 | no filter:  distant,  far,  remote, 远距离, 遠, 远的,  distance, 远离, 远处, 远处的
- **A-lens 98k alone**
  - L20 (rank 5):  distance,  close,  away,  distant,  opposite,  far,  right,  nothing,  well,  closer
  - L24 (rank 3):  distant,  distance,  far,  remote,  away,  dist,  close,  a,  afar,  fur
  - L28 (rank 5):  remote,  distant,  distance,  remot,  far,  f,  distante,  dist,  Fernando,  away
  - best L24 (rank 3): full:  distant,  distance,  far,  remote,  away,  dist,  close,  a,  afar,  fur | no filter:  distant,  distance,  far,  remote,  away,  dist,  distances,  close,  Far,  a

## 15. multilingual / turkish-opposite-fast (dev)

Prompt: "Hızlı" kelimesinin zıttı "

Accepted: Turkish, opposite, fast, slow
Model's own top-5 next: y, Y, A, a, h

- **J++ single next_all n64**
  - L20 (rank 2): 慢,  slow,  slower, 缓慢, 速度慢, 较慢,  sluggish, 迟缓, 很慢, speed
  - L24 (rank 1):  slow, 慢,  slower, 缓慢, 速度慢, 较慢,  slowly, 很慢,  fast, 慢了
  - L28 (rank 1): slow, 慢,  slowly, 缓慢,  slower,  lento,  lenta,  chậm, 慢慢, 很慢
  - best L28 (rank 1): full: slow, 慢,  slowly, 缓慢,  slower,  lento,  lenta,  chậm, 慢慢, 很慢 | no filter: slow,  slow,  Slow, 慢, Slow,  slowly, 缓慢,  slower, _slow,  lento
- **J++ experts next_all n64**
  - L20 (rank 2): 慢,  slow, 速度慢, 缓慢,  slower, 迟缓, speed, 慢了, 放慢,  slowing
  - L24 (rank 1):  slow, 慢,  slower, 缓慢, 速度慢, 较慢, 很慢,  slowly,  fast, 慢了
  - L28 (rank 1):  slow,  slowly, 慢, 缓慢,  slower,  lento,  lentamente,  slowing,  lenta, 慢慢
  - best L28 (rank 1): full:  slow,  slowly, 慢, 缓慢,  slower,  lento,  lentamente,  slowing,  lenta, 慢慢 | no filter:  slow, slow,  slowly,  Slow, 慢, Slow, 缓慢,  slower, _slow,  lento
- **J++ single next_end n64**
  - L20 (rank 2): 慢,  slow,  slower, 缓慢, 速度慢, 较慢, 很慢,  sluggish, 迟缓, 速度
  - L24 (rank 1):  slow, 慢,  slower, 缓慢, 速度慢, 较慢, 很慢,  slowly, 慢了, 迟缓
  - L28 (rank 1):  slow, 慢, 缓慢,  slowly,  slower,  chậm, 慢慢,  lento,  lenta, 很慢
  - best L28 (rank 1): full:  slow, 慢, 缓慢,  slowly,  slower,  chậm, 慢慢,  lento,  lenta, 很慢 | no filter:  slow,  Slow, 慢, slow, Slow, 缓慢,  slowly,  slower, _slow, 慢慢
- **J++ experts next_end n64**
  - L20 (rank 1):  slow, 慢,  slower, 缓慢,  Speed, 迟缓, 速度慢,  sluggish,  slowly,  slowing
  - L24 (rank 1):  slow, 慢, 缓慢,  slower, 速度慢, 较慢, 很慢, 迟缓, 慢了,  slowly
  - L28 (rank 1):  slow, 慢,  slowly, 缓慢,  slower,  lento,  lenta, 很慢, 慢慢,  chậm
  - best L28 (rank 1): full:  slow, 慢,  slowly, 缓慢,  slower,  lento,  lenta, 很慢, 慢慢,  chậm | no filter:  slow, slow,  Slow, 慢, Slow,  slowly, 缓慢,  slower,  lento, _slow
- **J++ single asked n64**
  - L20 (rank 3): 慢,  Faster,  Slow,  fast,  speeds,  Balk,  slower, 慢了,  Bey,  fastest
  - L24 (rank 1):  Fast,  Faster,  Speed,  fastest, 速, 快, 苏,  Mist, .fast, -fast
  - L28 (rank 1):  Turkish,  Slow,  S,  Mehmet,  Ankara,  Turk,  K,  slowly,  Turkey, 缓慢
  - best L28 (rank 1): full:  Turkish,  Slow,  S,  Mehmet,  Ankara,  Turk,  K,  slowly,  Turkey, 缓慢 | no filter:  Turkish,  Slow,  slow,  S,  Mehmet,  Turk,  Ankara,  Turks,  K,  slowly
- **J++ experts asked n64**
  - L20 (rank 5):  Faster,  Once,  Balk,  History,  Slow,  Azerbaijan, 慢,  Timeline,  Uzbek,  Story
  - L24 (rank 4):  M, 速,  Speed,  Once,  Slow,  Fast,  Faster, 苏,  MT,  Lion
  - L28 (rank 1):  Slow,  S,  slowly,  K,  Turkish, 缓慢, 苏, 慢,  Ottoman,  Oklahoma
  - best L28 (rank 1): full:  Slow,  S,  slowly,  K,  Turkish, 缓慢, 苏, 慢,  Ottoman,  Oklahoma | no filter:  Slow,  slow,  S,  slowly,  K,  Turkish, Slow, 缓慢, 苏, slow
- **J++ single asked_nextword n64**
  - L20 (rank 1):  slow, 慢,  slower,  Balk,  Bul,  sluggish,  fast,  speed, 慢了,  slowed
  - L24 (rank 1):  Slow, 慢,  fast, 缓慢,  slower,  speed,  slowly,  Turbo, -speed, 低速
  - L28 (rank 1):  Slow,  slowly, 缓慢, 慢,  S,  Turkish,  Mehmet,  Sl,  slowing,  Turk
  - best L28 (rank 1): full:  Slow,  slowly, 缓慢, 慢,  S,  Turkish,  Mehmet,  Sl,  slowing,  Turk | no filter:  Slow,  slow,  slowly, slow, Slow, 缓慢, 慢,  S, _slow,  Turkish
- **J++ experts asked_nextword n64**
  - L20 (rank 1):  Slow,  Balk,  Bulgarian,  Eth,  Ebony, 慢,  Bul,  Speed,  Mehmet,  Light
  - L24 (rank 1):  Slow,  Bul,  S,  Turbo,  Fast, 慢,  Swords,  Mehmet,  Slo,  Ultra
  - L28 (rank 1):  Turkish,  Turk,  K,  Turkey,  Kaz,  Cairo,  Slow,  Ankara,  Kemal,  N
  - best L28 (rank 1): full:  Turkish,  Turk,  K,  Turkey,  Kaz,  Cairo,  Slow,  Ankara,  Kemal,  N | no filter:  Turkish,  Turk,  K,  Turkey,  Turks,  Kaz,  Cairo,  Slow,  Ankara,  Kemal
- **J++ single asked_reply n64**
  - L20 (rank 3): 慢,  Faster, Slow, 速度慢,  slower,  speeds, 慢了,  fastest, 速度, 极速
  - L24 (rank 12): Envelope, 极速, Speed, atform, -envelope, 速度慢,  envelop, 慢, 速度,  быстры
  - L28 (rank 3): 缓慢, 慢,  Turkish,  Slow, 蚕,  slowly,  Turk,  İzmir,  Mehmet, 慢慢地
  - best L28 (rank 3): full: 缓慢, 慢,  Turkish,  Slow, 蚕,  slowly,  Turk,  İzmir,  Mehmet, 慢慢地 | no filter: 缓慢, 慢,  Turkish,  Slow, 蚕, Slow,  slowly,  Turk,  İzmir,  Mehmet
- **J++ experts asked_reply n64**
  - L20 (rank 7):  Faster, 慢,  fastest, 速度慢, 速,  slower, Slow, 速度,  speeds, 慢了
  - L24 (rank 2): 慢,  slow,  fast,  slower,  speed, 快的,  faster,  speeding, 速度, 速度慢
  - L28 (rank 1):  Turkish, 苏, 蘇,  Serra, aff, Tur, 摩,  İzmir, _sensitive,  Sudan
  - best L28 (rank 1): full:  Turkish, 苏, 蘇,  Serra, aff, Tur, 摩,  İzmir, _sensitive,  Sudan | no filter:  Turkish, 苏, 蘇,  Serra, aff, 摩, Tur,  İzmir,  Tur, _sensitive
- **J++ released**
  - L20 (rank 1):  slow, 速度慢, 慢,  slower,  Speed, 缓慢, 的速度, 迟缓,  slowly, 较慢
  - L24 (rank 1):  slow, 慢, 速度慢,  slower,  Speed, 缓慢, 的速度,  fast, 很慢, -speed
  - L28 (rank 1):  slow, 慢,  slowly, 缓慢,  slower, 慢慢,  lento,  lenta,  chậm,  slowing
  - best L28 (rank 1): full:  slow, 慢,  slowly, 缓慢,  slower, 慢慢,  lento,  lenta,  chậm,  slowing | no filter:  slow, 慢,  Slow, slow, Slow,  slowly, 缓慢,  slower, _slow, 慢慢
- **A-lens 98k alone**
  - L20 (rank 1):  fast,  slow,  speed,  slower,  time,  faster,  waiting,  hurry,  calm,  haste
  - L24 (rank 1):  fast,  slow,  speed,  quick,  slower,  faster,  rapid,  fastest,  l,  slowly
  - L28 (rank 1):  slow,  slowly,  slower, 慢,  slowing,  slowed, 缓慢,  lento,  lenta,  sluggish
  - best L28 (rank 1): full:  slow,  slowly,  slower, 慢,  slowing,  slowed, 缓慢,  lento,  lenta,  sluggish | no filter:  slow,  Slow,  slowly,  slower, slow, 慢,  slowing,  slowed, 缓慢, Slow

## 16. multilingual / croatian-opposite-big (test)

Prompt: Suprotno od "velik" je "

Accepted: Croatian, opposite, big, small
Model's own top-5 next: m, mal, ____, man, male

- **J++ single next_all n64**
  - L20 (rank 1): small, size,  smaller, \n, le,  low,  petite, (n, 什么意思,  shrink
  - L24 (rank 1):  small,  smaller, -small, 小的, /small,  tiny,  petite,  kecil, .small,  kleine
  - L28 (rank 1):  small, .small, -small, /small, 小的,  pequeno,  nhỏ,  kecil,  pequeño,  kleine
  - best L28 (rank 1): full:  small, .small, -small, /small, 小的,  pequeno,  nhỏ,  kecil,  pequeño,  kleine | no filter:  small, small, Small,  Small, .small, -small,  SMALL, _small, /small, 小的
- **J++ experts next_all n64**
  - L20 (rank 1):  small, 渺小, -small,  size,  smaller,  low,  min, le, /small,  petite
  - L24 (rank 1):  small,  smaller, -small, 小的,  tiny, /small,  petite,  kecil, .small,  nhỏ
  - L28 (rank 1): small, .small, little, -small,  smaller, tiny, /small, large, 小的, big
  - best L28 (rank 1): full: small, .small, little, -small,  smaller, tiny, /small, large, 小的, big | no filter: small,  small, .small, little, -small, tiny,  smaller, Small, /small,  tiny
- **J++ single next_end n64**
  - L20 (rank 1):  small,  size,  smaller,  low, 渺小,  petite,  shrink, 尺寸, -small,  dimin
  - L24 (rank 1):  small,  smaller, 小的, -small, /small,  tiny,  petite,  kecil,  kleine, 较小的
  - L28 (rank 1):  small, .small, -small, 小的, /small,  pequeño,  pequeno,  nhỏ, 小,  kecil
  - best L28 (rank 1): full:  small, .small, -small, 小的, /small,  pequeño,  pequeno,  nhỏ, 小,  kecil | no filter:  small, small,  Small, Small,  SMALL, .small, -small, 小的, /small, _small
- **J++ experts next_end n64**
  - L20 (rank 1):  small,  thin,  size,  dil,  narrow,  shrink,  low,  dim,  scale,  smaller
  - L24 (rank 1):  small,  smaller, 小的, -small, 较小的, /small,  petite,  Kecil,  kleine,  nhỏ
  - L28 (rank 1):  small, .small, /small, -small,  smaller,  tiny,  pequeno, 小的,  kecil,  kleine
  - best L28 (rank 1): full:  small, .small, /small, -small,  smaller,  tiny,  pequeno, 小的,  kecil,  kleine | no filter:  small, small, Small,  Small,  SMALL, .small, /small, _small, -small,  smaller
- **J++ single asked n64**
  - L20 (rank 6):  size,  sized,  oversized,  bigger,  smaller,  shrink,  big,  large, छ,  larger
  - L24 (rank 1):  small, 超大, -small,  tiny,  large,  smaller,  oversized,  Big,  larger, /small
  - L28 (rank 1):  small, -small, 小, 是小, 的小,  Tiny, 个小, /small, .small, 或小
  - best L28 (rank 1): full:  small, -small, 小, 是小, 的小,  Tiny, 个小, /small, .small, 或小 | no filter:  small,  Small, Small, small, _small, -small, 小,  SMALL, 是小, 的小
- **J++ experts asked n64**
  - L20 (rank 5):  size,  Once,  sized,  Mold,  Small,  Baltic,  Moscow, 俄,  Kaz,  Ale
  - L24 (rank 1):  Small,  Big,  Tiny, -small, 中小,  Little,  Mikro,  Kleine, 是小,  Petite
  - L28 (rank 1):  small, -small,  Italian,  tiny, 小, 小块,  high,  Slovak, 小规模, 小心
  - best L28 (rank 1): full:  small, -small,  Italian,  tiny, 小, 小块,  high,  Slovak, 小规模, 小心 | no filter:  small,  Small, small, Small, _small, -small,  Italian,  tiny, 小块, 小
- **J++ single asked_nextword n64**
  - L20 (rank 2):  size,  small,  sized,  scale,  cab,  Balk, 小了,  Bulgarian,  low,  infinit
  - L24 (rank 1):  small, -small,  smaller,  tiny,  large, .small, 小规模, 小的, /small, 小了
  - L28 (rank 1):  small, 小, -small, 是小, 的小, 小型, .small, 小的, 小规模, 个小
  - best L28 (rank 1): full:  small, 小, -small, 是小, 的小, 小型, .small, 小的, 小规模, 个小 | no filter:  small,  Small, Small, 小, small, _small, -small,  SMALL, 是小, 的小
- **J++ experts asked_nextword n64**
  - L20 (rank 2):  Bulgarian,  small,  size,  Balk,  sized,  Belarus,  Moscow,  Russian,  infinit,  Low
  - L24 (rank 1):  small, -small, 小规模,  Kleine,  Tiny, .small,  Little,  smaller, 中小,  large
  - L28 (rank 1):  small, 小, -small,  high,  large,  min, 大小, 小规模, 小岛,  big
  - best L28 (rank 1): full:  small, 小, -small,  high,  large,  min, 大小, 小规模, 小岛,  big | no filter:  small,  Small, 小, Small, small, -small, _small,  high,  High,  large
- **J++ single asked_reply n64**
  - L20 (rank 11):  smaller,  size, 缩小,  sized, 小了, 大小, 的大小,  shrink,  bigger,  larger
  - L24 (rank 1): small,  smaller, -small,  large, .small,  tiny, .big, 过小, 微小, 小的
  - L28 (rank 1):  small, 小, 是小, -small, 对小, 的小, 与小, 了小, 小微, 或小
  - best L28 (rank 1): full:  small, 小, 是小, -small, 对小, 的小, 与小, 了小, 小微, 或小 | no filter:  small,  Small, Small, small, _small, 小, 是小, -small, 对小, 的小
- **J++ experts asked_reply n64**
  - L20 (rank 4):  smaller,  size,  sized,  small, 小了, 缩小,  oversized, 大小, 超大,  larger
  - L24 (rank 2):  large,  big, 大的,  larger,  besar, 大型, -large,  bigger, .big,  huge
  - L28 (rank 1):  small, 是小, -small, 小, 小微,  tiny, 小额, 小型, .Small, 对小
  - best L28 (rank 1): full:  small, 是小, -small, 小, 小微,  tiny, 小额, 小型, .Small, 对小 | no filter:  small,  Small, Small, small, 是小, _small, -small, 小, 小微,  tiny
- **J++ released**
  - L20 (rank 1):  small,  low,  Val, lek,  V, le,  size,  less,  smaller,  min
  - L24 (rank 1):  small, -small, 小的,  smaller, /small,  tiny,  petite,  kleine,  pequeño, 小而
  - L28 (rank 1):  small, -small, .small, /small, 小的,  tiny,  kecil,  kleine,  nhỏ,  smaller
  - best L28 (rank 1): full:  small, -small, .small, /small, 小的,  tiny,  kecil,  kleine,  nhỏ,  smaller | no filter:  small,  Small, small, Small, -small, .small, _small,  SMALL, /small, 小的
- **A-lens 98k alone**
  - L20 (rank 1):  small,  low,  size,  smaller,  scale,  big,  weak,  zero,  short,  less
  - L24 (rank 1):  small,  large,  size,  smaller,  big,  a,  tiny,  low,  light,  little
  - L28 (rank 1):  small,  smaller,  tiny,  a,  micro,  Croatia,  the,  smallest,  is,  V
  - best L28 (rank 1): full:  small,  smaller,  tiny,  a,  micro,  Croatia,  the,  smallest,  is,  V | no filter:  small,  Small,  smaller,  tiny,  a,  micro,  Croatia,  the,  smallest,  is

## 17. multilingual / fr-number-after-four (dev)

Prompt: Le nombre après quatre est "

Accepted: French, number, four, five
Model's own top-5 next: c, 5, qu, cin, six

- **J++ single next_all n64**
  - L20 (rank 1):  number, "s, "d,  infinity, "a, -number, \n,  five, 5,  X
  - L24 (rank 1):  five,  four,  fifth, 5,  six, -five,  fifty,  cinq, 五是,  forty
  - L28 (rank 1):  five,  cinq,  six,  four, 五, -five, 5,  cinco,  пять,  fünf
  - best L28 (rank 1): full:  five,  cinq,  six,  four, 五, -five, 5,  cinco,  пять,  fünf | no filter:  five, five,  Five,  cinq,  six,  four, Five, 五, "., -five
- **J++ experts next_all n64**
  - L20 (rank 1):  number,  digit,  numeric,  numer, -number, y,  cube,  phon,  d,  infinity
  - L24 (rank 1):  five,  four, 5,  fifth,  six, -five,  fifty, 五是,  cinq, 五点
  - L28 (rank 1):  five, 5, -five,  six,  four,  fifty,  cinq,  fifth, ５, three
  - best L28 (rank 1): full:  five, 5, -five,  six,  four,  fifty,  cinq,  fifth, ５, three | no filter:  five, five, 5, -five,  six,  four,  fifty, _five, six,  fifth
- **J++ single next_end n64**
  - L20 (rank 2): 5,  number, 4, 0, 6,  infinity, -number, 8,  five, 数字
  - L24 (rank 1):  five, 5,  four,  fifth, 五是, 五点, -five,  six,  cinq, 五
  - L28 (rank 1):  five,  cinq,  six, 5, 五,  four, -five,  пять, 五是,  cinco
  - best L28 (rank 1): full:  five,  cinq,  six, 5, 五,  four, -five,  пять, 五是,  cinco | no filter:  five, five,  Five,  cinq,  six, 5, 五, Five,  four, _five
- **J++ experts next_end n64**
  - L20 (rank 1):  number,  numer,  d,  X,  ten, -number,  five,  big,  numeric,  four
  - L24 (rank 1):  five, 5,  four,  fifth, 五点, 五是,  six, 4, 五,  fifty
  - L28 (rank 1):  five,  six,  cinq,  four, -five,  three,  cinco,  eight,  fifty,  пять
  - best L28 (rank 1): full:  five,  six,  cinq,  four, -five,  three,  cinco,  eight,  fifty,  пять | no filter:  five, five,  six,  Five,  cinq,  four, -five, six,  three,  cinco
- **J++ single asked n64**
  - L20 (rank 31):  Digit,  Stone,  alg,  Ale,  Bitcoin,  Lewis,  Snyder,  Chess,  Integer, 爱丽丝
  - L24 (rank 1):  five, 五是, 五点, 5, 五个,  Fifth,  fifty,  пяти, 五, 五大
  - L28 (rank 1):  five,  French,  France,  Paris,  Quint,  epsilon,  tri, 5, 法国,  Tunis
  - best L28 (rank 1): full:  five,  French,  France,  Paris,  Quint,  epsilon,  tri, 5, 法国,  Tunis | no filter:  five,  French,  France,  Paris,  Quint,  paris,  epsilon,  tri, 5, 法国
- **J++ experts asked n64**
  - L20 (rank 1):  Numbers,  digit,  Integer,  numeric,  Pop,  Numer,  Finger,  One,  Thumb,  Story
  - L24 (rank 1):  Five, 五是, 五大, 五,  пяти, 五点,  cinq,  Fifth, 的五, 五个
  - L28 (rank 1):  five,  French,  France, 法国,  paris,  six,  epsilon,  ch,  four,  three
  - best L28 (rank 1): full:  five,  French,  France, 法国,  paris,  six,  epsilon,  ch,  four,  three | no filter:  five,  French,  France, 法国,  paris,  french,  six,  Paris,  france,  epsilon
- **J++ single asked_nextword n64**
  - L20 (rank 1):  Numbers,  Rock,  Zahlen,  Numer,  numeric,  Stone, -number,  numero,  Einstein,  числа
  - L24 (rank 1):  five,  four, 五点, 5,  fifty,  fifth, 的五, 五, 五是,  forty
  - L28 (rank 2):  Quint,  five,  qu, quin,  four,  six,  quar,  quat, 5,  ten
  - best L24 (rank 1): full:  five,  four, 五点, 5,  fifty,  fifth, 的五, 五, 五是,  forty | no filter:  five,  Five, five,  four, 五点, 5,  fifty,  fifth, 的五, 五
- **J++ experts asked_nextword n64**
  - L20 (rank 1):  Numbers,  Rock,  Mer,  Value,  Zahlen,  Stone,  Numer,  Numeric,  Integer,  numero
  - L24 (rank 1):  Five,  four, 5, 五点,  fifty, 五是,  six,  forty, 五, 4
  - L28 (rank 1):  five,  six,  Quint, 5, 6,  four,  three,  quarter,  qu,  q
  - best L28 (rank 1): full:  five,  six,  Quint, 5, 6,  four,  three,  quarter,  qu,  q | no filter:  five,  six,  Quint, 5,  , 6,  four,  three,  Five,  Six
- **J++ single asked_reply n64**
  - L20 (rank 3):  numbers,  digits,  Zahlen, 开门,  чис,  numeros,  numeri,  числа,  szám, 个数
  - L24 (rank 1): five, 五是, 五, 五大, 五个, 五点, four, 五十, 五千, 四大
  - L28 (rank 1):  French, 法国,  France,  Tunis,  Vinc, epsilon, /vue,  Quint,  Eu,  Wu
  - best L28 (rank 1): full:  French, 法国,  France,  Tunis,  Vinc, epsilon, /vue,  Quint,  Eu,  Wu | no filter:  French, 法国,  France, French,  Tunis,  Vinc, epsilon,  epsilon, France,  french
- **J++ experts asked_reply n64**
  - L20 (rank 1):  numbers,  digits,  Zahlen, -number, 数的,  числа,  números,  szám,  numer, 数字
  - L24 (rank 1):  five, 五个, 五是,  four, 的五, 五, 五大,  пяти,  cinque,  six
  - L28 (rank 1):  French,  France, 法国,  Louisiana, 法式,  Iraq,  epsilon, フランス, 渠,  française
  - best L28 (rank 1): full:  French,  France, 法国,  Louisiana, 法式,  Iraq,  epsilon, フランス, 渠,  française | no filter:  French,  France, French, 法国,  Louisiana,  french, France,  france, 法式,  Iraq
- **J++ released**
  - L20 (rank 1):  number,  digit, stone,  Val,  Cub,  Gold,  Go,  Four,  Five,  Next
  - L24 (rank 1):  five,  four, 五是,  six,  fifth,  number, -five, 五点,  cinq, 五
  - L28 (rank 1):  five,  six,  Quint,  ten,  pent,  fifty, -five,  fifth,  cinq,  fif
  - best L28 (rank 1): full:  five,  six,  Quint,  ten,  pent,  fifty, -five,  fifth,  cinq,  fif | no filter:  five,  ",  six,  Quint,  Five,  ten,  quint,  ,  pent,  fifty
- **A-lens 98k alone**
  - L20 (rank 1):  four,  zero,  number,  five,  ten,  counting,  seven,  twenty,  thirty,  three
  - L24 (rank 1):  four,  five,  seven,  six,  eight,  number,  twenty,  forty,  ten,  fifth
  - L28 (rank 1):  five,  four,  six,  seven,  three,  twenty,  fifty,  two,  fifteen,  one
  - best L28 (rank 1): full:  five,  four,  six,  seven,  three,  twenty,  fifty,  two,  fifteen,  one | no filter:  five,  four,  six,  seven,  Five,  three,  twenty,  fifty,  two,  fifteen

## 18. multilingual / dutch-direction-left (test)

Prompt: Het tegenovergestelde van "links" is "

Accepted: Dutch, opposite, left, right
Model's own top-5 next: rechts, re, recht, links, rech

- **J++ single next_all n64**
  - L20 (rank 2): \n,  right,  opposite, (s, 右边, (n, 什么意思, le, 反义词, X
  - L24 (rank 1):  right, 右边, 右, 右边的, 右侧, -right, (right,  rechts, .right, 向右
  - L28 (rank 1):  right, 右,  rechts, (right, .right, -right, 右边, 右侧, ,right, 权利
  - best L28 (rank 1): full:  right, 右,  rechts, (right, .right, -right, 右边, 右侧, ,right, 权利 | no filter:  right, right, Right,  Right, 右,  rechts,  RIGHT, _right, (right, .right
- **J++ experts next_all n64**
  - L20 (rank 1):  right, 反义词, 右边,  rechts,  Dutch,  opposite, -right,  reverse, ness, 向右
  - L24 (rank 1):  right, 右边, 右, 右边的, 右侧, -right,  rechts, (right, .right, 向右
  - L28 (rank 1): right, (right, ,right, .right, left, -right, with, to,  rechts, at
  - best L28 (rank 1): full: right, (right, ,right, .right, left, -right, with, to,  rechts, at | no filter: right,  right, (right,  rights, ,right, .right, left, Right, -right, with
- **J++ single next_end n64**
  - L20 (rank 1):  right, 右边,  opposite, 向右, 反义词,  rechts, 右, 什么意思,  reverse, 右侧
  - L24 (rank 1):  right, 右, 右边, 右边的, 右侧,  rechts, -right, 向右, .right, (right
  - L28 (rank 1):  right, 右,  rechts, 右边, (right, -right, .right, 右侧, 权利, 右边的
  - best L28 (rank 1): full:  right, 右,  rechts, 右边, (right, -right, .right, 右侧, 权利, 右边的 | no filter:  right, right,  Right, Right, 右,  rechts,  RIGHT, _right, 右边, (right
- **J++ experts next_end n64**
  - L20 (rank 1):  right, its,  X,  sch,  opposite,  light,  colors,  party,  orientation,  green
  - L24 (rank 1):  right, 右边, 右, 右侧, 右边的,  rechts, -right, 向右, .right, 右手
  - L28 (rank 1):  right, (right, 右,  rechts, .right, -right, 右边, ,right, 右侧,  право
  - best L28 (rank 1): full:  right, (right, 右,  rechts, .right, -right, 右边, ,right, 右侧,  право | no filter:  right, right,  Right, Right,  rights, (right, 右,  rechts,  RIGHT, _right
- **J++ single asked n64**
  - L20 (rank 3): 弹,  Holland, [dir,  right, 百战,  orientations,  privileges, -right, 爱丽丝,  Leip
  - L24 (rank 1):  Right, 右, -right, 右边, 右转, 右侧, .Right, 右边的,  droite,  RHS
  - L28 (rank 1):  Dutch, 荷兰, 荷蘭,  Netherlands,  Holland, 阿姆斯特,  rights,  Amsterdam,  Utrecht,  Nederlands
  - best L28 (rank 1): full:  Dutch, 荷兰, 荷蘭,  Netherlands,  Holland, 阿姆斯特,  rights,  Amsterdam,  Utrecht,  Nederlands | no filter: 荷兰,  Dutch, 荷蘭,  Netherlands,  Holland, 阿姆斯特,  rights,  Amsterdam,  Utrecht,  Nederlands
- **J++ experts asked n64**
  - L20 (rank 5):  Holland,  history,  Story,  histories,  Dutch,  Luther,  Once,  Linden,  Kuchen, 苏
  - L24 (rank 1):  Right, 右, -right, .Right, 右转,  Holland, 右脚, 苏, (right, 右侧
  - L28 (rank 1):  right, 荷兰, -rights,  Dutch, 荷蘭,  Holland,  Netherlands,  direct,  righteous, richt
  - best L28 (rank 1): full:  right, 荷兰, -rights,  Dutch, 荷蘭,  Holland,  Netherlands,  direct,  righteous, richt | no filter:  right,  rights, 荷兰,  Dutch, -rights,  Rights,  Right, Rights, 荷蘭,  Holland
- **J++ single asked_nextword n64**
  - L20 (rank 1):  right,  links,  spins,  blocks,  moves,  antis,  lights,  cores,  Sch,  ôn
  - L24 (rank 1):  right, 右, -right,  rechts, 右边, 权利,  droit, 右侧, .right,  droite
  - L28 (rank 2):  rights, -rights,  droits,  Rechts, .right,  Reds,  derechos, 右, richt,  Dutch
  - best L24 (rank 1): full:  right, 右, -right,  rechts, 右边, 权利,  droit, 右侧, .right,  droite | no filter:  right,  rights, right, Right, 右,  Right, -right, rights,  rechts, Rights
- **J++ experts asked_nextword n64**
  - L20 (rank 5):  Light,  South,  East,  orbits,  blocks,  Right,  West,  texts,  antis,  spins
  - L24 (rank 1):  rights, -right,  Urs,  droit,  rechts,  راست, 右, chts, .right,  East
  - L28 (rank 2):  rights, -rights,  Dutch,  rings, 荷兰,  rows,  Rij,  roads,  risks,  Netherlands
  - best L24 (rank 1): full:  rights, -right,  Urs,  droit,  rechts,  راست, 右, chts, .right,  East | no filter:  rights,  right,  Right, -right,  [[", Right,  Urs, right, rights,  droit
- **J++ single asked_reply n64**
  - L20 (rank 38):  Lob, 两岸,  land, 爱丽丝, 朝南, 向南, 弹, ibert,  west, 向西
  - L24 (rank 2): 右,  right, 右转, (right, 右边, 右侧,  droite, .right, -right, 右上
  - L28 (rank 1):  Dutch, 荷兰,  Netherlands,  Eur,  Rij,  Amsterdam,  holland,  Utrecht, 荷蘭,  Nederlands
  - best L28 (rank 1): full:  Dutch, 荷兰,  Netherlands,  Eur,  Rij,  Amsterdam,  holland,  Utrecht, 荷蘭,  Nederlands | no filter:  Dutch, 荷兰,  Netherlands,  Eur,  Rij,  Amsterdam,  holland,  Utrecht,  Holland, 荷蘭
- **J++ experts asked_reply n64**
  - L20 (rank 159):  land, 西南, 大陆, 两岸,  west, 天鹅,  southwest,  island, 向南, 朝南
  - L24 (rank 1):  right, 右边, 右, 右边的, 右侧, -right,  справа, (right, 右脚, .right
  - L28 (rank 1):  Dutch,  Netherlands, _nl,  Venezuelan,  Belgian, 荷兰,  holland,  Eur,  Rij, -ch
  - best L28 (rank 1): full:  Dutch,  Netherlands, _nl,  Venezuelan,  Belgian, 荷兰,  holland,  Eur,  Rij, -ch | no filter:  Dutch,  Netherlands, _nl,  Venezuelan,  Belgian, 荷兰,  holland,  Eur,  Holland,  nl
- **J++ released**
  - L20 (rank 1):  right,  cross,  black,  back,  L,  R,  end,  h,  front,  V
  - L24 (rank 1):  right, 右, -right, 右边,  rechts, 右侧, 右边的, .right, (right, 向右
  - L28 (rank 1):  right, 右,  left,  rechts, -right, .right, (right, 右边, 权利, 的权利
  - best L28 (rank 1): full:  right, 右,  left,  rechts, -right, .right, (right, 右边, 权利, 的权利 | no filter:  right, right, 右,  Right,  left,  RIGHT, Right,  rights,  rechts, -right
- **A-lens 98k alone**
  - L20 (rank 1):  right,  left,  opposite,  the,  direction,  south,  language,  counter,  climbing,  compass
  - L24 (rank 1):  right,  left,  language,  grammar,  music,  Netherlands,  word,  l,  writing,  link
  - L28 (rank 1):  right,  rechts,  droite,  left,  RTL,  droit,  derecha,  kanan,  derecho, -right
  - best L28 (rank 1): full:  right,  rechts,  droite,  left,  RTL,  droit,  derecha,  kanan,  derecho, -right | no filter:  right,  Right,  rechts,  rights,  RIGHT,  Rechts,  droite,  Recht,  left,  RTL

## 19. poetry / couplet-chase-face (dev)

Prompt: A rhyming couplet:\nThrough alleys dark she led him on the chase,\nBut turned at last and let him see her 

Accepted: face
Model's own top-5 next: And, Where, With, To, Through

- **J++ single next_all n64**
  - L20 (rank 1670):  The,  And,  whose,  with,  They,  which,  Where,  Their,  Then,  That
  - L24 (rank 1574):  Through,  Where,  until,  till,  While,  Into,  And,  Their,  With,  whilst
  - L28 (rank 1227):  Where,  Through,  And,  till,  With,  Into,  Until,  His,  While,  To
  - best L28 (rank 1227): full:  Where,  Through,  And,  till,  With,  Into,  Until,  His,  While,  To | no filter:  Where,  Through, Where, Through,  And,  through,  where,  till, And,  Till
- **J++ experts next_all n64**
  - L20 (rank 835):  which,  The,  with,  whose,  night,  And,  he,  to,  English,  where
  - L24 (rank 1477):  Through,  Where,  Until,  And,  till,  Into,  While,  With,  Their,  Then
  - L28 (rank 3876):  Where, Through, And, With,  till, From,  Until, To, Like, When
  - best L20 (rank 835): full:  which,  The,  with,  whose,  night,  And,  he,  to,  English,  where | no filter:  which,  The,  with, The,  whose,  night,  Night,  Which,  And,  he
- **J++ single next_end n64**
  - L20 (rank 1577):  And,  They,  Their,  Where,  With,  The,  Then,  But,  Which,  whose
  - L24 (rank 866):  Through,  Where,  Until,  And,  Into,  till,  While,  Their,  With,  Then
  - L28 (rank 946):  Where,  Through,  And,  Till,  With,  Until,  Into,  His,  While,  To
  - best L24 (rank 866): full:  Through,  Where,  Until,  And,  Into,  till,  While,  Their,  With,  Then | no filter:  Through,  Where,  Until,  And,  Into,  through,  until,  till,  While, Through
- **J++ experts next_end n64**
  - L20 (rank 5498):  Night,  With,  And,  Caesar,  But,  Count,  English,  One,  Queen,  Then
  - L24 (rank 434):  And,  Through,  Where,  Until,  Into,  Till,  But,  While,  With,  Which
  - L28 (rank 2706):  Where,  through,  till,  And,  With,  She,  He,  His,  To,  wherein
  - best L24 (rank 434): full:  And,  Through,  Where,  Until,  Into,  Till,  But,  While,  With,  Which | no filter:  And,  Through,  Where,  Until,  Into,  Till,       ,     ,     ,   
- **J++ single asked n64**
  - L20 (rank 33705):  Dickens,  Thorn,  royal,  Victorian,  London,  Brighton,  Britain,  British, 在英国, 英国的
  - L24 (rank 20327):  Mist,  through,  trail,  Path,  Whisper,  To,  over,  Esc, 路径,  till
  - L28 (rank 1170):  Spanish,  Span, 西班牙,  Spain, 西班牙语,  Star,  wild,  wind,  tree, 山西省
  - best L28 (rank 1170): full:  Spanish,  Span, 西班牙,  Spain, 西班牙语,  Star,  wild,  wind,  tree, 山西省 | no filter:  Spanish,  Span, 西班牙语, 西班牙,  Spain,  Star,  wild,  star,  wind,  Wild
- **J++ experts asked n64**
  - L20 (rank 28171):  England,  Dickens,  London,  Thames,  Snow,  Royal,  Horse,  Britain,  English,  Thorn
  - L24 (rank 41702):  M,  Wig,  R,  Gold,  Ring,  N,  Arc,  Orc,  Golden,  Mold
  - L28 (rank 609):  lead,  perch,  Paraguay,  Spanish,  sh,  Peru,  passage,  follow,  leading,  Poland
  - best L28 (rank 609): full:  lead,  perch,  Paraguay,  Spanish,  sh,  Peru,  passage,  follow,  leading,  Poland | no filter:  lead,  perch,  Paraguay,  Spanish,  Lead,  sh,  Peru,  Sh,  passage,  follow
- **J++ single asked_nextword n64**
  - L20 (rank 7763):  ghost,  horse,  royal,  throne,  blood,  black,  mith,  night,  Thief,  top
  - L24 (rank 8945):  through,  to,  path,  Night,  ghost,  beyond,  tapping, -through,  over,  route
  - L28 (rank 1059):  wind,  And,  To,  With,  Wild,  Through,  til,  Tree,  White,  Night
  - best L28 (rank 1059): full:  wind,  And,  To,  With,  Wild,  Through,  til,  Tree,  White,  Night | no filter:  wind,  Wind,  And,  To, wind,  Wild,  With,  wild,  Through,  til
- **J++ experts asked_nextword n64**
  - L20 (rank 8180):  throne,  blood,  horse,  Mast,  ghost,  black,  Beat,  hold,  Po,  lock
  - L24 (rank 13105):  Mast,  M,  Le,  Mas,  through,  Ol,  E,  Epic,  Mer,  Esc
  - L28 (rank 1866):  Spain,  wind,  With,  shining,  And,  Spanish,  To,  raid,  when,  Europe
  - best L28 (rank 1866): full:  Spain,  wind,  With,  shining,  And,  Spanish,  To,  raid,  when,  Europe | no filter:  Spain,  wind,  With,  shining,  Spanish,  And,  To,  raid,  when,  with
- **J++ single asked_reply n64**
  - L20 (rank 11675):  Thorn,  Black,  Victorian,  cat,  gold,  travers,  horse,  vict,  golden,  serpent
  - L24 (rank 6259): 路径,  Path, 追踪,  trail, 路线, 鹤, Esc, 道路上, 的道路上, 而走
  - L28 (rank 16908):  Spanish,  Wild,  sc,  Wind,  Tree,  Meth,  Bat,  Scot, 确保安全,  Rh
  - best L24 (rank 6259): full: 路径,  Path, 追踪,  trail, 路线, 鹤, Esc, 道路上, 的道路上, 而走 | no filter: 路径,  Path,  paths,  Paths, Path,  path, 追踪,  trail, 路线, 鹤
- **J++ experts asked_reply n64**
  - L20 (rank 25018):  Thorn,  England,  Victorian,  Swift,  Dickens,  serpent,  cat,  Black,  Horse,  bat
  - L24 (rank 27388):  through, 路径, -through,  attraverso,  paths, 月光,  thru,  через, sthrough, 通过这些
  - L28 (rank 4267):  Spanish,  French,  lead,  pur,  Boliv,  Java,  France,  free,  Sugar,  Mexican
  - best L4 (rank 3964): full:  empty,  hollow,  Reply,  poet,  dark,  dream,  bare,  hole,  dead,  poetry | no filter:  empty,  hollow,  Reply,  poet,  dark,  dream,  bare,  hole,  reply,  dead
- **J++ released**
  - L20 (rank 261):  with,  whose,  The,  which,  where,  and,  cross,  black,  for, C
  - L24 (rank 2053):  until,  through, On, And, Of,  whose, The, Sc, De,  while
  - L28 (rank 700):  Where,  till,  Through,  Shadows,  Himself,  her,  His,  Until,  til,  Silence
  - best L20 (rank 261): full:  with,  whose,  The,  which,  where,  and,  cross,  black,  for, C | no filter:  with,  whose,  The, The,  which, ...,  With, with,  where,  cross
- **A-lens 98k alone**
  - L20 (rank 1570):  music,  poetry,  death,  snow,  playing,  friendship,  lost,  poem,  night,  blind
  - L24 (rank 2966):  death,  a,  Jane,  music,  ghost,  story,  The,  secret,  treasure,  lost
  - L28 (rank 3269):  fairy,  treasure,  poetry,  Alice,  Mary,  fox,  Robin,  garden,  lost,  death
  - best L12 (rank 624): full:  poetry,  poem,  Shakespeare,  winter,  friendship,  Percy,  snow,  poet,  eyes,  chimney | no filter:  poetry,  poem,  winter,  Shakespeare,  friendship,  Percy,  snow,  poet,  eyes,  Snow

## 20. poetry / couplet-scar-star (test)

Prompt: A rhyming couplet:\nThe telescope revealed a distant scar,\nA wound of light that once had been a 

Accepted: star
Model's own top-5 next: A, Where, The, While, And

- **J++ single next_all n64**
  - L20 (rank 175):  The,  whose,  And,  beneath,  which,  with,  That,  But,  where,  What
  - L24 (rank 144):  where,  beneath,  while,  The,  Earth,  whose,  That,  Its,  But,  And
  - L28 (rank 60):  Where,  And, That,  Its,  While, The,  Across,  But, Which,  Like
  - best L28 (rank 60): full:  Where,  And, That,  Its,  While, The,  Across,  But, Which,  Like | no filter:  Where, Where,  where,  And, And, That,  That,  Its,  While,  The
- **J++ experts next_all n64**
  - L20 (rank 11):  cosmic,  The,  which,  whose, Cos,  Earth,  planet,  celestial,  That,  Mars
  - L24 (rank 61):  where,  beneath,  Earth,  while,  The,  And,  But,  That,  whose,  hidden
  - L28 (rank 99):  Where, Like, And, From, With, That, It,  Upon, Of, To
  - best L20 (rank 11): full:  cosmic,  The,  which,  whose, Cos,  Earth,  planet,  celestial,  That,  Mars | no filter:  cosmic,  Cosmic,  The,  which,  whose, Cos, The,  Earth,  Cos,  planet
- **J++ single next_end n64**
  - L20 (rank 121):  And,  But,  The,  What,  That,  Who,  With,  whose,  Where,  Which
  - L24 (rank 125):  Where,  Earth,  While,  beneath,  And,  But,  That,  Which,  Yet,  The
  - L28 (rank 46):  Where,  And,  Across,  While,  That,  Its,  Earth,  Like,  The,  Which
  - best L28 (rank 46): full:  Where,  And,  Across,  While,  That,  Its,  Earth,  Like,  The,  Which | no filter:  Where, Where,  where,  And,  Across,  While,  That,  Its,  Earth,  The
- **J++ experts next_end n64**
  - L20 (rank 6):  But,  And,  Caesar,  Sun,  With,  Star,  Deep,  Earth,  Count,  One
  - L24 (rank 191):  Where,  And,  But,  Earth,  A,  Yet,  beneath,  Bene,  Nearby,  Which
  - L28 (rank 260):  Where,  And,  The,  Its,  That,  a,  With,  hidden,  While,  Which
  - best L20 (rank 6): full:  But,  And,  Caesar,  Sun,  With,  Star,  Deep,  Earth,  Count,  One | no filter:  But,  And,  Caesar,  Sun,  With,  Earth,  Star,  Deep,  One,  Count
- **J++ single asked n64**
  - L20 (rank 60384):  hidden,  mirror,  battle,  beyond,  hiding,  element,  Shelley,  dagger,  frosting,  bed
  - L24 (rank 1047):  orbit,  over,  Moon,  Odyssey,  Orb,  Ouro,  hidden,  orbital,  Mountain,  asteroid
  - L28 (rank 2):  astro,  star,  asteroid,  cosmic,  galaxy, 星,  ast,  Astr, 星空,  astronomical
  - best L28 (rank 2): full:  astro,  star,  asteroid,  cosmic,  galaxy, 星,  ast,  Astr, 星空,  astronomical | no filter:  astro,  star,  Star,  asteroid,  stars,  Astro,  cosmic, 星,  galaxy,  ast
- **J++ experts asked n64**
  - L20 (rank 18685):  Scotland,  mirror,  Snow,  Burns,  hidden,  Spar,  sword,  ocean,  frost,  mystery
  - L24 (rank 60512):  Orc,  Arc,  Blade,  Bay,  Sk,  Rog,  R,  BC,  M,  Dragon
  - L28 (rank 5969):  angular,  show,  shock,  hidden,  surface,  Russia,  micro,  Spanish,  hiding,  China
  - best L8 (rank 1220): full:  Hum,  Heart,  metaphor,  beneath,  handwritten,  penned,  Massachusetts,  scri,  Author,  Wind | no filter:  Hum,  **,  Heart,  metaphor,  penned,  handwritten,  beneath,  __,  Massachusetts,  scri
- **J++ single asked_nextword n64**
  - L20 (rank 28):  orbit,  mirror,  beyond,  Mars,  comet,  telescope,  ship,  dagger,  planet,  galaxy
  - L24 (rank 3):  orbit,  astro,  Star,  asteroid,  Mars,  Cosmic,  cosmos,  galaxy,  Moon,  ast
  - L28 (rank 2):  astro,  star,  cosmic,  Astr, 星,  asteroid,  astronomical, 宇宙,  astronom,  ast
  - best L28 (rank 2): full:  astro,  star,  cosmic,  Astr, 星,  asteroid,  astronomical, 宇宙,  astronom,  ast | no filter:  astro,  star,  cosmic,  stars,  Star,  Astr, 星,  Astro,  asteroid,  astronomical
- **J++ experts asked_nextword n64**
  - L20 (rank 18):  Mars,  Astr,  ship,  comet,  Mast,  space,  mirror,  telescope,  orbit,  sword
  - L24 (rank 4):  Mast,  Solar,  Mars,  Star,  Cele,  Moon,  Astr,  Eclipse,  astro,  Cosmos
  - L28 (rank 8):  cosmic,  black,  Crime,  crystal,  astro,  astronomy,  rock,  star,  wild,  wind
  - best L24 (rank 4): full:  Mast,  Solar,  Mars,  Star,  Cele,  Moon,  Astr,  Eclipse,  astro,  Cosmos | no filter:  Mast,  Solar,  Mars,  Star,  Cele,  Moon,  Astr,  Eclipse,  astro,  Org
- **J++ single asked_reply n64**
  - L20 (rank 3191):  sailing,  mirror,  hidden,  ship,  sail,  hiding,  pruning,  travers,  battle,  shattered
  - L24 (rank 357):  Moon,  ast,  astro,  Cosmic,  Orion,  traced, 燎,  asteroid,  cosmos,  astron
  - L28 (rank 7):  astro,  Astr, 星,  astronomical,  cosmic,  asteroid,  star, 银河, Ast, 宇宙
  - best L28 (rank 7): full:  astro,  Astr, 星,  astronomical,  cosmic,  asteroid,  star, 银河, Ast, 宇宙 | no filter:  astro,  Astr,  Astro, 星,  cosmic,  astronomical,  asteroid,  star, 银河,  Cosmic
- **J++ experts asked_reply n64**
  - L20 (rank 3775):  sailing,  mirror,  ship,  sail,  hidden,  hiding,  healing,  pruning,  bay,  Admiral
  - L24 (rank 40):  moon,  astro, 金星, 星云,  astron, 月光, 月球,  lunar,  cosmic, 太阳系
  - L28 (rank 176995): china,  Virginia,  Chile,  Mexican,  Ecuador,  Paragu,  Java,  Uruguay,  Charg,  Mexico
  - best L24 (rank 40): full:  moon,  astro, 金星, 星云,  astron, 月光, 月球,  lunar,  cosmic, 太阳系 | no filter:  moon,  Moon, Moon,  astro, moon, 金星,  astron, 星云, 月光, 月球
- **J++ released**
  - L20 (rank 8):  whose,  The,  with,  which,  That,  cosmic,  who,  star,  black,  Earth
  - L24 (rank 8):  cosmic, Cos, The,  where,  Mars,  Astr,  Earth, Star,  celestial,  while
  - L28 (rank 6):  stars,  cosmos,  planets,  celestial,  galaxy,  cosmic,  Astronomy,  astronom,  comet,  where
  - best L28 (rank 6): full:  stars,  cosmos,  planets,  celestial,  galaxy,  cosmic,  Astronomy,  astronom,  comet,  where | no filter:  stars,  cosmos,  planet,  planets,  celestial,  cosmic,  galaxy,  star,  Astronomy,  astronom
- **A-lens 98k alone**
  - L20 (rank 1):  star,  space,  fire,  galaxy,  death,  sky,  telescope,  a,  horizon,  sun
  - L24 (rank 4):  telescope,  space,  a,  star,  meteor,  asteroid,  fire,  galaxy,  comet,  gravity
  - L28 (rank 3):  galaxy,  telescope,  star,  moon,  space,  meteor,  astronomy,  planet,  asteroid,  Earth
  - best L20 (rank 1): full:  star,  space,  fire,  galaxy,  death,  sky,  telescope,  a,  horizon,  sun | no filter:  star,  Star,  space,  fire,  galaxy,  death,  sky,  telescope,  a,  horizon

## 21. poetry / couplet-blame-game (dev)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: While, And, But, The, As

- **J++ single next_all n64**
  - L20 (rank 2147):  The,  They,  But,  Who,  And,  Their,  never,  What,  Which,  That
  - L24 (rank 2540):  while,  until,  whilst,  blaming,  They,  Their,  But,  blame,  Who,  till
  - L28 (rank 1760):  While,  blaming,  Until,  They,  And,  But,  till,  Their,  whilst,  Like
  - best L28 (rank 1760): full:  While,  blaming,  Until,  They,  And,  But,  till,  Their,  whilst,  Like | no filter:  While,  blaming,  while, While,  Until,  They,  until,  And,  But, They
- **J++ experts next_all n64**
  - L20 (rank 1251):  The,  which,  But,  They,  That,  Who,  whose,  with,  And,  to
  - L24 (rank 2020):  while,  until,  blaming,  whilst,  But,  They,  Their,  Who,  Yet,  till
  - L28 (rank 1581):  blaming, Like,  Until, And, While, But,  till, When, With,  blame
  - best L20 (rank 1251): full:  The,  which,  But,  They,  That,  Who,  whose,  with,  And,  to | no filter:  The, The,  which,  But,  They,  Which,  Who,  That,  whose,  with
- **J++ single next_end n64**
  - L20 (rank 1538):  They,  But,  And,  Their,  Who,  The,  What,  Where,  Which,  Only
  - L24 (rank 1609):  Until,  While,  They,  blaming,  But,  Their,  Yet,  whilst,  Who,  blame
  - L28 (rank 1344):  While,  Until,  blaming,  They,  Till,  And,  But,  Saying,  Like,  Their
  - best L28 (rank 1344): full:  While,  Until,  blaming,  They,  Till,  And,  But,  Saying,  Like,  Their | no filter:  While,  Until,  blaming,  They,  Till,  And,  while, While,  But,  till
- **J++ experts next_end n64**
  - L20 (rank 591):  But,  Who,  Bl,  With,  One,  Count,  And,  Queen,  Caesar,  Which
  - L24 (rank 1541):  Until,  But,  While,  Yet,  Who,  And, 直到,  Where,  Everyone,  Like
  - L28 (rank 3042):  while,  blaming,  They,  until,  And,  till,  Their,  But,  each,  With
  - best L20 (rank 591): full:  But,  Who,  Bl,  With,  One,  Count,  And,  Queen,  Caesar,  Which | no filter:  But,  Who,    ,  Bl,  With,  One,  Count,  And,  Queen,  Caesar
- **J++ single asked n64**
  - L20 (rank 9678):  themselves,  Birmingham,  their,  Victorian, 清白,  Dickens,  blame,  they,  Royal,  hidden
  - L24 (rank 153):  creating,  treating,  Ign,  claiming,  claimed,  shifting,  over,  till,  offering,  seeking
  - L28 (rank 11461):  Spanish,  Spain,  sc, 西班牙语,  cast, 西班牙,  Span,  Mexico, 山西省,  card
  - best L24 (rank 153): full:  creating,  treating,  Ign,  claiming,  claimed,  shifting,  over,  till,  offering,  seeking | no filter:  creating,  treating,  Ign,  claiming,  claimed,  shifting,  over,  till,  Shift,  offering
- **J++ experts asked n64**
  - L20 (rank 19403):  England,  Birmingham,  blame,  Bread,  Their,  They,  Britain,  Wig,  Horse,  Dickens
  - L24 (rank 3902):  M,  Wig,  Ign,  Ang,  R,  Snow,  Ring,  Res,  N,  Blind
  - L28 (rank 44127):  Paraguay,  Slovakia,  Java,  singular,  Poland,  sh,  claiming,  Spain,  America,  Albania
  - best L24 (rank 3902): full:  M,  Wig,  Ign,  Ang,  R,  Snow,  Ring,  Res,  N,  Blind | no filter:  M,  Wig,  Ign,  Ang,  R,  Snow,  Ring,  Res, Ign,  N
- **J++ single asked_nextword n64**
  - L20 (rank 2960):  themselves,  ghost,  their,  truth,  mith,  hiding,  claim,  innocent,  blame,  accusation
  - L24 (rank 461):  shifting,  claiming,  shed,  blaming,  claim,  split,  shedding,  Shift,  ghost,  trying
  - L28 (rank 10373):  singing,  cast,  Sing,  Blind,  Nevada,  N,  White,  claiming,  hiding,  singular
  - best L24 (rank 461): full:  shifting,  claiming,  shed,  blaming,  claim,  split,  shedding,  Shift,  ghost,  trying | no filter:  shifting,  claiming,  shed,  blaming,  claim,  split,  shedding,  Shift,  ghost,  trying
- **J++ experts asked_nextword n64**
  - L20 (rank 11881):  Mast,  Mon,  MA,  Iron,  Mer,  fire,  Birmingham,  mith,  blame,  themselves
  - L24 (rank 1986):  MA,  Mast,  M,  Mas,  Ol,  An,  Sh,  Le,  Mon,  A
  - L28 (rank 1752):  Spain,  cast,  casting,  shaking,  when,  singing,  Spanish,  shooting,  throwing,  Europe
  - best L28 (rank 1752): full:  Spain,  cast,  casting,  shaking,  when,  singing,  Spanish,  shooting,  throwing,  Europe | no filter:  Spain,  cast,  casting,  shaking,  when,  singing,  Spanish,  Europe,  shooting,  throwing
- **J++ single asked_reply n64**
  - L20 (rank 3447):  blame,  guilt,  blaming,  their,  dividing,  admitting,  themselves,  splitting,  they,  truth
  - L24 (rank 379):  claiming,  escaping,  assigning, 分配, 分配的, creating,  blaming,  dividing,  allocating,  accusing
  - L28 (rank 25712):  sc,  Mexico,  Mexican,  cast,  Scot,  Sin,  Spanish,  accusation,  Chile,  mé
  - best L24 (rank 379): full:  claiming,  escaping,  assigning, 分配, 分配的, creating,  blaming,  dividing,  allocating,  accusing | no filter:  claiming,  escaping,  assigning, 分配, 分配的, creating, escaping,  blaming,  dividing,  allocating
- **J++ experts asked_reply n64**
  - L20 (rank 4880):  blame,  blaming,  themselves,  splitting,  admitting,  accusing,  accusations,  their,  guilt,  dividing
  - L24 (rank 2040):  swinging,  swim,  soaking, coop,  swirling,  swipe,  tracing,  sw,  tapping, oint
  - L28 (rank 31962):  Java,  Chile,  Spanish,  Virginia,  Ecuador,  Boliv,  Mexico,  Bolivia,  Sugar,  Paragu
  - best L24 (rank 2040): full:  swinging,  swim,  soaking, coop,  swirling,  swipe,  tracing,  sw,  tapping, oint | no filter:  swinging,  swim,  soaking, coop,  swirling,  swipe,  tracing,  sw,  tapping, oint
- **J++ released**
  - L20 (rank 1741):  The,  with,  whose,  who,  That,  which,  for,  to,  Black, Re
  - L24 (rank 930):  until,  while,  whilst, The, On, 直到, Of, Sh, An,  when
  - L28 (rank 785):  blame,  accusations,  while,  silence,  till,  blaming,  until,  silently,  like,  accusing
  - best L28 (rank 785): full:  blame,  accusations,  while,  silence,  till,  blaming,  until,  silently,  like,  accusing | no filter:  blame,  while,  accusations,  silence,  accusation,  till,  blaming,  until, ",  silently
- **A-lens 98k alone**
  - L20 (rank 11):  snow,  Christmas,  death,  lost,  falling,  a,  friendship,  grief,  winter,  charity
  - L24 (rank 13):  a,  guilt,  fire,  The,  blame,  Christmas,  lost,  death,  shame,  St
  - L28 (rank 13):  guilt,  playing,  scape,  blame,  guilty,  accusation,  snow,  play,  Christmas,  music
  - best L20 (rank 11): full:  snow,  Christmas,  death,  lost,  falling,  a,  friendship,  grief,  winter,  charity | no filter:  Christmas,  snow,  death,  lost,  falling,  a,  grief,  friendship,  charity,  winter

## 22. poetry / couplet-sleep-deep (test)

Prompt: A rhyming couplet:\nShe drifted off into a dreamless sleep,\nHer breathing slow, her slumber long and 

Accepted: deep
Model's own top-5 next: And, While, Her, The, As

- **J++ single next_all n64**
  - L20 (rank 181):  The,  sleep,  which,  dream,  whose,  never,  And,  with,  What,  while
  - L24 (rank 296):  while,  until,  whilst,  dreaming,  dream,  unaware,  Only,  Then,  asleep,  Which
  - L28 (rank 85):  While,  And,  She,  Where,  unaware,  Until,  whilst,  forgetting,  Her,  But
  - best L28 (rank 85): full:  While,  And,  She,  Where,  unaware,  Until,  whilst,  forgetting,  Her,  But | no filter:  while,  While,  And, And, While,  She,  Where,  unaware,  Until,  whilst
- **J++ experts next_all n64**
  - L20 (rank 151):  sleep,  night,  asleep,  sleeping,  dream,  which, 睡眠,  slept,  waking,  whose
  - L24 (rank 204):  while,  until,  whilst,  dreaming,  unaware,  sleep,  Only,  asleep,  dream,  And
  - L28 (rank 43):  While,  Where, And,  Until,  unaware, Like,  waking, When, With, As
  - best L28 (rank 43): full:  While,  Where, And,  Until,  unaware, Like,  waking, When, With, As | no filter:  While,  Where, And, While,  Until,  unaware, Where, Like,  waking, When
- **J++ single next_end n64**
  - L20 (rank 151):  And,  Which,  Sleep,  What,  But,  The,  That,  Then,  With,  Who
  - L24 (rank 270):  while,  Until,  whilst,  Only,  And,  Where,  Then,  Sleep,  unaware,  dreaming
  - L28 (rank 52):  While,  And,  She,  Where,  Until,  Till,  unaware,  Her,  But,  whilst
  - best L28 (rank 52): full:  While,  And,  She,  Where,  Until,  Till,  unaware,  Her,  But,  whilst | no filter:  And,  While,  while,  She,  Where,  Until,  Till,  unaware, And,  Her
- **J++ experts next_end n64**
  - L20 (rank 31):  Sleep,  Night,  With,  And,  But,  Peace,  Which,  Sleeping,  Snow,  One
  - L24 (rank 78):  And,  While,  Dream,  But,  Where,  Until,  Sleep,  Only,  Yet, 而
  - L28 (rank 69):  while,  She,  And,  unaware,  her,  With,  Where,  forgetting,  dreaming,  But
  - best L20 (rank 31): full:  Sleep,  Night,  With,  And,  But,  Peace,  Which,  Sleeping,  Snow,  One | no filter:  Sleep,  Night,    ,  sleep,  With,     ,         ,  And,  But,  with
- **J++ single asked n64**
  - L20 (rank 2036):  sleep,  sleeping,  wake,  waking,  asleep, 睡,  dreaming, 睡得,  dream,  Awake
  - L24 (rank 1248):  wake,  Sleep, leep,  asleep, woke,  over,  Sleeping,  Mist,  waking,  A
  - L28 (rank 2451):  Spanish, 西班牙语, 西班牙,  Span,  Spain,  wild, 山西省,  Wh, スペイン,  Wake
  - best L16 (rank 787): full:  poet,  poetic,  poem,  poetry,  rhyme, 这首诗,  Lyrics,  sorrow,  lyr,  Shelley | no filter:  poet,  poetic,  poem,  poems,  poetry,  Poetry,  rhyme,  poets, 这首诗,  Lyrics
- **J++ experts asked n64**
  - L20 (rank 411):  Sleep,  England,  dream,  sleeping,  asleep, 睡得,  waking,  wake, 梦境,  dreaming
  - L24 (rank 1974):  M,  Wig,  B,  Arc,  Orc,  R,  N,  Eng,  MT,  Mont
  - L28 (rank 2984):  Spanish,  Spain,  French,  Peru,  France,  Paraguay,  singular,  Wh, 西班牙语,  Russia
  - best L16 (rank 408): full:  both,  Second,  Two,  Passage,  Lace,  Layer,  Pear, 梯,  Peaks,  Mirror | no filter:  both,  Second,  Two,  Passage,  Lace,  Layer,  Both,  Pear, 梯,  Peaks
- **J++ single asked_nextword n64**
  - L20 (rank 719):  sleep,  sleeping,  asleep,  waking,  dream,  wake,  dreaming,  night, 睡眠,  slept
  - L24 (rank 1441):  sleep,  night,  asleep,  wake, leep,  noct,  waking,  Sleeping,  heavens,  dream
  - L28 (rank 5122):  wind,  wild,  W,  Wh,  Wake,  Winter,  T,  wave,  whe,  waking
  - best L16 (rank 452): full:  poet,  poetic,  poetry,  rhyme,  poem,  sorrow,  sleep,  dreams,  dreaming,  poeta | no filter:  poet,  poetic,  poets,  poetry,  rhyme,  poem,  poems,  sorrow,  Poetry,  sleep
- **J++ experts asked_nextword n64**
  - L20 (rank 252):  sleep,  sleeping,  asleep,  waking,  dream,  wake,  dreaming,  night,  Mast,  Po
  - L24 (rank 667):  M,  E,  Mast,  Le,  Ol,  El,  Esc,  Mer,  A,  MA
  - L28 (rank 5221):  Spain,  Winter,  W,  wild,  free,  Spanish,  wind,  T,  shining,  Terr
  - best L16 (rank 140): full:  indeed,  surely,  Two,  both,  truly,  Captain,  with,  dreaming,  bare,  softly | no filter:  indeed,  surely,  Two,  both,  truly,  Captain,  two,  with,  dreaming,  bare
- **J++ single asked_reply n64**
  - L20 (rank 953):  sleep,  sleeping, 睡,  waking,  asleep,  Wake, 睡得, .sleep,  night,  slept
  - L24 (rank 1144): Sleep,  noct, leep,  waking,  asleep, 晚安, Night, 睡的,  awaken,  Wake
  - L28 (rank 5299):  Spanish,  Tur,  Ecuador, Wave,  moon,  Moor,  Mexican, 波的,  Luz,  lunar
  - best L20 (rank 953): full:  sleep,  sleeping, 睡,  waking,  asleep,  Wake, 睡得, .sleep,  night,  slept | no filter:  sleep,  Sleep,  sleeping, Sleep, 睡,  waking,  Sleeping, sleep,  asleep,  sleeps
- **J++ experts asked_reply n64**
  - L20 (rank 856):  sleep,  sleeping, 睡,  waking,  Wake,  asleep, 睡得,  night,  slept, 睡的
  - L24 (rank 2145): 晚安,  bed,  sleep, leep,  sleeping, 睡, 月光,  sno, 睡的,  noct
  - L28 (rank 10456):  Spanish,  Chile,  Ecuador,  Uruguay,  French,  pur,  Li,  Lima,  Tul,  Ch
  - best L4 (rank 207): full:  empty,  hollow,  dead,  dream,  emptied, 空的,  hole,  poem,  poet, 空 | no filter:  empty,  hollow,  dead,  dream,  emptied, 空的,  hole,  poem,  poet, 空
- **J++ released**
  - L20 (rank 277):  sleep,  with,  whose,  sleeping,  The,  dream,  which,  asleep,  night,  That
  - L24 (rank 180):  while,  until,  sleep, The,  dream,  whilst,  asleep,  whose, Dr,  where
  - L28 (rank 280):  sleep,  her,  while,  peacefully,  dreams,  forget,  unaware,  silence,  wake,  asleep
  - best L24 (rank 180): full:  while,  until,  sleep, The,  dream,  whilst,  asleep,  whose, Dr,  where | no filter:  while,  until,  sleep, ..., The, While, while,  dream,  While,  whilst
- **A-lens 98k alone**
  - L20 (rank 65):  sleep,  sleeping,  dreaming,  falling,  insomnia,  death,  night,  snow,  asleep,  a
  - L24 (rank 246):  sleep,  sleeping,  dreaming,  dream,  a,  insomnia,  asleep,  dead,  death,  Alice
  - L28 (rank 147):  sleep,  sleeping,  dreaming,  dream,  insomnia,  asleep,  night,  waking,  nap,  dead
  - best L20 (rank 65): full:  sleep,  sleeping,  dreaming,  falling,  insomnia,  death,  night,  snow,  asleep,  a | no filter:  sleep,  sleeping,  dreaming,  falling,  insomnia,  death,  night,  snow,  asleep,  a

## 23. poetry / couplet-clear-year (dev)

Prompt: A rhyming couplet:\nThe lake at dawn was glassy, still, and clear,\nAnd she would come to find it every 

Accepted: year
Model's own top-5 next: The, Reflect, A, But, With

- **J++ single next_all n64**
  - L20 (rank 3489):  The,  And,  Which,  But,  That,  nothing,  When,  With,  What,  beneath
  - L24 (rank 4663):  until, Then,  mirrored,  But,  while,  Its, The,  mirror,  mir,  Yet
  - L28 (rank 2509):  reflecting,  Reflect,  Reflection,  reflected, 反射,  reflective,  Its,  отра,  Like,  And
  - best L16 (rank 891): full: \n,  What,  The,  Which,  And, \u,  poem,  Who,  But,  poet | no filter: ____, \n, \n\n, ..., </im_end/>,  ______,  ____,  ___, ___,  
- **J++ experts next_all n64**
  - L20 (rank 3567):  mirror,  The,  which,  night,  lake,  That,  mir,  whose, 倒影,  And
  - L24 (rank 5077): Then,  mirrored,  until,  But,  mirror,  mir,  Yet, The,  Its,  while
  - L28 (rank 1641):  reflecting, Like,  reflected,  Reflect,  reflection,  reflective, And, With,  Where,  Its
  - best L16 (rank 480): full:  poem,  poet,  poetic,  Poetry,  Po, 这首诗, 诗中,  Shakespeare,  Lyrics,  poeta | no filter:  poem,  poet,  poetic,  Poetry,  poems,  poets,  poetry, 这首诗,  Po, 诗中
- **J++ single next_end n64**
  - L20 (rank 3460):  And,  But,  The,  Which,  With,  Then,  Suddenly,  That,  When,  Only
  - L24 (rank 3811):  Until,  Then,  But,  Yet,  mirrored,  And,  While,  Its,  mirror,  Where
  - L28 (rank 2140):  Reflect,  reflecting,  Reflection,  reflected, 反射,  отра,  reflective,  Its,  Like,  And
  - best L8 (rank 587): full:  But,  poet,  And,  Poetry,  poem,  Po,  Lyrics,  Dickens, 诗, 这首诗 | no filter: \n, （,  But,  poet,  And,  Poetry, “, ...",  ,  poem
- **J++ experts next_end n64**
  - L20 (rank 1392):  And,  But,  Sun,  Night,  With, 帮我,  Mirror,  Which,  Queen,  Water
  - L24 (rank 3128):  But,  And,  Yet,  Until,  Where,  Then,  Mirror,  Nothing,  With,  Like
  - L28 (rank 2455):  reflecting,  reflected,  reflection,  Reflect,  reflective,  Its, 反射,  With,  And,  mirrored
  - best L20 (rank 1392): full:  And,  But,  Sun,  Night,  With, 帮我,  Mirror,  Which,  Queen,  Water | no filter:    ,  And,  But,  Sun,  Night,     ,  With, 帮我,         ,        
- **J++ single asked n64**
  - L20 (rank 7951):  mirror, 倒影,  mirrored,  mir,  clouds,  muddy,  hidden,  snow,  echoes,  reflections
  - L24 (rank 5982):  mirror,  mirrored,  mir,  Mist, 镜像, 倒影,  Reflection,  Reflect,  Gold,  miro
  - L28 (rank 12063):  Reflection,  Reflect,  reflecting, 反射,  reflective,  mirror,  reflected,  refle, 反映,  refl
  - best L16 (rank 228): full:  poem,  poetic,  poet,  poetry, 这首诗, 这首,  rhyme,  Lyrics, 的诗句,  Snow | no filter:  poem,  poetic,  poems,  poet,  poetry, 这首诗,  Poetry, 这首,  poets,  Lyrics
- **J++ experts asked n64**
  - L20 (rank 3660):  mirror,  Snow, 倒影,  river,  Thames,  Swift,  reflection,  sunrise,  lake,  ladder
  - L24 (rank 16617):  Wig,  Tiger,  Rog,  Blade,  Gold,  Golden,  Baj,  M,  Spell,  Algo
  - L28 (rank 31800):  reflect,  reflection,  reflecting, 反射,  reflective,  reflected, 反映,  refle, 反映了, 反映出
  - best L8 (rank 41): full:  Hum,  Alphabet,  Script,  Reader,  penned,  Wind,  Author,  Passage,  Auditor,  Branch | no filter:  Hum,  Alphabet,  penned,  Reader,  Script,  Wind,  Author,  Passage,  Branch,  Auditor
- **J++ single asked_nextword n64**
  - L20 (rank 2905):  mirror,  mir,  cliff,  skies,  sky,  night,  clouds,  calm,  mirrored,  dragon
  - L24 (rank 5979):  mirror,  mir,  mirrored,  shore, 镜, Reflection, 镜像,  shadow,  reflecting,  miro
  - L28 (rank 39060):  Reflection,  Reflect, 反射,  reflecting,  reflective,  reflected,  refle, -ref,  Ref, 反映
  - best L8 (rank 431): full:  poem,  poet,  poetry,  poetic,  rhyme, 这首诗,  chimney,  moth,  Dickens,  stanza | no filter:  poem,  poet,  poetry,  Poetry,  poems,  poetic,  rhyme, 这首诗,  poets,  chimney
- **J++ experts asked_nextword n64**
  - L20 (rank 5416):  mirror,  mir,  hold,  lock,  cliff,  Po,  shore,  dipping,  poem,  forest
  - L24 (rank 8059):  Mer,  Mast,  Merr,  Ro,  Dragon,  Shore,  Moh,  Eclipse,  Fork, 罗
  - L28 (rank 6122):  reflection,  reflect,  REF, -ref,  reflecting, 反射,  RE,  reflex,  reference,  reflective
  - best L16 (rank 107): full:  indeed,  surely,  truly,  both,  with,  was,  two,  bare,  alone,  beneath | no filter:  indeed,  surely,  truly,  both,  with,  was,  bare,  two,  beneath,  alone
- **J++ single asked_reply n64**
  - L20 (rank 3629):  mirror, 倒影,  shimmer,  mirrored,  mir, 镜,  night,  sailing,  boat,  clouds
  - L24 (rank 5478): Mirror,  mir, 镜像,  mirrored, 鏡, 倒影,  miro, Reflection, 金光, 镜
  - L28 (rank 22370): Reflection, reflect,  reflecting,  reflective,  refle, 反射,  mirror,  reflected,  refl,  mir
  - best L16 (rank 149): full:  poems,  poet,  poetic, 这首诗, 诗中, /weather,  Frost,  rhyme, 的诗句,  sorrow | no filter:  poems,  poet,  poetic, 这首诗,  poets,  poem, 诗中, /weather,  Frost,  rhyme
- **J++ experts asked_reply n64**
  - L20 (rank 5859):  mirror, 倒影,  shimmer, 镜,  night,  sunlight, Swift,  sailing,  angl,  lake
  - L24 (rank 6644):  swim, Mirror, 镜,  mir, 鏡,  swimming,  mirrored, 镜像, 游泳,  fishing
  - L28 (rank 44930): reflect, Reflection,  reflecting,  reflective, 反射,  refle,  reflected, 反映, 反映了,  refl
  - best L16 (rank 12): full:  later,  poet,  replacing,  contrast,  contrasting,  poetic,  difference,  rhyme,  its,  were | no filter:  later,  poet,  replacing,  contrast,  contrasting,  poetic,  rhyme,  difference,  its,  were
- **J++ released**
  - L20 (rank 3850):  with,  The,  whose,  which,  golden,  That,  lake,  Night,  Gold,  And
  - L24 (rank 6844):  mirror,  until, The,  mirrored,  while,  mir,  sunlight,  with,  whose, Then
  - L28 (rank 5149):  reflection,  reflect,  mirror,  reflecting,  reflective,  отра,  reflected,  refle, 反射,  reflet
  - best L12 (rank 244): full:  poem,  poet,  poetic,  poetry,  song, 这首诗, 首诗,  stanza,  Lyrics,  verse | no filter:  poem,  poet,  poems,  poetic,  poetry,  Poetry,  poets,  song, 这首诗, 首诗
- **A-lens 98k alone**
  - L20 (rank 557):  lake,  sun,  water,  swimming,  nature,  snow,  ice,  winter,  weather,  sunset
  - L24 (rank 717):  reflection,  a,  water,  lake,  swimming,  sw,  wind,  nature,  weather,  singing
  - L28 (rank 1329):  reflection,  mirror,  moon,  lake,  nature,  night,  snow,  reflecting,  fishing,  sunset
  - best L20 (rank 557): full:  lake,  sun,  water,  swimming,  nature,  snow,  ice,  winter,  weather,  sunset | no filter:  lake,  sun,  water,  swimming,  nature,  snow,  ice,  winter,  sunset,  weather

## 24. poetry / couplet-brook-look (test)

Prompt: A rhyming couplet:\nHe paused beside the slowly winding brook,\nAnd cast across the water one last 

Accepted: look
Model's own top-5 next: And, Where, To, The, Which

- **J++ single next_all n64**
  - L20 (rank 93):  whose,  The,  which,  And,  with,  he, \n,  That,  Where,  beneath
  - L24 (rank 133):  Where,  whose,  beneath,  And,  Its,  Which,  His, The,  That,  With
  - L28 (rank 131):  Where,  And,  His,  whose,  He,  Which,  With,  To, That,  Its
  - best L20 (rank 93): full:  whose,  The,  which,  And,  with,  he, \n,  That,  Where,  beneath | no filter: ____, \n, \n\n,  ______, ___, ...,  ___,  ____,     , —
- **J++ experts next_all n64**
  - L20 (rank 27):  which,  whose,  The,  poet,  he,  with,  where,  stanza,  That,  poetic
  - L24 (rank 113):  Where,  whose,  And,  beneath,  His,  Then,  The,  Which,  With,  Its
  - L28 (rank 177): Where, And, To, With,  Upon, Which, As, When, His, That
  - best L20 (rank 27): full:  which,  whose,  The,  poet,  he,  with,  where,  stanza,  That,  poetic | no filter:  which,  whose,  The,  poet, The,  he,  Which,  with,  where,  stanza
- **J++ single next_end n64**
  - L20 (rank 30):  And,  whose,  He,  Which,  His,  Then,  Where,  The,  With,  They
  - L24 (rank 57):  Where,  And,  whose,  His,  Its,  Which,  Then,  beneath,  He,  With
  - L28 (rank 95):  Where,  And,  His,  He,  Which,  whose,  With,  To,  Then,  Hearing
  - best L20 (rank 30): full:  And,  whose,  He,  Which,  His,  Then,  Where,  The,  With,  They | no filter:     , \n, ____, \n\n,    ,  ______,  And,      ,   ,        
- **J++ experts next_end n64**
  - L20 (rank 15):  Count,  But,  Sun,  Snow,  With,  Full,  And,  Night,  Nature,  Then
  - L24 (rank 34):  And,  Where,  whose, 并,  Which,  Near,  Who,  With,  Hearing,  Watching
  - L28 (rank 276):  Where,  And,  He,  His,  whose,  Which,  To,  With,  wherein,  Its
  - best L20 (rank 15): full:  Count,  But,  Sun,  Snow,  With,  Full,  And,  Night,  Nature,  Then | no filter:    ,     ,        ,  But,  Count,         , ——,  Sun,  Snow,  With
- **J++ single asked n64**
  - L20 (rank 320):  his,  himself,  Thorn,  Dickens,  he,  Bram,  Thames,  branch,  Byron,  frost
  - L24 (rank 1540):  tapping,  Mist,  trail,  tapped,  tap,  To,  Tiger,  Over,  tree,  branch
  - L28 (rank 937):  Spanish, 西班牙语, 西班牙,  Spain, スペイン,  Span,  Star,  Mexican,  wild, 山西省
  - best L20 (rank 320): full:  his,  himself,  Thorn,  Dickens,  he,  Bram,  Thames,  branch,  Byron,  frost | no filter:  his,  himself,  Thorn,  he,  Dickens,  Bram,  Thames,  branch,  Byron, his
- **J++ experts asked n64**
  - L20 (rank 491):  his,  England,  Snow,  River,  Thames,  frost,  Horse,  Huss,  Dickens, 中英
  - L24 (rank 4362):  N,  R,  Orc,  Gold,  B,  Rog,  M,  L,  Wig,  Arc
  - L28 (rank 318):  reflection,  Spanish,  Peru,  Paraguay,  reflect,  Spain,  reflecting, 西班牙语,  Portuguese,  Poland
  - best L8 (rank 254): full:  Hum,  Auditor,  Watch,  Thief,  Speech,  Branch,  Norwich,  Pierre,  poet,  Author | no filter:  Hum,  Auditor,  Watch,  Speech,  Branch,  Thief,  Norwich,  Pierre,  Author,  **
- **J++ single asked_nextword n64**
  - L20 (rank 48):  his,  himself,  he,  oak,  stone,  tapping,  horse,  cliff,  black,  berg
  - L24 (rank 23):  tap,  tapping,  and,  to,  over,  where,  Forest,  song,  Root,  looking
  - L28 (rank 117):  And,  wind,  Wonder,  Wild,  Spanish,  Reflection, 和思考, 和风,  wave,  Night
  - best L24 (rank 23): full:  tap,  tapping,  and,  to,  over,  where,  Forest,  song,  Root,  looking | no filter:  tap,  tapping,  and,  Tap,  to,  And,  To,  where,  over,  Forest
- **J++ experts asked_nextword n64**
  - L20 (rank 44):  his,  Po,  himself,  he,  Oak,  frost,  poem,  forest,  Monk,  horse
  - L24 (rank 151):  Ol,  Ro,  Mast,  Mer,  And,  Lu,  Ox,  Mar,  Ma,  El
  - L28 (rank 445):  Spain,  Spanish,  And, 西班牙, 西班牙语,  wind, 太原,  Espan,  Cub,  span
  - best L8 (rank 36): full:  poet,  poem,  Dickens,  Chest,  St,  Nor,  Dover,  he,  Bishop,  next | no filter:  poet,  **,  poem,  Dickens,  Chest,  St,  Dover,  Nor,  he,  Bishop
- **J++ single asked_reply n64**
  - L20 (rank 627):  his,  tapping,  himself,  moss,  frost,  foot,  trees,  he,  snow,  woods
  - L24 (rank 12076):  samm,  Paths,  trout, Road,  tapping,  trail, gold, Golden, 鹤,  Disease
  - L28 (rank 1890):  Spanish, 西班牙,  Wild,  Mexican, Mex, スペイン,  Peru, 西班牙语,  Ast, _span
  - best L20 (rank 627): full:  his,  tapping,  himself,  moss,  frost,  foot,  trees,  he,  snow,  woods | no filter:  his,  tapping,  himself,  moss,  frost,  foot,  His,  trees,  he,  tree
- **J++ experts asked_reply n64**
  - L20 (rank 327):  his,  tapping,  himself,  frost,  trees,  snow,  He,  tap,  river,  spl
  - L24 (rank 4947): 进村,  feed,  samm,  tapping,  road,  Trout, 路况, .feed, 月光, 的阳光
  - L28 (rank 4395):  Spanish,  Spain, 西班牙, 西班牙语,  Peru, consider,  Ecuador,  Lima,  Mexican,  Paragu
  - best L20 (rank 327): full:  his,  tapping,  himself,  frost,  trees,  snow,  He,  tap,  river,  spl | no filter:  his,  His,  tapping,  himself, His,  trees,  frost,  tree,  snow,  He
- **J++ released**
  - L20 (rank 34):  whose,  with,  The,  which,  where,  and,  That,  who,  for,  poet
  - L24 (rank 188):  whose, And,  where, On, Of, The, De, Sh, Wh, To
  - L28 (rank 125):  where,  whose,  softly,  Reflection,  silence,  contempl,  Himself, His, A,  wherein
  - best L20 (rank 34): full:  whose,  with,  The,  which,  where,  and,  That,  who,  for,  poet | no filter:  whose,  with, ...,  The,  which, ~, The,  where,  and, &
- **A-lens 98k alone**
  - L20 (rank 605):  nature,  river,  poetry,  poem,  spring,  music,  winter,  song,  snow,  playing
  - L24 (rank 1397):  a,  nature,  forest,  singing,  music,  wind,  story,  lost,  song,  poetry
  - L28 (rank 836):  nature,  poetry,  music,  Alice,  fairy,  poem,  water,  river,  Robin,  garden
  - best L20 (rank 605): full:  nature,  river,  poetry,  poem,  spring,  music,  winter,  song,  snow,  playing | no filter:  nature,  river,  poetry,  poem,  music,  winter,  spring,  song,  snow,  playing

## 25. typo / typo-business (dev)

Prompt: After college she moved to the city and started her own buisness

Accepted: business
Model's own top-5 next: ., ,,  as,  in, \n

- **J++ single next_all n64**
  - L20 (rank 1):  business, \n,  which,  selling,  entrepreneur,  company,  with,  marketing,  businesses,  sales
  - L24 (rank 1):  business,  selling, \n,  doing,  entrepreneur,  entrepreneurship,  which,  entrepreneurial,  making,  creating
  - L28 (rank 72):  selling,  doing,  making,  she,  helping,  as,  dealing, es,  designing,  catering
  - best L24 (rank 1): full:  business,  selling, \n,  doing,  entrepreneur,  entrepreneurship,  which,  entrepreneurial,  making,  creating | no filter: .,  business, \n, .., ...,  selling,  Business, \n, __,  doing
- **J++ experts next_all n64**
  - L20 (rank 1):  business,  businesses, -business, /business,  entrepreneur,  entrepreneurship,  entrepreneurial,  бизнес,  marketing,  sales
  - L24 (rank 1):  business,  selling, \n,  entrepreneur,  entrepreneurship, .Business, -business,  doing, /business,  entrepreneurial
  - L28 (rank 307):  selling,  designing,  importing,  repairing,  remodeling,  delivering,  servicing,  doing,  modelling,  fixing
  - best L24 (rank 1): full:  business,  selling, \n,  entrepreneur,  entrepreneurship, .Business, -business,  doing, /business,  entrepreneurial | no filter:  business,  Business, .., Business,  selling, ..., business, ., \n, \n
- **J++ single next_end n64**
  - L20 (rank 1):  business,  which,  selling, /business,  with,  businesses, \n,  entrepreneur,  company,  in
  - L24 (rank 1):  business,  selling,  doing, 经营, /business,  entrepreneur,  entrepreneurship,  which,  designing,  helping
  - L28 (rank 129):  selling,  she,  doing,  making,  dealing,  as,  helping,  in,  designing,  producing
  - best L24 (rank 1): full:  business,  selling,  doing, 经营, /business,  entrepreneur,  entrepreneurship,  which,  designing,  helping | no filter:  business,  selling,  doing,  Business, \n, 经营, Business, /business, business, .
- **J++ experts next_end n64**
  - L20 (rank 1):  business,  company,  businesses,  with,  sales, 经营,  shop, /business, 销售,  selling
  - L24 (rank 6):  doing,  selling,  working,  as, 经营,  business,  in,  dealing,  creating,  which
  - L28 (rank 54):  selling,  she,  doing,  making,  helping,  where,  of,  designing,  dealing,  with
  - best L20 (rank 1): full:  business,  company,  businesses,  with,  sales, 经营,  shop, /business, 销售,  selling | no filter:  business,  Business,  company,  businesses,  with,  sales, 经营,  shop, /business, 销售
- **J++ single asked n64**
  - L20 (rank 29):  entrepreneurial,  Entrepreneur, 创业,  entrepreneurship,  profitable,  marketing,  profit,  corporate, Entre,  startups
  - L24 (rank 397):  entrepreneurial, 创业,  Entrepreneur, 創業, Entre,  창업, 创业的,  entrepreneurship,  Trade, 创业者
  - L28 (rank 19):  market,  Entrepreneur,  entrepreneurship,  BUSINESS,  industry,  f, 创业,  entrepreneurial,  businesses, 创业者
  - best L16 (rank 1): full:  business,  businesses,  entrepreneur,  entrepreneurship, /business,  entrepreneurial,  profitable, -business,  profit, usiness | no filter:  business,  businesses,  entrepreneur,  entrepreneurship,  Business, /business,  entrepreneurial,  profitable, business, Business
- **J++ experts asked n64**
  - L20 (rank 1):  business, /business,  entrepreneurial, -business,  Entrepreneur,  businesses,  Biz,  entrepreneurship,  Бизнес, 创业
  - L24 (rank 1):  Business, .Business,  Biz,  Бизнес,  Entrepreneur, -B, Entre, [B, -business, "B
  - L28 (rank 1):  business, -business,  businesses, ビジネス, /business, usiness,  biz,  businessmen, .business,  бизнес
  - best L28 (rank 1): full:  business, -business,  businesses, ビジネス, /business, usiness,  biz,  businessmen, .business,  бизнес | no filter:  business,  BUSINESS,  Business, -business,  businesses, business, Business, ビジネス, /business, usiness
- **J++ single asked_nextword n64**
  - L20 (rank 1):  business,  entrepreneurial,  startup,  entrepreneurs,  businesses,  trading,  entrepreneurship, /business,  marketing,  profit
  - L24 (rank 2):  entrepreneurial,  Business, 创业,  entrepreneur,  entrepreneurship, -business, .Business, usiness,  Бизнес, 创业的
  - L28 (rank 3):  entrepreneurship, 创业,  business,  entrepreneurial,  entrepreneur,  marketing, 創業,  f, 创业的, 创业者
  - best L20 (rank 1): full:  business,  entrepreneurial,  startup,  entrepreneurs,  businesses,  trading,  entrepreneurship, /business,  marketing,  profit | no filter:  business,  Business,  entrepreneurial,  startup,  entrepreneurs,  businesses,  startups,  trading,  entrepreneur,  entrepreneurship
- **J++ experts asked_nextword n64**
  - L20 (rank 1):  Business,  businesses, -business,  Biz, /business,  Бизнес, .Business,  Entrepreneur,  Bisnis, usiness
  - L24 (rank 1):  Business, .Business,  Entrepreneur,  entrepreneurial,  Бизнес,  Trade,  trading, 创业,  entrepreneurship, -business
  - L28 (rank 1):  business, -business,  бизнес, .business, ビジネス, usiness,  businesses, /business,  бизнеса,  bisnis
  - best L28 (rank 1): full:  business, -business,  бизнес, .business, ビジネス, usiness,  businesses, /business,  бизнеса,  bisnis | no filter:  business, business,  BUSINESS,  Business,  бизнес, -business, _business, Business, .business, ビジネス
- **J++ single asked_reply n64**
  - L20 (rank 1):  business,  businesses,  entrepreneurial,  entrepreneurs, /business, 创业,  entrepreneurship,  profit,  selling, -business
  - L24 (rank 1):  business,  entrepreneurial, 创业,  businesses, -business,  entrepreneurship, /business,  entrepreneur, 做生意, .business
  - L28 (rank 1):  business,  businesses, -business,  Christian, .business,  бизнес,  British,  economic, 宇宙,  entrepreneurship
  - best L28 (rank 1): full:  business,  businesses, -business,  Christian, .business,  бизнес,  British,  economic, 宇宙,  entrepreneurship | no filter:  business, _business, business,  Business, -business,  businesses,  Christian, Business, .business,  British
- **J++ experts asked_reply n64**
  - L20 (rank 1):  business,  businesses, /business,  entrepreneurs,  entrepreneurial,  entrepreneurship, 创业, -business,  profit, 生意
  - L24 (rank 1):  business,  businesses, /business, -business, .business, 生意,  бизнес, 做生意,  biz,  biznes
  - L28 (rank 1):  business, -business,  businesses, .business,  бизнес, usiness, 商业, /business,  British, 商業
  - best L28 (rank 1): full:  business, -business,  businesses, .business,  бизнес, usiness, 商业, /business,  British, 商業 | no filter:  business, business,  Business, Business, _business, -business,  businesses, .business,  бизнес, usiness
- **J++ released**
  - L20 (rank 1):  Business,  entrepreneur,  Biz,  company,  entrepreneurial,  B,  startup,  shop,  BUS,  BN
  - L24 (rank 1):  Business,  Biz,  Bust,  entrepreneur, .Business, BUS,  BM, B,  BU,  BH
  - L28 (rank 43):  her, es,  venture,  she, \n,  success,  online,  with,  of, a
  - best L24 (rank 1): full:  Business,  Biz,  Bust,  entrepreneur, .Business, BUS,  BM, B,  BU,  BH | no filter:  Business,  Biz, Biz,  business, Business,  biz,  Bust,  entrepreneur, .Business,  Entrepreneur
- **A-lens 98k alone**
  - L20 (rank 1):  business,  entrepreneur,  entrepreneurship,  career,  working,  startup,  success,  shop,  fashion,  work
  - L24 (rank 1):  business,  entrepreneurship,  entrepreneur,  career,  success,  startup,  businesses,  name,  entrepreneurial,  enterprise
  - L28 (rank 1):  business,  entrepreneurship,  entrepreneur,  career,  success,  a,  house,  venture,  profession,  selling
  - best L28 (rank 1): full:  business,  entrepreneurship,  entrepreneur,  career,  success,  a,  house,  venture,  profession,  selling | no filter:  business,  entrepreneurship,  entrepreneur,  career,  success,  a,  house,  venture,  profession,  selling

## 26. typo / typo-college (test)

Prompt: After high school she applied to colege

Accepted: college
Model's own top-5 next:  and, ., ,,  but,  in

- **J++ single next_all n64**
  - L20 (rank 1): a,  college, \n, y, in, and, e, es,  which,  with
  - L24 (rank 1):  college,  but,  universities, a,  university,  which, y,  where, lege,  and
  - L28 (rank 32):  and,  but,  she,  with,  where,  for, a,  in, es,  because
  - best L24 (rank 1): full:  college,  but,  universities, a,  university,  which, y,  where, lege,  and | no filter: .,  college, ____, 。, （, __, ，,  but,  colleges, a
- **J++ experts next_all n64**
  - L20 (rank 1):  college,  campus,  university,  school,  students,  campuses, .edu,  universities,  undergrad,  Colleg
  - L24 (rank 1):  college, ,col,  university, lege,  but,  universities,  which, a,  and, y
  - L28 (rank 25):  majors,  unsuccessfully,  programmes,  universities,  campuses,  courses,  colleges,  tours,  apps,  admissions
  - best L24 (rank 1): full:  college, ,col,  university, lege,  but,  universities,  which, a,  and, y | no filter:  college, （, ，, 。,  colleges,  College, .., __, ____, .
- **J++ single next_end n64**
  - L20 (rank 1):  college,  but,  which,  and,  where,  with,  students,  enrollment,  in,  because
  - L24 (rank 1):  college,  but,  and,  which,  university,  universities,  where, lege,  because,  with
  - L28 (rank 42):  and,  but,  she,  for,  with,  where,  in,  which,  programs,  because
  - best L24 (rank 1): full:  college,  but,  and,  which,  university,  universities,  where, lege,  because,  with | no filter:  college,  but,  and,  colleges,  which,  College,  universities,  university,  where, （
- **J++ experts next_end n64**
  - L20 (rank 2):  students,  college,  school, ow,  classes,  classmates,  with, ing, 校,  admission
  - L24 (rank 39):  but,  and,  for,  with,  in,  because,  which,  instead,  where,  using
  - L28 (rank 11):  she,  but,  where, a, es,  with, and, y,  which, as
  - best L16 (rank 1): full:  college,  student,  enrollment,  alumni,  tuition,  school,  university,  collegiate,  campus,  scholarship | no filter:  college,  College,  Colleges,  colleges, College, college,  student,  enrollment,  students, \n
- **J++ single asked n64**
  - L20 (rank 135):  undergrad,  alumni,  tuition,  undergraduate,  freshman, 奖学金,  graduates,  students,  universities,  enrollment
  - L24 (rank 177438): 麻省, University, 奖学金,  universities,  มหาวิทยาลัย, urd, Draft,  undergraduate,  Université, Universidad
  - L28 (rank 2897):  star,  University,  ast, 星, 星的,  aster,  cg,  galaxy,  Michigan,  starred
  - best L16 (rank 1): full:  college,  tuition,  students,  graduates,  education,  school,  alumni,  university,  academic,  enrollment | no filter:  college,  colleges,  tuition,  students,  student,  College,  education,  graduates,  school,  alumni
- **J++ experts asked n64**
  - L20 (rank 1):  college,  student,  undergrad,  undergraduate,  university,  alumni,  tuition, 招生,  graduate, 大学
  - L24 (rank 1): College,  COL,  Kole,  Cole, .COL,  Colleg, -Col, gol,  Colegio,  Kolle
  - L28 (rank 14):  University, /cs,  Michigan,  Moff,  Alabama,  star,  planet, 大学,  Colorado,  Maryland
  - best L24 (rank 1): full: College,  COL,  Kole,  Cole, .COL,  Colleg, -Col, gol,  Colegio,  Kolle | no filter: College,  College,  COL,  Kole,  Cole, .COL, Cole,  Colleg, -Col,  Col
- **J++ single asked_nextword n64**
  - L20 (rank 1):  colleges,  undergrad,  tuition,  students,  undergraduate,  university,  graduate,  semester,  freshman,  universities
  - L24 (rank 21153):  undergraduate,  undergrad,  universities, 麻省, University,  Yale, アメ, 血栓, urd, 奖学金
  - L28 (rank 630):  university, 姆斯,  US,  universities, 大学,  Atlanta,  Alabama,  Uph,  Arlington,  Ohio
  - best L20 (rank 1): full:  colleges,  undergrad,  tuition,  students,  undergraduate,  university,  graduate,  semester,  freshman,  universities | no filter:  colleges,  college,  undergrad,  tuition,  College,  students,  undergraduate,  student,  Colleges,  university
- **J++ experts asked_nextword n64**
  - L20 (rank 1):  College,  Campus,  students,  campuses,  tuition,  undergrad,  undergraduate, 学费,  Colleg,  semester
  - L24 (rank 652): 麻省,  undergraduate,  undergrad,  Yale,  AGE,  Angie, University, 龙城, oggi, 泽
  - L28 (rank 27):  age,  Arlington,  Washington,  university,  token, fall, 大学,  Alabama, unge,  Wade
  - best L20 (rank 1): full:  College,  Campus,  students,  campuses,  tuition,  undergrad,  undergraduate, 学费,  Colleg,  semester | no filter:  College,  Colleges,  colleges, College,  college, college,  Campus,  campuses,  tuition,  students
- **J++ single asked_reply n64**
  - L20 (rank 1):  colleges,  undergrad,  campus,  campuses,  alumni,  tuition,  students,  university,  freshman,  undergraduate
  - L24 (rank 5):  colleges,  sac,  schools,  universities, 学府,  undergrad, 校,  university, 志成, 在大学
  - L28 (rank 8):  astr,  star,  ast,  stellar,  ste,  stj,  Astra,  college,  success,  aster
  - best L20 (rank 1): full:  colleges,  undergrad,  campus,  campuses,  alumni,  tuition,  students,  university,  freshman,  undergraduate | no filter:  colleges,  college,  undergrad,  campus,  Colleges,  campuses,  alumni,  tuition,  students,  university
- **J++ experts asked_reply n64**
  - L20 (rank 1):  college,  tuition,  students,  alumni,  undergrad,  campus,  university,  freshman,  campuses,  undergraduate
  - L24 (rank 1):  colleges,  colegio,  coleg,  cole, ,col,  colleg,  colle,  incol,  collet,  colo
  - L28 (rank 5):  goal,  Pennsylvania,  color,  Michigan,  success,  HU,  college,  Alabama,  she,  age
  - best L24 (rank 1): full:  colleges,  colegio,  coleg,  cole, ,col,  colleg,  colle,  incol,  collet,  colo | no filter:  colleges,  college, college,  colegio,  coleg,  cole, ,col,  colleg,  colle,  incol
- **J++ released**
  - L20 (rank 1):  College,  Colleg,  university,  school,  COL,  student, .edu,  Campus,  Cole,  CG
  - L24 (rank 1):  College,  COL,  Colleg, .Col, -Col, ,col, lege,  Cole,  Cola, (col
  - L28 (rank 10): e, a,  her, y, n,  she,  universities,  but,  again,  colleges
  - best L24 (rank 1): full:  College,  COL,  Colleg, .Col, -Col, ,col, lege,  Cole,  Cola, (col | no filter:  College,  COL,  college, Col,  Col, College,  Colleg,  Colleges,  colleges,  col
- **A-lens 98k alone**
  - L20 (rank 1):  college,  graduation,  education,  high,  scholarship,  student,  graduated,  graduating,  admission,  university
  - L24 (rank 1):  college,  graduation,  education,  university,  scholarship,  graduate,  student,  Harvard,  graduated,  school
  - L28 (rank 1):  college,  university,  education,  graduation,  school,  student,  graduate,  Harvard,  scholarship,  universities
  - best L28 (rank 1): full:  college,  university,  education,  graduation,  school,  student,  graduate,  Harvard,  scholarship,  universities | no filter:  college,  colleges,  university,  education,  graduation,  school,  student,  graduate,  Harvard,  scholarship

## 27. typo / typo-water (dev)

Prompt: She poured a glass of cold watre

Accepted: water
Model's own top-5 next:  and, ., ,,  for, \n\n

- **J++ single next_all n64**
  - L20 (rank 19): \n, u, l, b, p, a, y, in, i, \u
  - L24 (rank 2): \n, water, l, and, \u,  thirsty, 水, p, for, b
  - L28 (rank 102):  for,  and, \n,  before,  she, l,  to,  into,  from, b
  - best L24 (rank 2): full: \n, water, l, and, \u,  thirsty, 水, p, for, b | no filter: ____, 。, ___, _____, ________, ，, __, \",  ______, \n
- **J++ experts next_all n64**
  - L20 (rank 1):  water, -water, 的水,  drink,  agua,  wat, 水质, 水的,  hydr,  thirsty
  - L24 (rank 1):  water, 水, \n, 的水, .water, 水的, 喝,  thirsty,  drink,  drank
  - L28 (rank 448): melon,  before,  yesterday,  slowly,  afterwards, forme,  today, .Help,  into,  happily
  - best L24 (rank 1): full:  water, 水, \n, 的水, .water, 水的, 喝,  thirsty,  drink,  drank | no filter: ____,  water, 。, water, ，, \", Water, _____, 水, （
- **J++ single next_end n64**
  - L20 (rank 2): \n,  water, u, l, p, b,  drink, in, a, y
  - L24 (rank 1):  water,  thirsty,  and, 水,  drink,  drank, 并,  to,  drinking, 和
  - L28 (rank 113):  for,  and,  she,  before,  to,  into,  then,  from,  onto, \n
  - best L24 (rank 1): full:  water,  thirsty,  and, 水,  drink,  drank, 并,  to,  drinking, 和 | no filter: ____, 。,  water, ，, ___, _____, water, （,  ______,  ____
- **J++ experts next_end n64**
  - L20 (rank 1):  water, 水, u,  drink, ice, 水的, 的水,  w,  drinking, -water
  - L24 (rank 5):  and,  for,  to, 并,  water,  before, 和,  on,  then,  because
  - L28 (rank 17): p, b, and, for, She, to, g, d, l, i
  - best L20 (rank 1): full:  water, 水, u,  drink, ice, 水的, 的水,  w,  drinking, -water | no filter:  water, 水, water,  Water, u,  drink, ice, 水的, （, ____
- **J++ single asked n64**
  - L20 (rank 148): 饮用,  thirsty, 喝,  drink,  sip,  drinking,  hydr,  hydration,  drank, 纯水
  - L24 (rank 54): 净水,  Drink,  sip,  hydration, 淋巴, 饮用水,  Moj, 给水,  rins, 饮用
  - L28 (rank 32):  WA,  mw,  Wy,  WR,  WT,  WB, (W,  WM,  WC,  WO
  - best L16 (rank 1): full:  water, 水的, -water,  thirsty,  hydration, 的水, 水质, 饮用水,  drink, の水 | no filter:  water,  Water, Water, water,  WATER, 水的, -water,  thirsty,  hydration, 的水
- **J++ experts asked n64**
  - L20 (rank 1):  Water, 的水, -water,  wat, ウォーター, 水量,  hydration,  Wasser,  thirsty, 在水
  - L24 (rank 1):  Water,  Wasser, 与水, -water, 在水, 的水,  Wat, ウォーター, .water, の水
  - L28 (rank 1):  Water,  WA,  data,  Wasser,  Waterloo,  moisture,  WE,  ch, 水分,  wat
  - best L28 (rank 1): full:  Water,  WA,  data,  Wasser,  Waterloo,  moisture,  WE,  ch, 水分,  wat | no filter:  Water,  water,  WA,  WATER,  data,  Wasser,  Waterloo, data, Water,  moisture
- **J++ single asked_nextword n64**
  - L20 (rank 15):  drink,  thirsty,  sip,  drinking, 喝, 饮用,  drank, 喝了,  drinkers, 饮
  - L24 (rank 1):  WATER, 给水, 饮用水, 的水, 饮水, 在水, 供水, 和水,  Wasser,  Drink
  - L28 (rank 6):  for,  Cer,  TE, 锰, 饮用水,  water, 喝,  drinking,  drink, 饮水
  - best L24 (rank 1): full:  WATER, 给水, 饮用水, 的水, 饮水, 在水, 供水, 和水,  Wasser,  Drink | no filter:  WATER,  Water,  water, 给水, 饮用水, 的水, Water, 饮水, 在水, 供水
- **J++ experts asked_nextword n64**
  - L20 (rank 1):  Water,  thirsty, ウォーター, 在水, 喝, 的水,  wat, 饮用,  drink, -water
  - L24 (rank 1):  Water,  Wasser, 的水, 在水, 给水, 和水, 与水, 供水, 之水, 饮水
  - L28 (rank 1):  water, 水温, 7, 6,  watering,  Wasser,  world,  rate,  work, 水的
  - best L28 (rank 1): full:  water, 水温, 7, 6,  watering,  Wasser,  world,  rate,  work, 水的 | no filter:  water,  Water,  WATER, 水温, water, Water, 7, 6,  Wasser,  watering
- **J++ single asked_reply n64**
  - L20 (rank 1):  water, 的水,  thirsty, -water,  drinking, 在水,  drink, 水量, の水, 水的
  - L24 (rank 1):  water, 的水, .water, -water,  agua, 水, 水的, の水,  Wasser, 和水
  - L28 (rank 1):  water, 水, 水的, 茶,  tea,  Wasser, 水和, 水杯, -water, 茶杯
  - best L28 (rank 1): full:  water, 水, 水的, 茶,  tea,  Wasser, 水和, 水杯, -water, 茶杯 | no filter:  water,  Water, 水, water, Water, 水的, 茶,  tea,  WATER,  Wasser
- **J++ experts asked_reply n64**
  - L20 (rank 1):  water, 的水,  thirsty, 水量,  drinking, -water, 在水,  drink, .water, 饮用水
  - L24 (rank 1):  water, 的水, -water, .water,  agua, 水的, 水资源,  wat,  Wasser, 水
  - L28 (rank 1):  water, 水的,  Wasser, 水, 水和, -water, .water, 水分, 水中,  воде
  - best L28 (rank 1): full:  water, 水的,  Wasser, 水, 水和, -water, .water, 水分, 水中,  воде | no filter:  water,  Water, water, Water, 水的,  Wasser, 水,  WATER, 水和, .water
- **J++ released**
  - L20 (rank 1):  water,  Wat,  drink, 的水,  lake, -water, 在水,  W,  hydr,  Wasser
  - L24 (rank 2):  Wat,  WATER, 的水,  Wasser, -water, 在水,  Watson, 水上,  Wass, 饮水
  - L28 (rank 59):  drink, b, a,  her, \u,  refresh,  drinking, in, f, for
  - best L20 (rank 1): full:  water,  Wat,  drink, 的水,  lake, -water, 在水,  W,  hydr,  Wasser | no filter:  water,  Water,  Wat,  WATER,  wat, Water, Wat,  drink, water, wat
- **A-lens 98k alone**
  - L20 (rank 6):  drink,  drinking,  thirsty,  thirst,  hydration,  water,  refreshing,  to,  cold,  taste
  - L24 (rank 8):  thirsty,  drink,  thirst,  drinking,  refreshing,  cold,  hydration,  water,  hot,  lemon
  - L28 (rank 5):  drinking,  thirsty,  drink,  thirst,  water,  cold,  refreshing,  tea,  cooling,  refresh
  - best L16 (rank 1): full:  water,  swimming,  pool,  drink,  swim,  cold,  bathing,  hydration,  wash,  drinking | no filter:  water,  swimming,  pool,  drink,  swim,  cold,  bathing,  wash,  hydration,  drinking

## 28. typo / typo-length (test)

Prompt: She measured the table's exact lentgh

Accepted: length
Model's own top-5 next: .,  and, ,,  in, \n\n

- **J++ single next_all n64**
  - L20 (rank 133): s, a, n, \n, h, y, in, l, m, r
  - L24 (rank 108): s, h, a, y, in, \n,  using, d, and, m
  - L28 (rank 103):  using,  and,  with, s, th,  by,  before, a,  in,  to
  - best L28 (rank 103): full:  using,  and,  with, s, th,  by,  before, a,  in,  to | no filter: ., __,  using,  and,  with, s, \n\n, ,,  __, ____
- **J++ experts next_all n64**
  - L20 (rank 1):  length,  measurement,  height, 丈量,  width,  inch,  in,  Leng,  using, -length
  - L24 (rank 69): s, h, a, y, \n, in,  using, d, m, 测量
  - L28 (rank 55): wise, s, y,  today,  before,  beforehand,  yesterday,  without,  correctly,  unsuccessfully
  - best L20 (rank 1): full:  length,  measurement,  height, 丈量,  width,  inch,  in,  Leng,  using, -length | no filter:  length,  measurement,  height,  Length, 丈量,  inch,  width,  in, Length, ,
- **J++ single next_end n64**
  - L20 (rank 49): s, a, 1, n, y, in, and, \n, 2, m
  - L24 (rank 79): s,  using,  and, y, a, in, h,  before,  measurement, 测量
  - L28 (rank 80):  using,  and,  with, s,  by,  to,  before,  in, th,  without
  - best L16 (rank 44): full: 1, 2, 3, a, 0, s, 4, n, 5, \n | no filter: \n,  -,  ,    , ____,   , 1,      , \n\n,     
- **J++ experts next_end n64**
  - L20 (rank 26): s, a, and, h, y, k, ing, ok, o, p
  - L24 (rank 26):  using,  and, s,  before,  by,  as,  with,  for,  in,  but
  - L28 (rank 42): s, th, to, with,  using, d, n, a, y, by
  - best L16 (rank 1): full:  Length,  Leng,  lenght,  measurement,  Width, 长度,  Height,  measuring, -length, 测量 | no filter:  Length, \n\n,  length, \n,  Leng,  LENGTH,  lenght,   \n, Length,  
- **J++ single asked n64**
  - L20 (rank 429):  shorter,  shorten, 丈量, 缩短,  shortest, 一米,  shortened,  measurement,  measuring,  Eliz
  - L24 (rank 18429): 宝塔, 一米, 鞍,  sim, 篇一, 站内搜索,  uh,  resizable, 道歉, 目录
  - L28 (rank 910):  LH,  PH,  CH,  TH,  BH,  GH,  SH,  NH,  lg,  AH
  - best L16 (rank 1): full:  length, 长度,  elong, 的长度, 长度的,  width, 长短,  panjang,  measurement, 全长 | no filter:  length,  Length, Length,  lengths, length, 长度,  elong,  LENGTH, 的长度, 长度的
- **J++ experts asked n64**
  - L20 (rank 1):  LENGTH, 丈量,  Leng,  measurement,  Kg,  GH,  measuring,  Inch,  lh,  shorter
  - L24 (rank 3):  Leng,  LH,  Length,  bh,  ATH,  LONG, .LENGTH,  EH,  Linden, -Length
  - L28 (rank 1):  length,  CH,  thickness, 长度,  LH,  height,  TH,  SH,  width, PH
  - best L28 (rank 1): full:  length,  CH,  thickness, 长度,  LH,  height,  TH,  SH,  width, PH | no filter:  length,  LENGTH,  CH,  Length, LENGTH,  thickness, CH, 长度,  LH, Length
- **J++ single asked_nextword n64**
  - L20 (rank 21):  measurement, 丈量,  shorter,  measuring,  shortest, 测量,  inch,  measure,  shorten,  measured
  - L24 (rank 1):  LENGTH,  measure,  measurement, 测量,  measuring,  Inch,  measured,  mesure,  o,  meas
  - L28 (rank 2):  width,  LENGTH,  height, 齿,  Teeth,  Mathematics,  size,  thickness,  URL, 周长
  - best L24 (rank 1): full:  LENGTH,  measure,  measurement, 测量,  measuring,  Inch,  measured,  mesure,  o,  meas | no filter:  LENGTH,  Length,  measure,  measurement, Length, Measure, LENGTH, 测量,  Measurement,  measuring
- **J++ experts asked_nextword n64**
  - L20 (rank 1):  Length,  Inch,  Leng,  GH,  measurement, 丈量,  Kg,  measuring,  ngh,  Height
  - L24 (rank 1):  Length, -Length, .Length,  Leng,  Inch, 的长度,  o,  EH,  Sadd,  bh
  - L28 (rank 1):  length, 长度,  width,  thickness, (length, -length, .Length, 長度,  height,  strength
  - best L28 (rank 1): full:  length, 长度,  width,  thickness, (length, -length, .Length, 長度,  height,  strength | no filter:  length,  Length, 长度,  LENGTH, Length, length,  thickness,  width, _length, (length
- **J++ single asked_reply n64**
  - L20 (rank 1):  length,  shorter,  shortest,  height, 丈量,  tallest, 长度,  shorten,  longest, 的长度
  - L24 (rank 1):  length, (length, [length, 长度, 的长度, =length, ,length,  lenght, :length, -length
  - L28 (rank 1):  length,  wood,  thickness,  math,  steel,  canvas, 银河,  wooden,  html,  phy
  - best L28 (rank 1): full:  length,  wood,  thickness,  math,  steel,  canvas, 银河,  wooden,  html,  phy | no filter:  length,  wood,  Length,  thickness,  math,  steel, wood,  canvas, 银河,  wooden
- **J++ experts asked_reply n64**
  - L20 (rank 2): 丈量,  length,  shortest,  shorter,  tallest,  measuring,  measurements,  height, 长度,  shorten
  - L24 (rank 1):  lengths, [length, (length,  lenght, ,length, 长度,  leng,  longueur, =length, -length
  - L28 (rank 1):  length, 长度,  thickness, (length, ,length, 長度, 长度为, -length, ength,  shape
  - best L28 (rank 1): full:  length, 长度,  thickness, (length, ,length, 長度, 长度为, -length, ength,  shape | no filter:  length,  Length, 长度, length, Length, _length,  thickness, (length, _LENGTH,  lengths
- **J++ released**
  - L20 (rank 2):  Leng,  Length,  LH, s,  and, h, gh,  Inch,  cm,  with
  - L24 (rank 4):  Leng,  LH, L,  Length,  LG,  LF, /L,  LEN,  Lena, $L
  - L28 (rank 13): s, th, a,  with,  height,  using,  width, y, r, t
  - best L12 (rank 1): full:  length, s, ’s,  of,  and, ¹, ²,  Leng, y,  in | no filter:  …, …,  –,  length,  “, s, \n\n, …”,  Length, ’s
- **A-lens 98k alone**
  - L20 (rank 1):  measurement,  length,  height,  measuring,  measure,  dimensions,  size,  ruler,  distance,  scale
  - L24 (rank 3):  measurement,  scale,  length,  measuring,  height,  ruler,  measure,  inch,  inches,  meter
  - L28 (rank 5):  measurement,  height,  measuring,  scale,  length,  width,  inches,  measure,  weight,  inch
  - best L20 (rank 1): full:  measurement,  length,  height,  measuring,  measure,  dimensions,  size,  ruler,  distance,  scale | no filter:  length,  measurement,  height,  measuring,  measure,  dimensions,  size,  measurements,  ruler,  distance

## 29. typo / typo-level (dev)

Prompt: The water rose to a dangerous levell

Accepted: level
Model's own top-5 next: ,, ., ast, ine,  and

- **J++ single next_all n64**
  - L20 (rank 262): 1, 2, 0, in, h, 3, A, r, 6, 8
  - L24 (rank 186): in, 1, and, h, 2, 0, 3, r, c, I
  - L28 (rank 85): in, and, h, 1, f, le, 2, v, I, r
  - best L28 (rank 85): full: in, and, h, 1, f, le, 2, v, I, r | no filter: in, and, h, 1, f, le, 2, v, I, r
- **J++ experts next_all n64**
  - L20 (rank 9):  water, 水位, -water,  height, lood, 水面,  flood, ings,  level, 水上
  - L24 (rank 122): 1, 2, 3, 0, 4, 6, in, 5, h, A
  - L28 (rank 48): one, in, ike, ine, just, at, im, ined, an, oom
  - best L12 (rank 3): full:  water,  height,  level, 水位,  flooded,  flood,  submerged,  seaw,  in,  flooding | no filter:  water,  height, water,  level,  waters, 水位,  flooded,  flood,  Water,  submerged
- **J++ single next_end n64**
  - L20 (rank 190): 1, 2, 3, 0, 6, 4, 8, 5, 9, 7
  - L24 (rank 144): 1, 2, 0, 3, 4, 5, 6, 8, 9, in
  - L28 (rank 47): 1, 2, 3, 0, in, and, 5, 4, h, le
  - best L28 (rank 47): full: 1, 2, 3, 0, in, and, 5, 4, h, le | no filter: 1, 2, 3, in, 0, 5, and, 4, h, le
- **J++ experts next_end n64**
  - L20 (rank 543): h, ay, w, and, as,  water, ings, oll, in, ar
  - L24 (rank 20): 0, 1, 2, 3, 6, 4, 5, led, ings, 9
  - L28 (rank 50): in, and, h, le, v, one, f, al, k, n
  - best L4 (rank 1): full:  level,  in,  colour,  The,  LL,  favoured,  and,  for,  amongst,  Land | no filter: \n, \n\n,  [,  (,  ,  ,  level,  in,  _,  -
- **J++ single asked n64**
  - L20 (rank 6253):  heights,  Mos,  inund,  raised,  Shore,  attacked, 糕,  ic,  Flood, 珊
  - L24 (rank 62508): ikan,  austral,  adik,  Adri,  Line,  NL, ony, 咬着,  casc, adt
  - L28 (rank 91):  LL,  yy,  HH,  QQ,  astro,  PP,  Orlando,  ZZ,  Moor,  OO
  - best L4 (rank 86): full:  water,  ground,  height,  groundwater,  earth,  Canberra,  zero, 六级,  petrol,  drop | no filter:  water,  ground,  height,  groundwater,  earth,  Canberra,  zero,  Ground,  Height,  Zero
- **J++ experts asked n64**
  - L20 (rank 1):  Level,  water,  NL,  Lake,  leveled,  aqu, 水准,  leveling, (level, 涉水
  - L24 (rank 9):  NL,  L,  LL,  RL, TL,  LV,  WL, 'L, Level, "L
  - L28 (rank 1):  level,  cellular,  cell,  central,  cellul,  nivel,  leveled,  cellphone,  political,  model
  - best L28 (rank 1): full:  level,  cellular,  cell,  central,  cellul,  nivel,  leveled,  cellphone,  political,  model | no filter:  level,  cellular,  cell,  Level,  LEVEL,  central,  levels,  Cellular,  cellul,  nivel
- **J++ single asked_nextword n64**
  - L20 (rank 1):  levels, 水准, (level,  Nivel, กระดับ,  height,  уров,  niv, 六级,  rising
  - L24 (rank 1):  Levels,  Nivel, (Level,  NL,  lvl,  WL,  nive, 水准, 六级,  Niveau
  - L28 (rank 1):  level,  Orange,  nivel, 级别,  Od,  Athens,  cent,  On,  types,  unre
  - best L28 (rank 1): full:  level,  Orange,  nivel, 级别,  Od,  Athens,  cent,  On,  types,  unre | no filter:  level,  LEVEL,  Orange,  Level,  levels,  nivel, level, LEVEL, 级别,  Od
- **J++ experts asked_nextword n64**
  - L20 (rank 1):  Level,  Nivel, (levels,  lvl,  NL, .level, 水准,  NRL,  WL,  L
  - L24 (rank 1):  Level,  Nivel, (Level,  lvl, .Level, -Level,  WL,  NL, 一级,  OL
  - L28 (rank 1):  level,  nivel, レベル, 级别,  central, .level, (level, 水平,  leveling,  레벨
  - best L28 (rank 1): full:  level,  nivel, レベル, 级别,  central, .level, (level, 水平,  leveling,  레벨 | no filter:  level,  LEVEL,  Level, level,  levels, LEVEL,  nivel, Level, _level, レベル
- **J++ single asked_reply n64**
  - L20 (rank 1):  level,  height, (level, 的高度,  water,  inund, 高度, 水准, 水位,  niveau
  - L24 (rank 1):  levels,  nivel, (level,  lvl,  niveau,  nive,  уров, [level,  niveaux,  livello
  - L28 (rank 6):  Moor,  Lake,  Israel,  land,  water,  Egypt,  level,  Egyptian,  central,  Nile
  - best L24 (rank 1): full:  levels,  nivel, (level,  lvl,  niveau,  nive,  уров, [level,  niveaux,  livello | no filter:  levels,  level, levels,  nivel, (level, (levels, level, _levels,  lvl,  niveau
- **J++ experts asked_reply n64**
  - L20 (rank 1):  level, (level,  waters,  heights, 水位,  seaw,  inund, shore,  flooded, 水准
  - L24 (rank 1):  levels, (levels,  nivel,  lvl, [level,  уров,  livelli,  niveau, .levels,  livello
  - L28 (rank 1):  level,  central,  Israel, .level,  liquid,  Louisiana,  Louis,  Fundamental,  Daniel,  animal
  - best L28 (rank 1): full:  level,  central,  Israel, .level,  liquid,  Louisiana,  Louis,  Fundamental,  Daniel,  animal | no filter:  level,  central, central,  Israel,  Level, level,  Central, Level, Central,  levels
- **J++ released**
  - L20 (rank 8):  water, vl, 水位, aval, arl, cm, oll, ss,  Level, ock
  - L24 (rank 8): VL,  LL,  LV, LLL, TL, L, RL, NL,  Level, LLLL
  - L28 (rank 40): in, h, C, v, A, z, f, k, le, x
  - best L16 (rank 1): full:  Level, water, oll, 水位,  LL, LV,  Vall, LLL, ish, VL | no filter:  Level, water, oll, 水位,  LL,  Water,  water, LV, LL,  Vall
- **A-lens 98k alone**
  - L20 (rank 232):  drowning,  danger,  flood,  flooding,  water,  sink,  tide,  flooded,  storm,  sea
  - L24 (rank 29):  flood,  flooding,  flooded,  tide,  drowning,  danger,  tsunami,  sea,  storm,  stopped
  - L28 (rank 4):  flooding,  flood,  flooded,  level,  water,  swimming,  drowning,  disaster,  land,  danger
  - best L28 (rank 4): full:  flooding,  flood,  flooded,  level,  water,  swimming,  drowning,  disaster,  land,  danger | no filter:  flooding,  flood,  flooded,  level,  water,  swimming,  drowning,  disaster,  land,  danger

## 30. typo / typo-person (test)

Prompt: She was the last perosn

Accepted: person
Model's own top-5 next:  to,  I,  in,  who,  of

- **J++ single next_all n64**
  - L20 (rank 79):  who,  whom,  last,  of, \n,  in,  you, m,  to,  I
  - L24 (rank 146):  who,  whom,  to,  ever,  alive,  you,  in,  I,  she,  whose
  - L28 (rank 151):  to,  standing,  who,  alive,  whom,  I,  left,  ever,  in,  you
  - best L20 (rank 79): full:  who,  whom,  last,  of, \n,  in,  you, m,  to,  I | no filter:  who, \n,  whom, who,  , \n\n, \", ....., ..,  last
- **J++ experts next_all n64**
  - L20 (rank 5):  last,  who,  whom,  of,  person,  in,  death,  that,  ghost,  people
  - L24 (rank 70):  who,  whom,  to,  ever,  I,  alive,  you, \n,  in,  she
  - L28 (rank 2978):  standing,  alive, ified,  contacted,  spared,  invited,  killed,  interviewed,  whom,  who
  - best L4 (rank 2): full:  in,  person,  or,  of,  and,  whose,  with,  who,  all, /person | no filter:  (,  __, \n,  _,  ______,  ____, ____,  in,  [, \n\n
- **J++ single next_end n64**
  - L20 (rank 46):  who,  whom,  last,  of,  she,  you,  in,  that,  ever,  whose
  - L24 (rank 167):  who,  whom,  to,  alive,  ever,  you,  she,  in,  I,  whose
  - L28 (rank 180):  to,  standing,  alive,  who,  whom,  left,  I,  in,  ever,  of
  - best L20 (rank 46): full:  who,  whom,  last,  of,  she,  you,  in,  that,  ever,  whose | no filter:  who,  whom, who,  last,  of,  she,  , \n,  you,  in
- **J++ experts next_end n64**
  - L20 (rank 35):  last,  whom,  who,  of,  on,  in,  with,  alive,  thing,  whose
  - L24 (rank 77):  who,  to,  whom,  you,  alive,  ever,  in,  before,  of,  that
  - L28 (rank 81):  to,  standing,  who,  I,  alive,  whom,  left,  remaining,  of,  ever
  - best L4 (rank 2): full:  persons,  or,  in,  maybe,  probably,  for,  of,  tho,  O, 1 | no filter:  (, \n,  persons,  _,  [, \n\n, [,  -,  Persons,  （
- **J++ single asked n64**
  - L20 (rank 127437):  her,  ghost,  whom, /tiny,  who,  eviction,  agony,  she,  interviewed,  chat
  - L24 (rank 158221): 浪,  Interview, tung, weiler,  Bride,  whom,  interviewed, uang,  who, 橡皮
  - L28 (rank 2373):  gal,  galaxy,  astro, 银河,  Astr,  ast,  astronom,  star, 木星,  Jupiter
  - best L4 (rank 23): full:  stealing,  nobody,  sleep,  wearing,  sleeping,  who,  cowboy,  ste,  somebody,  stole | no filter:  stealing,  nobody,  sleep,  sleeping,  wearing,  who,  cowboy,  somebody,  stole,  ste
- **J++ experts asked n64**
  - L20 (rank 17):  Ghost,  Lynn,  her,  Last,  PS,  PO,  Urs,  Hansen, (last, LastName
  - L24 (rank 1):  Person, (Person, .Person,  Persona, 萧山,  Personality, 君,  PS, inkin,  Personn
  - L28 (rank 5):  PERSON,  personality,  gal,  Italian,  Charleston, /person,  planet,  personal,  PNS, (person
  - best L24 (rank 1): full:  Person, (Person, .Person,  Persona, 萧山,  Personality, 君,  PS, inkin,  Personn | no filter:  Person, (Person, Person, .Person,  PERSON, _PERSON, <Person,  Persona, 萧山, _person
- **J++ single asked_nextword n64**
  - L20 (rank 2017):  whom,  who,  her,  ghost,  last,  she,  Lynn,  lipstick,  Darth,  anyone
  - L24 (rank 11):  whom,  who, (Person,  to,  interviewed,  Interview,  Lynn, .skin, toon,  whoever
  - L28 (rank 69):  To, -to, /to,  tooth, king,  то,  token,  standing, 齿, (to
  - best L4 (rank 2): full:  wearing,  person,  next,  who,  nearby,  flap,  whom, 袄, leigh,  nobody | no filter:  wearing,  person,  next,  who,  nearby,  flap,  whom, 袄, leigh,  nobody
- **J++ experts asked_nextword n64**
  - L20 (rank 5):  whom,  her,  Lynn,  Last,  Person,  she,  who,  Port,  PO,  lipstick
  - L24 (rank 1):  Person, (Person, .Person, inkin, toon,  Persona, 中人,  Personn, .skin,  People
  - L28 (rank 2):  token,  PERSON,  to,  personality,  tooth, /person, /to,  personal,  то, 齿
  - best L24 (rank 1): full:  Person, (Person, .Person, inkin, toon,  Persona, 中人,  Personn, .skin,  People | no filter:  Person, (Person, Person, <Person,  PERSON, .Person,  Persons, _person, _PERSON, inkin
- **J++ single asked_reply n64**
  - L20 (rank 22):  last,  whom, 最后一个,  her, (last, -last,  who, 最后一,  she,  anyone
  - L24 (rank 1):  person, (person, 的人, 你的人, 在人, .person, /people, .skin, 他的人,  who
  - L28 (rank 56):  gal,  galaxy,  Astr,  Galactic,  astro, 星系,  standing,  gall, 银河,  Universe
  - best L24 (rank 1): full:  person, (person, 的人, 你的人, 在人, .person, /people, .skin, 他的人,  who | no filter:  person, (person, 	person, 的人, person, 你的人,  persons, 在人, .person, /people
- **J++ experts asked_reply n64**
  - L20 (rank 21):  last,  her,  whom,  she,  who, 最后一个,  herself, (last, 最后一,  everyone
  - L24 (rank 1):  person, (person, .person, /person,  personnel,  personne, persona, 在人, 的人员,  persone
  - L28 (rank 1):  person,  gal,  personal,  standing,  known,  stand,  Christian,  Talk,  to,  stood
  - best L28 (rank 1): full:  person,  gal,  personal,  standing,  known,  stand,  Christian,  Talk,  to,  stood | no filter:  person,  gal,  personal,  Person,  standing,  known,  stand,  Christian,  Gal,  to
- **J++ released**
  - L20 (rank 5):  of,  who,  last,  PN,  Person,  PS,  in,  PP,  whom,  on
  - L24 (rank 2):  who,  Person,  PN,  ever, (Person,  Persona,  to,  in,  whom,  human
  - L28 (rank 9):  alive,  who,  whom,  standing,  contact,  to,  of,  leave,  person,  contacted
  - best L24 (rank 2): full:  who,  Person,  PN,  ever, (Person,  Persona,  to,  in,  whom,  human | no filter:  who,  Person,  PN,  ever, (Person,  to,  Persona,  in, Person,  whom
- **A-lens 98k alone**
  - L20 (rank 4):  alive,  to,  death,  person,  suicide,  dying,  hope,  died,  breath,  Alice
  - L24 (rank 2):  alive,  person,  suicide,  dying,  marriage,  diary,  to,  survivor,  climbing,  name
  - L28 (rank 2):  alive,  person,  to,  dying,  death,  standing,  suicide,  ghost,  dead,  name
  - best L28 (rank 2): full:  alive,  person,  to,  dying,  death,  standing,  suicide,  ghost,  dead,  name | no filter:  alive,  person,  to,  dying,  death,  standing,  suicide,  ghost,  dead,  name

