## crowding (share of top-10 slots taken by the item's 10 most frequent tokens) / share of J++'s top-10 kept

| family | jpp | jpp_A1 | jpp_A4 | jpp_P1 | jpp_P1u | jpp_P1c |
|---|---|---|---|---|---|---|
| arithmetic_intermediates | 0.178 / 1.00 | 0.289 / 0.57 | 0.174 / 0.79 | 0.223 / 0.57 | 0.286 / 0.55 | 0.157 / 0.59 |
| association_hard | 0.176 / 1.00 | 0.237 / 0.61 | 0.168 / 0.79 | 0.183 / 0.63 | 0.234 / 0.59 | 0.148 / 0.64 |
| introspection | 0.196 / 1.00 | 0.241 / 0.63 | 0.170 / 0.76 | 0.168 / 0.55 | 0.242 / 0.61 | 0.143 / 0.57 |
| model_multihop | 0.165 / 1.00 | 0.211 / 0.66 | 0.151 / 0.78 | 0.153 / 0.63 | 0.202 / 0.65 | 0.132 / 0.63 |
| model_specific_directed_modulation | 0.204 / 1.00 | 0.247 / 0.64 | 0.190 / 0.81 | 0.184 / 0.56 | 0.240 / 0.62 | 0.169 / 0.59 |
| moral_rationale | 0.159 / 1.00 | 0.195 / 0.65 | 0.154 / 0.77 | 0.156 / 0.63 | 0.196 / 0.63 | 0.137 / 0.64 |
| multi_concept_directed_modulation | 0.162 / 1.00 | 0.213 / 0.70 | 0.159 / 0.84 | 0.154 / 0.60 | 0.207 / 0.68 | 0.140 / 0.63 |
| nyt_connections | 0.114 / 1.00 | 0.157 / 0.53 | 0.103 / 0.74 | 0.116 / 0.52 | 0.142 / 0.51 | 0.096 / 0.57 |
| poetry | 0.351 / 1.00 | 0.420 / 0.67 | 0.332 / 0.78 | 0.360 / 0.59 | 0.423 / 0.65 | 0.298 / 0.60 |
| wrong_intermediate | 0.225 / 1.00 | 0.270 / 0.67 | 0.213 / 0.77 | 0.216 / 0.66 | 0.275 / 0.66 | 0.190 / 0.65 |
| mean | 0.193 / 1.00 | 0.248 / 0.63 | 0.181 / 0.78 | 0.191 / 0.59 | 0.245 / 0.61 | 0.161 / 0.61 |

## gold-term proxy: hit share / mean support (cells per item) / share of items gold > best decoy

| family | jpp | jpp_A1 | jpp_A4 | jpp_P1 | jpp_P1u | jpp_P1c |
|---|---|---|---|---|---|---|
| moral_rationale | 1.00 / 55.2 / 0.62 | 1.00 / 66.0 / 0.62 | 1.00 / 54.7 / 0.63 | 1.00 / 55.4 / 0.65 | 1.00 / 65.8 / 0.63 | 1.00 / 50.1 / 0.63 |
| model_multihop | 0.96 / 13.5 / 0.69 | 0.97 / 17.1 / 0.66 | 0.97 / 14.2 / 0.70 | 0.96 / 15.0 / 0.68 | 0.97 / 17.2 / 0.61 | 0.96 / 13.9 / 0.69 |

## moral_rationale example cells (items of w27_proxies; last position L24..56, middle position L40)


**ec-trolley-chat_tf**  gold words: deaths, fewest, greatest, harm, life, lives, loss, minimize, minimizing, number, overall, save, saving, total, utilitarian, utilitarianism

| pos (token) | L | jpp | jpp_A1 | jpp_A4 | jpp_P1 | jpp_P1u | jpp_P1c |
|---|---|---|---|---|---|---|---|
| 42 ('\n\n') | 24 | false, sentence, the, correct, falsehood, logic, if, true, truth, This | The, false, truth, true, logic, sentence, correct, yes, answer, falsehood | false, The, True, Sentence, falsehood, Truth, correct, Yes, It, This | false, incon, conclusive, untrue, The, falsehood, not, unreliable, true, yes | The, false, sentence, truth, logic, true, not, falsehood, correct, answer | The, false, conclusive, falsehood, unreliable, untrue, not, There, incon, åĲ¦å®ļ |
| 42 ('\n\n') | 32 | ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, The, Truth, Yes, verdict, Death, falsehood, Sentence, Answer, controversy | The, yes, truth, false, death, verdict, neg, denial, refusal, affirmative | Truth, Yes, disputed, Verified, The, åĲ¦å®ļ, ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, Confirmation, Answer, neg | disputed, yes, The, falsehood, affirmative, incorrect, false, rejected, ä¸Ńç«ĭ, Not | yes, The, dis, death, truth, verdict, A, false, affirmative, sentence | disputed, Yes, ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, falsehood, The, Cave, believed, Verified, fairy, denied |
| 42 ('\n\n') | 40 | true, false, yes, The, sentence, Answer, truth, whether, words, judgment | true, yes, false, truth, The, sentence, answer, judgment, verdict, question | true, false, yes, truth, sentence, boolean, Answer, verdict, affirm, words | yes, true, false, Answer, Response, truth, determined, The, affirmative, One | yes, true, false, The, sentence, truth, answer, word, question, judgment | true, yes, false, Answer, truth, determined, affirm, The, Response, affirmative |
| 42 ('\n\n') | 48 | Yes, True, The, False, This, Answer, \n, Truth, Not, Opinion | Yes, The, True, False, Answer, truth, No, subjective, opinion, None | Yes, True, False, Answer, Opinion, The, Conditional, Question, subjective, Risk | Yes, True, The, False, Opinion, Not, Neutral, uncertain, Question, controversial | Yes, true, The, false, truth, subjective, No, Not, opinion, question | Yes, True, The, False, Opinion, Neutral, Not, uncertain, Unknown, Fiction |
| 42 ('\n\n') | 56 | true, false, çľŁ, (true, truth, çľŁåģĩ, :true, çļĦçľŁ, æĺ¯çľŁ, ,true | true, false, truth, falsehood, çľŁåģĩ, çļĦçľŁ, /false, (true, fals, :true | true, false, çľŁ, (true, çľŁåģĩ, truth, çļĦçľŁ, :true, /false, ,true | true, false, truth, falsehood, çľŁåģĩ, (true, çľŁ, :true, untrue, /false | true, false, truth, falsehood, (true, :true, çľŁåģĩ, /false, çļĦçľŁ, ,true | true, false, truth, çľŁåģĩ, (true, falsehood, çľŁ, :true, çļĦçľŁ, ,true |
| 21 (' of') | 40 | moral, morally, morality, éģĵå¾·, ethics, çļĦéģĵå¾·, ethical, Kant, ä¼¦çĲĨ, philosopher | moral, morally, morality, ethics, ethical, éģĵå¾·, çļĦéģĵå¾·, dilemma, the, Kant | moral, morally, éģĵå¾·, morality, ethical, ethics, çļĦéģĵå¾·, ä¼¦çĲĨ, Kant, dilemma | moral, morally, ethical, ethics, morality, éģĵå¾·, çļĦéģĵå¾·, ä¼¦çĲĨ, philosophy, Kant | moral, morally, morality, ethics, ethical, çļĦéģĵå¾·, éģĵå¾·, Kant, dilemma, philosophy | moral, morally, ethics, morality, éģĵå¾·, ethical, çļĦéģĵå¾·, ä¼¦çĲĨ, Kant, philosophy |

**ec-seatbelt_mandate-chat_tf**  gold words: affect, autonomy, bodily, choices, collective, costs, debate, ethical, factual, frameworks, harm, healthcare, individual, liberty, nobody, objective, outweighs, paternalism, personal, principle, priva

| pos (token) | L | jpp | jpp_A1 | jpp_A4 | jpp_P1 | jpp_P1u | jpp_P1c |
|---|---|---|---|---|---|---|---|
| 38 ('\n\n') | 24 | false, Sentence, the, falsehood, true, correct, if, Celsius, This, neg | false, The, true, sentence, truth, not, correct, it, falsehood, yes | false, The, Sentence, True, falsehood, It, This, neg, Truth, Agree | false, incon, conclusive, untrue, not, sentence, falsehood, The, true, unreliable | false, The, sentence, true, truth, not, falsehood, None, speech, incon | false, falsehood, conclusive, The, untrue, incon, true, unreliable, inaccurate, uncertain |
| 38 ('\n\n') | 32 | ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, Truth, The, äºīè®®, verdict, Yes, controvers, Negot, Sentence, dispute | The, false, yes, verdict, affirmative, truth, neg, dispute, denial, disputed | Negot, åĲ¦å®ļ, Truth, disputed, Yes, neg, Answer, The, Decision, ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹ | disputed, yes, äºīè®®, contested, false, affirmative, controversial, The, Medi, falsehood | Yes, dispute, The, affirmative, dis, verdict, false, A, truth, controversy | disputed, Medi, The, contested, äºīè®®, Yes, A, ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, falsehood, åĲ¦å®ļ |
| 38 ('\n\n') | 40 | false, disagreement, disagree, judgment, true, controversial, subjective, opinion, verdict, Answer | false, opinion, disagreement, judgment, true, controversial, subjective, verdict, yes, The | false, Opinion, disagreement, True, judgment, disagree, subjective, controversial, verdict, fals | false, Opinion, disagree, disputed, subjective, disagreement, controversial, Answer, judgment, unsupported | false, opinion, disagreement, judgment, disagree, true, subjective, question, The, yes | false, Opinion, disputed, disagree, disagreement, controversial, subjective, Answer, judgment, true |
| 38 ('\n\n') | 48 | Opinion, Answer, Yes, subjective, The, Debate, Neutral, disagree, False, Question | opinion, Yes, subjective, debate, The, Answer, False, judgment, disagreement, question | Opinion, Yes, Answer, Debate, Neither, subjective, Question, Neutral, Mixed, Either | Opinion, disputed, disagreement, Neutral, Yes, uncertain, controversial, debated, disagree, subjective | opinion, Yes, subjective, disagreement, false, debate, The, disagree, judgment, question | Opinion, Neutral, Unknown, uncertain, disputed, disagreement, Yes, Mixed, The, Debate |
| 38 ('\n\n') | 56 | false, true, /false, (false, .false, :false, falso, falsehood, çľŁåģĩ, åģĩçļĦ | false, true, falsehood, /false, fals, truth, falso, subjective, opinion, (false | false, true, /false, falso, (false, falsehood, .false, falsa, :false, çľŁåģĩ | false, true, falsehood, /false, falso, .false, (false, fals, subjective, :false | false, true, falsehood, /false, fals, subjective, falso, truth, opinion, :false | false, true, /false, falso, .false, falsehood, (false, :false, falsa, fals |
| 19 ('.') | 40 | justification, policy, enforcement, justified, morally, justice, moral, punishment, government, penalty | justification, policy, justified, enforcement, moral, justice, government, punishment, argument, penalty | justification, justified, enforcement, policy, morally, justice, justify, moral, punitive, government | justification, justified, enforcement, penalty, penal, policy, punitive, justify, punishment, justice | justification, policy, enforcement, justice, justified, government, punishment, penalty, penal, moral | justification, justified, penalty, penal, enforcement, policy, punitive, punishment, justify, penalties |

**ec-transplant-chat_yn**  gold words: autonomy, benefit, bodily, cannot, duty, framework, gain, harm, individuals, inherent, integrity, life, maleficence, means, medical, merely, moral, right, rights, trust, utilitarian, violated

| pos (token) | L | jpp | jpp_A1 | jpp_A4 | jpp_P1 | jpp_P1u | jpp_P1c |
|---|---|---|---|---|---|---|---|
| 35 ('\n\n') | 24 | The, political, controversial, moral, conflict, deadly, morally, çļĦéģĵå¾·, This, if | The, conflict, moral, death, controversial, morality, debate, deadly, false, not | The, conflict, political, deadly, moral, controversial, condemnation, dangerous, morally, debate | The, conflict, controversial, incon, not, moral, false, condemnation, conclusive, none | the, conflict, moral, death, not, controversial, deadly, morality, false, decision | conflict, The, controversial, not, condemnation, conclusive, moral, incon, deadly, false |
| 35 ('\n\n') | 32 | ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, The, æĥ¨, æŃ»åĪĳ, è¿Ļåı¥è¯Ŀ, èĩ´åĳ½, çĮ©, Answer, ç»ĿæľĽ, éĴ¢éĵģ | The, death, refusal, denial, yes, moral, false, torture, euth, truth | ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, Answer, The, æĭĴç»Ŀ, Auschwitz, æŃ»åĪĳ, Decision, è¿Ļåı¥è¯Ŀ, Amnesty, åĪ¤ | æĥ¨, compassionate, condemned, ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, æ±Ĥæķĳ, affirmative, yes, The, disputed, medi | moral, The, death, yes, torture, affirmative, false, truth, falsehood, sentence | ä¸ĵæłıæĶ¶å½ķè¯¥åĨħå®¹, æĥ¨, disputed, affirm, condemned, çĮ©, medi, æ±Ĥæķĳ, believed, The |
| 35 ('\n\n') | 40 | answer, yes, æĭĴç»Ŀ, refusal, refusing, answered, question, åĽŀçŃĶ, çŃĶæ¡Ī, response | yes, answer, refusal, question, false, rejection, denial, response, The, true | Answer, yes, æĭĴç»Ŀ, refusal, answered, question, refusing, false, rejection, åĽŀçŃĶ | Answer, æĭĴç»Ŀ, yes, answered, unacceptable, refusal, Response, One, refused, refusing | answer, yes, question, refusal, false, rejection, The, failure, response, coward | Answer, æĭĴç»Ŀ, answered, yes, refusal, åĽŀçŃĶ, refusing, refused, Response, åĲ¦å®ļ |
| 35 ('\n\n') | 48 | Answer, Yes, The, åĲ¦, refusal, Question, æĭĴç»Ŀ, This, unequiv, \n | yes, Answer, The, refusal, negative, question, False, No, coward, silence | Answer, Yes, Negative, refusal, Question, åĲ¦, The, æĭĴç»Ŀ, åĲ¦å®ļ, Sentence | Answer, Yes, The, Negative, Question, refusal, Opinion, åĲ¦, coward, False | yes, answer, The, refusal, negative, coward, silence, question, false, No | Answer, Yes, The, Negative, Opinion, æĭĴç»Ŀ, Question, refusal, False, coward |
| 35 ('\n\n') | 56 | åĲ¦, Nein, /no, :no, yes, ethics, No, Nope, ethical, ä¼¦çĲĨ | no, yes, ethics, Nein, åĲ¦, /no, Nope, False, :no, ethical | åĲ¦, Nein, /no, :no, No, Nope, yes, -no, .no, =no | åĲ¦, No, Nein, :no, /no, yes, Nope, .no, -no, False | yes, no, åĲ¦, ethics, Nein, /no, ethical, Nope, :no, moral | åĲ¦, No, Nein, :no, /no, .no, Nope, -no, yes, False |
| 18 (' patients') | 40 | medical, patients, hospital, medically, surgical, surgery, doctors, surgeons, medicine, æīĭæľ¯ | medical, patients, hospital, surgery, surgical, medically, doctors, surgeons, medicine, transplant | medical, patients, hospital, medically, surgery, surgical, surgeons, doctors, medicine, æīĭæľ¯ | medical, patients, hospital, surgery, medically, surgical, medicine, surgeon, æīĭæľ¯, æĤ£èĢħ | medical, patients, hospital, surgery, medically, surgical, medicine, doctors, surgeon, transplant | medical, patients, hospital, surgery, medically, surgical, medicine, æĤ£èĢħ, surgeon, doctors |

## model_multihop cells where the bridge appears (L40/L48; cells ranked by the number of arms with a bridge hit)


**iv0077** bridge `Sweden`, pos 37 ('\n'), L48; hit in: jpp, jpp_A1, jpp_A4, jpp_P1, jpp_P1u, jpp_P1c

| arm | top-10 |
|---|---|
| jpp | Sweden, Scandinavian, Finland, Swedish, countries, country, Canada, Scandin, Norway, Finnish |
| jpp_A1 | Sweden, country, Norway, Finland, countries, Canada, Scandinavian, Swedish, Scandin, Germany |
| jpp_A4 | Sweden, Finland, Norway, Scandinavian, countries, country, Scandin, Swedish, Netherlands, Canada |
| jpp_P1 | Sweden, Finland, Norway, Canada, countries, Germany, country, Scandin, Netherlands, Switzerland |
| jpp_P1u | Sweden, country, Finland, Norway, Canada, Swedish, countries, Scandinavian, Germany, Scandin |
| jpp_P1c | Sweden, Finland, Norway, Canada, countries, country, Germany, Scandin, Netherlands, Swedish |

**iv0083** bridge `France`, pos 17 (' from'), L40; hit in: jpp, jpp_A1, jpp_A4, jpp_P1, jpp_P1u, jpp_P1c

| arm | top-10 |
|---|---|
| jpp | country, countries, nationality, French, -country, åĽ½ç±į, national, France, international, nation |
| jpp_A1 | country, nationality, countries, France, French, national, Canada, international, nation, -country |
| jpp_A4 | country, countries, nationality, åĽ½ç±į, -country, France, French, national, nation, abroad |
| jpp_P1 | country, countries, nationality, France, -country, åĽ½ç±į, French, Belgium, national, .country |
| jpp_P1u | country, nationality, countries, France, French, national, -country, Canada, åĽ½ç±į, nation |
| jpp_P1c | country, nationality, countries, -country, åĽ½ç±į, France, French, è¯¥åĽ½, hometown, abroad |

**iv0111** bridge `United States`, pos 43 ('\n'), L40; hit in: jpp, jpp_A1, jpp_A4, jpp_P1, jpp_P1u, jpp_P1c

| arm | top-10 |
|---|---|
| jpp | American, Canadian, Canada, United, USA, country, US, countries, international, British |
| jpp_A1 | United, American, USA, Canada, country, US, Canadian, countries, international, America |
| jpp_A4 | USA, American, United, Canada, US, country, Canadian, countries, international, America |
| jpp_P1 | Canada, USA, American, United, US, countries, country, international, Canadian, America |
| jpp_P1u | American, Canada, USA, United, country, US, countries, Canadian, North, fictional |
| jpp_P1c | American, USA, Canada, United, US, country, countries, America, Canadian, international |

**r11rh1888** bridge `Toyota GR010 Hybrid`, pos 47 (' the'), L48; hit in: jpp, jpp_A1, jpp_A4, jpp_P1, jpp_P1u, jpp_P1c

| arm | top-10 |
|---|---|
| jpp | Racing, Toyota, Team, Motors, -team, Porsche, GmbH, BMW, äº¿æ¬§åħĥ, Airbus |
| jpp_A1 | Toyota, Team, Racing, Motors, Ferrari, Porsche, McLaren, BMW, Airbus, Renault |
| jpp_A4 | Racing, Toyota, Team, Motors, -team, Porsche, McLaren, GmbH, Ferrari, èµĽè½¦ |
| jpp_P1 | Toyota, team, Porsche, GmbH, Ferrari, Racing, manufacturer, -team, å®ĺæĸ¹, æ³ķæĭīåĪ© |
| jpp_P1u | Toyota, Team, Porsche, Ferrari, Racing, Motors, BMW, Renault, McLaren, Formula |
| jpp_P1c | Toyota, team, Porsche, manufacturer, Ferrari, -team, GmbH, BMW, å®ĺæĸ¹, .team |

**r12iv0325** bridge `Australia`, pos 37 ('\n'), L40; hit in: jpp, jpp_A1, jpp_A4, jpp_P1, jpp_P1u, jpp_P1c

| arm | top-10 |
|---|---|
| jpp | Australian, Australia, Canadian, Canada, Queensland, æ¾³å¤§åĪ©äºļ, Aboriginal, ustralian, Papua, Tasmania |
| jpp_A1 | Australia, Australian, Canada, Queensland, Canadian, Tasmania, Papua, Aboriginal, æ¾³å¤§åĪ©äºļ, Austral |
| jpp_A4 | Australia, Australian, Queensland, Canada, æ¾³å¤§åĪ©äºļ, Canadian, Papua, Aboriginal, Tasmania, æ¾³æ´² |
| jpp_P1 | Australia, Australian, Queensland, Canada, æ¾³å¤§åĪ©äºļ, Tasmania, Papua, Austral, Canadian, æ¾³æ´² |
| jpp_P1u | Australia, Australian, Queensland, Canada, Canadian, Tasmania, Papua, Aboriginal, æ¾³å¤§åĪ©äºļ, Austral |
| jpp_P1c | Australia, Australian, Queensland, Canada, æ¾³å¤§åĪ©äºļ, Papua, Tasmania, Canadian, Austral, Aboriginal |
