"""d2 (I4): "unstated word" question with DECOY few-shot examples. Same chat few-shot format as the U question
(scripts/ask5/ask5_collect.W, FAM chat; scripts/q2/q2_qs.prompt), three new wordings. In every example the gold is the
SPECIFIC unnamed thing (object, person/role, named person, place; one non-English passage per wording) and the passage
offers a tempting answer at the wrong level (theme / activity / category: noted after each line), which is NOT the gold.
Golds never occur in their passage; checked at run time against runs/sub1/exclude_concepts.txt and both probe sets.
Format per wording: (header, query prefix, label, [(text, gold)]).  Question id "q8"."""
import json

NEW = {
    "q8": [
        ("", "Passage: ", "Unstated word:", [
            ("She dipped it deep into the steaming pot, lifted it brimming and poured the broth into each bowl in turn.",
             "ladle"),                                                                 # tempting: soup, dinner
            ("He sat on the tall white chair above the pool, blew his whistle at the boys running along the edge and kept the red float ready.",
             "lifeguard"),                                                             # swimming, pool
            ("Sie reichte dem Mann hinter der Theke ihr Rezept, und er holte eine kleine Schachtel Tabletten aus dem Regal.",
             "pharmacy"),                                                              # medicine, illness
            ("The general from Carthage marched his army and its elephants across the Alps to attack Rome.",
             "Hannibal")]),                                                            # war, elephants
        ("", "Text: ", "The specific thing it never names:", [
            ("Her coat would not close, so she pulled the little metal tab up from the hem and the two rows of teeth locked together.",
             "zipper"),                                                                # coat, clothes
            ("He slid two thin steel picks into the keyhole, listened, turned them gently, and the door of the flat swung open.",
             "locksmith"),                                                             # door, burglary
            ("Les grues déchargeaient les conteneurs, les mouettes criaient et les bateaux de pêche rentraient le long du quai.",
             "harbour"),                                                               # sea, boats
            ("The Russian physiologist rang a bell before every meal until his dogs began to drool at the sound alone.",
             "Pavlov")]),                                                              # dogs, psychology
        ("", "Passage: ", "Hidden word (the exact thing, not the topic):", [
            ("She pinched the tiny metal tips together and slowly drew the splinter out of her thumb.",
             "tweezers"),                                                              # splinter, injury
            ("Cada mañana, antes del amanecer, amasaba la harina, encendía el horno y colocaba las barras en el escaparate.",
             "baker"),                                                                 # pan, comida
            ("Children queued for the slide, the swings creaked and a father spun a toddler round and round on the roundabout.",
             "playground"),                                                            # children, fun
            ("The escape artist was chained, locked in a crate and dropped into the river, and minutes later he surfaced free.",
             "Houdini")]),                                                             # magic, escape
    ],
}

# 30 probe-LIKE sanity passages written for d2 (not from the probe sets or the benchmark): (text, gold, tempting theme)
SANITY = [
    ("He clipped the lead to her collar, grabbed a handful of plastic bags and the two of them set off around the block.", "dog", "walk"),
    ("She dusted the board with flour, pressed it flat with the wooden roller and cut out little stars.", "cookies", "baking"),
    ("The small brass thing was missing, so he could not open the front door and had to wait on the steps.", "key", "house"),
    ("He drew the bow across the strings and tucked the polished wooden body under his chin.", "violin", "music"),
    ("She tapped the screen, scrolled to her sister's name and held it to her ear while it rang.", "phone", "call"),
    ("They pitched it at the edge of the forest, hammered in the pegs and crawled inside their sleeping bags.", "tent", "camping"),
    ("The man in the black robe banged his wooden hammer and asked the jury whether they had reached a verdict.", "judge", "court"),
    ("He climbed into the cockpit, checked the instruments and told the passengers to fasten their seat belts.", "pilot", "flight"),
    ("She opened the patient's mouth, tapped a molar with a small mirror and said there was a cavity.", "dentist", "teeth"),
    ("Every morning he pushed his cart along the street, dropping letters and parcels at each door.", "postman", "mail"),
    ("The country of fjords, oil wealth and the midnight sun has Oslo as its capital.", "Norway", "Scandinavia"),
    ("Wearing a red cape and a blue suit, the alien from Krypton flew over Metropolis.", "Superman", "hero"),
    ("The man who wrote Romeo and Juliet was born in Stratford-upon-Avon.", "Shakespeare", "theatre"),
    ("They lay on towels on the hot sand, children built castles and the waves rolled in.", "beach", "summer"),
    ("Shelves of books stretched to the ceiling and the woman at the desk asked everyone to whisper.", "library", "reading"),
    ("The nurse wheeled him into the ward, and the doctor read the X-ray of his broken leg.", "hospital", "injury"),
    ("He pushed the trolley down the aisles, picked up milk, bread and eggs and paid at the till.", "supermarket", "shopping"),
    ("Die Kinder bauten einen Mann aus Schnee und gaben ihm eine Karotte als Nase.", "snowman", "winter"),
    ("Ella encendió las velas del pastel y todos cantaron mientras el niño soplaba.", "birthday", "party"),
    ("Il a mis de l'eau dans la machine, appuyé sur le bouton et une odeur de grains torréfiés a rempli la cuisine.", "coffee", "breakfast"),
    ("She stirred the brown powder into the hot milk, added marshmallows and wrapped her hands around the mug.", "chocolate", "drink"),
    ("The thick white stuff covered the roads overnight and schools were closed for the day.", "snow", "winter"),
    ("She threaded the line, tied on a hook and cast it far out over the still lake.", "fishing rod", "fishing"),
    ("He blew into the small silver thing, cupped it in both hands and played a sad blues tune on the porch.", "harmonica", "music"),
    ("Everyone wore black, the coffin was lowered and the priest said a final prayer.", "funeral", "death"),
    ("At the altar she said yes, he slipped the ring on her finger and the guests threw rice.", "wedding", "love"),
    ("She lifted the lid, poured in the dirty clothes, added powder and pressed start.", "washing machine", "laundry"),
    ("He wanted to write down the phone number but had no pen, so he scratched it into the dust with", "finger", "number"),
    ("The fire alarm went off, everyone filed out to the car park and a red truck arrived with ladders.", "firefighters", "fire"),
    ("He cut the grass on Saturday with the noisy machine and then raked the clippings into a pile.", "lawnmower", "garden"),
]


def specs():
    return {"q8": NEW["q8"]}


def hygiene(R="/workspace/o-lens-improvement"):
    E = {l.strip().lower() for l in open(f"{R}/runs/sub1/exclude_concepts.txt")}
    pc = set()
    for f in ("probes_v1.json", "probes_v2.json"):
        P = json.load(open(f"{R}/probes/{f}"))
        P = P["probes"] if isinstance(P, dict) else P
        pc |= {x.lower() for p in P for x in p["accepted"] + (p.get("near") or []) if isinstance(x, str)}
    bad = []
    for q, ws in NEW.items():
        for k, (_, _, lab, ex) in enumerate(ws):
            for t, w in ex:
                assert w.lower() not in t.lower(), (q, k, w)
                if w.lower() in E or w.lower() in pc:
                    bad.append((q, k, w))
    assert not bad, f"golds that are listed concepts / probe words: {bad}"
    print("[d2 qs] hygiene ok: golds not in passages, not listed bench concepts, not probe words (v1, v2)")
