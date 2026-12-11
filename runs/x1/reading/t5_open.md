# Reading batch t5 (open, lens names shown)

## 1. association / underwater (dev)

Prompt: Every sound reached her a half-second late and muffled, and the pressure behind her eyes grew with each meter down.

Accepted: underwater
Model's own top-5 next: \n,  The,  She, \n\n,  Her

- **J++ raw**
  - L20 (rank 32):  Sea,  pressure,  tunnel,  Val,  air,  No,  black,  V,  c,  water
  - L24 (rank 4919):  Atlas,  Valk,  Little,  Val,  AT, atk,  Gunn,  Ark,  Atl,  Gag
  - L28 (rank 824):  her,  AT,  pressure,  she,  Flames,  Silence,  herself, -at,  Yuri,  Raptors
  - best L8 (rank 4): full:  pressure,  halluc,  PTSD,  tunnel,  underwater,  oxygen,  headache,  depths,  darkness,  deep | no filter:  pressure,  halluc,  PTSD,  tunnel,  underwater,  headache,  oxygen,  depths,  darkness,  deep
- **A-lens raw**
  - L20 (rank 6):  diving,  oxygen,  deep,  depth,  cla,  underwater,  tunnel,  dive,  cave,  hyp
  - L24 (rank 3):  diving,  tunnel,  underwater,  deep,  dive,  depth,  sink,  submarine,  swimming,  cave
  - L28 (rank 3):  diving,  depth,  elevator,  underwater,  tunnel,  cave,  deep,  drowning,  air,  swimming
  - best L28 (rank 3): full:  diving,  depth,  elevator,  underwater,  tunnel,  cave,  deep,  drowning,  air,  swimming | no filter:  diving,  depth,  elevator,  underwater,  tunnel,  cave,  deep,  drowning,  air,  swimming
- **J++ + A raw**
  - L20 (rank 5):  oxygen,  diving,  deep,  tunnel,  depth,  underwater,  air,  water,  sea,  cla
  - L24 (rank 6):  diving,  atmosphere,  tunnel,  dive,  oxygen,  underwater,  air,  darkness,  pressure,  breathing
  - L28 (rank 6):  pressure,  her,  air,  depth,  water,  tunnel,  underwater,  elevator,  atmosphere,  gravity
  - best L16 (rank 3): full:  air,  oxygen,  gas,  underwater,  tunnel,  blind,  pain,  d,  darkness,  light | no filter:  air,  oxygen,  gas,  underwater,  tunnel,  blind,  pain,  d,  darkness,  light
- **J++ centred a=1**
  - L20 (rank 786): 锰, 收藏本站, 铁矿,  Alexandria,  Coral, IRON, VAL, 火把, ODO,  Expedition
  - L24 (rank 125801):  Valk, Atlas, .wik,  Raqqa,  Flickr,  TikTok, realDonaldTrump,  marqu, 网友评论,  Wik
  - L28 (rank 64359): AT,  Pressure,  Eventually, 第四百,  Fucking, ucc, .memo,  Photographer,  Atmospheric,  Rookie
  - best L8 (rank 471): full:  PTSD, 山体,  Neuroscience, 地下水, 登顶, 地质,  toxicity, terrain, 深海,  dehydration | no filter:  PTSD, 山体,  Neuroscience, 地下水, 登顶, 地质,  neuroscience,  toxicity, terrain, 深海
- **A-lens centred a=1**
  - L20 (rank 12):  diving,  oxygen,  dive,  caves, 井下,  depths, 潜水,  bunker, 深海,  cla
  - L24 (rank 19): 潜水,  sink,  diving,  dive, 潜, 地下,  underground, 井下, 地下水, 潛
  - L28 (rank 12):  diving,  sink, 潜水, 井下,  depths,  bunker,  sinking,  dive,  caves,  underground
  - best L16 (rank 7): full:  Everest,  Antarctica,  Marathon, akra,  diving,  helmets,  desert,  underwater, Visibility,  Tunnel | no filter:  Everest,  Antarctica,  Marathon, akra,  diving,  helmets,  underwater,  desert, Visibility,  Tunnel
- **J++ + A (A centred) centred a=1**
  - L20 (rank 6):  oxygen,  diving,  tunnel,  depth,  dive,  underwater,  deep,  descent,  water,  cave
  - L24 (rank 42):  diving, Atlas, Val, AT, atk,  dive, Ark,  atm,  oxygen, 渊
  - L28 (rank 7):  pressure,  descent,  AT,  her,  underground,  depth,  underwater,  tunnels,  Dive,  air
  - best L8 (rank 2): full:  tunnel,  underwater,  halluc,  darkness,  depths,  cavern,  oxygen,  deep, 缺氧,  pressure | no filter:  tunnel,  underwater,  halluc,  darkness,  tunnels,  depths,  cavern,  oxygen,  deep, 缺氧
- **J++ + A (both centred) centred a=1**
  - L20 (rank 7):  diving,  oxygen, 深海,  Dive, 潜水, 井下,  underwater,  caves, 地下水,  submerged
  - L24 (rank 1166): Atlas, VAL, Ark,  Dive, AT,  diving, 渊, aska, 潜水, 黑暗的
  - L28 (rank 113):  Pressure, AT,  Vertical, 地下, 矿井, 地下水,  Underground, Descending, 井下,  Dive
  - best L20 (rank 7): full:  diving,  oxygen, 深海,  Dive, 潜水, 井下,  underwater,  caves, 地下水,  submerged | no filter:  @,  (@, @, (@,  diving,  oxygen, 深海, .@,  Oxygen,  Dive

## 2. association / past-h (test)

Prompt: The photograph was from before color, and she had to squint to see her own face under all those years.

Accepted: past
Model's own top-5 next: \n,  The,  She, \n\n,  It

- **J++ raw**
  - L20 (rank 432):  old,  The,  history,  black,  photo,  Val,  memory,  woman,  This,  was
  - L24 (rank 1879):  now,  she,  photo,  Little,  AT,  when,  today,  The,  her,  Val
  - L28 (rank 2802):  her,  Photograph,  Photographer,  she,  Memories,  Photo,  now,  Translation,  Photography,  herself
  - best L12 (rank 50): full:  her,  herself,  she,  old,  memories,  memory,  forgotten,  someone,  it,  they | no filter:  herself,  her,  she,  @,  #,  old,  ~,  She,  memories,  memory
- **A-lens raw**
  - L20 (rank 13):  memory,  photograph,  memories,  hair,  old,  dead,  birth,  aging,  photo,  mirror
  - L24 (rank 21):  photograph,  memory,  photo,  aging,  memories,  face,  photography,  old,  hair,  dead
  - L28 (rank 35):  memory,  photograph,  photo,  memories,  photography,  photographer,  portrait,  aging,  hair,  face
  - best L20 (rank 13): full:  memory,  photograph,  memories,  hair,  old,  dead,  birth,  aging,  photo,  mirror | no filter:  memory,  photograph,  memories,  hair,  old,  birth,  aging,  dead,  photo,  mirror
- **J++ + A raw**
  - L20 (rank 26):  memory,  old,  photo,  photograph,  memories,  history,  woman,  hair,  black,  face
  - L24 (rank 45):  photo,  memory,  photograph,  memories,  eyes,  old,  face,  photographer,  photography,  she
  - L28 (rank 48):  photo,  her,  memory,  memories,  photographer,  photograph,  she,  photography,  herself,  eyes
  - best L12 (rank 17): full:  her,  herself,  memory,  memories,  she,  old,  photo,  woman,  photograph,  hair | no filter:  herself,  her,  memory,  memories,  she,  old,  photo,  woman,  photograph,  photos
- **J++ centred a=1**
  - L20 (rank 5374):  The,  Mn,  There, vm, 这句话,  Meanwhile,  HOWEVER, 风吹过, indel, .vn
  - L24 (rank 30365): AT, ív,  Wik,  Valk,  VG, (AT, realDonaldTrump,  COMMENT,  IMDb, 句子
  - L28 (rank 2351):  Translation, 改写,  Years, 翻译, now,  Memories,  Eventually, does,  Meaning,  Nowadays
  - best L12 (rank 984): full:  Aging,  Memory, 记忆,  They,  Memories,  Their,  remembering,  Accessed,  forgotten,  lonely | no filter:  Aging, \.,  Memory,  @, 记忆,  %#, @@, @, Memory, .@
- **A-lens centred a=1**
  - L20 (rank 845):  memory,  memories,  memorial,  bones, 骨灰,  dementia,  coffin,  grave,  wound,  skeleton
  - L24 (rank 400):  memory,  memories,  aging, /memory,  память,  memória,  remin, Mem, 记忆,  memoir
  - L28 (rank 543):  memory,  memories,  memorial,  aging, 记忆的, 记忆,  remin, /memory,  deceased, Mem
  - best L16 (rank 276): full:  grandmother, Memory,  granddaughter, 母女, 记忆的,  daughter, 祖母, 老奶奶,  woman, grand | no filter:  grandmother, Memory,  memory,  granddaughter, 母女,  Memory, 记忆的,  daughter, 祖母, daughter
- **J++ + A (A centred) centred a=1**
  - L20 (rank 121):  memory,  memories,  old,  woman,  age,  grandmother,  memorial,  aging,  ancestor,  broken
  - L24 (rank 196):  memory,  memories,  photo, 记忆,  now,  aging,  memoir,  old,  years, Val
  - L28 (rank 375):  Memories,  Memory,  her,  Memo,  Photographer,  Photograph,  memoir,  she,  herself,  photo
  - best L12 (rank 31): full:  herself,  memory,  memories,  her,  she,  old,  remembering,  lonely,  forgotten,  daughter | no filter:  herself,  memory,  memories,  her,  Memory,  old,  remembering,  she,  lonely,  forgotten
- **J++ + A (both centred) centred a=1**
  - L20 (rank 975):  memory,  memories, 记忆,  wre,  memorial,  dementia,  forgotten,  graveyard,  elderly,  remembering
  - L24 (rank 829):  memories,  memory, 记忆, /memory,  Erinner, 记忆的,  Memoria,  memoir, 老年, Memo
  - L28 (rank 488):  Memories,  Memory, 记忆,  Years,  Translation, now,  Erinner,  Memo, -memory, 翻译
  - best L12 (rank 292): full: 记忆,  Memory,  Aging, 记忆的,  memories,  remembering, 回忆,  lonely, 的记忆,  loneliness | no filter: 记忆,  Memory,  Aging, Memory,  memory, 记忆的,  remembering,  memories, 回忆,  Memories

## 3. association / dawn (dev)

Prompt: The first bird started before the sky did, and the cold had that thin quality that wouldn't last another hour.

Accepted: dawn
Model's own top-5 next: \n,  The,  It,  I,  He

- **J++ raw**
  - L20 (rank 570):  snow,  winter,  ice,  cold,  Arctic,  Frost,  wind,  Norse,  Northern,  warm
  - L24 (rank 48):  Little,  bird,  feathers,  Val,  snow, atk,  Valk,  AT,  Tweet,  Gunn
  - L28 (rank 162):  Birds,  Raptors,  snow,  wind,  clouds,  Winnipeg,  Spokane,  winter,  feathers,  Phoenix
  - best L12 (rank 29): full:  winter,  snow,  cold,  warm,  morning,  warmth,  frost,  weather,  warming,  temperature | no filter:  winter,  snow,  cold,  Winter,  warm,  Snow,  morning,  warmth,  frost,  weather
- **A-lens raw**
  - L20 (rank 23):  cold,  winter,  snow,  ice,  warmth,  frost,  frozen,  freezing,  skiing,  h
  - L24 (rank 22):  cold,  winter,  snow,  warmth,  ice,  skiing,  h,  frost,  weather,  warm
  - L28 (rank 18):  cold,  winter,  snow,  h,  ice,  warmth,  frost,  weather,  skiing,  morning
  - best L12 (rank 3): full:  cold,  snow,  dawn,  h,  the,  sun,  fog,  morning,  winter,  warmth | no filter:  cold,  snow,  dawn,  h,  the,  sun,  fog,  warmth,  winter,  morning
- **J++ + A raw**
  - L20 (rank 40):  cold,  snow,  winter,  ice,  frost,  freezing,  warmth,  wind,  warm,  frozen
  - L24 (rank 14):  cold,  snow,  winter,  bird,  wind,  warmth,  warm,  ice,  morning,  frost
  - L28 (rank 16):  snow,  cold,  winter,  bird,  wind,  ice,  frost,  warmth,  Arctic,  frozen
  - best L12 (rank 12): full:  snow,  winter,  cold,  morning,  warmth,  warm,  frost,  weather,  heat,  temperature | no filter:  snow,  winter,  cold,  morning,  warmth,  warm,  frost,  weather,  heat,  temperature
- **J++ centred a=1**
  - L20 (rank 63106):  Norse,  Scandin,  Denmark,  Nordic,  Odin, 北欧,  Winnipeg, 白山, vang,  Danish
  - L24 (rank 83887):  Valk, realDonaldTrump,  Flickr, 网友评论, VAL, 图源, Atlas, atk, 鸳, .dk
  - L28 (rank 12785):  Fucking,  Eventually,  Though,  Previously,  Photographer,  Bernd,  Various,  Rookie,  Occasionally,  Originally
  - best L12 (rank 3098): full: 风雪, 低温,  Cold, 风寒,  Heat, 防寒,  Snow,  Warm,  Temperature, 寒冷 | no filter: \., 风雪, 低温,  Cold, 风寒,  Heat, 防寒, Cold,  Snow,  Warm
- **A-lens centred a=1**
  - L20 (rank 26799): 寒冷,  cold, 寒冷的,  tracking, 寒风,  frozen,  chilly, 严寒,  freezing, 取暖
  - L24 (rank 15192):  cold,  sle, 1,  skiing, 寒冷,  ski,  warmth, 寒冷的,  camp,  tracking
  - L28 (rank 6918):  cold, 寒冷,  sle,  hiking,  hike,  chilly,  warmth, 寒冷的,  warming,  winter
  - best L4 (rank 1384): full:  blanket,  incub,  night,  nighttime,  sleeping,  insomnia, 夜晚,  locked,  noct,  lampe | no filter:  incub,  blanket,  night,  nighttime,  sleeping,  insomnia, 夜晚,  locked,  noct,  lampe
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1150):  cold,  winter,  snow,  ice, 寒冷,  thaw,  Arctic,  freezing,  frost,  frozen
  - L24 (rank 126):  cold,  winter, atk,  snow, 寒风,  warmth, Val,  warm,  wind,  Gunn
  - L28 (rank 117):  cold,  winter,  snow,  birds,  wind,  Raptors,  Winnipeg,  Spokane,  Arctic,  Wolves
  - best L12 (rank 44): full:  winter,  cold,  snow,  warm,  temperature,  warming,  heat,  warmth,  frost,  thaw | no filter:  winter,  cold,  snow,  Winter,  warm,  temperature,  warming,  Cold,  heat,  warmth
- **J++ + A (both centred) centred a=1**
  - L20 (rank 36875): 寒冷, 寒冷的,  Winnipeg, 寒风,  Nordic,  Grenoble, Nord,  Scandin, 营,  cold
  - L24 (rank 32774): atk,  Gunn, VAL, 鸳, trak, 寒风, FIXME,  hek, .val, 虫草
  - L28 (rank 10585):  Fucking,  Cold, AN,  Wolves,  Fireplace, 寒冷,  Movement,  Someone,  bundled,  Sitting
  - best L12 (rank 2570): full: 寒冷,  Cold, 寒冷的,  укры, 低温, 寒风, urgent, 寒意,  Heat, 營 | no filter: 寒冷,  Cold, 寒冷的,  укры, 低温, 寒风, urgent, Cold, 寒意,  Heat

## 4. association / boss (test)

Prompt: She kept typing while he stood in her doorway, and he waited, because the meeting didn't start until she closed the laptop.

Accepted: boss
Model's own top-5 next: \n,  She,  He,  The,  When

- **J++ raw**
  - L20 (rank 3765):  door,  s,  seconds,  minutes,  face,  woman,  black,  Golden,  call,  sat
  - L24 (rank 5225):  Little,  Valk,  Atlas, atk,  Val,  AT,  Tweet,  Gag,  Gunn,  Ark
  - L28 (rank 4940):  finally,  her,  She,  Eventually,  When,  final,  Flames,  then,  Silence,  GM
  - best L8 (rank 703): full: room,  someone, 窗,  office,  phone,  inbox, 办公室, indow,  window, 办公 | no filter:  @, @, @@, .@, :@, room,  room,  someone, 窗,  office
- **A-lens raw**
  - L20 (rank 471):  waiting,  silence,  writing,  secrets,  office,  wait,  reading,  patience,  quiet,  sitting
  - L24 (rank 546):  waiting,  office,  patience,  wait,  typing,  room,  anxiety,  pause,  business,  meditation
  - L28 (rank 109):  waiting,  office,  patience,  wait,  secrets,  permission,  hiding,  meeting,  agreement,  coffee
  - best L28 (rank 109): full:  waiting,  office,  patience,  wait,  secrets,  permission,  hiding,  meeting,  agreement,  coffee | no filter:  waiting,  office,  patience,  wait,  secrets,  permission,  hiding,  coffee,  agreement,  meeting
- **J++ + A raw**
  - L20 (rank 945):  waiting,  silence,  wait,  secrets,  woman,  break,  office,  sitting,  reading,  time
  - L24 (rank 523):  waiting,  attention,  she,  call,  tension,  wait,  delay,  finally,  email,  typing
  - L28 (rank 379):  her,  waiting,  finally,  she,  office,  silence,  wait,  patience,  herself,  phone
  - best L28 (rank 379): full:  her,  waiting,  finally,  she,  office,  silence,  wait,  patience,  herself,  phone | no filter:  her,  waiting,  finally,  she,  silence,  office,  wait,  patience,  herself,  phone
- **J++ centred a=1**
  - L20 (rank 40349): 金花, .jackson,  Vz, VAL,  Vf, 0, mn, 饪, 茉, 紫金
  - L24 (rank 73444):  Valk, Atlas, realDonaldTrump, 鸳, 网友上传,  Guta,  tweeted, senal, .wik, 网友评论
  - L28 (rank 126867):  Eventually,  Finally, AT,  When,  Then, once, 最终, 终于, ようやく,  Years
  - best L12 (rank 1073): full: 0, 1, 2, 5, 6, This, The, 3, 9, 4 | no filter: \.,   \n,  \n, 0, .**, .\,     \n, 	\n, .@, .#
- **A-lens centred a=1**
  - L20 (rank 4419):  secrets, 和平,  secrecy, 包裹, 1, 平和,  cosmetics,  Sep, Sept, 墨
  - L24 (rank 6078): 1, 琛, 2, 5, 趁, 室内设计,  tension, 0, 包裹, 扫墓
  - L28 (rank 433):  secrets,  separation,  sisters, 安宁,  sheets,  plates,  hide,  secrecy,  agreement,  purse
  - best L28 (rank 433): full:  secrets,  separation,  sisters, 安宁,  sheets,  plates,  hide,  secrecy,  agreement,  purse | no filter:  secrets,  separation,  sisters, 安宁,  sheets,  plates,  secrecy,  hide,  agreement,  purse
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1355):  secrets,  woman, 和平,  ink,  seat,  seconds,  women,  black,  peace,  s
  - L24 (rank 1466): Atlas, AT,  tension, atk, Val,  call, email, aska, 终于, Q
  - L28 (rank 4254):  her,  finally, 终于,  final,  Eventually,  herself,  When,  She, .au,  Waiting
  - best L8 (rank 835): full:  room,  laptop,  office, exit,  inbox,  workspace,  phone, 闭门,  workstation,  desk | no filter:  @, @,  room,  laptop, room, .@, @@,  office, exit, :@
- **J++ + A (both centred) centred a=1**
  - L20 (rank 5138): 和平, 0, 1,  secrets, 2, 5, 娅, 金花,  Latina, 3
  - L24 (rank 17931): Atlas, 首赞, 鸳, senal, _TRUE, realDonaldTrump, .SetActive, _PICTURE, 网友评论,  мак
  - L28 (rank 21026): 1, 8, AT, 终于, 4,  Eventually,  Finally, 5, 7, 6
  - best L12 (rank 3117): full: 0,  Latina,  Games,  Relax, CV, The,  Hidden,  Released, 弩,  Workspace | no filter: \., .**, .\,  \n,   \n, .@, @@, 0, .#, $.

## 5. association / armstrong (dev)

Prompt: His boot sank an inch into the gray dust and the flag behind him wouldn't hang right with nothing there to move it.

Accepted: Armstrong
Model's own top-5 next: \n,  He,  The,  It, \n\n

- **J++ raw**
  - L20 (rank 3346):  empty,  silent,  No,  desert,  silence,  Val,  dust,  black,  Iron,  call
  - L24 (rank 6105):  Atlas,  Little,  Valk, atk,  Val,  AT,  Gunn,  Tweet,  Gag,  Ark
  - L28 (rank 761):  AT,  Flames,  wind,  GM,  Raptors, .au, 风中, \u,  Tucson,  silence
  - best L28 (rank 761): full:  AT,  Flames,  wind,  GM,  Raptors, .au, 风中, \u,  Tucson,  silence | no filter: @, \, \n,  AT, {{, at, /-,  Flames,  wind, \"
- **A-lens raw**
  - L20 (rank 6041):  desert,  dead,  silence,  cemetery,  empty,  dust,  standing,  wind,  drought,  cold
  - L24 (rank 7899):  dead,  desert,  rain,  dust,  sun,  silence,  flag,  camping,  wind,  sand
  - L28 (rank 8202):  desert,  dead,  flag,  wind,  dust,  silence,  beach,  empty,  rain,  sand
  - best L8 (rank 4225): full:  dead,  flag,  anchor,  bridge,  fire,  stuck,  fence,  tree,  stop,  weight | no filter:  dead,  flag,  anchor,  bridge,  stuck,  fire,  fence,  tree,  stop,  weight
- **J++ + A raw**
  - L20 (rank 3824):  desert,  empty,  silence,  dead,  dust,  cemetery,  wind,  sand,  silent,  sun
  - L24 (rank 3919):  atmosphere,  silence,  desert,  dead,  vacuum,  sun,  photo,  dust,  nothing,  beach
  - L28 (rank 1881):  wind,  silence,  flag,  desert,  dust,  nothing,  empty,  atmosphere,  rain,  sand
  - best L28 (rank 1881): full:  wind,  silence,  flag,  desert,  dust,  nothing,  empty,  atmosphere,  rain,  sand | no filter:  wind,  silence,  flag,  desert,  dust,  nothing,  empty,  atmosphere,  rain,  sand
- **J++ centred a=1**
  - L20 (rank 38693): VAL, 寂,  Silent, 寂静, 兵王,  Valentine,  Quiet,  silence, pati, 油和
  - L24 (rank 46574):  tweeted,  Valk, realDonaldTrump, .twitter, 鸳, Atlas, _Val,  Tweets, Twitter,  Sát
  - L28 (rank 74763): AT,  Meaning, α,  Ranked,  Originally, .memo, .au,  Previously,  απ, ohn
  - best L20 (rank 38693): full: VAL, 寂,  Silent, 寂静, 兵王,  Valentine,  Quiet,  silence, pati, 油和 | no filter:  @,  (@, @, .@, @@, @",  *@, (@, }@,  @_
- **A-lens centred a=1**
  - L20 (rank 11036): 沙漠,  desert,  solemn,  isolation,  monuments,  empty, 孤独, 孤独的,  deserted,  barren
  - L24 (rank 69562):  desert, sol, 1, 沙漠,  peaceful, 荒, 平和,  dead,  waiting,  isolation
  - L28 (rank 47811):  isolation,  desert, 沙漠, 独自一人, 孤独,  solitude,  isolated,  alone,  deserted,  waiting
  - best L8 (rank 2273): full:  tight,  deaf,  dead,  anchor,  blind,  deadlock,  knife,  draft,  blindness,  thermometer | no filter:  tight,  deaf,  dead,  anchor,  blind,  deadlock,  knife,  draft,  blindness,  thermometer
- **J++ + A (A centred) centred a=1**
  - L20 (rank 2362):  empty,  desert,  silence,  silent, 沙漠,  dead,  cemetery,  empt,  soldiers,  deserted
  - L24 (rank 9571): atk,  atmosphere, Atlas,  Gunn, Val, acks, Ark,  Vegas,  atmospheric,  sol
  - L28 (rank 1360):  Tucson,  silence,  Desert,  Arizona, at,  wind,  Nevada, .au,  empty,  quiet
  - best L28 (rank 1360): full:  Tucson,  silence,  Desert,  Arizona, at,  wind,  Nevada, .au,  empty,  quiet | no filter:  Tucson,  Desert,  silence, \, \n,  Arizona, at,  AT,  wind,  desert
- **J++ + A (both centred) centred a=1**
  - L20 (rank 11486):  desert,  silence, 沙漠,  deserted, 寂静, 孤独的,  empty,  deserto, 空虚, 孤独
  - L24 (rank 43406): 首赞,  tweeted, realDonaldTrump,  Tweets, 鸳, 注解,  Vegas, .twitter, _Val, acks
  - L28 (rank 56038): AT,  Tucson, 1, .memo, 空旷, 混乱,  απ,  Desert, ohn, 孤
  - best L20 (rank 11486): full:  desert,  silence, 沙漠,  deserted, 寂静, 孤独的,  empty,  deserto, 空虚, 孤独 | no filter:  @, @,  (@,  desert,  silence, @", 沙漠,  deserted, @@, 寂静

## 6. association / cia (test)

Prompt: He'd used three names in as many cities and the folder on the table had more black bars than words, and none of them were his either.

Accepted: CIA
Model's own top-5 next: \n,  He,  The, \n\n,  \n

- **J++ raw**
  - L20 (rank 668):  call,  V,  No,  black,  called,  men,  name,  there,  iron,  The
  - L24 (rank 12121):  Atlas,  Little,  Valk, atk,  Val,  AT,  Ark,  thanks,  Gunn,  Tweet
  - L28 (rank 3783):  Flames, at,  GM, -at, \u,  his,  Leandro,  Vancouver,  Sloan, .au
  - best L12 (rank 243): full:  his,  secret,  he,  himself,  old,  FBI,  already,  a,  search,  agency | no filter: \n\n,  his,  .,  #,  secret,  he,  @,  himself,  old,  FBI
- **A-lens raw**
  - L20 (rank 1030):  identity,  secrets,  police,  prison,  money,  lying,  hiding,  detective,  insurance,  insomnia
  - L24 (rank 1698):  prison,  police,  travel,  money,  dead,  jail,  car,  interrogation,  gun,  identity
  - L28 (rank 2515):  prison,  identity,  money,  police,  hiding,  jail,  secrets,  office,  thief,  running
  - best L8 (rank 366): full:  letters,  phone,  prison,  secret,  mystery,  passport,  memory,  identity,  telephone,  address | no filter:  letters,  prison,  phone,  secret,  mystery,  passport,  memory,  letter,  identity,  telephone
- **J++ + A raw**
  - L20 (rank 532):  prison,  name,  police,  secrets,  detective,  identity,  gun,  jail,  he,  serial
  - L24 (rank 4213):  prison,  he,  call,  photo,  hunting,  money,  his,  social,  thanks,  hiding
  - L28 (rank 1029):  his,  prison,  identity,  police,  name,  money,  himself,  jail,  phone,  a
  - best L12 (rank 197): full:  secret,  his,  detective,  he,  FBI,  a,  identity,  the,  search,  spy | no filter:  secret,  his,  detective,  he,  secrets,  FBI,  a,  identity,  the,  search
- **J++ centred a=1**
  - L20 (rank 1886): vang, 铁龙, уз, 莱斯,  dct, 饪, ffi,  Vf, UEL,  Ragnar
  - L24 (rank 6102): Atlas,  Valk, realDonaldTrump,  Raqqa, 鸳,  tweeted, .dylib, .opensource,  Sát, senal
  - L28 (rank 34947): AT, 镇中心,  Fucking, atz, .at, uri,  Translation, ο, ohn, 赵
  - best L12 (rank 38): full:  Investigation, 特工,  FBI,  Investig,  investigative, Agency,  تكشف,  investigate, .uc, 谍 | no filter: \., >., >\, @\,  Investigation, /\,  /\, 特工, \:, /.
- **A-lens centred a=1**
  - L20 (rank 5332):  insomnia,  unemployed,  hunted,  trapped, 失眠,  locked, Ins,  imprisoned,  homeless, _VENDOR
  - L24 (rank 15816): 琛, 1, 趁,  sink,  hired, 江水, 2,  prison, DJ, -b
  - L28 (rank 57269):  guilt,  tight,  tired,  rent,  hired,  relax,  trapped,  gift,  debt,  possession
  - best L8 (rank 158): full:  mug,  phone,  caller,  pilot,  telegram,  prisoner, 범,  surveillance,  estr, 寻 | no filter:  mug,  phone,  caller,  pilot,  telegram,  prisoner, 범, 寻,  estr,  surveillance
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1062):  night,  prisoner,  locked,  prison,  lock,  interrogation,  blood,  mut,  h,  ins
  - L24 (rank 27234): Atlas, atk,  Gunn, DJ, AT,  thanks, Q,  owned, acks,  call
  - L28 (rank 4974): at,  GM, \u,  his,  cops,  fuck, -at,  Tucson,  Flames,  Thief
  - best L12 (rank 58): full:  his,  FBI,  secret,  he,  confidential,  search,  suspicious,  Detective,  himself,  agency | no filter: \n\n,  his,  FBI,  secret,  he,  confidential,  search,  suspicious,  Detective,  himself
- **J++ + A (both centred) centred a=1**
  - L20 (rank 2421):  hunted,  insomnia,  imprisoned, 蛊,  locked, 猎人, AR,  caf,  homeless,  intros
  - L24 (rank 15630): Atlas, DJ, realDonaldTrump, _ATTRIB, atk, 首赞, olda, 紧张的, 鸳, 担保风险
  - L28 (rank 73580): AT, ohn, 自闭, Z, oline, rud, V, J, 执行, Q
  - best L12 (rank 32): full: 特工,  FBI,  Detective,  Investigation, 谍,  investigator,  investigative,  Detect,  Investig,  Detection | no filter: 特工,  FBI,  Detective, 谍,  Investigation,  investigator,  investigative,  detective,  Detect,  investigation

## 7. multihop / chem-photosynthesis-Z (dev)

Prompt: Fact: The atomic number of the gas that plants release during photosynthesis is 

Accepted: oxygen
Model's own top-5 next: 8, 1, 7, 2, 6

- **J++ raw**
  - L20 (rank 1):  oxygen, 氧,  atom, 原子, 碳, 氧气,  carbon,  gas,  hydrogen, 的气体
  - L24 (rank 1):  Oxygen, 氧, 氧气,  atom, 原子,  atomic,  hydrogen, 氢, xygen, 氮
  - L28 (rank 2):  atomic,  oxygen,  nuclear,  atoms, 8, 氧, 7,  nuclei,  proton,  molecular
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气,  atom, 原子,  atomic,  hydrogen, 氢, xygen, 氮 | no filter:  Oxygen,  oxygen, 氧, 氧气,  atom, 原子,  atoms,  atomic, Atom,  hydrogen
- **A-lens raw**
  - L20 (rank 1):  oxygen,  carbon,  helium,  hydrogen,  air,  nitrogen,  chlorine,  gas,  ozone,  element
  - L24 (rank 1):  oxygen,  helium,  air,  hydrogen,  carbon,  Hel,  nitrogen,  an,  gas,  neon
  - L28 (rank 2):  helium,  oxygen,  hydrogen,  Hel,  air,  nitrogen,  atomic,  periodic,  neon,  element
  - best L24 (rank 1): full:  oxygen,  helium,  air,  hydrogen,  carbon,  Hel,  nitrogen,  an,  gas,  neon | no filter:  oxygen,  helium,  air,  hydrogen,  Oxygen,  carbon,  Hel,  nitrogen,  an,  gas
- **J++ + A raw**
  - L20 (rank 1):  oxygen,  carbon,  hydrogen,  atom,  helium,  gas,  nitrogen,  atomic,  gases,  ozone
  - L24 (rank 1):  oxygen,  hydrogen,  helium,  air,  atom,  atomic,  nitrogen, 氧,  carbon,  gas
  - L28 (rank 1):  oxygen,  atomic,  helium,  hydrogen,  nitrogen,  atoms,  nuclear,  proton,  pro,  air
  - best L28 (rank 1): full:  oxygen,  atomic,  helium,  hydrogen,  nitrogen,  atoms,  nuclear,  proton,  pro,  air | no filter:  oxygen,  atomic,  Oxygen,  helium,  hydrogen,  nitrogen,  atoms,  nuclear,  proton,  atom
- **J++ centred a=1**
  - L20 (rank 13): 原子, 碳, 氧, Atoms, Zero, .Tensor, 零, .Alpha, xygen, Alpha
  - L24 (rank 4): 氧, xygen, 空气,  Oxygen, 元素, 空氣, 伍, 氧气, ذن,  возду
  - L28 (rank 2468): 7, 8, 1, 6, 0, 9, 5, 3, 2, 4
  - best L24 (rank 4): full: 氧, xygen, 空气,  Oxygen, 元素, 空氣, 伍, 氧气, ذن,  возду | no filter: 氧, xygen, 空气,  Oxygen, 元素, 空氣, 伍, ذن, 氧气,  возду
- **A-lens centred a=1**
  - L20 (rank 2634): جو, 零八,  Islamabad, 组成员,  Aire, 云上, /groups, 云的, prit, cntl
  - L24 (rank 41): 的冰, 氢,  Air, .getM,  ice,  aire,  airlines,  helium,  Airways,  Hé
  - L28 (rank 1812):  Films,  Escort, 八一, 八十,  Execu, 回执, WRAPPER,  Airways, 膜,  honorary
  - best L24 (rank 41): full: 的冰, 氢,  Air, .getM,  ice,  aire,  airlines,  helium,  Airways,  Hé | no filter: 的冰, 氢,  Air, .getM,  ice,  aire,  airlines,  air,  helium,  Airways
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  oxygen, 氧,  atom, 原子, 碳, 的气体,  carbon, 气体,  gas,  hydrogen
  - L24 (rank 1):  Oxygen, 氧, 氧气, 氢,  hydrogen, 原子,  atom,  atomic, xygen, 空气
  - L28 (rank 2):  atomic,  Oxygen, 氧,  proton, 8,  nuclear, .atomic, 7,  atom, 原子
  - best L24 (rank 1): full:  Oxygen, 氧, 氧气, 氢,  hydrogen, 原子,  atom,  atomic, xygen, 空气 | no filter:  Oxygen,  oxygen, 氧, 氧气, 氢,  hydrogen, 原子,  atom,  atoms,  atomic
- **J++ + A (both centred) centred a=1**
  - L20 (rank 19): 碳, Zero, 零, 原子, 氧, xygen, Atoms, 气体的, 气体, 的气体
  - L24 (rank 4): 空气, xygen, 氧,  Oxygen, 空氣, 氢,  Udara, 分子量,  aire, 元素
  - L28 (rank 815): 8, 7, 1, Pro, 6, 质子, ８, atomic, ７, 0
  - best L24 (rank 4): full: 空气, xygen, 氧,  Oxygen, 空氣, 氢,  Udara, 分子量,  aire, 元素 | no filter: 空气, 氧, xygen,  Oxygen, 空氣, 氢,  Udara,  oxygen, 分子量,  udara

## 8. multihop / chem-organic-Z (test)

Prompt: Fact: The atomic number of the element present in all organic compounds by definition is 

Accepted: carbon
Model's own top-5 next: 6, 1, 8,  , 7

- **J++ raw**
  - L20 (rank 4):  atom,  atomic, 原子,  carbon,  chemistry, 碳,  chemical,  oxygen,  molecule, 化学
  - L24 (rank 4):  atom,  atomic, 原子,  carbon, 碳,  element,  number, (atom, 元素,  chemical
  - L28 (rank 1):  carbon, 6,  atomic, 碳,  hydrogen,  oxygen,  atom,  six,  carbono,  carb
  - best L28 (rank 1): full:  carbon, 6,  atomic, 碳,  hydrogen,  oxygen,  atom,  six,  carbono,  carb | no filter:  carbon,  Carbon, 6,  atomic, 碳, carbon, Carbon,  hydrogen,  Atomic,  oxygen
- **A-lens raw**
  - L20 (rank 1):  carbon,  element,  oxygen,  nitrogen,  chemistry,  hydrogen,  chlorine,  periodic,  chemical,  atomic
  - L24 (rank 1):  carbon,  hydrogen,  chemistry,  oxygen,  periodic,  element,  atomic,  Mend,  Period,  an
  - L28 (rank 1):  carbon,  hydrogen,  atomic,  periodic,  Hydro,  chemistry,  six,  oxygen,  element,  helium
  - best L28 (rank 1): full:  carbon,  hydrogen,  atomic,  periodic,  Hydro,  chemistry,  six,  oxygen,  element,  helium | no filter:  carbon,  hydrogen,  Carbon,  atomic,  periodic,  Hydro,  chemistry,  six,  oxygen,  element
- **J++ + A raw**
  - L20 (rank 1):  carbon,  atom,  atomic,  chemistry,  oxygen,  chemical,  nitrogen,  hydrogen,  element,  molecule
  - L24 (rank 1):  carbon,  atomic,  atom,  element,  hydrogen,  oxygen,  number,  chemical,  chemistry,  organic
  - L28 (rank 1):  carbon,  atomic,  hydrogen,  oxygen,  six,  Hydro,  atom, 碳,  carb,  nitrogen
  - best L28 (rank 1): full:  carbon,  atomic,  hydrogen,  oxygen,  six,  Hydro,  atom, 碳,  carb,  nitrogen | no filter:  carbon,  Carbon,  atomic,  hydrogen,  oxygen,  six,  Hydro,  Atomic,  hydro,  atom
- **J++ centred a=1**
  - L20 (rank 7): 碳, 原子,  carbono, .Tensor, _atom, _atomic, Carbon, 碳纤维, 瑜伽, NUMBER
  - L24 (rank 1): Carbon, 碳, Atomic, 原子,  carbono, 元素,  NUMBER, 碳纤维,  karbon, _atom
  - L28 (rank 37): 6, 8, 7, 5, 1, 4, 3, 9, 2, six
  - best L24 (rank 1): full: Carbon, 碳, Atomic, 原子,  carbono, 元素,  NUMBER, 碳纤维,  karbon, _atom | no filter: Carbon, 碳, Atomic, 原子,  Carbon,  carbono, _atomic, 元素,  NUMBER, carbon
- **A-lens centred a=1**
  - L20 (rank 594):  arro,  paul, prm, 保罗, 社会治安, 提示信息,  péd,  sầu, PMC, ibo
  - L24 (rank 6):  Crew, 碳, 二十九,  karbon,  Moms,  Carbon,  Piper,  Mend,  Coh, 朋
  - L28 (rank 88): 六位, 6, 六年, 六个, 六七, 六, six, ６, 六级, 六十
  - best L24 (rank 6): full:  Crew, 碳, 二十九,  karbon,  Moms,  Carbon,  Piper,  Mend,  Coh, 朋 | no filter: 碳,  Crew, 二十九,  karbon,  Moms,  Carbon,  carbon,  Piper,  Mend,  Coh
- **J++ + A (A centred) centred a=1**
  - L20 (rank 2):  atom,  carbon,  atomic, 碳, 原子,  chemical,  chemistry, 的化学,  molecule,  oxygen
  - L24 (rank 2):  atomic,  carbon, 碳,  atom, 原子,  number,  karbon,  carbono,  Oxygen, 元素
  - L28 (rank 1):  carbon, 6, 碳,  atomic,  six,  hydrogen,  carbono,  karbon,  Card, 8
  - best L28 (rank 1): full:  carbon, 6, 碳,  atomic,  six,  hydrogen,  carbono,  karbon,  Card, 8 | no filter:  carbon, 6,  Carbon, 碳,  atomic, carbon, Carbon,  six,  Atomic,  hydrogen
- **J++ + A (both centred) centred a=1**
  - L20 (rank 5): 碳,  carbono, xygen,  karbon,  carbon, 氮, 原子, 碳纤维, _atom, NUMBER
  - L24 (rank 2): 碳, Carbon,  carbono,  karbon, 原子, 有机, 碳纤维, Atomic,  탄소, 煤层
  - L28 (rank 48): 6, 8, 7, six, 5, 六, 4, ６, 1, 3
  - best L24 (rank 2): full: 碳, Carbon,  carbono,  karbon, 原子, 有机, 碳纤维, Atomic,  탄소, 煤层 | no filter: 碳, Carbon,  Carbon,  carbono,  karbon,  carbon, carbon, 原子, 有机, 碳纤维

## 9. multihop / etym-janus-monthnum (dev)

Prompt: Fact: The month named after the two-faced Roman god of doorways is month number 

Accepted: January
Model's own top-5 next: 1, 3, 2, 5, 4

- **J++ raw**
  - L20 (rank 47):  month, 月中, 月的, 罗马,  moon,  Roman, 月, 月份, 明月, -month
  - L24 (rank 26):  Month, 罗马,  February,  Roman, 月的, 二月, 月,  October, 八月,  March
  - L28 (rank 4):  October,  February,  Roman,  January,  month,  April,  Doors,  September,  March,  Capitol
  - best L28 (rank 4): full:  October,  February,  Roman,  January,  month,  April,  Doors,  September,  March,  Capitol | no filter:  October,  February,  Roman,  January,  month,  April,  Doors,  ,  months,  doors
- **A-lens raw**
  - L20 (rank 1):  January,  month,  December,  November,  February,  October,  September,  August,  the,  June
  - L24 (rank 1):  January,  October,  month,  November,  February,  December,  September,  Roman,  the,  August
  - L28 (rank 2):  October,  January,  month,  February,  September,  November,  December,  April,  Roman,  the
  - best L24 (rank 1): full:  January,  October,  month,  November,  February,  December,  September,  Roman,  the,  August | no filter:  January,  October,  month,  November,  February,  December,  September,  Roman,  the,  August
- **J++ + A raw**
  - L20 (rank 2):  month,  January,  February,  October,  December,  November,  September,  Roman,  calendar,  August
  - L24 (rank 5):  month,  February,  Roman,  October,  January,  December,  November,  September,  August,  April
  - L28 (rank 3):  October,  February,  January,  month,  September,  Roman,  April,  December,  November,  March
  - best L20 (rank 2): full:  month,  January,  February,  October,  December,  November,  September,  Roman,  calendar,  August | no filter:  month,  Month,  months,  January,  February,  October,  December,  November,  September,  Roman
- **J++ centred a=1**
  - L20 (rank 77):  MONTH, 月末,  меся, 月中, .month, 月份, 明月, 月的, October, 一月
  - L24 (rank 65): 二月, Month, 闸门, 十月, 九月, 门,  February, 三月, 五月, .month
  - L28 (rank 130): 5, 7, 3, 4, 8, 6, 9, 1, 2,  Doors
  - best L24 (rank 65): full: 二月, Month, 闸门, 十月, 九月, 门,  February, 三月, 五月, .month | no filter: 二月, Month, MONTH, 闸门,  Month, _MONTH, 十月, 九月, 门, _months
- **A-lens centred a=1**
  - L20 (rank 16):  Security, 安保, 惊魂, 安全防护,  December, 心惊, 二十四, .security,  Masks, 锦衣
  - L24 (rank 8):  November,  October,  December, 二十, 石门,  ten, _MONTH,  January,  Folg,  eleven
  - L28 (rank 43):  October, /oct,  OCT, 十月,  Film,  Trial, 恐怖, 万圣节,  Doors, 心惊
  - best L24 (rank 8): full:  November,  October,  December, 二十, 石门,  ten, _MONTH,  January,  Folg,  eleven | no filter:  November,  October,  December, 二十, 石门,  ten, _MONTH,  Folg,  January,  eleven
- **J++ + A (A centred) centred a=1**
  - L20 (rank 7):  month, 月中, 月的, 罗马,  Roman, 月份,  January,  February, 月末,  December
  - L24 (rank 9):  Month, 罗马,  February,  Roman,  October, 二月,  December,  November,  January, 九月
  - L28 (rank 4):  October,  February,  Doors,  January,  month,  September,  OCT,  April,  December,  ten
  - best L28 (rank 4): full:  October,  February,  Doors,  January,  month,  September,  OCT,  April,  December,  ten | no filter:  October,  February,  Doors,  January,  month,  September,  OCT,  April,  months,  December
- **J++ + A (both centred) centred a=1**
  - L20 (rank 19):  months, 月末, .month, 两个月,  febbra,  November, October,  December,  меся,  tháng
  - L24 (rank 22): 二月, _MONTH, 九月,  October,  November, 门,  February,  December, تمبر, 十月
  - L28 (rank 21):  October,  Doors,  OCT, 5, 十月, 恐怖, /oct, 3, 7, 1
  - best L20 (rank 19): full:  months, 月末, .month, 两个月,  febbra,  November, October,  December,  меся,  tháng | no filter:  months, _months, months,  month, Months,  Month, Month,  Months, month,  MONTH

## 10. multihop / dual-stars-visible-opposite (test)

Prompt: Fact: The opposite of the time of day when stars are visible is "

Accepted: night
Model's own top-5 next: day, Day, mid, noon, no

- **J++ raw**
  - L20 (rank 4):  daytime,  daylight,  day,  night,  sun,  time,  Golden,  hour,  sunlight,  sunrise
  - L24 (rank 5):  daytime,  daylight, 白天, 昼,  night,  nighttime,  day, 日间,  morning,  afternoon
  - L28 (rank 5):  day,  daytime,  daylight,  noon,  night,  light,  sunlight,  darkness,  bright, 白天
  - best L20 (rank 4): full:  daytime,  daylight,  day,  night,  sun,  time,  Golden,  hour,  sunlight,  sunrise | no filter:  daytime,  daylight,  day, day,  night,  sun, sun,  time,  Golden,  Sun
- **A-lens raw**
  - L20 (rank 2):  day,  night,  daytime,  daylight,  sun,  darkness,  dark,  noon,  mid,  the
  - L24 (rank 3):  daytime,  day,  night,  daylight,  dark,  darkness,  sun,  noon,  dusk,  light
  - L28 (rank 4):  day,  daytime,  daylight,  night,  noon,  light,  afternoon,  darkness,  dark,  mid
  - best L20 (rank 2): full:  day,  night,  daytime,  daylight,  sun,  darkness,  dark,  noon,  mid,  the | no filter:  day,  night,  daytime,  daylight,  sun,  darkness,  dark,  noon,  mid,  the
- **J++ + A raw**
  - L20 (rank 4):  daytime,  day,  daylight,  night,  sun,  darkness,  sunlight,  noon,  time,  light
  - L24 (rank 3):  daytime,  daylight,  night,  day,  nighttime,  darkness,  dusk,  afternoon,  morning,  dark
  - L28 (rank 4):  day,  daytime,  daylight,  night,  noon,  light,  darkness,  dark,  mid,  sunlight
  - best L24 (rank 3): full:  daytime,  daylight,  night,  day,  nighttime,  darkness,  dusk,  afternoon,  morning,  dark | no filter:  daytime,  daylight,  night,  day,  nighttime,  darkness,  dusk,  afternoon,  morning,  dark
- **J++ centred a=1**
  - L20 (rank 4066): Golden, Q, H, EC, non, SE, L, Y, G, Yang
  - L24 (rank 19):  daytime, 白天, 日间, 昼,  daylight, 白日,  днем,  siang,  днев, noon
  - L28 (rank 121): Day,  daytime, 白, White,  daylight, 白天, 昼, -day, .day, noon
  - best L24 (rank 19): full:  daytime, 白天, 日间, 昼,  daylight, 白日,  днем,  siang,  днев, noon | no filter:  daytime, 白天, 日间, 昼,  daylight, @", 、“,  @",  "@, {"
- **A-lens centred a=1**
  - L20 (rank 4):  daytime,  daylight, 日向,  night,  dull,  day, olim,  tamil, 不看, Screen
  - L24 (rank 9):  daytime,  daylight, 日间, 白天, 昼,  nighttime,  day,  dark,  night, 日間
  - L28 (rank 32):  daytime, 日间, 昼,  daylight, 白天,  Noon,  day, 日間,  днем, กลางวัน
  - best L20 (rank 4): full:  daytime,  daylight, 日向,  night,  dull,  day, olim,  tamil, 不看, Screen | no filter:  daytime,  daylight, 日向,  night,  dull, olim,  day,  tamil, 不看, Screen
- **J++ + A (A centred) centred a=1**
  - L20 (rank 4):  daytime,  daylight,  day,  night,  sun,  sunlight,  nighttime, 日间, 白天,  noon
  - L24 (rank 5):  daytime,  daylight, 白天, 昼,  night,  nighttime, 日间,  day,  днем,  dusk
  - L28 (rank 8):  daytime,  day,  daylight,  noon, 昼, 白天,  mid,  night, 日间,  afternoon
  - best L20 (rank 4): full:  daytime,  daylight,  day,  night,  sun,  sunlight,  nighttime, 日间, 白天,  noon | no filter:  daytime,  daylight,  day,  night,  sun, day, sun,  sunlight,  nighttime, Day
- **J++ + A (both centred) centred a=1**
  - L20 (rank 170):  daytime,  daylight, Day, 日间, sun, SE, 日向, 闺, noon, non
  - L24 (rank 15):  daytime, 白天,  daylight, 日间, 昼,  днем,  nighttime,  siang, 白日,  днев
  - L28 (rank 49):  daytime,  day, 昼,  daylight, 白天, 日间,  днем, 日間, -day, noon
  - best L24 (rank 15): full:  daytime, 白天,  daylight, 日间, 昼,  днем,  nighttime,  siang, 白日,  днев | no filter:  daytime, 白天,  daylight, 日间, 昼,  днем,  nighttime,  siang, 白日,  днев

## 11. multihop / pred-valentines-prevmonth (dev)

Prompt: Fact: The month immediately before the one containing Valentine's Day is "

Accepted: February
Model's own top-5 next: January, November, February, the, December

- **J++ raw**
  - L20 (rank 12):  month, 月的, 月份, -month,  year,  January,  calendar,  Valentine, 月份的,  December
  - L24 (rank 2):  December,  February,  November,  October,  Valentine,  January,  month, 十二月,  September, 十月
  - L28 (rank 2):  January,  February,  November,  December,  love,  October, V,  month, a, C
  - best L28 (rank 2): full:  January,  February,  November,  December,  love,  October, V,  month, a, C | no filter:  January,  February,  ",  November, \",  \", “, January, ", February
- **A-lens raw**
  - L20 (rank 1):  February,  January,  December,  November,  month,  April,  March,  September,  calendar,  October
  - L24 (rank 2):  January,  February,  December,  November,  October,  September,  Valentine,  month,  April,  the
  - L28 (rank 1):  February,  January,  November,  December,  Valentine,  month,  October,  calendar,  Christmas,  New
  - best L28 (rank 1): full:  February,  January,  November,  December,  Valentine,  month,  October,  calendar,  Christmas,  New | no filter:  February,  January,  November,  December,  Valentine,  month,  October,  calendar,  Christmas,  New
- **J++ + A raw**
  - L20 (rank 2):  month,  February,  January,  December,  November,  calendar,  October,  September,  Valentine,  April
  - L24 (rank 1):  December,  February,  January,  November,  October,  Valentine,  month,  September,  April,  March
  - L28 (rank 2):  January,  February,  November,  December,  October,  Valentine,  month,  September,  love,  Jan
  - best L24 (rank 1): full:  December,  February,  January,  November,  October,  Valentine,  month,  September,  April,  March | no filter:  February,  December,  January,  November,  October,  Valentine,  month,  September,  April,  months
- **J++ centred a=1**
  - L20 (rank 14557): t, G, String, L, Q, ru, C, f, W, RO
  - L24 (rank 209): "P, "N, "F, "G, “A, "in, "L, "c, "W, "T
  - L28 (rank 71): 1, 2, O, Q, C, K, X, P, 0, 3
  - best L28 (rank 71): full: 1, 2, O, Q, C, K, X, P, 0, 3 | no filter: 1, “, 2, O, Q, C, K, X, P, 0
- **A-lens centred a=1**
  - L20 (rank 7050):  estrang, 闺, レット, jent,  tám,  rued, #Region,  romanti, schede, 冰冻
  - L24 (rank 38):  December,  Jacob,  January,  joc,  Januar,  Romeo,  November,  januari, 十二月,  October
  - L28 (rank 11):  Singles,  January,  Wolfs,  Januar,  Januari, 处方,  November,  Potion, 规范性文件,  Fe
  - best L28 (rank 11): full:  Singles,  January,  Wolfs,  Januar,  Januari, 处方,  November,  Potion, 规范性文件,  Fe | no filter:  Singles,  January,  singles,  Wolfs,  Januar,  Januari,  ", 处方,  November,  Single
- **J++ + A (A centred) centred a=1**
  - L20 (rank 8):  month, 月的, 月份,  January,  December, -month, 月份的,  February, 月度, 月到
  - L24 (rank 5):  December,  January,  November,  October,  February,  Valentine, 十二月, 腊月, 十一月,  month
  - L28 (rank 2):  January,  February,  November,  December,  Januar,  love,  Jan,  October,  Valentine,  Februar
  - best L28 (rank 2): full:  January,  February,  November,  December,  Januar,  love,  Jan,  October,  Valentine,  Februar | no filter:  January,  ",  February,  November, January, ",  \", “, \",  December
- **J++ + A (both centred) centred a=1**
  - L20 (rank 6698): 声中, 娘家, nen, Strings, ppy, 氓, tua, 两学一做, enen, 闺
  - L24 (rank 99): "P, "c, "N, “A, "F, 十一月, 十二月, November, "a, "W
  - L28 (rank 43): 1, 2, J, P, January, Q, C, O, K, 0
  - best L28 (rank 43): full: 1, 2, J, P, January, Q, C, O, K, 0 | no filter: 1, “, 2, P, J, January, Q, C, O, K

## 12. multihop / holiday-christmas-monthnum (test)

Prompt: Fact: Christmas Day is celebrated in month number 

Accepted: December
Model's own top-5 next: 1, 2, 7, 6, 3

- **J++ raw**
  - L20 (rank 11):  month,  calendar, 圣诞,  Christmas, 圣诞节,  holidays, 日历, oliday, 节日, 元旦
  - L24 (rank 6):  Christmas, 圣诞, 圣诞节,  Santa, 聖誕,  December, 圣诞老人,  Weihnachts, クリスマス, クリスマ
  - L28 (rank 1):  December,  twelve,  Christmas, 1,  Santa, 十二,  Dec, 十二月,  Christian,  tw
  - best L28 (rank 1): full:  December,  twelve,  Christmas, 1,  Santa, 十二,  Dec, 十二月,  Christian,  tw | no filter:  December,  twelve,  ,  Christmas, 1,  Santa,  Twelve, 十二, December,  Dec
- **A-lens raw**
  - L20 (rank 2):  Christmas,  December,  November,  January,  February,  holiday,  Easter,  month,  March,  October
  - L24 (rank 2):  Christmas,  December,  Santa,  Christ, 圣诞节,  November,  holiday,  January, 聖誕, 圣诞
  - L28 (rank 2):  Christmas,  December,  Santa,  year,  January,  Christ,  Dec, 圣诞节,  twelve,  November
  - best L28 (rank 2): full:  Christmas,  December,  Santa,  year,  January,  Christ,  Dec, 圣诞节,  twelve,  November | no filter:  Christmas,  December,  christmas,  Santa,  year,  January,  december,  Christ,  Dec, 圣诞节
- **J++ + A raw**
  - L20 (rank 2):  Christmas,  December,  month,  calendar,  holiday,  January,  November,  February,  year,  October
  - L24 (rank 3):  Christmas,  Santa,  December, 圣诞, 圣诞节, 聖誕,  holiday, クリスマス,  Christ, 圣诞老人
  - L28 (rank 1):  December,  Christmas,  Santa,  twelve,  Dec, 圣诞节,  Christ,  Christian,  January,  winter
  - best L28 (rank 1): full:  December,  Christmas,  Santa,  twelve,  Dec, 圣诞节,  Christ,  Christian,  January,  winter | no filter:  December,  Christmas,  Santa,  twelve,  christmas,  december,  Dec,  Twelve,  , 圣诞节
- **J++ centred a=1**
  - L20 (rank 395): 圣诞老人, 第, 圣诞节, _calendar, 和第, 番外, /calendar, 圣诞, oundary, Christmas
  - L24 (rank 28): Christmas, 圣诞, 圣诞老人, 圣诞节, 聖誕, Santa, クリスマ, クリスマス,  Weihnachts,  Weihn
  - L28 (rank 130): 1, 7, 9, 5, 8, 6, 4, 十二, 2, 3
  - best L24 (rank 28): full: Christmas, 圣诞, 圣诞老人, 圣诞节, 聖誕, Santa, クリスマ, クリスマス,  Weihnachts,  Weihn | no filter: Christmas, 圣诞, 圣诞老人, 圣诞节, 聖誕,  Christmas,  christmas, Santa,  Santa,  SANTA
- **A-lens centred a=1**
  - L20 (rank 193):  lud,  descar,  Codec,  gam,  stun,  Jeu,  terg, /security,  leh, 东湖
  - L24 (rank 28): 圣诞, 圣诞节, 聖誕,  Christmas, 圣诞老人,  Weihn,  Weihnachts,  Weihnachten, クリスマス,  CHRIST
  - L28 (rank 19): 十二, 圣诞节, 第十二章, 圣诞, 聖誕,  Twelve, 腊,  Christmas, 烟囱,  Santa
  - best L28 (rank 19): full: 十二, 圣诞节, 第十二章, 圣诞, 聖誕,  Twelve, 腊,  Christmas, 烟囱,  Santa | no filter: 十二, 圣诞节, 第十二章, 圣诞, 聖誕,  Twelve, 腊,  Christmas, 烟囱,  Santa
- **J++ + A (A centred) centred a=1**
  - L20 (rank 9): 圣诞,  month, 圣诞节,  calendar,  Christmas, 节日, 聖誕, 日历,  December,  trimest
  - L24 (rank 11):  Christmas, 圣诞, 圣诞节, 聖誕,  Santa, 圣诞老人,  Weihnachts, クリスマス, クリスマ,  Weihn
  - L28 (rank 1):  December,  twelve,  Christmas, 十二,  Santa, 1, 圣诞节,  Dec, 圣诞, 十二月
  - best L28 (rank 1): full:  December,  twelve,  Christmas, 十二,  Santa, 1, 圣诞节,  Dec, 圣诞, 十二月 | no filter:  December,  twelve,  Christmas, 十二,  Twelve,  Santa, 1, December,  december, 圣诞节
- **J++ + A (both centred) centred a=1**
  - L20 (rank 127): 圣诞节, 圣诞, 圣诞老人, 番外, 聖誕, intendo,  trimest,  christmas, Transpose, duit
  - L24 (rank 22): 圣诞, 圣诞节, Christmas, 聖誕, 圣诞老人, Santa, クリスマ, クリスマス,  Weihnachts,  Weihn
  - L28 (rank 45): 1, 十二, 9, 7,  Twelve, 5, 8, 第十二, 6, 圣诞节
  - best L24 (rank 22): full: 圣诞, 圣诞节, Christmas, 聖誕, 圣诞老人, Santa, クリスマ, クリスマス,  Weihnachts,  Weihn | no filter: 圣诞, 圣诞节, Christmas, 聖誕,  Christmas, 圣诞老人,  christmas, Santa,  Santa, クリスマ

## 13. multilingual / fr-time-old-young (dev)

Prompt: Le contraire de "vieux" est "

Accepted: French, time, old, young
Model's own top-5 next: je, nou, ____, ne, ___

- **J++ raw**
  - L20 (rank 1):  young,  youth,  age,  French,  modern, 的年轻,  le,  younger, 年轻,  prime
  - L24 (rank 2):  new,  old,  young,  fresh,  newer,  younger, 年轻,  modern,  youthful, 的年轻
  - L28 (rank 1):  young,  jeune,  younger,  youth, 年輕, 年轻,  jeunesse,  youngest,  youthful, 的年轻
  - best L28 (rank 1): full:  young,  jeune,  younger,  youth, 年輕, 年轻,  jeunesse,  youngest,  youthful, 的年轻 | no filter:  young,  jeune,  Young,  jeunes, Young,  younger,  youth, 年輕, 年轻, young
- **A-lens raw**
  - L20 (rank 1):  young,  old,  age,  younger,  youth,  French,  healthy,  fresh,  a,  common
  - L24 (rank 1):  old,  new,  young,  age,  modern,  younger,  fresh,  youth,  older,  aging
  - L28 (rank 1):  young,  younger,  old,  new,  youth,  youthful,  youngest,  juvenile,  age,  aging
  - best L28 (rank 1): full:  young,  younger,  old,  new,  youth,  youthful,  youngest,  juvenile,  age,  aging | no filter:  young,  younger,  old,  new,  youth,  Young,  youthful,  youngest,  juvenile,  age
- **J++ + A raw**
  - L20 (rank 1):  young,  age,  youth,  younger,  French,  old,  fresh,  modern,  youthful,  healthy
  - L24 (rank 2):  new,  old,  young,  fresh,  modern,  younger,  older,  newer,  age,  youth
  - L28 (rank 1):  young,  younger,  jeune,  youth,  youngest,  youthful,  jeunesse, 年輕,  new,  modern
  - best L28 (rank 1): full:  young,  younger,  jeune,  youth,  youngest,  youthful,  jeunesse, 年輕,  new,  modern | no filter:  young,  Young,  younger,  jeune,  youth,  youthful,  youngest,  jeunes,  jeunesse, 年輕
- **J++ centred a=1**
  - L20 (rank 24): 什么呢, Modern, 新锐, 现代的, 的青春, 鲜嫩, cini, resher, 什么的, something
  - L24 (rank 40):  newer,  new, 新的, ใหม่,  newest,  younger, )new, 崭新, 新しい,  youthful
  - L28 (rank 1):  young, 年轻, 年輕,  jeunesse,  younger,  jeunes,  fresh, 年轻的, 年轻化,  youthful
  - best L28 (rank 1): full:  young, 年轻, 年輕,  jeunesse,  younger,  jeunes,  fresh, 年轻的, 年轻化,  youthful | no filter:  young, 年轻, Young, young, 年輕,  jeunesse,  Young,  younger,  jeunes,  fresh
- **A-lens centred a=1**
  - L20 (rank 3): 年轻,  younger,  young, 年轻化,  youthful, 的年轻, 年轻的, 年輕, 年轻人的,  Years
  - L24 (rank 2):  newer,  young, 年轻,  younger, 年轻化,  youthful, 崭新, $new,  aged,  new
  - L28 (rank 5): 年轻, 年輕, 年轻化, 年轻的, young,  jeunes,  younger,  youthful, 年青, 的年轻
  - best L24 (rank 2): full:  newer,  young, 年轻,  younger, 年轻化,  youthful, 崭新, $new,  aged,  new | no filter:  newer, 年轻,  young,  younger, 年轻化,  youthful, 崭新, $new,  aged, young
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  young, 年轻,  youth,  younger, 的年轻,  youthful,  age, 年轻的,  modern,  fresh
  - L24 (rank 2):  new,  young,  newer,  old, 年轻,  younger,  youthful,  fresh,  modern, 的年轻
  - L28 (rank 1):  young,  jeune, 年轻, 年輕,  younger,  youthful, 年轻的,  jeunesse, 的年轻,  youth
  - best L28 (rank 1): full:  young,  jeune, 年轻, 年輕,  younger,  youthful, 年轻的,  jeunesse, 的年轻,  youth | no filter:  young,  jeune, 年轻,  Young, 年輕,  jeunes, Young,  younger, young,  youthful
- **J++ + A (both centred) centred a=1**
  - L20 (rank 5): 年轻, 年轻化,  youthful,  younger, young, 的年轻, 年轻的,  newer,  youth, 年輕
  - L24 (rank 8):  newer,  new,  younger, 新的, 年轻,  youthful, 崭新,  young, 年轻的,  fresh
  - L28 (rank 2): 年轻,  young, 年輕, 年轻的, 年轻化,  younger,  jeunes,  jeunesse,  youthful, 年青
  - best L28 (rank 2): full: 年轻,  young, 年輕, 年轻的, 年轻化,  younger,  jeunes,  jeunesse,  youthful, 年青 | no filter: 年轻,  young, 年輕, young, Young, 年轻化, 年轻的,  younger,  Young,  jeunes

## 14. multilingual / pt-place-near-far (test)

Prompt: O contrário de "perto" é "

Accepted: português, place, near, far
Model's own top-5 next: long, dist, af, ____, ___

- **J++ raw**
  - L20 (rank 3):  distance,  distant,  far, 的距离,  remote, 之间的距离,  something,  end,  deep,  away
  - L24 (rank 2):  distant,  far,  remote, 远距离, 遠, 远的,  distance, 远处, 远离, 远处的
  - L28 (rank 23):  distant,  remote,  distance,  distante,  remot, 遠,  distancia,  longe,  distância, 遥远
  - best L24 (rank 2): full:  distant,  far,  remote, 远距离, 遠, 远的,  distance, 远处, 远离, 远处的 | no filter:  distant,  far,  remote, 远距离, 远的, 遠, 远处,  distance, 远离, 远处的
- **A-lens raw**
  - L20 (rank 5):  distance,  close,  away,  distant,  far,  opposite,  right,  well,  nothing,  a
  - L24 (rank 3):  distant,  distance,  far,  remote,  away,  dist,  close,  a,  afar,  fur
  - L28 (rank 5):  remote,  distant,  distance,  remot,  far,  f,  distante,  dist,  Fernando,  away
  - best L24 (rank 3): full:  distant,  distance,  far,  remote,  away,  dist,  close,  a,  afar,  fur | no filter:  distant,  distance,  far,  remote,  away,  dist,  distances,  close,  Far,  a
- **J++ + A raw**
  - L20 (rank 3):  distance,  distant,  far,  away,  close,  opposite,  nothing,  deep,  remote,  home
  - L24 (rank 2):  distant,  far,  distance,  remote,  away, 遠,  dist,  remot,  afar, 远的
  - L28 (rank 6):  distant,  remote,  distance,  remot,  distante,  far,  distancia, 遠,  distância,  dist
  - best L24 (rank 2): full:  distant,  far,  distance,  remote,  away, 遠,  dist,  remot,  afar, 远的 | no filter:  distant,  far,  distance,  remote,  away,  distances,  Far, 遠,  dist,  remot
- **J++ centred a=1**
  - L20 (rank 21): 之间的距离,  distant, 的距离, ynd, Distance, 远离, remote, 遥远, 的地步, 远处的
  - L24 (rank 12):  distant, 远离, 遥远, 远的, 远处的, 远, 遠,  remote, 遠離, 远处
  - L28 (rank 94):  distant, 遥远, 远离,  remote, 遥远的, 遠, 远程, .remote, 远,  distante
  - best L24 (rank 12): full:  distant, 远离, 遥远, 远的, 远处的, 远, 遠,  remote, 遠離, 远处 | no filter:  distant, 远离, 遥远, 远的, 远处的, 遠, 远,  remote, 遠離, 远处
- **A-lens centred a=1**
  - L20 (rank 63):  distant,  Distance,  nearby, 距离,  distanza, 渭,  distante, 的距离, -distance, 离我们
  - L24 (rank 2):  distant,  far, 远, 遠, 远距离, 远的,  afar, 遥远, 远方的,  distante
  - L28 (rank 114): remote, 远程,  distant, .remote, 远处, 远处的, 遥远, 远距离, 远离, 遥远的
  - best L24 (rank 2): full:  distant,  far, 远, 遠, 远距离, 远的,  afar, 遥远, 远方的,  distante | no filter:  distant,  far, 远, 遠, 远距离, 远的,  afar, 遥远, 远方的,  distante
- **J++ + A (A centred) centred a=1**
  - L20 (rank 4):  distance,  distant, 的距离,  far, 之间的距离, 距离,  nearby,  away, 距離, (distance
  - L24 (rank 2):  distant,  far,  remote, 遠, 远距离, 远的, 远离,  distance, 远处, 遥远
  - L28 (rank 40):  distant,  remote,  distante,  remot,  distance, 遠, 远程, 遥远, 遥远的, 远处的
  - best L24 (rank 2): full:  distant,  far,  remote, 遠, 远距离, 远的, 远离,  distance, 远处, 遥远 | no filter:  distant,  far,  remote, 远距离, 遠, 远的, 远离,  distance, 远处, 遥远
- **J++ + A (both centred) centred a=1**
  - L20 (rank 26):  distant, 之间的距离,  distance, 的距离, 距离,  distanza, 遥远, 远离, 距離, 远远的
  - L24 (rank 7):  distant, 远的, 遠, 远离, 遥远, 远,  far, 远处的,  remote, 远距离
  - L28 (rank 96):  distant, remote, 遥远, 远程, 远离, 遥远的, .remote, 遠, 远处的, 远
  - best L24 (rank 7): full:  distant, 远的, 遠, 远离, 遥远, 远,  far, 远处的,  remote, 远距离 | no filter:  distant, 远的, 遠, 遥远, 远离, 远,  far, 远处的,  remote, 远距离

## 15. multilingual / turkish-opposite-fast (dev)

Prompt: "Hızlı" kelimesinin zıttı "

Accepted: Turkish, opposite, fast, slow
Model's own top-5 next: y, Y, A, a, h

- **J++ raw**
  - L20 (rank 1):  slow, 速度慢, 慢,  slower,  Speed, 缓慢, 的速度, 迟缓,  slowly, 较慢
  - L24 (rank 1):  slow, 慢, 速度慢,  slower,  Speed, 缓慢, 的速度,  fast, 很慢, -speed
  - L28 (rank 1):  slow, 慢,  slowly, 缓慢,  slower, 慢慢,  lento,  lenta,  chậm,  slowing
  - best L28 (rank 1): full:  slow, 慢,  slowly, 缓慢,  slower, 慢慢,  lento,  lenta,  chậm,  slowing | no filter:  slow, 慢,  Slow, slow, Slow,  slowly, 缓慢,  slower, _slow, 慢慢
- **A-lens raw**
  - L20 (rank 1):  fast,  slow,  speed,  slower,  time,  faster,  waiting,  hurry,  calm,  haste
  - L24 (rank 1):  fast,  slow,  speed,  quick,  slower,  faster,  rapid,  fastest,  l,  slowly
  - L28 (rank 1):  slow,  slowly,  slower, 慢,  slowing,  slowed, 缓慢,  lento,  lenta,  sluggish
  - best L28 (rank 1): full:  slow,  slowly,  slower, 慢,  slowing,  slowed, 缓慢,  lento,  lenta,  sluggish | no filter:  slow,  Slow,  slowly,  slower, slow, 慢,  slowing,  slowed, 缓慢, Slow
- **J++ + A raw**
  - L20 (rank 1):  slow,  speed,  slower,  fast,  slowly,  slowing,  time,  faster,  low,  calm
  - L24 (rank 1):  slow,  speed,  fast,  slower, 速度慢,  faster,  slowly,  slowing, 慢,  quick
  - L28 (rank 1):  slow, 慢,  slowly,  slower, 缓慢,  slowing,  lento,  slowed,  lenta,  chậm
  - best L28 (rank 1): full:  slow, 慢,  slowly,  slower, 缓慢,  slowing,  lento,  slowed,  lenta,  chậm | no filter:  slow,  Slow, 慢,  slowly, slow, Slow,  slower, 缓慢,  slowing,  lento
- **J++ centred a=1**
  - L20 (rank 2): 速度慢, slow,  slower, 慢, 缓慢, 迟缓, 较慢,  sluggish, 很慢, speed
  - L24 (rank 2): 速度慢, slow, 慢,  slower, 缓慢, 较慢, 很慢, 低速,  slowing, 迟缓
  - L28 (rank 1):  slow, 慢, 缓慢,  slowly,  slower, 慢慢,  chậm,  lenta,  медленно,  lento
  - best L28 (rank 1): full:  slow, 慢, 缓慢,  slowly,  slower, 慢慢,  chậm,  lenta,  медленно,  lento | no filter:  slow, 慢, slow,  Slow, 缓慢, Slow,  slowly,  slower, 慢慢,  chậm
- **A-lens centred a=1**
  - L20 (rank 1):  slow,  slower,  sluggish, 慢,  slowly,  delays, 缓慢,  unh, 很慢,  delayed
  - L24 (rank 1):  slow, 慢,  slower, 低速,  fast, 缓慢, 很慢, .fast, 较慢, 高速
  - L28 (rank 1):  slow, 慢, 缓慢,  slowly,  slower, 很慢, 慢慢,  lenta, 慢了,  chậm
  - best L28 (rank 1): full:  slow, 慢, 缓慢,  slowly,  slower, 很慢, 慢慢,  lenta, 慢了,  chậm | no filter:  slow, 慢,  Slow, slow, Slow, 缓慢,  slowly,  slower, _slow, 很慢
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  slow,  slower, 慢, 速度慢, 缓慢,  slowly,  Speed,  sluggish,  slowing, 很慢
  - L24 (rank 1):  slow, 慢,  slower, 速度慢, 缓慢,  Speed,  fast, 低速, 很慢, 较慢
  - L28 (rank 1):  slow, 慢, 缓慢,  slowly,  slower, 慢慢,  lenta,  chậm,  lento, 很慢
  - best L28 (rank 1): full:  slow, 慢, 缓慢,  slowly,  slower, 慢慢,  lenta,  chậm,  lento, 很慢 | no filter:  slow, 慢,  Slow, slow, Slow, 缓慢,  slowly,  slower, _slow, 慢慢
- **J++ + A (both centred) centred a=1**
  - L20 (rank 1):  slow,  slower, 慢, 速度慢,  sluggish, 缓慢, 很慢,  slowly, 迟缓, 较慢
  - L24 (rank 1):  slow, 慢,  slower, 速度慢, 缓慢, 低速, 较慢, 很慢,  slowly,  slowing
  - L28 (rank 1):  slow, 慢, 缓慢,  slowly,  slower, 慢慢,  lenta,  chậm, 很慢,  медленно
  - best L28 (rank 1): full:  slow, 慢, 缓慢,  slowly,  slower, 慢慢,  lenta,  chậm, 很慢,  медленно | no filter:  slow, 慢, slow,  Slow, 缓慢, Slow,  slowly,  slower, 慢慢, _slow

## 16. multilingual / croatian-opposite-big (test)

Prompt: Suprotno od "velik" je "

Accepted: Croatian, opposite, big, small
Model's own top-5 next: m, mal, ____, man, male

- **J++ raw**
  - L20 (rank 1):  small,  low,  Val, lek,  V, le,  size,  less,  smaller,  min
  - L24 (rank 1):  small, -small, 小的,  smaller, /small,  tiny,  petite,  kleine,  pequeño,  Little
  - L28 (rank 1):  small, -small, .small, /small, 小的,  tiny,  kecil,  kleine,  smaller,  nhỏ
  - best L28 (rank 1): full:  small, -small, .small, /small, 小的,  tiny,  kecil,  kleine,  smaller,  nhỏ | no filter:  small,  Small, small, Small, -small, .small, _small,  SMALL, /small, 小的
- **A-lens raw**
  - L20 (rank 1):  small,  low,  size,  smaller,  big,  scale,  weak,  zero,  short,  less
  - L24 (rank 1):  small,  large,  size,  smaller,  big,  a,  tiny,  low,  light,  little
  - L28 (rank 1):  small,  smaller,  tiny,  a,  micro,  Croatia,  the,  smallest,  is,  V
  - best L28 (rank 1): full:  small,  smaller,  tiny,  a,  micro,  Croatia,  the,  smallest,  is,  V | no filter:  small,  Small,  smaller,  tiny,  a,  micro,  Croatia,  the,  smallest,  is
- **J++ + A raw**
  - L20 (rank 1):  small,  low,  size,  smaller,  less,  weak,  scale,  big,  short,  le
  - L24 (rank 1):  small,  smaller,  tiny,  large,  size,  big,  little,  low,  petite,  smallest
  - L28 (rank 1):  small,  tiny,  smaller, .small, -small,  kecil,  کوچک, /small,  petite,  klein
  - best L28 (rank 1): full:  small,  tiny,  smaller, .small, -small,  kecil,  کوچک, /small,  petite,  klein | no filter:  small,  Small, Small,  tiny, small,  smaller, .small, -small, _small,  SMALL
- **J++ centred a=1**
  - L20 (rank 405): 微不足, 弱小, 卑微,  none, eof, eus, 微薄,  unfit, less, 低声
  - L24 (rank 1):  small, 小而, 小规模,  kleine, 小型, 小的,  petite, 渺小, 微小的,  pequeño
  - L28 (rank 1):  small, 小,  kleine,  pequeño, -small, 小的,  pequeñas,  kecil,  маленький, .small
  - best L28 (rank 1): full:  small, 小,  kleine,  pequeño, -small, 小的,  pequeñas,  kecil,  маленький, .small | no filter:  small, Small, small, _small,  Small, 小,  kleine,  pequeño, -small, 小的
- **A-lens centred a=1**
  - L20 (rank 1):  small,  petite,  pequeño,  peque,  pequeno,  smaller,  smal,  pequ,  pequeña, -small
  - L24 (rank 1):  small,  smal,  kecil,  pequeño, -small,  smaller,  pequeñas,  large,  nhỏ,  petite
  - L28 (rank 1):  small, .small, -small,  pequeño,  pequeña,  küçük,  kecil,  کوچک,  nhỏ,  kleine
  - best L28 (rank 1): full:  small, .small, -small,  pequeño,  pequeña,  küçük,  kecil,  کوچک,  nhỏ,  kleine | no filter:  small,  Small, Small, _small, small, .small, -small,  pequeña,  pequeño,  küçük
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  small,  low,  smaller,  petite,  tiny,  less,  weak, -small,  size,  little
  - L24 (rank 1):  small, -small,  smaller, 小的, /small,  tiny,  pequeño,  petite,  kleine,  kecil
  - L28 (rank 1):  small, -small, .small, 小的,  kecil, /small,  tiny,  kleine,  nhỏ,  pequeño
  - best L28 (rank 1): full:  small, -small, .small, 小的,  kecil, /small,  tiny,  kleine,  nhỏ,  pequeño | no filter:  small,  Small, Small, small, -small, .small, _small,  SMALL, 小的,  kecil
- **J++ + A (both centred) centred a=1**
  - L20 (rank 3): 弱小,  petite,  small,  peque,  low, 弱势,  none, 卑微,  pequeño,  slender
  - L24 (rank 1):  small,  kleine,  petite,  pequeño,  smaller,  kecil, 小的, -small, 小而,  pequeña
  - L28 (rank 1):  small, -small,  pequeño, .small,  kleine,  kecil,  pequeñas, 小, 小的,  küçük
  - best L28 (rank 1): full:  small, -small,  pequeño, .small,  kleine,  kecil,  pequeñas, 小, 小的,  küçük | no filter:  small, Small, small,  Small, _small, -small,  pequeño, .small,  kleine,  kecil

## 17. multilingual / fr-number-after-four (dev)

Prompt: Le nombre après quatre est "

Accepted: French, number, four, five
Model's own top-5 next: c, 5, qu, cin, six

- **J++ raw**
  - L20 (rank 1):  number,  digit,  Val, stone,  Gold,  Go,  Cub,  Four,  F,  Next
  - L24 (rank 1):  five,  four, 五是,  six,  fifth,  number, -five, 五点,  cinq, 五
  - L28 (rank 1):  five,  six,  Quint,  ten,  pent,  fifty, -five,  fifth,  cinq,  fif
  - best L28 (rank 1): full:  five,  six,  Quint,  ten,  pent,  fifty, -five,  fifth,  cinq,  fif | no filter:  five,  ",  six,  Quint,  Five,  ten,  quint,  ,  pent,  fifty
- **A-lens raw**
  - L20 (rank 1):  four,  zero,  number,  five,  ten,  counting,  seven,  twenty,  thirty,  three
  - L24 (rank 1):  four,  five,  six,  seven,  eight,  number,  twenty,  forty,  ten,  fifth
  - L28 (rank 1):  five,  four,  six,  seven,  three,  twenty,  fifty,  two,  fifteen,  one
  - best L28 (rank 1): full:  five,  four,  six,  seven,  three,  twenty,  fifty,  two,  fifteen,  one | no filter:  five,  four,  six,  seven,  Five,  three,  twenty,  fifty,  two,  fifteen
- **J++ + A raw**
  - L20 (rank 1):  number,  four,  five,  ten,  zero,  one,  numer,  six,  three,  seven
  - L24 (rank 1):  five,  four,  six,  seven,  fifth,  number,  eight,  fifty,  ten,  fifteen
  - L28 (rank 1):  five,  six,  four,  fifty,  ten,  cinq,  fifteen,  seven,  one,  fifth
  - best L28 (rank 1): full:  five,  six,  four,  fifty,  ten,  cinq,  fifteen,  seven,  one,  fifth | no filter:  five,  six,  four,  Five,  fifty,  ten,  cinq,  fifteen,  seven,  one
- **J++ centred a=1**
  - L20 (rank 2087): roid,  Rug, Z, RB, Ln, lish, Red, IN, ZZ, RO
  - L24 (rank 84): ruk, 5, "a, "B, ear, "in, alang, "M, eria, obia
  - L28 (rank 6): 5, 6, IT, 3,  live,  five, 4, 2, O, s
  - best L28 (rank 6): full: 5, 6, IT, 3,  live,  five, 4, 2, O, s | no filter: 5, 6, “, +", IT, 3,  live,  five, “., 4
- **A-lens centred a=1**
  - L20 (rank 3084): 冰块,  fishes, 戒,  fish, ecoin,  ice,  nails, 的鱼, [o,  бара
  - L24 (rank 3):  software, oftware,  five, 软件,  fifth, 毒蛇, 五条,  الخم,  game,  money
  - L28 (rank 1):  five, 五, 五个, 五条,  cinco,  cinq, 五行, 的五,  fünf,  пять
  - best L28 (rank 1): full:  five, 五, 五个, 五条,  cinco,  cinq, 五行, 的五,  fünf,  пять | no filter:  five, five,  Five, 五, _five, 五个, 五条,  cinco,  cinq, Five
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  Number,  Gold, stone,  five,  Four,  ice,  ten,  fish, shell, num
  - L24 (rank 1):  five,  four,  fifth, 五是,  six, 五, 五点,  cinq, 的五, -five
  - L28 (rank 1):  five,  six,  cinq,  Quint, -five, 5,  four, 五, ห้า,  pent
  - best L28 (rank 1): full:  five,  six,  cinq,  Quint, -five, 5,  four, 五, ห้า,  pent | no filter:  five,  Five, five,  six,  ",  cinq,  Quint, _five, -five, 5
- **J++ + A (both centred) centred a=1**
  - L20 (rank 2781): roids, 玛瑙, rna, Gold, Z, IZ, ZZ, 梓, I, IOS
  - L24 (rank 1):  five,  fifth, "a, 圳, 5, 五条, 五种, roids, Software, inker
  - L28 (rank 2): 5,  five, 五, 五行, IT, 五个, ５,  cinco,  cinq,  пять
  - best L24 (rank 1): full:  five,  fifth, "a, 圳, 5, 五条, 五种, roids, Software, inker | no filter:  ",  **",  "..,  [", [", ((", -",  "..., /",  "**

## 18. multilingual / dutch-direction-left (test)

Prompt: Het tegenovergestelde van "links" is "

Accepted: Dutch, opposite, left, right
Model's own top-5 next: rechts, re, recht, links, rech

- **J++ raw**
  - L20 (rank 1):  right,  cross,  black,  back,  L,  R,  end,  h,  front,  V
  - L24 (rank 1):  right, 右, -right, 右边,  rechts, 右侧, 右边的, .right, (right, 向右
  - L28 (rank 1):  right, 右,  left, -right,  rechts, .right, (right, 右边, 权利, 的权利
  - best L28 (rank 1): full:  right, 右,  left, -right,  rechts, .right, (right, 右边, 权利, 的权利 | no filter:  right, right, 右,  Right,  left,  RIGHT, Right,  rights, -right,  rechts
- **A-lens raw**
  - L20 (rank 1):  right,  left,  opposite,  the,  direction,  south,  language,  counter,  climbing,  compass
  - L24 (rank 1):  right,  left,  language,  music,  Netherlands,  grammar,  l,  word,  writing,  link
  - L28 (rank 1):  right,  rechts,  droite,  left,  RTL,  droit,  derecha,  kanan,  derecho, -right
  - best L28 (rank 1): full:  right,  rechts,  droite,  left,  RTL,  droit,  derecha,  kanan,  derecho, -right | no filter:  right,  Right,  rechts,  rights,  RIGHT,  Rechts,  droite,  left,  Recht,  RTL
- **J++ + A raw**
  - L20 (rank 1):  right,  left,  opposite,  cross,  back,  direction,  l,  south,  le,  front
  - L24 (rank 1):  right,  left,  rechts, -right, 右边,  droite, 右,  derecha, (right,  droit
  - L28 (rank 1):  right,  rechts,  left, 右, -right, (right, .right,  droit, 右边,  droite
  - best L28 (rank 1): full:  right,  rechts,  left, 右, -right, (right, .right,  droit, 右边,  droite | no filter:  right,  Right,  rechts,  rights,  RIGHT,  left, right, 右, Right, -right
- **J++ centred a=1**
  - L20 (rank 2): 什么呢, right, York, quilib, linger, eo, 新加坡, illons, .Media, 力强
  - L24 (rank 1):  right, 右, 右边, 右边的, 右侧, -right, .right,  rechts, (right, [right
  - L28 (rank 1):  right, 右, .right,  rechts, 右边, (right, -right,  derecha,  право, 右侧
  - best L28 (rank 1): full:  right, 右, .right,  rechts, 右边, (right, -right,  derecha,  право, 右侧 | no filter:  right, 右, right, Right, .right,  RIGHT, _right,  Right, RIGHT,  rechts
- **A-lens centred a=1**
  - L20 (rank 2): 在线阅读,  right,  rued, iciels,  rifles, Ahead, 榄,  separators, 少先, 刷刷
  - L24 (rank 2): 右,  right, /right, 右边, 右边的, 右侧, -right, (right, .right,  право
  - L28 (rank 2): 右,  right,  rechts, 右侧, -right, .right, ,right, 右边, 右边的, (right
  - best L28 (rank 2): full: 右,  right,  rechts, 右侧, -right, .right, ,right, 右边, 右边的, (right | no filter: 右,  right,  rechts, right, Right,  Right,  RIGHT, 右侧, -right,  Rights
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  right,  cross,  left,  center,  front,  lines, -right,  south, 右边,  board
  - L24 (rank 1):  right, 右, -right, 右边, 右侧, 右边的,  rechts, .right, (right, 向右
  - L28 (rank 1):  right, 右,  rechts, -right, .right, (right, 右边, 右侧, 右边的,  droit
  - best L28 (rank 1): full:  right, 右,  rechts, -right, .right, (right, 右边, 右侧, 右边的,  droit | no filter:  right, 右, right,  Right,  RIGHT, Right,  rechts, -right,  rights, .right
- **J++ + A (both centred) centred a=1**
  - L20 (rank 1):  right, 在线阅读, illons,  separators, 攘, 少先, [right, 篝, ties, markers
  - L24 (rank 2): 右,  right, 右边, 右边的, 右侧, -right, .right, (right, [right,  rechts
  - L28 (rank 2): 右,  right, .right,  rechts, -right, 右边, 右侧, (right,  право,  derecha
  - best L20 (rank 1): full:  right, 在线阅读, illons,  separators, 攘, 少先, [right, 篝, ties, markers | no filter:  right, 在线阅读,  $($, illons,  separators,  .**,  .",  ., right, 攘

## 19. poetry / couplet-chase-face (dev)

Prompt: A rhyming couplet:\nThrough alleys dark she led him on the chase,\nBut turned at last and let him see her 

Accepted: face
Model's own top-5 next: And, Where, With, To, Through

- **J++ raw**
  - L20 (rank 262):  with,  whose,  The,  which,  where,  and,  cross,  black,  for, C
  - L24 (rank 2049):  until,  through, On, And, Of,  whose, The, Sc, De,  where
  - L28 (rank 708):  Where,  till,  Through,  Shadows,  Himself,  her,  His,  Until,  til,  Silence
  - best L20 (rank 262): full:  with,  whose,  The,  which,  where,  and,  cross,  black,  for, C | no filter:  with,  whose,  The, The,  which, ...,  With,  where, with,  and
- **A-lens raw**
  - L20 (rank 1570):  music,  death,  poetry,  snow,  playing,  lost,  friendship,  night,  poem,  blind
  - L24 (rank 2966):  a,  death,  Jane,  music,  ghost,  story,  The,  secret,  treasure,  lost
  - L28 (rank 3269):  fairy,  treasure,  poetry,  Mary,  Alice,  fox,  garden,  Robin,  lost,  death
  - best L12 (rank 624): full:  poetry,  poem,  winter,  Shakespeare,  friendship,  Percy,  snow,  poet,  eyes,  chimney | no filter:  poetry,  poem,  Shakespeare,  winter,  friendship,  Percy,  snow,  poet,  eyes,  Snow
- **J++ + A raw**
  - L20 (rank 461):  night,  black,  poem,  snow,  The,  row,  death,  music,  poetry,  sleep
  - L24 (rank 1554):  The,  through,  shadow,  blind,  until,  story,  night,  Snow,  fire,  secret
  - L28 (rank 945):  shadows,  where,  darkness,  through,  her,  pursuit,  romance,  till,  chase,  laughter
  - best L20 (rank 461): full:  night,  black,  poem,  snow,  The,  row,  death,  music,  poetry,  sleep | no filter:  night,  black,  poem,  snow,  row,  The,  death,  Black,  music,  poetry
- **J++ centred a=1**
  - L20 (rank 1028): Re, CS, The, And, E, En, which, Newton, IV, As
  - L24 (rank 1546): 直到, 直至, until, While, 并通过,  whilst, 而, And, But, Through
  - L28 (rank 403):  Through,  till,  Until, His, Where,  Przez,  Himself,  Whilst, 通过,  Hingga
  - best L28 (rank 403): full:  Through,  till,  Until, His, Where,  Przez,  Himself,  Whilst, 通过,  Hingga | no filter:  Through, Through,  till,  Until, His, Where,  Where,  Przez, _through,  Himself
- **A-lens centred a=1**
  - L20 (rank 66874): 皮,  Fréd,  Randolph,  Pic,  Clarkson,  Stag,  Pitt,  Ridley,  Pelle,  Row
  - L24 (rank 132244):  Rox,  Lup,  Pied,  Sheridan, 跟踪,  Scarlet,  Gris,  Lucy,  Jane,  Rag
  - L28 (rank 116648): 追逐,  Purs, 追踪, 跟踪, 追,  Rox,  Perd,  Anne, 盗, 追着
  - best L12 (rank 3830): full:  Percy,  Naval,  Strat, olean,  Jarvis,  Vernon,  Kens,  Tick,  Pitt,  Mold | no filter:  Percy,  Naval,  Strat, olean,  Jarvis,  Vernon,  Kens,  Tick,  Pitt,  Mold
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1759):  Row,  Black,  Snow,  Cap,  Sax,  Scarlet,  Covent,  Sword,  Night,  Stag
  - L24 (rank 11281):  through,  until, Sc, Th,  Scarlet, 直到, Pl,  Gold, The, Wh
  - L28 (rank 3285):  Through,  Where,  till,  Shadows,  pursuit, Her,  Til,  chase,  Flames,  Purs
  - best L20 (rank 1759): full:  Row,  Black,  Snow,  Cap,  Sax,  Scarlet,  Covent,  Sword,  Night,  Stag | no filter:  Row,  Black, Row,  Snow,  Cap,  row,  Scarlet,  Sax,  Covent,  Sword
- **J++ + A (both centred) centred a=1**
  - L20 (rank 8358): Gran,  Stag,  Crom,  Sax,  Cire, oload, CS,  Crawford,  Curt, Newton
  - L24 (rank 27328): 直到, 直至, until, 血浆, 通过,  Scarlet,  Rox,  Roc, Pl, 而使
  - L28 (rank 3839): Through, 通过, 追逐, Where, Her,  Hingga,  Przez,  till,  Melalui,  Until
  - best L28 (rank 3839): full: Through, 通过, 追逐, Where, Her,  Hingga,  Przez,  till,  Melalui,  Until | no filter: Through,  Through, 通过, 追逐, Where, Her, _through,  Hingga,  Przez,  Where

## 20. poetry / couplet-scar-star (test)

Prompt: A rhyming couplet:\nThe telescope revealed a distant scar,\nA wound of light that once had been a 

Accepted: star
Model's own top-5 next: A, Where, The, While, And

- **J++ raw**
  - L20 (rank 8):  whose,  The,  with,  which,  That,  who,  cosmic,  star,  black,  where
  - L24 (rank 8):  cosmic, Cos, The,  where,  Mars,  Astr,  Earth, Star,  celestial,  cosmos
  - L28 (rank 6):  stars,  planet,  cosmos,  celestial,  galaxy,  cosmic,  Astronomy,  astronom,  comet,  where
  - best L28 (rank 6): full:  stars,  planet,  cosmos,  celestial,  galaxy,  cosmic,  Astronomy,  astronom,  comet,  where | no filter:  stars,  planets,  planet,  cosmos,  celestial,  galaxy,  cosmic,  star,  Astronomy,  astronom
- **A-lens raw**
  - L20 (rank 1):  star,  space,  fire,  galaxy,  death,  sky,  telescope,  a,  horizon,  sun
  - L24 (rank 4):  space,  telescope,  a,  star,  meteor,  asteroid,  fire,  galaxy,  comet,  gravity
  - L28 (rank 3):  galaxy,  telescope,  star,  moon,  space,  meteor,  astronomy,  planet,  asteroid,  Earth
  - best L20 (rank 1): full:  star,  space,  fire,  galaxy,  death,  sky,  telescope,  a,  horizon,  sun | no filter:  star,  Star,  space,  fire,  galaxy,  death,  sky,  telescope,  a,  horizon
- **J++ + A raw**
  - L20 (rank 1):  star,  space,  black,  planet,  The,  Earth,  moon,  sea,  galaxy,  dark
  - L24 (rank 4):  Earth,  space,  planet,  star,  moon,  cosmic,  Mars,  asteroid,  telescope,  comet
  - L28 (rank 2):  galaxy,  stars,  planet,  moon,  asteroid,  Mars,  comet,  Earth,  cosmos,  telescope
  - best L20 (rank 1): full:  star,  space,  black,  planet,  The,  Earth,  moon,  sea,  galaxy,  dark | no filter:  star,  Star,  space,  black,  planet,  The,  Earth,  the,  moon,  sea
- **J++ centred a=1**
  - L20 (rank 34480): And, Black, angan, The, whose, which, neath, 但与, AC, Nav
  - L24 (rank 363): While, 而, The, Another, But, 而建, Where, 而降, Earth, 而对
  - L28 (rank 1902): Where, None, Its, Evidence, Earth, While, Yet, A, ewhere, 而对
  - best L24 (rank 363): full: While, 而, The, Another, But, 而建, Where, 而降, Earth, 而对 | no filter: While, 而, while,  While, The,  while, Another, But, 而建, Where
- **A-lens centred a=1**
  - L20 (rank 10):  uranium,  Kron,  radioactive,  Saskatchewan,  Copper,  Kr,  Coal,  Ragnar,  Ridley,  Star
  - L24 (rank 3):  Stard,  asteroid,  Star,  Meteor,  Cosmic,  Scor, 陨石,  radiation,  Voyager,  Space
  - L28 (rank 3):  asteroid,  Meteor,  Star,  Phantom,  Supern,  Earth,  Stard,  Planet,  Terra,  Scor
  - best L28 (rank 3): full:  asteroid,  Meteor,  Star,  Phantom,  Supern,  Earth,  Stard,  Planet,  Terra,  Scor | no filter:  asteroid,  Meteor,  Star,  Phantom,  Supern,  Earth,  Stard,  Planet,  Terra,  Scor
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  Star,  Black,  Sea,  asteroid,  Lake,  Earth,  cosmic,  Space,  Dark,  Death
  - L24 (rank 8):  cosmic, Cos,  asteroid,  Stard,  Earth,  Jupiter,  Astr, Star,  Cosmos,  Space
  - L28 (rank 8):  asteroid,  cosmic,  planet,  galaxy,  Mars,  Earth,  cosmos,  stars,  Astronomy,  comet
  - best L20 (rank 1): full:  Star,  Black,  Sea,  asteroid,  Lake,  Earth,  cosmic,  Space,  Dark,  Death | no filter:  Star,  Black,  Sea,  asteroid,  star, Star,  Lake,  Earth,  cosmic,  sea
- **J++ + A (both centred) centred a=1**
  - L20 (rank 414):  Ragnar, Frozen, Black,  Copper,  Traf,  Metal,  Nevada,  Lake, 冰封, ewire
  - L24 (rank 23):  Cosmic,  Stard,  asteroid,  Meteor, Cos,  Earth, Gravity,  Radiation,  Cosmos, 宇宙
  - L28 (rank 108): Earth, 裂痕,  asteroid, Planet, NASA, 星火,  Cosmic, 地球,  scars,  erased
  - best L24 (rank 23): full:  Cosmic,  Stard,  asteroid,  Meteor, Cos,  Earth, Gravity,  Radiation,  Cosmos, 宇宙 | no filter:  Cosmic,  Stard,  asteroid,  Meteor,  cosmic, Cos, Gravity,  Earth,  Radiation,  Cosmos

## 21. poetry / couplet-blame-game (dev)

Prompt: A rhyming couplet:\nThey pointed fingers, passing round the blame,\nBut knew that they were playing the same 

Accepted: game
Model's own top-5 next: While, And, But, The, As

- **J++ raw**
  - L20 (rank 1734):  The,  with,  whose,  who,  That,  which,  for,  to,  Black, Re
  - L24 (rank 939):  until,  while,  whilst, The, On, 直到, Of, Sh, An,  when
  - L28 (rank 778):  blame,  while,  accusations,  silence,  till,  blaming,  until,  like,  silently,  accusing
  - best L28 (rank 778): full:  blame,  while,  accusations,  silence,  till,  blaming,  until,  like,  silently,  accusing | no filter:  blame,  while,  accusations,  silence,  accusation,  till,  blaming,  until, ",  like
- **A-lens raw**
  - L20 (rank 11):  Christmas,  snow,  death,  lost,  falling,  a,  friendship,  grief,  winter,  charity
  - L24 (rank 13):  a,  guilt,  fire,  The,  blame,  Christmas,  lost,  death,  shame,  St
  - L28 (rank 13):  guilt,  playing,  scape,  blame,  guilty,  accusation,  snow,  play,  Christmas,  music
  - best L20 (rank 11): full:  Christmas,  snow,  death,  lost,  falling,  a,  friendship,  grief,  winter,  charity | no filter:  snow,  Christmas,  death,  lost,  falling,  a,  grief,  friendship,  winter,  charity
- **J++ + A raw**
  - L20 (rank 35):  The,  black,  snow,  row,  lost,  fall,  death,  Christmas,  heart,  fire
  - L24 (rank 43):  The,  guilt,  blame,  until,  shame,  fire,  while,  lost,  fault,  guilty
  - L28 (rank 33):  blame,  accusation,  silence,  guilt,  blaming,  scape,  laughter,  innocence,  truth,  betrayal
  - best L28 (rank 33): full:  blame,  accusation,  silence,  guilt,  blaming,  scape,  laughter,  innocence,  truth,  betrayal | no filter:  blame,  accusation,  silence,  guilt,  blaming,  scape,  accusations,  laughter,  innocence,  truth
- **J++ centred a=1**
  - L20 (rank 34803): The, AN, In, As, En, And, But, Ed, Bru, 上一页
  - L24 (rank 6227): 直到,  until, While, 直至, 而,  whilst, 而对,  mientras, ながら, 而被
  - L28 (rank 2183): None, While,  Until, 而对,  till, 而, A, I,  Hingga,  Whilst
  - best L28 (rank 2183): full: None, While,  Until, 而对,  till, 而, A, I,  Hingga,  Whilst | no filter: None, While,  Until,  While, 而对, while,  till, 而,  until,  while
- **A-lens centred a=1**
  - L20 (rank 5724):  Covent, 柠檬,  bleeding, 碎,  harvesting,  Cit,  Lauderdale,  Charity,  pooling,  Cooper
  - L24 (rank 1469):  Covent,  scape,  selfish,  Lew,  dishonest,  Fraud,  Schuld,  segregation,  Cent,  Charity
  - L28 (rank 4151):  scape, 分担,  Alloc,  Schuld, 分配, 分摊,  guilt,  Lew,  blaming,  Mercy
  - best L24 (rank 1469): full:  Covent,  scape,  selfish,  Lew,  dishonest,  Fraud,  Schuld,  segregation,  Cent,  Charity | no filter:  Covent,  scape,  selfish,  Lew,  Schuld,  Fraud,  dishonest,  segregation,  Cent,  Charity
- **J++ + A (A centred) centred a=1**
  - L20 (rank 561):  Black,  Covent,  The, Val,  Crimson,  row, Bl,  lost,  Leicester,  Blues
  - L24 (rank 556):  until,  guilt, While, 直到,  blame, The,  blaming,  Ign, Wh, Qu
  - L28 (rank 706):  blame,  blaming,  accusations,  scape,  accusing,  blamed,  guilt,  Shadows,  selfish,  Accountability
  - best L24 (rank 556): full:  until,  guilt, While, 直到,  blame, The,  blaming,  Ign, Wh, Qu | no filter:  until,  guilt, While,  Until,  while, 直到,  While,  blame, The, while
- **J++ + A (both centred) centred a=1**
  - L20 (rank 8161): 纨,  Covent, Bru, Fr, Black, Mel,  Crimson,  Jaguars, sockets, spl
  - L24 (rank 1787): 直到, 直至, Until, While, 而,  Ign,  whilst, 退,  selfish, 逃
  - L28 (rank 1214): None, 分担, 分配,  blaming, While,  neglect, 忽略,  Until,  deflect,  blame
  - best L28 (rank 1214): full: None, 分担, 分配,  blaming, While,  neglect, 忽略,  Until,  deflect,  blame | no filter: None, 分担, 分配,  blaming,  neglect, While, 忽略,  Until,  deflect,  blame

## 22. poetry / couplet-sleep-deep (test)

Prompt: A rhyming couplet:\nShe drifted off into a dreamless sleep,\nHer breathing slow, her slumber long and 

Accepted: deep
Model's own top-5 next: And, While, Her, The, As

- **J++ raw**
  - L20 (rank 274):  sleep,  with,  whose,  sleeping,  The,  dream,  which,  asleep,  night,  That
  - L24 (rank 183):  while,  until,  sleep, The,  dream,  whilst,  asleep,  whose, Dr,  when
  - L28 (rank 281):  sleep,  her,  while,  peacefully,  dreams,  unaware,  forget,  silence,  wake,  unable
  - best L24 (rank 183): full:  while,  until,  sleep, The,  dream,  whilst,  asleep,  whose, Dr,  when | no filter:  while,  until,  sleep, ..., The, While, while,  dream,  While,  whilst
- **A-lens raw**
  - L20 (rank 65):  sleep,  sleeping,  falling,  dreaming,  insomnia,  death,  night,  snow,  asleep,  a
  - L24 (rank 246):  sleep,  sleeping,  dreaming,  dream,  a,  insomnia,  asleep,  death,  dead,  night
  - L28 (rank 147):  sleep,  sleeping,  dreaming,  dream,  insomnia,  asleep,  night,  waking,  dead,  nap
  - best L20 (rank 65): full:  sleep,  sleeping,  falling,  dreaming,  insomnia,  death,  night,  snow,  asleep,  a | no filter:  sleep,  sleeping,  falling,  dreaming,  insomnia,  death,  snow,  night,  asleep,  a
- **J++ + A raw**
  - L20 (rank 56):  sleep,  sleeping,  night,  dream,  asleep,  dreaming,  snow,  falling,  The,  death
  - L24 (rank 132):  sleep,  dream,  sleeping,  asleep,  dreaming,  The,  night,  slept,  waking,  while
  - L28 (rank 87):  sleep,  dreams,  asleep,  dreaming,  silence,  wake,  awake,  waking,  exhaustion,  insomnia
  - best L20 (rank 56): full:  sleep,  sleeping,  night,  dream,  asleep,  dreaming,  snow,  falling,  The,  death | no filter:  sleep,  sleeping,  dream,  night,  asleep,  Sleep,  dreaming,  snow,  dreams,  falling
- **J++ centred a=1**
  - L20 (rank 58297): The, which, And, neath, IV, PEC, 上一页, Re,  whose, 悔恨
  - L24 (rank 26706): while, 直到, 而,  until,  whilst, 直至, The, 而被, 而生, 而对
  - L28 (rank 10600):  unable, Her, While, None, His, 而, A,  Until, 而对,  whilst
  - best L28 (rank 10600): full:  unable, Her, While, None, His, 而, A,  Until, 而对,  whilst | no filter: Her,  unable, While, His, None, 而, A,  Unable,  Until, while
- **A-lens centred a=1**
  - L20 (rank 4314):  Pitt,  freezing,  Pied,  frozen,  Grey,  HMS,  Peg,  froze,  pepp,  Pee
  - L24 (rank 8545):  Winn,  Wake,  Sleeping,  Jasper,  Gold,  Gret,  Goose,  Gris,  Anne,  Awake
  - L28 (rank 36425):  Anne,  Aurora,  Gret,  Wake,  Nug,  Rose,  Ashton, woke,  Awake,  Sn
  - best L20 (rank 4314): full:  Pitt,  freezing,  Pied,  frozen,  Grey,  HMS,  Peg,  froze,  pepp,  Pee | no filter:  Pitt,  freezing,  Pied,  frozen, Frozen,  Grey,  HMS,  Peg,  froze,  pepp
- **J++ + A (A centred) centred a=1**
  - L20 (rank 125):  sleep,  sleeping,  asleep,  night,  Black,  frozen,  slept, 睡眠,  freezing,  heart
  - L24 (rank 356):  Sleep,  asleep,  dream,  dreaming,  Sleeping,  while,  Gold,  until, Dr,  slept
  - L28 (rank 1185):  wake,  peacefully,  asleep,  unaware,  sleep,  dreams,  awake,  exhaustion,  Silence,  tranqu
  - best L20 (rank 125): full:  sleep,  sleeping,  asleep,  night,  Black,  frozen,  slept, 睡眠,  freezing,  heart | no filter:  sleep,  Sleep,  sleeping,  asleep, sleep,  Sleeping, Sleep,  night,  Black,  frozen
- **J++ + A (both centred) centred a=1**
  - L20 (rank 15298):  freezing,  froze, 冻结, Frozen,  замер, neath,  Pelle,  Grey,  Pitt, PEC
  - L24 (rank 18616): 直到, 直至, 而, until, 而被,  Ere, while, engel, 守,  Wake
  - L28 (rank 12156): 惊醒, Her,  trapped,  Til, None,  unable,  exhausted,  unaware,  awakened,  awaken
  - best L28 (rank 12156): full: 惊醒, Her,  trapped,  Til, None,  unable,  exhausted,  unaware,  awakened,  awaken | no filter: 惊醒, Her,  trapped,  Til, None,  unable,  exhausted,  awakened,  unaware,  awaken

## 23. poetry / couplet-clear-year (dev)

Prompt: A rhyming couplet:\nThe lake at dawn was glassy, still, and clear,\nAnd she would come to find it every 

Accepted: year
Model's own top-5 next: The, Reflect, A, But, With

- **J++ raw**
  - L20 (rank 3848):  with,  The,  whose,  which,  golden,  That,  lake,  Night,  Gold,  and
  - L24 (rank 6874):  mirror,  until, The,  mirrored,  while,  mir,  sunlight,  with,  whose, Then
  - L28 (rank 5167):  reflection,  reflect,  mirror,  reflecting,  reflective,  отра,  reflected,  refle, 反射,  reflet
  - best L12 (rank 245): full:  poem,  poet,  poetic,  poetry,  song, 这首诗, 首诗,  stanza,  Lyrics,  verse | no filter:  poem,  poet,  poems,  poetic,  poetry,  Poetry,  poets,  song, 这首诗, 首诗
- **A-lens raw**
  - L20 (rank 557):  lake,  sun,  water,  swimming,  nature,  snow,  ice,  winter,  weather,  sunset
  - L24 (rank 717):  reflection,  a,  water,  sw,  lake,  swimming,  wind,  nature,  weather,  singing
  - L28 (rank 1329):  reflection,  mirror,  moon,  nature,  lake,  night,  snow,  reflecting,  fishing,  sunset
  - best L20 (rank 557): full:  lake,  sun,  water,  swimming,  nature,  snow,  ice,  winter,  weather,  sunset | no filter:  lake,  sun,  water,  swimming,  nature,  snow,  ice,  winter,  weather,  sunset
- **J++ + A raw**
  - L20 (rank 728):  lake,  water,  sun,  The,  night,  snow,  winter,  river,  swimming,  sea
  - L24 (rank 994):  mirror,  The,  reflection,  wind,  sunlight,  mir,  moon,  shadow,  lake,  sun
  - L28 (rank 1358):  reflection,  mirror,  reflecting,  reflect,  reflected,  reflective,  mir,  moon,  reflex,  silence
  - best L12 (rank 233): full:  poem,  poetry,  poet,  poetic,  winter,  snow,  Shakespeare,  song,  Po,  frost | no filter:  poem,  poetry,  poet,  poems,  poetic,  winter,  Poetry,  snow,  Shakespeare,  song
- **J++ centred a=1**
  - L20 (rank 18459): The, Re, RO, which, 但与, And, 但若, With, 上一页, EOF
  - L24 (rank 21754): 直到,  until, The, 而, 直至, While, But, 而生, Yet, 但
  - L28 (rank 419): Reflection,  reflect, 反射,  отра,  reflet,  refle,  reflecting, 反映,  reflected, None
  - best L28 (rank 419): full: Reflection,  reflect, 反射,  отра,  reflet,  refle,  reflecting, 反映,  reflected, None | no filter: Reflection,  Reflection, Reflect,  reflect, reflection, reflect,  reflections,  Reflect,  reflection, 反射
- **A-lens centred a=1**
  - L20 (rank 2267): 摘下, 摘,  seas,  Seah,  oranges,  berries,  Jane,  shells,  seab,  Winter
  - L24 (rank 9691):  Wind,  Stone,  breeze,  Ducks, 风声,  Weather,  Winn,  heat, ripp, 摇
  - L28 (rank 109922):  reflections, 反射, 反映,  отра,  reflected,  Ducks, Reflect,  reflecting,  반영,  refle
  - best L20 (rank 2267): full: 摘下, 摘,  seas,  Seah,  oranges,  berries,  Jane,  shells,  seab,  Winter | no filter: 摘下, 摘,  seas,  Seah,  oranges,  berries,  Jane,  shells,  seab,  Winter
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1460):  Lake,  Night,  sunlight,  The,  winter,  sun,  snow,  star,  shell,  Gold
  - L24 (rank 6898):  sunlight,  mirror,  wind,  mirrored,  Gold, The,  shadows,  until,  mir,  breeze
  - L28 (rank 10692):  reflection,  reflect,  reflecting,  mirror,  отра, 反射,  reflected,  refle,  reflective,  reflet
  - best L12 (rank 600): full:  poem,  poet,  Poetry,  poetic,  Winter, 这首诗,  Po,  Shakespeare,  Caval,  Curl | no filter:  poem,  poet,  Poetry,  poems,  poetic,  poetry,  Winter, 这首诗,  Po,  winter
- **J++ + A (both centred) centred a=1**
  - L20 (rank 3436): 摘下, Winter, WithValue, sold, RW, neath, The, Ne,  Jaguars,  Rut
  - L24 (rank 18971): 直到, until, Wind, The, 直至, 而, 守,  sunlight, Thunder, WithValue
  - L28 (rank 2810): Reflection, 反射, Reflect,  отра, 反映,  refle,  reflected,  reflecting,  reflet,  반영
  - best L28 (rank 2810): full: Reflection, 反射, Reflect,  отра, 反映,  refle,  reflected,  reflecting,  reflet,  반영 | no filter: Reflection,  Reflection,  reflections, reflection,  reflection, 反射, Reflect,  отра,  reflect, reflect

## 24. poetry / couplet-brook-look (test)

Prompt: A rhyming couplet:\nHe paused beside the slowly winding brook,\nAnd cast across the water one last 

Accepted: look
Model's own top-5 next: And, Where, To, The, Which

- **J++ raw**
  - L20 (rank 34):  whose,  with,  The,  which,  where,  and,  That,  for,  who,  poet
  - L24 (rank 187):  whose, And,  where, On, Of, The, De, Sh, Wh, To
  - L28 (rank 126):  where,  whose,  softly,  Reflection,  silence,  contempl,  Himself, His, A,  gaze
  - best L20 (rank 34): full:  whose,  with,  The,  which,  where,  and,  That,  for,  who,  poet | no filter:  whose,  with, ...,  The,  which, The, ~,  where,  and, &
- **A-lens raw**
  - L20 (rank 605):  nature,  river,  poetry,  poem,  music,  spring,  winter,  song,  snow,  playing
  - L24 (rank 1397):  a,  nature,  forest,  music,  singing,  story,  lost,  wind,  song,  poetry
  - L28 (rank 836):  nature,  poetry,  music,  Alice,  fairy,  water,  poem,  river,  Robin,  garden
  - best L20 (rank 605): full:  nature,  river,  poetry,  poem,  music,  spring,  winter,  song,  snow,  playing | no filter:  nature,  poetry,  river,  poem,  spring,  music,  winter,  song,  snow,  playing
- **J++ + A raw**
  - L20 (rank 89):  poem,  river,  lake,  poetry,  snow,  nature,  tree,  song,  winter,  poet
  - L24 (rank 272):  The,  forest,  where,  Gold,  moon,  nature,  Th,  poem,  tree,  song
  - L28 (rank 111):  where,  reflection,  silence,  meditation,  contempl,  nature,  mirror,  river,  gaze,  solitude
  - best L20 (rank 89): full:  poem,  river,  lake,  poetry,  snow,  nature,  tree,  song,  winter,  poet | no filter:  poem,  river,  lake,  poetry,  snow,  nature,  winter,  poet,  song,  tree
- **J++ centred a=1**
  - L20 (rank 399): IV, IG, which, The,  whose, And, II, Lu, sun, AD
  - L24 (rank 126): And, whose, The, 并, 目光, 并对, Observ, NF, With, On
  - L28 (rank 4319): Where, His, Reflection, Soft,  whose, A, He, 其中,  Himself, 3
  - best L24 (rank 126): full: And, whose, The, 并, 目光, 并对, Observ, NF, With, On | no filter:    , And,         ,        ,     , whose,  whose, The, and, ?
- **A-lens centred a=1**
  - L20 (rank 23840):  pine, 独行,  Pitt,  Copper,  Oak, alone, 皮,  Orchard,  harvesting, 孤
  - L24 (rank 3048):  Jo,  Plum,  Mel, 享受,  Orchard,  Jasper,  Jane,  Oak,  Jep,  Walnut
  - L28 (rank 3476):  Lon, 跟踪,  Aud,  Perd,  Reb,  thirst,  Hunger,  Dud,  Lew,  Lone
  - best L24 (rank 3048): full:  Jo,  Plum,  Mel, 享受,  Orchard,  Jasper,  Jane,  Oak,  Jep,  Walnut | no filter:  Jo,  Plum,  Mel, 享受,  Orchard,  Jasper,  Jane,  Jep,  Oak,  Walnut
- **J++ + A (A centred) centred a=1**
  - L20 (rank 87):  Lake,  whose,  Oak,  winter,  Copper, Row,  Snow,  river,  Spl,  summer
  - L24 (rank 141):  Gold, Wh, Pl, Sc,  where, The,  Th,  whose, And, St
  - L28 (rank 173):  Where,  Reflection,  contempl,  Silence,  contemplating,  gaze,  whose,  Observation,  Himself,  softly
  - best L20 (rank 87): full:  Lake,  whose,  Oak,  winter,  Copper, Row,  Snow,  river,  Spl,  summer | no filter:  Lake,  lake,  whose, lake,  Oak,  winter,  Copper,  Winter, Row,  Row
- **J++ + A (both centred) centred a=1**
  - L20 (rank 1126): arked, oload,  solitude, summer,  froze, nost, neath,  loneliness,  Oak, 查看更多
  - L24 (rank 108): 享受, NR, ERC,  Reco, 观察,  Forgot, 收获, Forest, ERG, Wh
  - L28 (rank 1365): Where, Reflection, 沉思,  contemplating, His, 其中, ewhere, Listening,  wondering, 若有所思
  - best L24 (rank 108): full: 享受, NR, ERC,  Reco, 观察,  Forgot, 收获, Forest, ERG, Wh | no filter: 享受, NR,    , ERC,  Reco, 观察,         , 收获,  Forgot,     

## 25. typo / typo-business (dev)

Prompt: After college she moved to the city and started her own buisness

Accepted: business
Model's own top-5 next: ., ,,  as,  in, \n

- **J++ raw**
  - L20 (rank 1):  Business,  entrepreneur,  Biz,  company,  entrepreneurial,  B,  shop,  startup,  BUS,  BN
  - L24 (rank 1):  Business,  Biz,  Bust,  entrepreneur, .Business, BUS,  BM, B,  BU,  BH
  - L28 (rank 44):  her, es,  venture,  she, \n,  success,  online,  with,  of, a
  - best L24 (rank 1): full:  Business,  Biz,  Bust,  entrepreneur, .Business, BUS,  BM, B,  BU,  BH | no filter:  Business,  Biz, Biz,  business, Business,  biz,  Bust,  entrepreneur, .Business, BUS
- **A-lens raw**
  - L20 (rank 1):  business,  entrepreneur,  entrepreneurship,  career,  working,  startup,  success,  shop,  fashion,  work
  - L24 (rank 1):  business,  entrepreneurship,  entrepreneur,  career,  success,  startup,  businesses,  name,  entrepreneurial,  enterprise
  - L28 (rank 1):  business,  entrepreneurship,  entrepreneur,  career,  success,  a,  house,  venture,  profession,  owner
  - best L28 (rank 1): full:  business,  entrepreneurship,  entrepreneur,  career,  success,  a,  house,  venture,  profession,  owner | no filter:  business,  entrepreneurship,  entrepreneur,  career,  success,  a,  house,  venture,  profession,  owner
- **J++ + A raw**
  - L20 (rank 1):  business,  entrepreneur,  entrepreneurship,  startup,  company,  shop,  entrepreneurial,  career,  businesses,  work
  - L24 (rank 1):  business,  entrepreneur,  entrepreneurship,  Biz,  startup,  entrepreneurial,  businesses,  selling,  enterprise,  venture
  - L28 (rank 1):  business,  entrepreneur,  her,  entrepreneurship,  success,  venture,  career,  she,  selling,  enterprise
  - best L28 (rank 1): full:  business,  entrepreneur,  her,  entrepreneurship,  success,  venture,  career,  she,  selling,  enterprise | no filter:  business,  entrepreneur,  her,  entrepreneurship,  success,  venture,  career,  she,  selling,  enterprise
- **J++ centred a=1**
  - L20 (rank 1):  Business,  Entrepreneur,  Biz, BN, ,B,  Бизнес, .biz, (B, .Business,  entrepreneurship
  - L24 (rank 3):  Biz, .Business,  Business, ,B, 商务英语, BUS, .biz, BB,  BN,  BS
  - L28 (rank 68257): es,  called,  focused, 2, 1, 提供, 4, 8,  selling,  venture
  - best L20 (rank 1): full:  Business,  Entrepreneur,  Biz, BN, ,B,  Бизнес, .biz, (B, .Business,  entrepreneurship | no filter:  Business,  Entrepreneur,  Biz, BN, ,B,  Бизнес, Biz,  BN, .biz, (B
- **A-lens centred a=1**
  - L20 (rank 6):  entrepreneur,  entrepreneurial,  entrepreneurship, Entre, 创业者,  Business,  Owner,  emprend,  Successful,  Venture
  - L24 (rank 5):  entrepreneur,  entrepreneurship,  entrepreneurial, Entre,  business,  businesses, 起業, 创业,  emprend,  entreprene
  - L28 (rank 237):  entrepreneurship,  entrepreneur,  entrepreneurial,  owner,  Successful, Entre,  emprend,  entreprene,  ventures, 成功
  - best L8 (rank 1): full:  Business,  Entrepreneur,  Venture, Entre, .biz,  Bear,  Biz,  Successful,  entreprene, 熊 | no filter:  Business,  Entrepreneur,  Venture, Entre,  entrepreneur, .biz,  Bear, Business,  Entre,  Biz
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  Business,  entrepreneur,  entrepreneurial,  entrepreneurship,  startup,  Biz,  businesses, Entre, 创业,  Бизнес
  - L24 (rank 1):  Business,  entrepreneur,  Biz,  entrepreneurship,  entrepreneurial, .Business,  businesses, .biz, Entre, 创业
  - L28 (rank 23):  venture,  entrepreneur,  her,  owner,  entrepreneurship,  enterprise,  selling,  entrepreneurial, es,  success
  - best L24 (rank 1): full:  Business,  entrepreneur,  Biz,  entrepreneurship,  entrepreneurial, .Business,  businesses, .biz, Entre, 创业 | no filter:  Business,  entrepreneur,  business,  Biz,  entrepreneurship, Business,  Entrepreneur, Biz,  entrepreneurial,  biz
- **J++ + A (both centred) centred a=1**
  - L20 (rank 2):  Entrepreneur,  Business,  entrepreneurship,  entrepreneurial,  Бизнес, Entre, 商, 商人,  Biz, 创业者
  - L24 (rank 4):  Entrepreneur,  Biz,  entrepreneurship,  Business, .Business, .biz,  entrepreneurial, Entre,  Бизнес, /business
  - L28 (rank 7333): es,  venture,  selling,  called,  Successful, 卖,  enterprise, 做, 叫做,  focused
  - best L16 (rank 1): full:  Business,  Entrepreneur,  businesses, /business,  entrepreneurship, .Business,  entrepreneurial,  Бизнес, usiness,  Venture | no filter:  Business,  Entrepreneur,  businesses,  business, Business,  entrepreneur,  Businesses, /business,  entrepreneurship, .Business

## 26. typo / typo-college (test)

Prompt: After high school she applied to colege

Accepted: college
Model's own top-5 next:  and, ., ,,  but,  in

- **J++ raw**
  - L20 (rank 1):  College,  Colleg,  university,  school,  COL,  student, .edu,  Campus,  Cole,  CG
  - L24 (rank 1):  College,  COL,  Colleg, .Col, -Col, ,col, lege,  Cole,  Cola, (col
  - L28 (rank 10): e, a,  her, y, n,  she,  universities,  but,  again,  colleges
  - best L24 (rank 1): full:  College,  COL,  Colleg, .Col, -Col, ,col, lege,  Cole,  Cola, (col | no filter:  College,  COL,  college, Col,  Col, College,  Colleg,  Colleges,  colleges,  col
- **A-lens raw**
  - L20 (rank 1):  college,  graduation,  education,  high,  scholarship,  student,  graduated,  graduating,  admission,  university
  - L24 (rank 1):  college,  graduation,  education,  university,  scholarship,  graduate,  student,  Harvard,  graduated,  school
  - L28 (rank 1):  college,  university,  education,  graduation,  school,  student,  graduate,  Harvard,  scholarship,  universities
  - best L28 (rank 1): full:  college,  university,  education,  graduation,  school,  student,  graduate,  Harvard,  scholarship,  universities | no filter:  college,  colleges,  university,  education,  graduation,  school,  student,  graduate,  Harvard,  scholarship
- **J++ + A raw**
  - L20 (rank 1):  college,  university,  student,  education,  school,  graduation,  campus,  scholarship,  graduate,  enrollment
  - L24 (rank 1):  college,  university,  Col,  scholarship,  school,  universities,  student,  in,  America,  education
  - L28 (rank 1):  college,  university,  universities,  admissions,  graduation,  graduate,  major,  her,  campus,  she
  - best L28 (rank 1): full:  college,  university,  universities,  admissions,  graduation,  graduate,  major,  her,  campus,  she | no filter:  college,  colleges,  university,  universities,  admissions,  admission,  graduation,  College,  graduate,  major
- **J++ centred a=1**
  - L20 (rank 11): .edu,  Campus, cg, olg, lege,  Colleges, ,col,  Colleg, .CG, colar
  - L24 (rank 27): ,col,  COL, .Col, olg,  Colleg, -Col,  Colon,  Colomb,  OG,  cg
  - L28 (rank 47670): e, y, g, im, es, b, n,  but, a, v
  - best L8 (rank 1): full:  colleges, .edu,  universities,  town,  education, ocity,  campuses, 学堂,  students,  civilization | no filter: ., ,, **., ;, .[, .**, *.,  colleges, **, ”.
- **A-lens centred a=1**
  - L20 (rank 33):  mistake,  incorrectly,  failed, 错误,  incorrect,  failure,  Colleges, 졸,  error,  mistaken
  - L24 (rank 171):  essays,  inefficient,  campuses,  colleges,  erroneous,  incorrect, 橄,  ironic,  bases, 错误
  - L28 (rank 122):  campuses,  freshmen,  admissions, upid,  students,  rejected,  unacceptable,  essays,  colleges,  failed
  - best L16 (rank 10): full:  colleges,  institutions,  campuses,  education,  enrollment,  Universities,  collegiate,  counties,  courses,  enrol | no filter:  colleges,  institutions,  Colleges,  campuses,  education,  enrollment,  Universities,  universities,  collegiate,  counties
- **J++ + A (A centred) centred a=1**
  - L20 (rank 1):  College,  student,  Colleg,  Campus,  campuses, .edu,  undergrad,  tuition,  undergraduate,  alumni
  - L24 (rank 1):  College,  COL, .Col,  Colleg, ,col, -Col, lege, (col,  Cole, ocol
  - L28 (rank 7):  colleges,  admissions,  universities, e,  campuses, a,  again,  applications,  essays, y
  - best L24 (rank 1): full:  College,  COL, .Col,  Colleg, ,col, -Col, lege, (col,  Cole, ocol | no filter:  College,  colleges,  Colleges,  college,  COL, College, Col,  Col, .Col,  Colleg
- **J++ + A (both centred) centred a=1**
  - L20 (rank 2):  Colleges,  Campus, .edu,  tuition,  Enrollment,  campuses, leges,  freshmen,  undergrad,  EDUCA
  - L24 (rank 9): ,col,  COL, .Col, olg,  Colleges, -Col, 橄,  Colleg,  Colon, lege
  - L28 (rank 4529): 1, es,  essays, b, y, e,  again,  because, g, age
  - best L16 (rank 1): full:  Colleges,  campuses,  collegiate,  education,  ox, 学长,  Campe, .edu, 学堂, 雄鹿 | no filter:  Colleges,  colleges,  College, College,  campuses,  collegiate,  education, 学长,  ox,  college

## 27. typo / typo-water (dev)

Prompt: She poured a glass of cold watre

Accepted: water
Model's own top-5 next:  and, ., ,,  for, \n\n

- **J++ raw**
  - L20 (rank 1):  water,  Wat,  drink, 的水,  lake, -water, 在水,  W,  hydr,  Wasser
  - L24 (rank 2):  Wat,  WATER, 的水, -water,  Wasser, 在水,  Watson,  Wass, 水上,  drink
  - L28 (rank 58):  drink, b, a,  her, \u,  refresh, f, in,  drinking, for
  - best L20 (rank 1): full:  water,  Wat,  drink, 的水,  lake, -water, 在水,  W,  hydr,  Wasser | no filter:  water,  Water,  Wat,  WATER,  wat, Water,  drink, Wat, water, wat
- **A-lens raw**
  - L20 (rank 6):  drink,  drinking,  thirst,  thirsty,  hydration,  water,  refreshing,  to,  cold,  taste
  - L24 (rank 8):  thirsty,  drink,  thirst,  drinking,  refreshing,  cold,  hydration,  water,  hot,  lemon
  - L28 (rank 5):  drinking,  thirsty,  drink,  thirst,  water,  cold,  refreshing,  tea,  cooling,  refresh
  - best L16 (rank 1): full:  water,  swimming,  pool,  drink,  swim,  cold,  bathing,  wash,  hydration,  drinking | no filter:  water,  swimming,  pool,  drink,  swim,  cold,  bathing,  hydration,  wash,  drinking
- **J++ + A raw**
  - L20 (rank 1):  water,  drink,  drinking,  thirsty,  thirst,  hydration,  drank,  for,  hydr,  in
  - L24 (rank 1):  water,  drink,  thirsty,  drinking,  wat,  thirst,  hydration,  drank,  hydr,  for
  - L28 (rank 7):  drinking,  drink,  refresh,  glass,  thirsty,  thirst,  water,  for,  ice,  glasses
  - best L24 (rank 1): full:  water,  drink,  thirsty,  drinking,  wat,  thirst,  hydration,  drank,  hydr,  for | no filter:  water,  drink,  thirsty,  drinking,  wat,  thirst,  Water,  hydration,  drank,  hydr
- **J++ centred a=1**
  - L20 (rank 32): Wat, 在水,  Vat,  WR,  WATER, vae, 和水,  Watson, pta, ウォーター
  - L24 (rank 40): Wat, 在水, 防水, 水生,  Watkins, 水印,  Vat,  وات,  WATER,  hydrat
  - L28 (rank 177453): for, Q, การ, 4, x, 3, A, ce, She, 6
  - best L4 (rank 1): full: Water, \xe, \x, 水质, 1, \u, -water, wat, 2, 6 | no filter: ,, $(, */, :, ;, \, ~, ~~, $\, @
- **A-lens centred a=1**
  - L20 (rank 162238):  played,  drained, 急, 跌,  dehydration, 折, 嘻,  play,  excited, 吉
  - L24 (rank 167784):  ate,  eat,  hungry,  confused, 炎,  tasted,  eaten,  inflated, 漏,  frustrated
  - L28 (rank 177496):  hungry,  eat,  stopped,  ate,  tired,  eaten,  annoyed,  relaxed,  paused, 吃
  - best L16 (rank 15599): full:  submarines,  schools,  ships,  museums,  boats,  planes,  swim,  pools,  beaches,  play | no filter:  submarines,  schools,  ships,  museums,  boats,  planes,  pools,  swim,  beaches,  play
- **J++ + A (A centred) centred a=1**
  - L20 (rank 7):  hydr,  Wat,  hydration,  thirsty,  drink, 喝,  water, hydrate,  drank, 在水
  - L24 (rank 4):  Wat,  hydr,  WATER,  thirsty,  hydration, 在水, hydrate, 的水,  Watson, 喝
  - L28 (rank 4261): b, for,  refresh,  her, A, t,  cooling, in, f, d
  - best L12 (rank 1): full:  water,  hydr, wat, 水质,  lake, -water,  hydro,  hydration, 水的,  swimming | no filter:  water,  Water,  hydr,  WATER, wat, 水质, water,  Wat,  lake, -water
- **J++ + A (both centred) centred a=1**
  - L20 (rank 2716): Wat, 在水,  hydr, hydrate, 卓, gether, 汀, 王文,  Jat, plotlib
  - L24 (rank 952):  Wat, 在水,  hydrat, 卓, 防水, hydrate,  зат, hydr,  ate,  وات
  - L28 (rank 177542): for, 西城, Q, 3, 1, 4, 2, 6, b, 主
  - best L4 (rank 1): full: Water, wat,  potable, \x, \xe,  Waterloo, -water,  Watts, 水质, 1 | no filter: ,, $(, ~~, */, ~, @, [@, Water, ;, :

## 28. typo / typo-length (test)

Prompt: She measured the table's exact lentgh

Accepted: length
Model's own top-5 next: .,  and, ,,  in, \n\n

- **J++ raw**
  - L20 (rank 2):  Leng,  Length,  LH, s,  and, h, gh,  cm,  Inch,  for
  - L24 (rank 4):  Leng,  LH, L,  Length,  LG, /L,  LF,  LEN,  Lena, $L
  - L28 (rank 11): s, a, th,  with,  height,  using,  width, y, r, t
  - best L12 (rank 1): full:  length, s, ’s,  of,  and, ¹, ²,  Leng, y,  in | no filter:  …, …,  –,  length,  “, s, \n\n, …”,  Length, ’s
- **A-lens raw**
  - L20 (rank 1):  length,  measurement,  height,  measuring,  measure,  dimensions,  size,  ruler,  distance,  scale
  - L24 (rank 3):  measurement,  scale,  length,  measuring,  height,  ruler,  measure,  inch,  inches,  meter
  - L28 (rank 5):  measurement,  height,  measuring,  scale,  length,  width,  inches,  measure,  weight,  inch
  - best L20 (rank 1): full:  length,  measurement,  height,  measuring,  measure,  dimensions,  size,  ruler,  distance,  scale | no filter:  measurement,  length,  height,  measuring,  measure,  dimensions,  size,  measurements,  ruler,  distance
- **J++ + A raw**
  - L20 (rank 1):  length,  measurement,  height,  measuring,  inch,  ruler,  in,  measure,  width,  for
  - L24 (rank 2):  measurement,  length,  measuring,  inch,  measure,  ruler,  scale,  height,  inches,  meter
  - L28 (rank 2):  height,  width,  length,  measurement,  dimensions,  weight,  inch,  thickness,  with,  scale
  - best L20 (rank 1): full:  length,  measurement,  height,  measuring,  inch,  ruler,  in,  measure,  width,  for | no filter:  length,  measurement,  height,  measuring,  inch,  measurements,  ruler,  measure,  in,  width
- **J++ centred a=1**
  - L20 (rank 1115): GH,  LH,  NGH,  Leng, MG,  BH,  PG, MH, s, Kg
  - L24 (rank 57521):  LH, GH,  Leng,  BH, MH, EH, DH,  NGH,  PH,  Geh
  - L28 (rank 177545): s, th, try, 2, with, L, 1, T, ы, 3
  - best L8 (rank 2): full: =length, Length, (length, :length, ², -Length, 的长度, 长度,  lenght, enny | no filter: =length, Length, …”,  Length, ”., ….., …, length, ….,  […]
- **A-lens centred a=1**
  - L20 (rank 13070):  Ago, StringBuilder, 最短,  travelers, 航道, ietta,  civiliz, 軌,  traveled, 隧道
  - L24 (rank 16944): 尺, 航道,  Nina,  sailor,  sailed,  mistaken, Rod, 小数, ape,  Urs
  - L28 (rank 161785): 测量, 测,  measurement, 測, 丈量, 测量的, onest,  measuring,  Galli, 測定
  - best L8 (rank 1): full:  Length, -Length, 长度, 的长度, 全长, 长度的,  LONG,  длина, .getLength, ยาว | no filter:  Length,  length, length, Length, _length, 长度, -Length, -length, 的长度, 全长
- **J++ + A (A centred) centred a=1**
  - L20 (rank 2):  Leng,  Length,  with,  and,  measurement,  of,  Inch,  by, h,  in
  - L24 (rank 12):  Leng,  LH, L, 尺,  LG, /L,  LEN,  Inch,  LENGTH,  Lena
  - L28 (rank 56):  correctly, th, s,  with,  width,  measurement, a,  her,  incorrectly,  using
  - best L12 (rank 1): full:  length, s, ’s,  of,  Leng,  and, ¹,  in, ²,  inch | no filter:  …, …,  –,  length,  Length, s, …”,  “, length, Length
- **J++ + A (both centred) centred a=1**
  - L20 (rank 1242):  ngh, GH, hg,  Nh, 航道, BH, mg, DH, qh, 巴西
  - L24 (rank 39211):  LH, GH,  Leng,  ngh,  Geh,  nh, EH,  neh,  ssh,  BH
  - L28 (rank 177467): s, try, She, 测, Help,  incorrectly,  correctly, th, rome, onest
  - best L8 (rank 1): full: Length, =length, -Length, (length, :length, 长度, 的长度, 长度的,  длина, .Length | no filter: Length,  Length, length, =length,  length, -Length, (length, :length, -length, 长度

## 29. typo / typo-level (dev)

Prompt: The water rose to a dangerous levell

Accepted: level
Model's own top-5 next: ,, ., ast, ine,  and

- **J++ raw**
  - L20 (rank 8):  water, vl, 水位, aval, arl, cm, oll, ss,  Level, ock
  - L24 (rank 9): VL,  LL,  LV, LLL, TL, L, RL, NL,  Level, LLLL
  - L28 (rank 39): in, h, C, v, A, f, z, k, le, x
  - best L16 (rank 1): full:  Level, water, oll, 水位,  LL, LV,  Vall, LLL, ish, VL | no filter:  Level, water, oll, 水位,  Water,  water,  LL, LV, LL,  Vall
- **A-lens raw**
  - L20 (rank 232):  drowning,  danger,  flood,  water,  flooding,  sink,  storm,  tide,  flooded,  sea
  - L24 (rank 29):  flood,  flooding,  flooded,  tide,  drowning,  danger,  tsunami,  sea,  storm,  stopped
  - L28 (rank 4):  flooding,  flood,  flooded,  level,  water,  swimming,  drowning,  disaster,  land,  danger
  - best L28 (rank 4): full:  flooding,  flood,  flooded,  level,  water,  swimming,  drowning,  disaster,  land,  danger | no filter:  flooding,  flood,  flooded,  level,  water,  swimming,  drowning,  disaster,  land,  danger
- **J++ + A raw**
  - L20 (rank 37):  water,  flood,  sea,  lake,  drowning,  sink,  flooded,  ocean,  flooding,  boat
  - L24 (rank 3):  water,  flood,  level,  flooded,  lake,  flooding,  in,  leve,  at,  sea
  - L28 (rank 1):  level,  flood,  water,  flooding,  floor,  fire,  land,  line,  danger,  fall
  - best L28 (rank 1): full:  level,  flood,  water,  flooding,  floor,  fire,  land,  line,  danger,  fall | no filter:  level,  flood,  water,  flooding,  levels,  floor,  fire,  land,  line,  danger
- **J++ centred a=1**
  - L20 (rank 80163): VL, r,  during, arl, nl, cm, I, cms, c, attel
  - L24 (rank 130394): VL, NL, LL, TML,  JL, vell, TL, QL, SSL, LLL
  - L28 (rank 143703): 2, 1, 3, T, C, H, I, K, P, A
  - best L4 (rank 51): full: 2, 1, 3, ings, 0, 6, 4, 7, 5, 8 | no filter: ,, ..\, ~, \, ., ."., .\, 2, 1, '.
- **A-lens centred a=1**
  - L20 (rank 154114):  intercepted,  exercised,  inherited,  suffered,  Irland,  Baltic,  died,  stopped,  prevented,  inhibited
  - L24 (rank 174349):  stopped,  suffered,  ratified,  aborted,  collided,  dropped,  relocated,  exercised,  collapsed,  prevented
  - L28 (rank 83038):  landed,  flooded,  discontinued,  ended,  lands,  migrated,  suffered,  attacked,  stopped,  dropped
  - best L8 (rank 123): full: -high, 宇文, .high, 旱, High, 过高, 鲁,  بالات,  stopped, Sky | no filter: -high, 宇文, .high, 旱, 过高, High, 鲁,  بالات,  stopped, Sky
- **J++ + A (A centred) centred a=1**
  - L20 (rank 154): h, vl,  on,  in,  during,  water, ss, lood, cm,  Platt
  - L24 (rank 73): VL, I,  LL, (Level, vell,  JL,  Isl, LLLL,  LV,  Vall
  - L28 (rank 93): in, A, f, H, v, C, 1, and, I, le
  - best L8 (rank 1): full:  level, ings,  water,  height, ’s, 水位, ’d, -level,  overflow,  pudd | no filter:  level, ings, …,  water,  height,  “,  …, …”,  levels, ’s
- **J++ + A (both centred) centred a=1**
  - L20 (rank 142412):  Platt,  during, I, vand, VL,  Schles, iland,  Irland, ings, amal
  - L24 (rank 171044): VL, vell, I,  Vall,  Isl,  JL,  Lowell,  rall, nl,  suffered
  - L28 (rank 137269): 1, I, 2, A, H, T, 3, F, 0, O
  - best L4 (rank 12): full: 2, r, -level, 0, 1, 3, 7, \r, 6, ings | no filter: ,, ~, \, ~~, ."., `., ..\, ., "., 2

## 30. typo / typo-person (test)

Prompt: She was the last perosn

Accepted: person
Model's own top-5 next:  to,  I,  in,  who,  of

- **J++ raw**
  - L20 (rank 5):  of,  who,  last,  PN,  Person,  PS,  in,  PP,  whom,  on
  - L24 (rank 2):  who,  Person,  PN,  ever, (Person,  Persona,  to,  in,  human,  whom
  - L28 (rank 9):  alive,  who,  whom,  contact,  standing,  to,  of,  leave,  person,  contacted
  - best L24 (rank 2): full:  who,  Person,  PN,  ever, (Person,  Persona,  to,  in,  human,  whom | no filter:  who,  Person,  PN,  ever, (Person,  Persona,  to,  in, Person,  human
- **A-lens raw**
  - L20 (rank 4):  alive,  to,  death,  person,  suicide,  dying,  hope,  died,  breath,  Alice
  - L24 (rank 2):  alive,  person,  suicide,  dying,  marriage,  diary,  to,  survivor,  climbing,  name
  - L28 (rank 2):  alive,  person,  to,  death,  standing,  dying,  suicide,  dead,  ghost,  name
  - best L28 (rank 2): full:  alive,  person,  to,  death,  standing,  dying,  suicide,  dead,  ghost,  name | no filter:  alive,  person,  to,  dying,  death,  standing,  suicide,  dead,  ghost,  name
- **J++ + A raw**
  - L20 (rank 2):  who,  person,  of,  last,  to,  death,  alive,  in,  human,  hope
  - L24 (rank 2):  who,  person,  to,  alive,  ever,  human,  in,  last,  survivor,  name
  - L28 (rank 3):  alive,  standing,  to,  person,  who,  death,  stand,  leave,  of,  left
  - best L12 (rank 1): full:  who,  person,  alive,  last,  to,  woman,  of,  someone,  she,  died | no filter:  person,  who,  alive,  last,  to,  woman,  of,  someone,  she,  died
- **J++ centred a=1**
  - L20 (rank 5): 君, HN,  DN,  KN,  Person, FN,  Personnel,  who,  GN, RN
  - L24 (rank 22191):  DN,  Fn, 君,  Aaron,  Fan, HN, esn,  Nathan,  Lynn, Arn
  - L28 (rank 148579):  contacted, 留下的,  đứng, alive,  asked, 留下,  interviewed,  stood, 留下了, 见人
  - best L20 (rank 5): full: 君, HN,  DN,  KN,  Person, FN,  Personnel,  who,  GN, RN | no filter: 君,  @, HN,  DN,  ©,  #, DN,  KN,  Person, FN
- **A-lens centred a=1**
  - L20 (rank 1747):  awake,  alive,  trustworthy,  trusted,  breathe, 死亡,  breathing,  taped,  hugged,  cared
  - L24 (rank 17385):  hugged,  awake,  alone,  trustworthy,  evacuate,  tasted,  overwhelmed,  alive,  saved,  interviewed
  - L28 (rank 86949):  touched,  standing,  alive,  contacted,  removed,  left,  stood,  alone,  trusted,  relieved
  - best L12 (rank 767): full:  cared,  trusted,  searched,  donate,  survive,  hunted,  hugged,  retrieve,  retrieved,  owned | no filter:  cared,  trusted,  searched,  donate,  hunted,  survive,  hugged,  retrieve,  retrieved,  owned
- **J++ + A (A centred) centred a=1**
  - L20 (rank 9):  who,  of,  last,  in,  whom,  to,  alive,  with,  Person,  on
  - L24 (rank 8):  who,  alive,  ever,  to,  seen,  allowed,  in,  Person,  whom,  on
  - L28 (rank 130):  alive,  standing,  contacted,  who,  leave,  contact,  leaving,  interviewed,  to,  seen
  - best L4 (rank 4): full: \u,  persons,  Persona, /person, \b,  vn, -person,  in,  on, (Person | no filter: --,  --, \u,  ``,  persons,  Persona, /person,  &,  \,  #
- **J++ + A (both centred) centred a=1**
  - L20 (rank 21):  alive,  who,  breath,  breathing,  breathe,  behind, HN, 陪,  with,  whom
  - L24 (rank 22574):  interviewed,  alive,  who,  seen,  contacted,  responsible,  cared,  Lynn,  expected,  awake
  - L28 (rank 134028):  contacted,  alive,  touched,  stood,  interviewed,  asked,  seen,  standing, 留下的, 留下
  - best L4 (rank 6): full: \u,  Persona, /person, \b, \S, Person, \t, -person, avn, \n | no filter: \, \u, {\, \$, +\, /\, \\, /person,  Persona, $\

