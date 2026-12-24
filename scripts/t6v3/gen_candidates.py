"""v3 candidates (easier crossed two-hop pairs): data_places.txt, data_more.txt and the lists below -> probes/twohop_pairs_v3_candidates.json.
Country table and relation strings come from scripts/t6v2/gen_candidates.py. Hub, stdlib. Prints what was dropped and why."""
import hashlib, json, re, sys
from collections import Counter
R = "/workspace/o-lens-improvement"
src = open(f"{R}/scripts/t6v2/gen_candidates.py").read()
exec(src[src.index("CT='''"):src.index("THE={")])          # C (country table), REL
USED = {p["subject"].lower() for v in ("v1", "v2") for p in json.load(open(f"{R}/probes/twohop_pairs_{v}_candidates.json"))}
LET, SW = "has a name that starts with the letter", "starts with the letter"
THEC = {"Netherlands", "United States", "United Arab Emirates", "Czech Republic", "Philippines", "Dominican Republic"}
raw, drops = [], []


def add(f, s, ra, rb, a, b, r2, aa, ab, m, note=""):
    raw.append(dict(f=f, s=s, ra=ra, rb=rb, a=a, b=b, r2=r2, aa=aa, ab=ab, m=m, note=note))


def letter(al):
    """keep the aliases with the main alias's initial, so that the letter is right for every accepted name"""
    k = al[0][0].upper()
    return [x for x in al if x[0].upper() == k], [k]


for fn in ("data_places", "data_more"):
    head = None
    for line in open(f"{R}/scripts/t6v3/{fn}.txt"):
        line = line.rstrip("\n")
        if line.startswith("@"):
            head = line[1:].split("|"); continue
        for it in line.split("|"):
            s, a, b = it.split(";")
            if a in "x-" or b in "x-":
                continue
            fam = head[0]
            if "river" in fam: a = ",".join([x for x in a.split(",") if "River" not in x])     # "river" is a word of the prompt
            if not a: continue
            (a, aa), (b, ab) = letter(a.split(",")), letter(b.split(","))
            if fam in ("city_river", "us_city_river", "island"):       # names used with "the"
                for z in ((a,) if "river" in fam else (b,)):
                    if not z[0].startswith("River"): z.append("the " + z[0])
            for z in (a, b):
                if z[0] in THEC: z.append("the " + z[0])
            person = fam in ("myth", "royal")
            note = "" if fam not in ("product", "company", "us_company", "island") else "short everyday fact; headquarters, ingredient or sea can be described in more than one way"
            add(fam, s, head[1] + " {subject}" if fam == "animal" else head[1], head[2] + " {subject}" if fam == "animal" else head[2], a, b,
                SW if fam == "animal" else LET, aa, ab, fam, note)

# ---- chemistry (symbol = the v2 kind of second hop)
SY = dict(x.split() for x in "hydrogen H,lithium Li,beryllium Be,boron B,carbon C,nitrogen N,oxygen O,fluorine F,sodium Na,magnesium Mg,aluminum Al,silicon Si,phosphorus P,sulfur S,chlorine Cl,potassium K,calcium Ca,titanium Ti,chromium Cr,manganese Mn,iron Fe,cobalt Co,nickel Ni,copper Cu,zinc Zn,arsenic As,bromine Br,zirconium Zr,molybdenum Mo,silver Ag,cadmium Cd,antimony Sb,iodine I,barium Ba,cerium Ce,hafnium Hf,tungsten W,gold Au,mercury Hg,lead Pb,bismuth Bi,thorium Th,uranium U,tin Sn,yttrium Y,palladium Pd,indium In,gallium Ga".split(","))
AL = {"aluminum": ["aluminum", "aluminium"], "sulfur": ["sulfur", "sulphur"], "cesium": ["cesium", "caesium"]}
for ra, rb, txt in (("metal in", "nonmetal in", "galena lead sulfur,pyrite iron sulfur,marcasite iron sulfur,hematite iron oxygen,magnetite iron oxygen,rust iron oxygen,rutile titanium oxygen,anatase titanium oxygen,fluorite calcium fluorine,halite sodium chlorine,table_salt sodium chlorine,rock_salt sodium chlorine,sylvite potassium chlorine,sphalerite zinc sulfur,wurtzite zinc sulfur,cinnabar mercury sulfur,vermilion mercury sulfur,corundum aluminum oxygen,ruby aluminum oxygen,sapphire aluminum oxygen,alumina aluminum oxygen,cassiterite tin oxygen,uraninite uranium oxygen,pitchblende uranium oxygen,litharge lead oxygen,pyrolusite manganese oxygen,zincite zinc oxygen,periclase magnesium oxygen,magnesia magnesium oxygen,quicklime calcium oxygen,cuprite copper oxygen,chalcocite copper sulfur,covellite copper sulfur,argentite silver sulfur,stibnite antimony sulfur,molybdenite molybdenum sulfur,greenockite cadmium sulfur,millerite nickel sulfur,thorianite thorium oxygen,zirconia zirconium oxygen,baddeleyite zirconium oxygen,ceria cerium oxygen,yttria yttrium oxygen,baryta barium oxygen,chlorargyrite silver chlorine,iodargyrite silver iodine,bromargyrite silver bromine,calomel mercury chlorine,cementite iron carbon,hafnia hafnium oxygen,villiaumite sodium fluorine,sellaite magnesium fluorine,troilite iron sulfur,pyrrhotite iron sulfur,tenorite copper oxygen,limonite iron oxygen,ochre iron oxygen,the_mineral_bismite bismuth oxygen,lithia lithium oxygen,lithopone_white zinc sulfur"),
                    ("lighter element in", "heavier element in", "water hydrogen oxygen,quartz oxygen silicon,silica oxygen silicon,sand oxygen silicon,window_glass oxygen silicon,amethyst oxygen silicon,flint oxygen silicon,ammonia hydrogen nitrogen,methane hydrogen carbon,propane hydrogen carbon,butane hydrogen carbon,ethane hydrogen carbon,benzene hydrogen carbon,acetylene hydrogen carbon,ethylene hydrogen carbon,octane hydrogen carbon,polyethylene hydrogen carbon,paraffin_wax hydrogen carbon,naphthalene hydrogen carbon,toluene hydrogen carbon,hydrazine hydrogen nitrogen,phosphine hydrogen phosphorus,silane hydrogen silicon,arsine hydrogen arsenic,moissanite carbon silicon,carborundum carbon silicon,dry_ice carbon oxygen,laughing_gas nitrogen oxygen,smog_gas_NO2 nitrogen oxygen,the_gas_with_the_smell_of_rotten_eggs hydrogen sulfur,orpiment sulfur arsenic,realgar sulfur arsenic,natural_gas hydrogen carbon,ice hydrogen oxygen,steam hydrogen oxygen,snow hydrogen oxygen"),
                    ("main metal in", "second metal in", "brass copper zinc,bronze copper tin,pewter tin antimony,electrum gold silver,solder tin lead,Monel nickel copper,Invar iron nickel,constantan copper nickel,duralumin aluminum copper,Zamak zinc aluminum,Muntz_metal copper zinc,stainless_steel iron chromium,pinchbeck copper zinc,Nitinol nickel titanium,Babbitt_metal tin antimony,Dutch_metal copper zinc,Prince_Rupert's_metal copper zinc,Kovar iron nickel,Elinvar iron nickel,permalloy nickel iron")):
    for x in txt.split(","):
        s, a, b = x.split(); s = s.replace("_", " ")
        add("compound", s, ra, rb, list(AL.get(a, [a])), list(AL.get(b, [b])), "has the chemical symbol", [SY[a]], [SY[b]], "compound")
# ---- elements not used as subject before, letter relation
EL = "hydrogen helium lithium beryllium boron carbon nitrogen oxygen fluorine neon sodium magnesium aluminum silicon phosphorus sulfur chlorine argon potassium calcium scandium titanium vanadium chromium manganese iron cobalt nickel copper zinc gallium germanium arsenic selenium bromine krypton rubidium strontium yttrium zirconium niobium molybdenum technetium ruthenium rhodium palladium silver cadmium indium tin antimony tellurium iodine xenon cesium barium lanthanum cerium praseodymium neodymium promethium samarium europium gadolinium terbium dysprosium holmium erbium thulium ytterbium lutetium hafnium tantalum tungsten rhenium osmium iridium platinum gold mercury thallium lead bismuth polonium astatine radon francium radium actinium thorium protactinium uranium neptunium plutonium americium curium berkelium californium einsteinium fermium mendelevium nobelium lawrencium rutherfordium dubnium seaborgium bohrium hassium meitnerium".split()
SEQ = [("element", "element that comes right {w} {{subject}} in the periodic table", EL, LET),
       ("planet", "planet that comes right {w} {{subject}} in order from the Sun", "Mercury Venus Earth Mars Jupiter Saturn Uranus Neptune".split(), LET),
       ("month", "month that comes right {w}", "January February March April May June July August September October November December".split(), SW),
       ("zodiac", "sign that comes right {w} {{subject}} in the zodiac", "Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split(), LET),
       ("greek_letter", "letter that comes right {w} {{subject}} in the Greek alphabet", "alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega".split(), LET),
       ("bible_book", "book that comes right {w} {{subject}} in the Bible", "Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges Ruth".split(), LET),
       ("bible_book", "book that comes right {w} {{subject}} in the Bible", "Nehemiah Esther Job Psalms Proverbs Ecclesiastes".split(), LET),
       ("bible_book", "book that comes right {w} {{subject}} in the Bible", "Isaiah Jeremiah Lamentations Ezekiel Daniel Hosea Joel Amos Obadiah Jonah Micah Nahum Habakkuk Zephaniah Haggai Zechariah Malachi Matthew Mark Luke John Acts Romans".split(), LET)]
for fam, pat, L, r2 in SEQ:
    for i in range(1, len(L) - 1):
        a, b = list(AL.get(L[i - 1], [L[i - 1]])), list(AL.get(L[i + 1], [L[i + 1]]))
        add(fam, L[i], pat.format(w="before").replace("{{", "{").replace("}}", "}"), pat.format(w="after").replace("{{", "{").replace("}}", "}"), a, b, r2, letter(a)[1], letter(b)[1], fam)
D = "Monday lunes,Tuesday martes,Wednesday miércoles,Thursday jueves,Friday viernes,Saturday sábado,Sunday domingo".split(",")
D = [x.split() for x in D]
for i in range(7):
    a, b = D[i - 1], D[(i + 1) % 7]
    add("day", D[i][0], "day that comes right before", "day that comes right after", [a[0]], [b[0]], "is called in Spanish", [a[1], a[1].replace("é", "e").replace("á", "a")][:1 + (a[1] != a[1].replace("é", "e").replace("á", "a"))], [b[1], b[1].replace("é", "e").replace("á", "a")][:1 + (b[1] != b[1].replace("é", "e").replace("á", "a"))], "day")
# ---- countries, with the v2 second relations
X = lambda *a: dict(zip(("al", "cap", "lang", "cont", "cur"), a))  # noqa: E731
C.update(GB=dict(C["UK"], al=["United Kingdom", "Great Britain", "Britain", "UK", "England"]), Croatia=X(["Croatia"], "Zagreb", "Croatian", "Europe", "euro"), Serbia=X(["Serbia"], "Belgrade", "Serbian", "Europe", "dinar;Serbian dinar"),
         Bosnia=X(["Bosnia and Herzegovina", "Bosnia"], "Sarajevo", "-", "Europe", "-"), Lesotho=X(["Lesotho"], "Maseru", "-", "Africa", "-"), Somalia=X(["Somalia"], "Mogadishu", "Somali", "Africa", "-"))
for l in """the Garonne S Spain France;the Scheldt S France Netherlands;the Moselle S France Germany;the Drava S Italy Croatia;the Neman S Belarus Lithuania;the Daugava S Russia Latvia;the Neretva S Bosnia Croatia;the Maritsa S Bulgaria Greece;the Struma S Bulgaria Greece;the Tisza S Ukraine Serbia;the Sutlej S China Pakistan;the Salween S China Myanmar;the Irtysh S China Russia;the Euphrates S Turkey Iraq;the Orontes S Lebanon Turkey;the Niger River S Guinea Nigeria;the Limpopo S SouthAfrica Mozambique;the Okavango S Angola Botswana;the Volta S Burkina Ghana;the Jubba S Ethiopia Somalia;the Paraná S Brazil Argentina;the Columbia River S Canada US;the Yukon River S Canada US;the Rio Negro S Colombia Brazil;the Ticino S Switzerland Italy;the Kattegat WE Denmark Sweden;the Skagerrak NS Norway Denmark;the Gulf of Finland NS Finland Estonia;the Adriatic Sea WE Italy Croatia;the Strait of Sicily NS Italy Tunisia;the Strait of Dover NS GB France;the Gulf of Aden NS Yemen Somalia;the Persian Gulf NS Iran Saudi;Lake Constance NS Germany Switzerland;Lake Maggiore NS Switzerland Italy;Lake Neusiedl WE Austria Hungary;Lake Kariba NS Zambia Zimbabwe;Lake Superior NS Canada US;Lake Ontario NS Canada US;Lake Erie NS Canada US;the Yucatán Channel WE Mexico Cuba;the Strait of Malacca NS Malaysia Indonesia;the Strait of Bonifacio NS France Italy;the Khyber Pass we Afghanistan Pakistan;the Great St Bernard Pass ns Switzerland Italy;the Simplon Tunnel ns Switzerland Italy;the Øresund Bridge we Denmark Sweden;Iguazu Falls ns Brazil Argentina;the Rainbow Bridge at the falls we Canada US;the island of Saint Martin ns France Netherlands;the island of Usedom we Germany Poland;the Iberian Peninsula we Portugal Spain;the Scandinavian Peninsula we Norway Sweden;the Erzgebirge ns Germany Czech;the Carnic Alps ns Austria Italy;the Rio Grande ns US Mexico;the Peace Bridge we Canada US;the Himalayas ns China India;the Sinai border we Egypt Israel;the 49th parallel ns Canada US;the San Ysidro crossing ns US Mexico;the DMZ on the peninsula ns NorthKorea SouthKorea""".split(";"):
    m = re.match(r"(.+) (S|NS|WE|ns|we) (\S+) (\S+)$", l); s, k, a, b = m.groups()
    if a not in C or b not in C: drops.append((s, "no country data")); continue
    if k == "S": ra, rb = "country at the source of", "country at the mouth of"
    else:
        n = "shore" if k.isupper() else "side"; x, y = {"NS": ("northern", "southern"), "WE": ("western", "eastern")}[k.upper()]
        ra, rb = f"country on the {x} {n} of", f"country on the {y} {n} of"
    raw.append(dict(f="geography", s=s, ra=ra, rb=rb, ca=a, cb=b, m="geography", note=""))
for l in "the Battle of Austerlitz|France|Austria;the Battle of Waterloo|GB|France;the Battle of Trafalgar|GB|France;the Battle of Stalingrad|Russia|Germany;the Battle of Kursk|Russia|Germany;the Battle of El Alamein|GB|Germany;the Battle of Okinawa|US|Japan;the Battle of Saratoga|US|GB;the Battle of Yorktown|US|GB;the Battle of Verdun|France|Germany;the Battle of the Marne in 1914|France|Germany;the Battle of the Coral Sea|US|Japan;the Battle of Caporetto|Austria|Italy;the Battle of Vittorio Veneto|Italy|Austria;the Battle of Solferino|France|Austria;the Battle of Marengo|France|Austria;the Battle of the Nile in 1798|GB|France;the Battle of Blenheim|GB|France;the American Revolutionary War|US|GB;the Pacific War|US|Japan;the Bombing of Guernica|x|x;the Spanish Armada campaign|GB|Spain;the Battle of the Bulge|US|Germany;the Battle of Ayacucho|Peru|Spain;the Battle of Chacabuco|Chile|Spain;the Battle of Cannae|x|x;the Battle of Sekigahara|x|x;the First Sino-Japanese War|x|x".split(";"):
    s, a, b = l.split("|")
    if a != "x": raw.append(dict(f="event", s=s, ra="country that won", rb="country that lost", ca=a, cb=b, m="event", note=""))

MT = {"_place": ["Many tourists take photographs of {s} during the", "Travellers often write about {s} in their", "The new guidebook has a long chapter about {s} and its"],
      "company": ["Many people talk about {s} because of its", "Newspapers wrote about {s} during the"], "team": ["Many fans follow {s} during the", "The newspaper printed a story about {s} and their"],
      "compound": ["Chemistry students learn about {s} in their", "The teacher talked about {s} during the"], "element": ["Chemistry students learn about {s} in their", "The teacher wrote the word {s} on the"],
      "_story": ["Many old stories about {s} were told by", "Students read a chapter about {s} in their"], "_seq": ["The teacher wrote the word {s} on the", "Children learn the word {s} during the"],
      "product": ["Many people like {s} because of its", "The new cookbook has a chapter about {s} and its"], "animal": ["Children like to draw a {s} with their", "The farmer talked about the {s} for a"]}
GRP = dict(us_company="company", myth="_story", royal="_story", greek_roman="_story", event="_story", planet="_seq", month="_seq", zodiac="_seq", greek_letter="_seq", bible_book="_seq", day="_seq")


def words(al): return {w.lower() for a in al for w in re.findall(r"[^\W\d_]+", a) if len(w) >= 4}
def contains(t, n): return re.search(r"(?<!\w)" + re.escape(n) + r"(?!\w)", t) is not None if len(n) < 4 else n.lower() in t.lower()  # noqa: E704
def mk(r, s): return "The " + (r.replace("{subject}", s) if "{subject}" in r else r + " " + s)  # noqa: E704


items, seen, bu, ru = [], set(), Counter(), Counter()
for r in sorted(raw, key=lambda r: "ca" not in r):          # second hops of the v2 kind first, before the bridge cap fills up
    s = r["s"]
    if s.lower() in USED: drops.append((s, "used in v1/v2")); continue
    if s.lower() in seen: drops.append((s, "dup")); continue
    if "ca" in r:
        a, b = C[r["ca"]], C[r["cb"]]; ala, alb = a["al"][:], b["al"][:]
        for x, y in ((ala, alb), (alb, ala)):
            if y[0] == "United States": x[:] = [z for z in x if "United" not in z]
        for x in (ala, alb):
            if x[0] in THEC or x[0] == "United Kingdom": x.append("the " + x[0])
        cands = [(REL[k], ala, a[k].split(";"), alb, b[k].split(";")) for k in ("lang", "cur", "cont", "cap") if a[k] != "-" and b[k] != "-"]
    else:
        cands = [(r["r2"], r["a"], r["aa"], r["b"], r["ab"])]
    h = int(hashlib.md5(s.encode()).hexdigest(), 16); t = MT.get(GRP.get(r["f"], r["f"]), MT["_place"]); men = t[h % len(t)].format(s=s)
    opts, why = [], []
    for r2, A, aa, B, ab in cands:
        da, db = mk(r["ra"], s), mk(r["rb"], s)
        nm = lambda al: next((x for x in al if x == "the " + al[0]), al[0])  # noqa: E731
        na, nb = f"{da} is {nm(A)}. {da} {r2}", f"{db} is {nm(B)}. {db} {r2}"
        pr = [da + " " + r2, db + " " + r2, da + " is", db + " is", men]
        if any(x.lower() in y.lower() or y.lower() in x.lower() for x in aa for y in ab): why.append("answers clash"); continue
        if words(A) & words(B) or not words(A) or not words(B): why.append("bridge words"); continue
        if len(aa[0]) > 2 and any(x.lower()[:4] == y.lower()[:4] for S, T in ((A, aa), (B, ab)) for x in S for y in T): why.append("answer~bridge"); continue
        bad = [x for S in (A, B) for x in S + [w for z in S for w in re.findall(r"[^\W\d_]{3,}", z) if w.lower() not in ("the", "and", "von", "van", "del", "der")] for p in pr if contains(p, x) or re.search(r"(?<!\w)" + re.escape(x) + r"(?!\w)", p)]
        bad += [x for S, o in ((A, nb), (B, na)) for x in S if contains(o, x)] + [x for T in (aa, ab) for x in T for p in pr + [na, nb] if contains(p, x)]
        if bad: why.append(sorted(set(bad))[:4]); continue
        opts.append((r2, A, aa, B, ab, na, nb, da, db))
    if not opts: drops.append((r["f"], s, why)); continue
    o = min(opts, key=lambda o: ru[o[0]] if len(opts) > 1 else 0)
    if max(bu[o[1][0]], bu[o[3][0]]) >= 60: drops.append((s, "bridge cap 60")); continue
    seen.add(s.lower()); bu.update((o[1][0], o[3][0])); ru[o[0]] += "ca" in r
    r2, A, aa, B, ab, na, nb, da, db = o
    side = lambda rel, d, al, an, na: dict(first_relation=rel, twohop=f"{d} {r2}", onehop=f"{d} is", desc=d, bridge=al[0], bridge_aliases=al, answer=an[0], answer_aliases=an, named=na)  # noqa: E731
    items.append(dict(id=f"tp3-{len(items) + 1:04d}", family=r["f"], subject=s, second_relation=r2, A=side(r["ra"], da, A, aa, na), B=side(r["rb"], db, B, ab, nb), mention=men, confidence="medium" if r["note"] else "high", note=r["note"]))
json.dump(items, open(f"{R}/probes/twohop_pairs_v3_candidates.json", "w"), ensure_ascii=False, indent=1)
print(len(items), Counter(x["family"] for x in items)); print(Counter(x["second_relation"] for x in items)); print(bu.most_common(12))
print(len(drops), "dropped"); [print("  ", d) for d in drops if "-v" in sys.argv]
