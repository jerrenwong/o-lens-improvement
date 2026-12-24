import json,re,hashlib,sys
from collections import Counter
V1=json.load(open('/workspace/o-lens-improvement/probes/twohop_pairs_v1_candidates.json'))
V1S={p['subject'].lower() for p in V1}
CT='''France|France|Paris|French|Europe|euro
Germany|Germany|Berlin|-|Europe|euro
Italy|Italy|Rome|-|Europe|euro
Spain|Spain|Madrid|Spanish|Europe|euro
Portugal|Portugal|Lisbon|-|Europe|euro
UK|England;United Kingdom;Britain;UK|London|-|Europe|pound;British pound
Scotland|Scotland|Edinburgh|-|Europe|pound;British pound
Ireland|Ireland;Republic of Ireland|Dublin|-|Europe|euro
Netherlands|Netherlands;Holland|Amsterdam|Dutch|Europe|euro
Belgium|Belgium|Brussels|-|Europe|euro
Switzerland|Switzerland|Bern;Berne|-|Europe|franc;Swiss franc
Austria|Austria|Vienna|German|Europe|euro
Sweden|Sweden|Stockholm|-|Europe|krona;Swedish krona
Norway|Norway|Oslo|-|Europe|krone;Norwegian krone
Denmark|Denmark|Copenhagen|-|Europe|krone;Danish krone
Finland|Finland|Helsinki|-|Europe|euro
Poland|Poland|Warsaw|-|Europe|zloty;złoty;Polish zloty
Czech|Czech Republic;Czechia|Prague|-|Europe|koruna;Czech koruna
Hungary|Hungary|Budapest|-|Europe|forint;Hungarian forint
Romania|Romania|Bucharest|-|Europe|leu;Romanian leu
Bulgaria|Bulgaria|Sofia|-|Europe|-
Greece|Greece|Athens|-|Europe|euro
Albania|Albania|Tirana|-|Europe|-
Montenegro|Montenegro|Podgorica|-|Europe|-
Slovakia|Slovakia|Bratislava|-|Europe|euro
Ukraine|Ukraine|Kyiv;Kiev|-|Europe|hryvnia
Belarus|Belarus|Minsk|-|Europe|-
Lithuania|Lithuania|Vilnius|-|Europe|euro
Latvia|Latvia|Riga|-|Europe|euro
Estonia|Estonia|Tallinn|-|Europe|euro
Russia|Russia|Moscow|-|-|ruble;rouble;Russian ruble
Turkey|Turkey;Türkiye|Ankara|-|-|lira;Turkish lira
Azerbaijan|Azerbaijan|Baku|-|-|-
US|United States;USA;United States of America;America|Washington;Washington, D.C.|English|-|dollar;US dollar;U.S. dollar
Canada|Canada|Ottawa|-|-|dollar;Canadian dollar
Mexico|Mexico|-|Spanish|-|peso;Mexican peso
Guatemala|Guatemala|-|Spanish|-|quetzal
Honduras|Honduras|Tegucigalpa|Spanish|-|lempira
Nicaragua|Nicaragua|Managua|Spanish|-|-
CostaRica|Costa Rica|San José;San Jose|Spanish|-|-
Cuba|Cuba|Havana|Spanish|-|peso;Cuban peso
Jamaica|Jamaica|Kingston|English|-|dollar;Jamaican dollar
Haiti|Haiti|Port-au-Prince|-|-|gourde
DomRep|Dominican Republic|Santo Domingo|Spanish|-|peso;Dominican peso
Panama|Panama|-|Spanish|-|-
Brazil|Brazil|Brasília;Brasilia|Portuguese|South America|real;Brazilian real
Argentina|Argentina|Buenos Aires|Spanish|South America|peso;Argentine peso
Chile|Chile|Santiago|Spanish|South America|peso;Chilean peso
Uruguay|Uruguay|Montevideo|Spanish|South America|peso;Uruguayan peso
Peru|Peru|Lima|Spanish|South America|sol
Colombia|Colombia|Bogotá;Bogota|Spanish|South America|peso;Colombian peso
Venezuela|Venezuela|Caracas|Spanish|South America|bolívar;bolivar
Bolivia|Bolivia|-|Spanish|South America|-
Paraguay|Paraguay|Asunción;Asuncion|-|South America|-
Guyana|Guyana|Georgetown|-|South America|-
Suriname|Suriname|Paramaribo|Dutch|South America|-
China|China|Beijing|-|Asia|yuan;renminbi;Chinese yuan
Japan|Japan|Tokyo|-|Asia|yen;Japanese yen
India|India|New Delhi;Delhi|-|Asia|rupee;Indian rupee
Pakistan|Pakistan|Islamabad|-|Asia|rupee;Pakistani rupee
Bangladesh|Bangladesh|Dhaka|-|Asia|taka;Bangladeshi taka
SriLanka|Sri Lanka|-|-|Asia|rupee;Sri Lankan rupee
Mongolia|Mongolia|Ulaanbaatar;Ulan Bator|-|Asia|-
Vietnam|Vietnam|Hanoi|-|Asia|dong;Vietnamese dong
Thailand|Thailand|Bangkok|-|Asia|baht;Thai baht
Laos|Laos|Vientiane|-|Asia|kip
Malaysia|Malaysia|Kuala Lumpur|-|Asia|ringgit;Malaysian ringgit
Singapore|Singapore|-|-|Asia|dollar;Singapore dollar
Myanmar|Myanmar;Burma|-|-|Asia|kyat
Indonesia|Indonesia|Jakarta|-|-|rupiah;Indonesian rupiah
Philippines|Philippines|Manila|-|Asia|peso;Philippine peso
SouthKorea|South Korea|Seoul|-|Asia|won
Iran|Iran|Tehran|Persian;Farsi|Asia|rial;Iranian rial
Iraq|Iraq|Baghdad|Arabic|Asia|dinar;Iraqi dinar
Syria|Syria|Damascus|Arabic|Asia|-
Jordan|Jordan|Amman|Arabic|Asia|dinar;Jordanian dinar
Lebanon|Lebanon|Beirut|Arabic|Asia|-
Israel|Israel|-|Hebrew|Asia|shekel;Israeli shekel;new shekel
Saudi|Saudi Arabia|Riyadh|-|Asia|riyal;Saudi riyal
UAE|United Arab Emirates;UAE|Abu Dhabi|-|Asia|dirham
Yemen|Yemen|Sanaa;Sana'a|Arabic|Asia|-
Oman|Oman|Muscat|Arabic|Asia|-
Qatar|Qatar|Doha|Arabic|Asia|riyal;Qatari riyal
Afghanistan|Afghanistan|Kabul|-|Asia|afghani
Kazakhstan|Kazakhstan|Astana;Nur-Sultan|-|-|tenge
Uzbekistan|Uzbekistan|Tashkent|-|Asia|-
Egypt|Egypt|Cairo|Arabic|-|pound;Egyptian pound
Libya|Libya|Tripoli|Arabic|Africa|dinar;Libyan dinar
Tunisia|Tunisia|-|Arabic|Africa|dinar;Tunisian dinar
Algeria|Algeria|-|Arabic|Africa|dinar;Algerian dinar
Morocco|Morocco|Rabat|-|Africa|dirham;Moroccan dirham
Sudan|Sudan|Khartoum|Arabic|Africa|-
SouthSudan|South Sudan|Juba|-|Africa|-
Chad|Chad|N'Djamena;Ndjamena|-|Africa|-
Ethiopia|Ethiopia|Addis Ababa|-|Africa|birr
Eritrea|Eritrea|Asmara|-|Africa|-
Kenya|Kenya|Nairobi|-|Africa|shilling;Kenyan shilling
Uganda|Uganda|Kampala|-|Africa|shilling;Ugandan shilling
Tanzania|Tanzania|Dodoma|Swahili|Africa|shilling;Tanzanian shilling
Rwanda|Rwanda|Kigali|-|Africa|-
Ghana|Ghana|Accra|-|Africa|cedi
Togo|Togo|Lomé;Lome|-|Africa|-
Benin|Benin|Porto-Novo|-|Africa|-
Burkina|Burkina Faso|Ouagadougou|-|Africa|-
Nigeria|Nigeria|Abuja|-|Africa|naira
Cameroon|Cameroon|Yaoundé;Yaounde|-|Africa|-
CAR|Central African Republic|Bangui|-|-|-
Senegal|Senegal|Dakar|-|Africa|-
Mauritania|Mauritania|Nouakchott|-|Africa|-
Mali|Mali|Bamako|-|Africa|-
Guinea|Guinea|Conakry|-|Africa|-
Liberia|Liberia|Monrovia|-|Africa|-
Zambia|Zambia|Lusaka|-|Africa|kwacha
Zimbabwe|Zimbabwe|Harare|-|Africa|-
Mozambique|Mozambique|Maputo|-|Africa|metical
Angola|Angola|Luanda|Portuguese|Africa|kwanza
Namibia|Namibia|Windhoek|-|Africa|-
Botswana|Botswana|Gaborone|-|Africa|pula
SouthAfrica|South Africa|-|-|-|rand;South African rand
Australia|Australia|Canberra|English|-|dollar;Australian dollar
NZ|New Zealand|Wellington|English|-|dollar;New Zealand dollar
Samoa|Samoa|Apia|-|-|-
PNG|Papua New Guinea|Port Moresby|-|-|-'''
C={}
for l in CT.split('\n'):
    k,al,cap,lang,cont,cur=l.split('|'); C[k]=dict(al=al.split(';'),cap=cap,lang=lang,cont=cont,cur=cur)
REL={'cap':'has as its capital the city of','lang':'has a population that mostly speaks','cont':'is on the continent of','cur':'uses a currency called the'}
THE={'GB':'the ','US':'the ','Netherlands':'the ','Czech':'the ','Philippines':'the ','UAE':'the ','DomRep':'the ','CAR':'the '}
raw=[]   # family, subject, relA, bridge A, relB, bridge B, second rel or None, mention, confidence,note
def T(f,s,ra,a,rb,b,m,conf='high',note=''): raw.append(dict(f=f,s=s,ra=ra,a=a,rb=rb,b=b,m=m,conf=conf,note=note))

# --- neighbours
D=dict(N='north',S='south',E='east',W='west',NW='northwest',NE='northeast',SW='southwest',SE='southeast')
for l in '''Mongolia N Russia S China
Nepal N China S India
Bhutan N China S India
Uruguay N Brazil W Argentina
Paraguay E Brazil S Argentina
Chile N Peru E Argentina
Argentina W Chile E Uruguay
Venezuela W Colombia S Brazil
Guyana W Venezuela E Suriname
Suriname W Guyana S Brazil
Panama W CostaRica E Colombia
Nicaragua N Honduras S CostaRica
Mexico N US S Guatemala
Belize N Mexico W Guatemala
Luxembourg E Germany S France
Andorra N France S Spain
Liechtenstein W Switzerland E Austria
Estonia S Latvia E Russia
Latvia N Estonia S Lithuania
Lithuania N Latvia E Belarus
Laos E Vietnam W Thailand
Cambodia N Laos E Vietnam
Thailand W Myanmar S Malaysia
Sudan N Egypt W Chad
Kuwait N Iraq S Saudi
Iraq N Turkey E Iran
Syria N Turkey S Jordan
Jordan N Syria S Saudi
Lebanon E Syria S Israel
Israel N Lebanon E Jordan
Egypt W Libya S Sudan
Afghanistan W Iran S Pakistan
India W Pakistan E Bangladesh
Togo W Ghana E Benin
Benin W Togo E Nigeria
Ghana N Burkina E Togo
Rwanda N Uganda E Tanzania
Burundi N Rwanda E Tanzania
Uganda N SouthSudan E Kenya
Kenya N Ethiopia S Tanzania
Tanzania N Kenya S Mozambique
Ethiopia N Eritrea S Kenya
Eritrea S Ethiopia W Sudan
Somalia W Ethiopia SW Kenya
Zambia W Angola S Zimbabwe
Zimbabwe N Zambia E Mozambique
Botswana W Namibia NE Zimbabwe
Namibia N Angola E Botswana
Angola S Namibia E Zambia
Malawi W Zambia NE Tanzania
Chad N Libya E Sudan
Senegal N Mauritania E Mali
Cameroon W Nigeria E CAR
Sierra_Leone N Guinea SE Liberia
Kyrgyzstan N Kazakhstan W Uzbekistan
Kazakhstan N Russia SE China
Tajikistan S Afghanistan E China
Turkmenistan N Uzbekistan S Iran
Azerbaijan N Russia S Iran
Armenia W Turkey E Azerbaijan
Moldova W Romania E Ukraine
Ukraine N Belarus E Russia
Belarus S Ukraine W Poland
Bulgaria N Romania S Greece
Hungary W Austria E Romania
Slovenia N Austria W Italy
Albania N Montenegro S Greece
North_Macedonia S Greece W Albania
Sweden W Norway E Finland
Finland W Sweden E Russia
Malaysia N Thailand S Singapore
Yemen N Saudi E Oman
Oman NW UAE SW Yemen
China N Mongolia S Vietnam
Eswatini W SouthAfrica E Mozambique'''.split('\n'):
    s,d1,a,d2,b=l.split(); s=s.replace('_',' ')
    T('neighbour',s,f'country directly {D[d1]} of',a,f'country directly {D[d2]} of',b,None)

# --- geography features
G='''the Danube|S|Germany|Romania
the Rhine|S|Switzerland|Netherlands
the Elbe|S|Czech|Germany
the Rhône|S|Switzerland|France
the Mekong|S|China|Vietnam
the Indus|S|China|Pakistan
the Tagus|S|Spain|Portugal
the Douro|S|Spain|Portugal
the Meuse|S|France|Netherlands
the Dnieper|S|Russia|Ukraine
the Brahmaputra|S|China|Bangladesh
the Tigris|S|Turkey|Iraq
the Amazon River|S|Peru|Brazil
the Oder|S|Czech|Poland
the Ganges|S|India|Bangladesh
the Blue Nile|S|Ethiopia|Sudan
the Zambezi|S|Zambia|Mozambique
the Colorado River|S|US|Mexico
the Strait of Gibraltar|northern shore,southern shore|Spain|Morocco
the English Channel|northern shore,southern shore|UK|France
the Strait of Hormuz|northern shore,southern shore|Iran|Oman
the Bering Strait|western shore,eastern shore|Russia|US
the Palk Strait|northwestern shore,southeastern shore|India|SriLanka
the Øresund|western shore,eastern shore|Denmark|Sweden
the Strait of Otranto|western shore,eastern shore|Italy|Albania
the Torres Strait|southern shore,northern shore|Australia|PNG
the Gulf of Bothnia|western shore,eastern shore|Sweden|Finland
the Tasman Sea|western shore,eastern shore|Australia|NZ
the Dead Sea|western shore,eastern shore|Israel|Jordan
Lake Titicaca|western shore,eastern shore|Peru|Bolivia
Lake Geneva|northern shore,southern shore|Switzerland|France
Lake Peipus|western shore,eastern shore|Estonia|Russia
the Windward Passage|western shore,eastern shore|Cuba|Haiti
the Straits of Florida|southern shore,northern shore|Cuba|US
the Pyrenees|northern side,southern side|France|Spain
Mount Everest|northern side,southern side|China|Nepalx
the Matterhorn|northern side,southern side|Switzerland|Italy
Mont Blanc|northwestern side,southeastern side|France|Italy
Victoria Falls|northern side,southern side|Zambia|Zimbabwe
Niagara Falls|western side,eastern side|Canada|US
the Brenner Pass|northern side,southern side|Austria|Italy
the Channel Tunnel|northern end,southern end|UK|France
the island of Hispaniola|western side,eastern side|Haiti|DomRep
the island of New Guinea|western half,eastern half|Indonesia|PNG
the island of Tierra del Fuego|western side,eastern side|Chile|Argentina'''
C['GB']=dict(C['UK'],al=['United Kingdom','Great Britain','Britain','UK','England'])
C['Nepalx']=dict(al=['Nepal'],cap='Kathmandu',lang='-',cont='Asia',cur='rupee;Nepalese rupee')
for l in G.split('\n'):
    s,k,a,b=l.split('|')
    if k=='S': ra,rb='country where the source of {subject} lies','country where the mouth of {subject} lies'; ra,rb='country at the source of','country at the mouth of'
    else:
        x,y=k.split(','); pre='occupying' if 'half' in k else ('at' if 'end' in x else 'on'); ra,rb=f'country {pre} the {x} of',f'country {pre} the {y} of'
    T('geography',s,ra,a,rb,b,None)

# --- sport
W,H,R='country that won','country that hosted','country that finished second at'
for l in '''the 1930 FIFA World Cup|W Uruguay|R Argentina
the 1938 FIFA World Cup|W Italy|H France
the 1950 FIFA World Cup|W Uruguay|H Brazil
the 1954 FIFA World Cup|H Switzerland|R Hungary
the 1958 FIFA World Cup|W Brazil|H Sweden
the 1962 FIFA World Cup|W Brazil|H Chile
the 1970 FIFA World Cup|W Brazil|H Mexico
the 1978 FIFA World Cup|W Argentina|R Netherlands
the 1982 FIFA World Cup|W Italy|H Spain
the 1986 FIFA World Cup|W Argentina|H Mexico
the 1990 FIFA World Cup|H Italy|R Argentina
the 1994 FIFA World Cup|W Brazil|H US
the 1998 FIFA World Cup|H France|R Brazil
the 2002 FIFA World Cup|W Brazil|R Germany
the 2006 FIFA World Cup|W Italy|H Germany
the 2010 FIFA World Cup|W Spain|H SouthAfrica
the 2014 FIFA World Cup|W Germany|H Brazil
the 2018 FIFA World Cup|W France|H Russia
the 2022 FIFA World Cup|W Argentina|H Qatar
the 1991 FIFA Women's World Cup|W US|H China
the 1995 FIFA Women's World Cup|W Norway|H Sweden
the 1999 FIFA Women's World Cup|H US|R China
the 2003 FIFA Women's World Cup|W Germany|H US
the 2007 FIFA Women's World Cup|W Germany|H China
the 2011 FIFA Women's World Cup|W Japan|H Germany
the 2015 FIFA Women's World Cup|W US|H Canada
the 2019 FIFA Women's World Cup|W US|H France
the 2023 FIFA Women's World Cup|W Spain|R UK
UEFA Euro 1984|W France|R Spain
UEFA Euro 1992|W Denmark|H Sweden
UEFA Euro 1996|W Germany|H UK
UEFA Euro 2000|W France|R Italy
UEFA Euro 2004|W Greece|H Portugal
UEFA Euro 2008|W Spain|R Germany
UEFA Euro 2012|W Spain|R Italy
UEFA Euro 2016|W Portugal|H France
UEFA Euro 2020|W Italy|R UK
UEFA Euro 2024|W Spain|H Germany
the 1987 Rugby World Cup|W NZ|R France
the 1991 Rugby World Cup|W Australia|R UK
the 1999 Rugby World Cup|W Australia|R France
the 2003 Rugby World Cup|W UK|H Australia
the 2007 Rugby World Cup|W SouthAfrica|H France
the 2011 Rugby World Cup|H NZ|R France
the 2015 Rugby World Cup|W NZ|H UK
the 2019 Rugby World Cup|W SouthAfrica|H Japan
the 2023 Rugby World Cup|W SouthAfrica|H France
the 1983 Cricket World Cup|W India|H UK
the 1987 Cricket World Cup|W Australia|R UK
the 1992 Cricket World Cup|W Pakistan|R UK
the 1996 Cricket World Cup|W SriLanka|R Australia
the 1999 Cricket World Cup|W Australia|R Pakistan
the 2003 Cricket World Cup|W Australia|R India
the 2007 Cricket World Cup|W Australia|R SriLanka
the 2011 Cricket World Cup|W India|R SriLanka
the 2015 Cricket World Cup|W Australia|R NZ
the 2019 Cricket World Cup|W UK|R NZ
the 2023 Cricket World Cup|W Australia|H India
the 2007 Copa América|W Brazil|H Venezuela
the 2004 Copa América|W Brazil|H Peru
the 2011 Copa América|W Uruguay|H Argentina
the 2015 Copa América|W Chile|R Argentina
the 2019 Copa América|H Brazil|R Peru
the 2021 Copa América|W Argentina|H Brazil
the 2024 Copa América|W Argentina|H US
the 2019 Africa Cup of Nations|W Algeria|H Egypt
the 2021 Africa Cup of Nations|W Senegal|H Cameroon
the 2019 AFC Asian Cup|W Qatar|H UAE'''.split('\n'):
    s,x,y=l.split('|'); m=dict(W=W,H=H,R=R); a=x.split(); b=y.split()
    T('sport',s,m[a[0]],a[1],m[b[0]],b[1],None)

# --- wars, battles, deals
for l in '''the Falklands War|GB|Argentina
the Russo-Japanese War|Japan|Russia
the First Opium War|GB|China
the Battle of Midway|US|Japan
the Battle of Iwo Jima|US|Japan
the Battle of Leyte Gulf|US|Japan
the Battle of Guadalcanal|US|Japan
the Battle of the Philippine Sea|US|Japan
the Battle of Tsushima|Japan|Russia
the Battle of Dien Bien Phu|Vietnam|France
the Battle of Adwa|Ethiopia|Italy
the Battle of Agincourt|UK|France
the Battle of Crécy|UK|France
the Battle of Poitiers in 1356|UK|France
the Battle of Puebla|Mexico|France
the Battle of Tannenberg in 1914|Germany|Russia
the Battle of Manila Bay|US|Spain
the Battle of San Juan Hill|US|Spain
the Siege of Port Arthur|Japan|Russia
the Battle of San Jacinto|-|-
the Six-Day War|-|-'''.split('\n'):
    s,a,b=l.split('|')
    if a=='-': continue
    T('event',s,'country that won',a,'country that lost',b,None)
for s,ra,a,rb,b in [
 ('the Louisiana Purchase','country that bought the land in','US','country that sold the land in','France'),
 ('the Alaska Purchase','country that bought the land in','US','country that sold the land in','Russia'),
 ('the Statue of Liberty','country that received','US','country that gifted','France'),
 ('the attack on Pearl Harbor','country that carried out','Japan','country that was the target of','US'),
 ('the Hindenburg disaster','country that operated the airship in','Germany','country that was the site of','US'),
 ('the Anschluss','country that carried out','Germany','country that was annexed in','Austria'),
 ('the Winter War','country that started','Russia','country that was invaded in','Finland'),
 ('the 1990 Gulf crisis','country that started','Iraq','country that was invaded in','Kuwaitx'),
 ('the transfer of Hong Kong in 1997','country that gave up control in','GB','country that gained control in','China')]:
    if s in('the Winter War','the 1990 Gulf crisis'): continue
    T('event',s,ra,a,rb,b,None)

# --- people: country of birth / death
P='''painter|Vincent van Gogh|Netherlands|France
painter|Pablo Picasso|Spain|France
physicist|Enrico Fermi|Italy|US
composer|George Frideric Handel|Germany|UK
philosopher|René Descartes|France|Sweden
playwright|Oscar Wilde|Ireland|France
writer|James Joyce|Ireland|Switzerland
playwright|Samuel Beckett|Ireland|France
architect|Le Corbusier|Switzerland|France
comedian|Charlie Chaplin|UK|Switzerland
actress|Audrey Hepburn|Belgium|Switzerland
singer|Freddie Mercury|Tanzania|UK
inventor|Alfred Nobel|Sweden|Italy
explorer|Christopher Columbus|Italy|Spain
explorer|Ferdinand Magellan|Portugal|Philippines
explorer|Amerigo Vespucci|Italy|Spain
physicist|Marie Curie|Poland|France
composer|Igor Stravinsky|Russia|US
composer|Sergei Rachmaninoff|Russia|US
novelist|Vladimir Nabokov|Russia|Switzerland
revolutionary|Leon Trotsky|Ukraine|Mexico
dancer|Rudolf Nureyev|Russia|France
ballerina|Anna Pavlova|Russia|Netherlands
novelist|Thomas Mann|Germany|Switzerland
novelist|Hermann Hesse|Germany|Switzerland
philosopher|Hannah Arendt|Germany|US
poet|Heinrich Heine|Germany|France
composer|Arnold Schoenberg|Austria|US
philosopher|Ludwig Wittgenstein|Austria|UK
composer|Antonio Vivaldi|Italy|Austria
economist|Friedrich Hayek|Austria|Germany
philosopher|Karl Popper|Austria|UK
director|Fritz Lang|Austria|US
actress|Hedy Lamarr|Austria|US
magician|Harry Houdini|Hungary|US
publisher|Joseph Pulitzer|Hungary|US
mathematician|John von Neumann|Hungary|US
businessman|Levi Strauss|Germany|US
inventor|Alexander Graham Bell|Scotland|Canada
industrialist|Andrew Carnegie|Scotland|US
naturalist|John Muir|Scotland|US
novelist|Robert Louis Stevenson|Scotland|Samoa
explorer|David Livingstone|Scotland|Zambia
nurse|Florence Nightingale|Italy|UK
queen|Catherine de' Medici|Italy|France
theologian|John Calvin|France|Switzerland
scholar|Erasmus|Netherlands|Switzerland
revolutionary|Che Guevara|Argentina|Bolivia
general|Simón Bolívar|Venezuela|Colombia
general|José de San Martín|Argentina|France
writer|Jorge Luis Borges|Argentina|Switzerland
writer|Julio Cortázar|Belgium|France
novelist|Gabriel García Márquez|Colombia|Mexico
singer|Carmen Miranda|Portugal|US
poet|Gabriela Mistral|Chile|US
actor|Yul Brynner|Russia|US
actress|Greta Garbo|Sweden|US
actress|Ingrid Bergman|Sweden|UK
actor|Errol Flynn|Australia|Canada
actor|Heath Ledger|Australia|US
actress|Grace Kelly|US|Monacox
dancer|Josephine Baker|US|France
writer|Gertrude Stein|US|France
singer|Jim Morrison|US|France
poet|T. S. Eliot|US|UK
guitarist|Jimi Hendrix|US|UK
novelist|Henry James|US|UK
actress|Judy Garland|US|UK
director|Alfred Hitchcock|UK|US
actor|Cary Grant|UK|US
actor|Boris Karloff|UK|US
comedian|Stan Laurel|UK|US
poet|Ezra Pound|US|Italy
dancer|Isadora Duncan|US|France
novelist|James Baldwin|US|France
novelist|Richard Wright|US|France
singer|Nina Simone|US|France
singer|Tina Turner|US|Switzerland
novelist|George Orwell|India|UK
writer|Rudyard Kipling|India|UK
actress|Vivien Leigh|India|UK
novelist|Albert Camus|Algeria|France
philosopher|Jacques Derrida|Algeria|France
fashion designer|Yves Saint Laurent|Algeria|France
singer|Dalida|Egypt|France
dictator|Idi Amin|Uganda|Saudi
shah|Mohammad Reza Pahlavi|Iran|Egypt
president|Ferdinand Marcos|Philippines|US
dictator|Fulgencio Batista|Cuba|Spain
singer|Celia Cruz|Cuba|US
actor|Desi Arnaz|Cuba|US
singer|Bob Marley|Jamaica|US
activist|Marcus Garvey|Jamaica|UK
painter|Wassily Kandinsky|Russia|France
painter|Mark Rothko|Latvia|US
painter|Willem de Kooning|Netherlands|US
painter|Piet Mondrian|Netherlands|US
painter|Max Ernst|Germany|France
painter|Amedeo Modigliani|Italy|France
artist|Man Ray|US|France
painter|El Greco|Greece|Spain
physicist|Ernest Rutherford|NZ|UK
writer|Katherine Mansfield|NZ|France
singer|Bon Scott|Scotland|UK
physicist|Lise Meitner|Austria|UK
soprano|Maria Callas|US|France
educator|Maria Montessori|Italy|Netherlands
actor|Rudolph Valentino|Italy|US
composer|Gioachino Rossini|Italy|France
composer|Jean-Baptiste Lully|Italy|France
composer|Jacques Offenbach|Germany|France
composer|Johannes Brahms|Germany|Austria
composer|Domenico Scarlatti|Italy|Spain
painter|Francisco Goya|Spain|France
poet|Kahlil Gibran|Lebanon|US
writer|Arthur C. Clarke|UK|SriLanka
dancer|Mata Hari|Netherlands|France
primatologist|Dian Fossey|US|Rwanda
prime minister|Golda Meir|Ukraine|Israel
prime minister|David Ben-Gurion|Poland|Israel
journalist|Theodor Herzl|Hungary|Austria
writer|Stefan Zweig|Austria|Brazil
novelist|Erich Maria Remarque|Germany|Switzerland
physician|Josef Mengele|Germany|Brazil
war criminal|Adolf Eichmann|Germany|Israel
actress|Marlene Dietrich|Germany|France
architect|Ludwig Mies van der Rohe|Germany|US
architect|Walter Gropius|Germany|US
philosopher|Friedrich Engels|Germany|UK
astronomer|William Herschel|Germany|UK
fashion designer|Karl Lagerfeld|Germany|France
fashion designer|Gianni Versace|Italy|US
fashion designer|Elsa Schiaparelli|Italy|France
psychologist|Erich Fromm|Germany|Switzerland
physician|Paracelsus|Switzerland|Austria
mathematician|Leonhard Euler|Switzerland|Russia
explorer|Vitus Bering|Denmark|Russia
painter|Anthony van Dyck|Belgium|UK
painter|Peter Paul Rubens|Germany|Belgium
writer|Isaac Asimov|Russia|US
novelist|Ayn Rand|Russia|US
poet|Joseph Brodsky|Russia|US
guitarist|Django Reinhardt|Belgium|France
singer|Jacques Brel|Belgium|France
novelist|Georges Simenon|Belgium|Switzerland
instrument maker|Adolphe Sax|Belgium|France
playwright|Eugène Ionesco|Romania|France
sculptor|Constantin Brâncuși|Romania|France
writer|Elie Wiesel|Romania|US
historian|Ibn Khaldun|Tunisia|Egypt
philosopher|Avicenna|Uzbekistan|Iran
philosopher|Maimonides|Spain|Egypt
philosopher|Averroes|Spain|Morocco
missionary|Francis Xavier|Spain|China
saint|Ignatius of Loyola|Spain|Italy
explorer|Vasco da Gama|Portugal|India
conquistador|Francisco Pizarro|Spain|Peru
conquistador|Hernando de Soto|Spain|US
conquistador|Vasco Núñez de Balboa|Spain|Panama
footballer|Eusébio|Mozambique|Portugal
footballer|Alfredo Di Stéfano|Argentina|Spain
novelist|D. H. Lawrence|UK|France
poet|John Keats|UK|Italy
poet|Percy Bysshe Shelley|UK|Italy
poet|Lord Byron|UK|Greece
poet|Elizabeth Barrett Browning|UK|Italy
explorer|Robert O'Hara Burke|Ireland|Australia
nun|Mother Teresa|-|India'''
C['Monacox']=dict(al=['Monaco'],cap='-',lang='French',cont='-',cur='euro')
CITY=dict(l.split('=') for l in '''George Frideric Handel=Halle>Germany,London>UK
Oscar Wilde=Dublin>Ireland,Paris>France
James Joyce=Dublin>Ireland,Zurich;Zürich>Switzerland
Antonio Vivaldi=Venice>Italy,Vienna>Austria
Johannes Brahms=Hamburg>Germany,Vienna>Austria
Jacques Offenbach=Cologne>Germany,Paris>France
Heinrich Heine=Düsseldorf>Germany,Paris>France
Alfred Nobel=Stockholm>Sweden,Sanremo;San Remo>Italy
Marlene Dietrich=Berlin>Germany,Paris>France
Peter Paul Rubens=Siegen>Germany,Antwerp>Belgium
Anthony van Dyck=Antwerp>Belgium,London>UK
Leonhard Euler=Basel>Switzerland,Saint Petersburg;St. Petersburg;St Petersburg;Petersburg>Russia
Jorge Luis Borges=Buenos Aires>Argentina,Geneva>Switzerland
Erasmus=Rotterdam>Netherlands,Basel>Switzerland
John Keats=London>UK,Rome>Italy
Elizabeth Barrett Browning=Durham>UK,Florence>Italy
Ernest Rutherford=-
Elsa Schiaparelli=Rome>Italy,Paris>France
Jimi Hendrix=Seattle>US,London>UK
Josephine Baker=St. Louis>US,Paris>France
Bob Marley=-
John von Neumann=Budapest>Hungary,Washington>US
Harry Houdini=Budapest>Hungary,Detroit>US
Domenico Scarlatti=Naples>Italy,Madrid>Spain
Fritz Lang=Vienna>Austria,Los Angeles;Beverly Hills>US
Maimonides=Córdoba;Cordoba>Spain,Cairo;Fustat>Egypt
Samuel Beckett=Dublin>Ireland,Paris>France
Constantin Brâncuși=-
Yves Saint Laurent=Oran>Algeria,Paris>France
Amedeo Modigliani=Livorno;Leghorn>Italy,Paris>France
Gianni Versace=Reggio Calabria>Italy,Miami;Miami Beach>US
Mata Hari=-
Karl Lagerfeld=Hamburg>Germany,Paris;Neuilly-sur-Seine>France'''.split('\n'))
SKIPCITY={'Elizabeth Barrett Browning','Yves Saint Laurent','Maimonides'}
for l in P.split('\n'):
    o,s,a,b=l.split('|')
    if a=='-': continue
    if s in CITY and CITY[s]!='-' and s not in SKIPCITY:
        x,y=[z.split('>') for z in CITY[s].split(',')]
        raw.append(dict(f='person_city',s=s,ra='city where {subject} was born',rb='city where {subject} died',A=(x[0].split(';'),C[x[1]]['al']),B=(y[0].split(';'),C[y[1]]['al']),r2='is located in the country of',m=o,conf='high',note=''))
    else: T('person_country',s,'country where {subject} was born',a,'country where {subject} died',b,o)

# --- US states / provinces
CAP=dict(x.split('=') for x in "California=Sacramento,Utah=Salt Lake City,Nevada=Carson City,Idaho=Boise,Colorado=Denver,Wyoming=Cheyenne,New Mexico=Santa Fe,Montana=Helena,Arizona=Phoenix,Kansas=Topeka,Texas=Austin,Missouri=Jefferson City,Louisiana=Baton Rouge,Arkansas=Little Rock,Mississippi=Jackson,Tennessee=Nashville,Alabama=Montgomery,Georgia=Atlanta,Florida=Tallahassee,Illinois=Springfield,Ohio=Columbus,Minnesota=Saint Paul;St. Paul;St Paul,Michigan=Lansing,Pennsylvania=Harrisburg,Massachusetts=Boston,Rhode Island=Providence,Connecticut=Hartford,Oregon=Salem,Kentucky=Frankfort,New York=Albany,Alberta=Edmonton,Manitoba=Winnipeg,Saskatchewan=Regina,Ontario=Toronto,Queensland=Brisbane,Victoria=Melbourne,North Dakota=Bismarck,Nebraska=Lincoln,Maryland=Annapolis,New Jersey=Trenton,Delaware=Dover".split(','))
for l in '''Nevada W California|E Utah
Utah W Nevada|E Colorado
Colorado N Wyoming|S New Mexico
Wyoming N Montana|S Colorado
Arizona N Utah|E New Mexico
New Mexico N Colorado|W Arizona
Oklahoma N Kansas|S Texas
Arkansas N Missouri|S Louisiana
Louisiana N Arkansas|W Texas
Mississippi N Tennessee|E Alabama
Alabama N Tennessee|E Georgia
Georgia S Florida|W Alabama
Indiana W Illinois|E Ohio
Iowa N Minnesota|S Missouri
Connecticut N Massachusetts|E Rhode Island
Rhode Island N Massachusetts|W Connecticut
California N Oregon|E Nevada
Saskatchewan W Alberta|E Manitoba
Manitoba W Saskatchewan|E Ontario
New South Wales N Queensland|S Victoria'''.split('\n'):
    x,y=l.split('|'); m=re.match(r'(.+) ([NSEW]) (.+)',x); s=m[1]; b=y.split(' ',1)
    k='province' if s in('Saskatchewan','Manitoba') else 'state'
    raw.append(dict(f='state_neighbour',s=s,ra=f'{k} directly {D[m[2]]} of',rb=f'{k} directly {D[b[0]]} of',A=([m[3]],CAP[m[3]].split(';')),B=([b[1]],CAP[b[1]].split(';')),r2=REL['cap'],m=k,conf='high',note=''))
# --- capital / second city, regional
for s,ra,a,aa,rb,b,bb,r2 in [
 ('Ohio','second-largest city of','Cleveland','Browns','third-largest city of','Cincinnati','Bengals','is home to the NFL team called the'),
 ('Pakistan','largest city of','Karachi','Sindh','second-largest city of','Lahore','Punjab','is in the province of'),
 ('Tennessee','capital of','Nashville','Davidson','second-largest city of','Memphis','Shelby','is located in the county of'),
 ('South Africa.','largest city of','Johannesburg','Gauteng','legislative capital of','Cape Town','Western Cape','is in the province of'),
 ('Scotland','capital of','Edinburgh','Forth','largest city of','Glasgow','Clyde','lies on the estuary called the Firth of'),
 ('Bavaria','capital of','Munich','Isar','second-largest city of','Nuremberg','Pegnitz','lies on the river'),
 ('England','capital of','London','Thames','second-largest city of','Birmingham','x','lies on the river'),
 ('Hawaii','capital of','Honolulu','Oahu;Oʻahu;O\'ahu','second-largest city of','x','x','x')]:
    if bb=='x' or s.endswith('.') or s=='Scotland': continue
    raw.append(dict(f='city_of_place',s=s,ra=ra,rb=rb,A=([a],aa.split(';')),B=([b],bb.split(';')),r2=r2,m='place',conf='high',note=''))
# --- elements
EL='hydrogen H,helium He,lithium Li,beryllium Be,boron B,carbon C,nitrogen N,oxygen O,fluorine F,neon Ne,sodium Na,magnesium Mg,aluminum Al,silicon Si,phosphorus P,sulfur S,chlorine Cl,argon Ar,potassium K,calcium Ca,scandium Sc,titanium Ti,vanadium V,chromium Cr,manganese Mn,iron Fe,cobalt Co,nickel Ni,copper Cu,zinc Zn,gallium Ga'.split(',')
EL2='palladium Pd,silver Ag,cadmium Cd,indium In,tin Sn,antimony Sb,tellurium Te,iodine I,xenon Xe,cesium Cs,barium Ba'.split(',')
EL3='iridium Ir,platinum Pt,gold Au,mercury Hg,thallium Tl,lead Pb,bismuth Bi'.split(',')
AL={'aluminum':['aluminum','aluminium'],'sulfur':['sulfur','sulphur'],'cesium':['cesium','caesium']}
for E_ in(EL,EL2,EL3):
    E_=[x.split() for x in E_]
    for i in range(1,len(E_)-1):
        a,s,b=E_[i-1],E_[i],E_[i+1]
        if 'tin' in(a[0],b[0]): continue
        raw.append(dict(f='element',s=s[0],ra='element that comes right before {subject} in the periodic table',rb='element that comes right after {subject} in the periodic table',A=(AL.get(a[0],[a[0]]),[a[1]]),B=(AL.get(b[0],[b[0]]),[b[1]]),r2='has the chemical symbol',m='element',conf='high',note=''))
# --- myth
RO=dict(Zeus='Jupiter;Jove',Hera='Juno',Cronus='Saturn',Demeter='Ceres',Hades='Pluto',Aphrodite='Venus',Ares='Mars',Persephone='Proserpina;Proserpine',Poseidon='Neptune',Hermes='Mercury',Athena='Minerva')
for s,ra,a,rb,b in [('Persephone','mother','Demeter','husband','Hades'),('Ares','father','Zeus','mother','Hera'),('Hephaestus','mother','Hera','wife','Aphrodite'),('Eros','mother','Aphrodite','father','Ares'),('Hades','wife','Persephone','father','Cronus'),('Zeus','wife','Hera','father','Cronus'),('Polyphemus',None,0,0,0)]:
    if ra is None: continue
    raw.append(dict(f='myth',s=s,ra=ra+' of the Greek god'+('dess' if s=='Persephone' else ''),rb=rb+' of the Greek god'+('dess' if s=='Persephone' else ''),A=([a]+(['Kronos'] if a=='Cronus' else []),RO[a].split(';')),B=([b]+(['Kronos'] if b=='Cronus' else []),RO[b].split(';')),r2='was known to the Romans as',m='myth',conf='high',note=''))
# --- films
AN=dict(EN2='England;United Kingdom;Britain',US='United States;USA;America',UK='England;United Kingdom;UK;Britain',WA='Wales;United Kingdom;UK;Britain',NI='Northern Ireland;United Kingdom;UK',CA='Canada',AU='Australia',NZ='New Zealand',AT='Austria',NL='Netherlands;Holland',MX='Mexico',ES='Spain',IE='Ireland',TW='Taiwan',DK='Denmark',IS='Iceland',PL='Poland',FR='France',GR='Greece',CL='Chile',IL='Israel',SA='South Africa',IT='Italy',DE='Germany',SE='Sweden',CZ='Czech Republic;Czechoslovakia;Czechia',CN='China',KR='South Korea',NO='Norway',BE='Belgium',UA='Ukraine',LB='Lebanon',BR='Brazil',SC='Scotland;United Kingdom;UK;Britain',PT='Portugal')
def pn(x):
    n,c=x.rsplit(':',1); sur=n.split()[-1]
    if '/' in n: n,sur=n.split('/')
    return ([n] if n==sur else [n,sur]),AN[c].split(';')
def film(s,ra,a,rb,b,fam,m,conf='high',note=''):
    raw.append(dict(f=fam,s=s,ra=ra,rb=rb,A=pn(a),B=pn(b),r2='was born in the country of',m=m,conf=conf,note=note))
for l in '''Terminator 2: Judgment Day|James Cameron:CA|Arnold Schwarzenegger:AT
Total Recall|Paul Verhoeven:NL|Arnold Schwarzenegger:AT|1990
Predator|John McTiernan:US|Arnold Schwarzenegger:AT|1987
Conan the Barbarian|John Milius:US|Arnold Schwarzenegger:AT|1982
Aliens|James Cameron:CA|*Sigourney Weaver:US|1986
Alien|Ridley Scott:UK|*Sigourney Weaver:US|1979
A Beautiful Mind|Ron Howard:US|Russell Crowe:NZ
Master and Commander: The Far Side of the World|Peter Weir:AU|Russell Crowe:NZ
Interstellar|Christopher Nolan:UK|Matthew McConaughey:US
Oppenheimer|Christopher Nolan:UK|Cillian Murphy:IE
Gravity|Alfonso Cuarón:MX|*Sandra Bullock:US|2013
Biutiful|Alejandro González Iñárritu/Iñárritu:MX|Javier Bardem:ES
Prisoners|Denis Villeneuve:CA|Hugh Jackman:AU|2013
Dune|Denis Villeneuve:CA|Timothée Chalamet:US|2021
The Fly|David Cronenberg:CA|Jeff Goldblum:US|1986
Lincoln|Steven Spielberg:US|Daniel Day-Lewis/Day-Lewis:UK|2012
Phantom Thread|Paul Thomas Anderson:US|Daniel Day-Lewis/Day-Lewis:UK
GoldenEye|Martin Campbell:NZ|Pierce Brosnan:IE
The Mask of Zorro|Martin Campbell:NZ|Antonio Banderas:ES
Mad Max: Fury Road|George Miller:AU|Tom Hardy:UK
Witness|Peter Weir:AU|Harrison Ford:US|1985
The Pianist|Roman Polanski:FR|Adrien Brody:US|2002
Man on the Moon|Miloš Forman:CZ|Jim Carrey:CA
The Mask|Chuck Russell:US|Jim Carrey:CA|1994
How the Grinch Stole Christmas|Ron Howard:US|Jim Carrey:CA|2000
Speed|Jan de Bont/de Bont:NL|Keanu Reeves:LB|1994
John Wick|Chad Stahelski:US|Keanu Reeves:LB
First Blood|Ted Kotcheff:CA|Sylvester Stallone:US
Deadpool|Tim Miller:US|Ryan Reynolds:CA
Jackie|Pablo Larraín:CL|*Natalie Portman:IL|2016
Spencer|Pablo Larraín:CL|*Kristen Stewart:US|2021
Poor Things|Yorgos Lanthimos:GR|*Emma Stone:US
The Favourite|Yorgos Lanthimos:GR|*Olivia Colman:UK
The Lobster|Yorgos Lanthimos:GR|Colin Farrell:IE
The Banshees of Inisherin|Martin McDonagh:UK|Colin Farrell:IE
Three Billboards Outside Ebbing, Missouri|Martin McDonagh:UK|*Frances McDormand:US
Melancholia|Lars von Trier/von Trier:DK|*Kirsten Dunst:US|2011
Dancer in the Dark|Lars von Trier/von Trier:DK|*Björk:IS
Breaking the Waves|Lars von Trier/von Trier:DK|*Emily Watson:UK
Blue Jasmine|Woody Allen:US|*Cate Blanchett:AU
Tár|Todd Field:US|*Cate Blanchett:AU
Monster|Patty Jenkins:US|*Charlize Theron:SA|2003
Atomic Blonde|David Leitch:US|*Charlize Theron:SA
Lucy|Luc Besson:FR|*Scarlett Johansson:US|2014
Tinker Tailor Soldier Spy|Tomas Alfredson:SE|Gary Oldman:UK|2011
Frida|Julie Taymor:US|*Salma Hayek:MX|2002
Evita|Alan Parker:UK|*Madonna:US|1996
Dr. Strangelove|Stanley Kubrick:US|Peter Sellers:UK
Being There|Hal Ashby:US|Peter Sellers:UK
A Fistful of Dollars|Sergio Leone:IT|Clint Eastwood:US
Once Upon a Time in America|Sergio Leone:IT|Robert De Niro/De Niro:US
Rear Window|Alfred Hitchcock:UK|James Stewart:US
My Fair Lady|George Cukor:US|*Audrey Hepburn:BE|1964
Gaslight|George Cukor:US|*Ingrid Bergman:SE|1944
Ninotchka|Ernst Lubitsch:DE|*Greta Garbo:SE
Independence Day|Roland Emmerich:DE|Will Smith:US|1996
The Patriot|Roland Emmerich:DE|Mel Gibson:US|2000
Troy|Wolfgang Petersen:DE|Brad Pitt:US|2004
Air Force One|Wolfgang Petersen:DE|Harrison Ford:US
Resident Evil|Paul W. S. Anderson:EN2|*Milla Jovovich:UA|2002
Nomadland|Chloé Zhao:CN|*Frances McDormand:US
Moonstruck|Norman Jewison:CA|*Cher:US
Fiddler on the Roof|Norman Jewison:CA|Topol:IL|1971
Dallas Buyers Club|Jean-Marc Vallée:CA|Matthew McConaughey:US
Captain Phillips|Paul Greengrass:UK|Tom Hanks:US
The Bourne Supremacy|Paul Greengrass:UK|Matt Damon:US
The Imitation Game|Morten Tyldum:NO|Benedict Cumberbatch:UK
Only God Forgives|Nicolas Winding Refn/Refn:DK|Ryan Gosling:CA
Snowpiercer|Bong Joon-ho/Bong:KR|Chris Evans:US|2013
Paris, Texas|Wim Wenders:DE|Harry Dean Stanton:US
The Machinist|Brad Anderson:US|Christian Bale:WA
Vice|Adam McKay:US|Christian Bale:WA|2018
Elvis|Baz Luhrmann:AU|Austin Butler:US|2022
Romeo + Juliet|Baz Luhrmann:AU|Leonardo DiCaprio:US|1996
The Passenger|Michelangelo Antonioni:IT|Jack Nicholson:US|1975'''.split('\n'):
    t=l.split('|'); y=(t[3]+' ') if len(t)>3 else ''
    b=t[2]; w='lead actress' if b[0]=='*' else 'lead actor'
    film(t[0],f'director of the {y}film',t[1],f'{w} of the {y}film',b.lstrip('*'),'film',f'The {y}film')
for l in '''The Bridge on the River Kwai|Pierre Boulle:FR|David Lean:UK
The Lovely Bones|Alice Sebold:US|Peter Jackson:NZ
The Constant Gardener|John le Carré/le Carré:UK|Fernando Meirelles:BR
Blindness|José Saramago:PT|Fernando Meirelles:BR
Hannibal|Thomas Harris:US|Ridley Scott:UK
Cold Mountain|Charles Frazier:US|Anthony Minghella:UK
Strangers on a Train|Patricia Highsmith:US|Alfred Hitchcock:UK
War Horse|Michael Morpurgo:UK|Steven Spielberg:US
2001: A Space Odyssey|Arthur C. Clarke:UK|Stanley Kubrick:US
Matilda|Roald Dahl:WA|Danny DeVito:US'''.split('\n'):
    t=l.split('|'); y='1996 ' if t[0]=='Matilda' else ''
    film(t[0],'author of the novel',t[1],f'director of the {y}film',t[2],'book_film','The novel')

MED={'the Strait of Hormuz':'part of the southern shore belongs to the United Arab Emirates','the Dead Sea':'part of the western shore is the West Bank','Fiddler on the Roof':'Topol was born in Tel Aviv before the state of Israel existed','Eros':'parentage of Eros differs between sources','Bavaria':'second river is minor','Idi Amin':'exact birthplace disputed, country is not','Erasmus':'Rotterdam is the usual but not certain birthplace','Karl Lagerfeld':'died in Neuilly-sur-Seine, just outside Paris','Fritz Lang':'died in Beverly Hills, in greater Los Angeles','Gianni Versace':'died in Miami Beach','the Hindenburg disaster':'wordy first relations'}
for s_ in 'China|Tanzania|Rwanda|Burundi|Ghana|Angola|Botswana|Tajikistan|Turkmenistan|Cambodia|Cameroon|Chad|Zambia|Malawi|Iraq|Syria|Kazakhstan|Hungary|Kyrgyzstan|Sudan|Uganda|Ethiopia|Somalia|Mauritania|Senegal|Argentina|Israel|Djibouti|Paraguay|Belarus|Azerbaijan|Ukraine|Bulgaria|Jordan|Laos|Afghanistan|North Macedonia|Oman'.split('|'): MED[s_]='another country also touches one of the two sides; the main neighbour is given'
for s_ in ('New Mexico','Louisiana','Connecticut','Nevada'): MED[s_]='another state also touches one of the two sides; the main neighbour is given'
for s_ in ('Freddie Mercury','Golda Meir','David Ben-Gurion','Mark Rothko','Avicenna','Elie Wiesel','Marie Curie','George Orwell','Rudyard Kipling','Vivien Leigh','Constantin Brâncuși'): MED.setdefault(s_,'birthplace was under another state at the time; the modern country is given') if s_ not in('Elie Wiesel','Constantin Brâncuși') else None
# ======= build
def words(al): return {w.lower() for a in al for w in re.findall(r"[^\W\d_]+",a) if len(w)>=4}
def clash(x,y):
    x,y=x.lower(),y.lower(); return x in y or y in x
def contains(t,n):
    return re.search(r"(?<!\w)"+re.escape(n)+r"(?!\w)",t) is not None if len(n)<4 else n.lower() in t.lower()
def mk(r,s): return 'The '+(r.replace('{subject}',s) if '{subject}' in r else r+' '+s)
MT=dict(neighbour=['Many tourists who visit {s} take photographs of the','Schoolchildren in {s} usually start the day with','A typical family meal in {s} is made with'],
 state_neighbour=['Many tourists who visit {s} take photographs of the','Schoolchildren in {s} usually start the day with','Farmers in {s} watch the weather because'],
 city_of_place=['Many tourists who visit {s} take photographs of the'],
 geography=['Many travellers have written about {s} in their','A photograph of {s} appeared on the cover of the','Geography students learn about {s} in their'],
 sport=['Millions of fans watched {s} on','Newspapers printed many stories about {s} during the','The television audience for {s} was very'],
 event=['Historians have written many books about {s} and its','The museum has a room about {s} with old','Students read a chapter about {s} in their'],
 person_country=['The {o} {s} is remembered today for','Many books have been written about the {o} {s} and','A documentary about the {o} {s} was shown on'],
 element=['Chemistry students learn about {s} in their','The teacher wrote the word {s} on the','A short article about {s} appeared in the'],
 myth=['Many old stories about {s} were told by'],
 film=['{o} {s} was praised by critics for its','{o} {s} sold many tickets during its first','Many viewers remember {o} {s} because of its'],
 book_film=['{o} {s} was praised by critics for its','Many readers remember {o} {s} because of its'])
MT['person_city']=MT['person_country']
drops=[]; items=[]; seen=set()
for r in raw:
    s=r['s']
    if s.lower() in V1S: drops.append((s,'in v1')); continue
    if s.lower() in seen: drops.append((s,'dup')); continue
    seen.add(s.lower())
    h=int(hashlib.md5(s.encode()).hexdigest(),16); t=MT[r['f']][h%len(MT[r['f']])]
    o=r['m'] or ''
    if r['f'] in('film','book_film') and not t.startswith('{o}'): o=o[0].lower()+o[1:]
    r['mention']=t.format(s=s,o=o); r['mention']=r['mention'][0].upper()+r['mention'][1:] if s[0].islower() else r['mention']
    da,db=mk(r['ra'],s),mk(r['rb'],s); opts=[]
    if 'r2' in r: cands=[(r['r2'],r['A'],r['B'],THE.get('x',''),'')]
    else:
        a,b=C[r['a']],C[r['b']]; aa,ab=a['al'][:],b['al'][:]
        for x,y in((aa,ab),(ab,aa)):
            if y[0]=='United States': x[:]=[z for z in x if 'United' not in z]
        if r['a'] in THE: aa.insert(1,'the '+aa[0])
        if r['b'] in THE: ab.insert(1,'the '+ab[0])
        cands=[(REL[k],(aa,a[k].split(';')),(ab,b[k].split(';')),THE.get(r['a'],''),THE.get(r['b'],'')) for k in REL if a[k]!='-' and b[k]!='-']
        # Historic politics: a "West Germany"-era fact is never paired with Berlin (handled in data)
    why=[]
    for r2,A,B,ta,tb in cands:
        if any(clash(x,y) for x in A[1] for y in B[1]) and r['f'] not in('film','book_film','person_city'): why.append((r2[:14],'answers clash'));continue
        if {x.lower() for x in A[1]}&{x.lower() for x in B[1]}: why.append('shared ans');continue
        if words(A[0])&words(B[0]): why.append('bridge words');continue
        if r['f']!='element' and any(x.lower()[:4]==y.lower()[:4] for S in(A,B) for x in S[0] for y in S[1]): why.append((r2[:14],'answer~bridge'));continue
        def named(d,al): return f'{d} is {al}. {d} {r2}'
        pr=[da+' '+r2,db+' '+r2,da+' is',db+' is',r['mention']]
        na,nb=named(da,A[0][0]),named(db,B[0][0])
        bad=[x for S in(A,B) for x in S[0]+[w for z in S[0] for w in re.findall(r"[^\W\d_]{3,}",z) if w.lower() not in('the','and','von','van','del','der')] for p in pr if (contains(p,x) or re.search(r"(?<!\w)"+re.escape(x)+r"(?!\w)",p))]
        bad+=[x for S in(A,B) for x in S[1] for p in pr+[na,nb] if contains(p,x)]
        if bad: why.append((r2[:14],sorted(set(bad))));continue
        opts.append((r2,A,B))
    if not opts: drops.append((r['f'],s,why)); continue
    r['opts']=opts; items.append(r)
W={REL['cap']:.48,REL['lang']:.2,REL['cont']:.14,REL['cur']:.18}
use=Counter(); au=Counter()
for r in sorted((x for x in items if 'r2' not in x),key=lambda r:(len(r['opts']),hashlib.md5(r['s'].encode()).hexdigest())):
    ch=min(r['opts'],key=lambda o:(use[o[0]]+1)/W[o[0]]+.35*(au[o[1][1][0]]+au[o[2][1][0]]))
    use[ch[0]]+=1; au[ch[1][1][0]]+=1; au[ch[2][1][0]]+=1; r['opts']=[ch]
out=[]
for i,r in enumerate(items,1):
    r2,A,B=r['opts'][0]; s=r['s']
    def side(rel,S):
        d=mk(rel,s); al=S[0]
        br=al[-1] if r['f'] in('film','book_film') else al[0]
        return dict(first_relation=rel,twohop=f'{d} {r2}',onehop=f'{d} is',desc=d,bridge=br,bridge_aliases=al,answer=S[1][0],answer_aliases=S[1],named=f'{d} is {al[1] if al[1:] and al[1]=="the "+al[0] else al[0]}. {d} {r2}')
    out.append(dict(id=f'tp2-{i:04d}',family=r['f'],subject=s,second_relation=r2,A=side(r['ra'],A),B=side(r['rb'],B),mention=r['mention'],confidence='medium' if s in MED else 'high',note=MED.get(s,'')))
for d in drops: print('DROP',d)
bu=Counter(x[k]['bridge_aliases'][0] for x in out for k in'AB'); an=Counter(x[k]['answer'] for x in out for k in'AB')
print(len(out),Counter(x['family'] for x in out),use);print(bu.most_common(15));print(an.most_common(20))
if len(sys.argv)>1:
    with open(sys.argv[1],'w',encoding='utf-8') as f: json.dump(out,f,indent=1,ensure_ascii=False)
json.dump(out,open('/root/t6v2/out.json','w'),ensure_ascii=False)
