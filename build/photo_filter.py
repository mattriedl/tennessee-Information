"""Picks gallery photos worth showing: drops off-topic, upsetting, private or low-value Wikimedia
Commons images and ranks the rest so landmarks and scenery come first.

Shared by the Washington, Oregon, Nevada and Tennessee sites; keep the copies identical.
Usage: pick(photos, place_name, get=lambda p: (file, caption), limit=6, exclude=set_of_files)
"""
import re

# Never show these: violence/crime, death, sex industry, politics/people, documents, products, ads, private snapshots.
BAD = re.compile(r'''\b(shoot(ing|er|ers)?|gunman|murder\w*|homicide|crime|criminal|victim\w*|police|sheriff|arrest\w*|swat|
    crash\w*|accident\w*|wreck(ed|age)?|collision|explosion|riot\w*|protest\w*|
    brothel\w*|cathouse|strip\s?club|adult\s(store|shop)|gentlemen'?s\sclub|
    grave\w*|headstone\w*|cemetery|cemeteries|funeral|memorial\sservice|tomb\w*|
    president|senator|governor|obama|trump|biden|clinton|debate|candidate|campaign|rally|politician|
    enumeration|scope\sand\scontent|identifier:|abstract/medium|persistent\surl|piction\sid|album\scaption|index\scard|
    record\sgroup|nara\b|scanned|manuscript|document|newspaper|letterhead|certificate|census\b|
    kleinite|mineral|specimen|locality:|fossil\sspecimen|
    howitzer|tank\b|missile|ammunition|rifle|gun\b|guns\b|firearm\w*|paintball|
    dolphin\w*|captive|zoo\senclosure|
    gas\sstation|petrol|fuel\sstation|mcdonald'?s|family\sdollar|dollar\stree|walmart|costco|7-eleven|starbucks|
    gesture\scontrol|smart\sdevice\w*|headset|smartphone|iphone|camera\sdrone|drone\sshot|booth|trade\sshow|conference|
    team\sphoto|wrestlemania|wwe\b|
    cotton\sregion\sshelter|thermometer\w*|rain\sgauge|sensor|cell\stower|transformer|substation|
    my\swife|my\shusband|my\sson|my\sdaughter|my\sfriend|selfie|i\ssnapped|i\stook|we\stook|me\sand|tagged|
    toilet\w*|restroom\w*|trash|garbage|dumpster|graffiti|homeless|encampment|
    parking\slot|parking\sgarage|interior\sof\sa\sstore|aisle|
    mugshot|prison|jail|penitentiary|inmate\w*|detention|courtroom|
    hippy|hippie|naked|nude|bikini|lingerie|beer\scan|beers|drunk|hangover|
    weed|cannabis|marijuana|dispensar\w*|vape|tobacco|cigar\w*|
    for\ssale|real\sestate\slisting|advertis\w*|billboard|
    photo\sby|complete\sassignment|ambulance|fire\s(engine|truck|department)|engine\s\d+|firefight\w*|brush\sfire|wildfire|fire\sburns|
    satellite|color\sguard|k-9|interceptor|patrol|mobile\scommand|night\sout|bus\s\d+|lizard|weed|at\shome|my\sdad|hilarious|
    sorry|blurry|dirt\slot|logo|moving\stape|scale\smodel|spricht|mayor|award\w*|students?|high\sschool|elementary|
    500px|dahlstroms|www\.|https?://|debutante|burro\sin\sa\sbar|pop\sart|jacket|hat\swith|unknown\swoman|unknown\sman|
    \bI\s(found|was|went|got|had|saw)\b|my\s(\w+\s)?friends|=\)|:\)|national\sguard|soldiers?|sgt\.|spc\.|
    humping|toy\strains?|debris|tires|files\sproduced|pagebanner|wikivoyage|disaster|tracking\sdevice|exercise\ssystem|\bdevice\b|
    we\s(were|went|had|got|stayed)|our\s(condo|hotel|trip|room|car|house)|
    acura|integra|corvette|mustang|car\sshow|cocktails?|freezers?|buffet|menu|pizza|burgers?|fries|wikipedia\.org|secretary|school\sbus|u\.s\.\sarmy\sphoto|cleared\sfor\spublic\srelease)\b''', re.X | re.I)

# Words that usually mean a picture worth showing a visitor.
GOOD = re.compile(r'''\b(downtown|skyline|panorama|aerial|overlook|view\sof|sunset|sunrise|night|park|plaza|square|
    waterfront|river|lake|bay|harbor|harbour|beach|falls|waterfall|mountain\w*|peak|butte|canyon|valley|trail|garden\w*|
    main\sstreet|historic|museum|theat(er|re)|opera\shouse|courthouse|capitol|city\shall|church|cathedral|mission|
    bridge|lighthouse|pier|marina|ferry|station|depot|library|university|college|campus|stadium|arena|
    festival|parade|market|mural|street\sart|fountain|monument|landmark|district|neighborhood|vineyard|farm|orchard|
    snow|autumn|fall\scolors|spring|blossom\w*|tulip\w*|forest|desert|dunes|hot\ssprings|casino|resort|hotel|ski)\b''', re.X | re.I)

# Highway-survey style photos: fine once, but never a whole gallery of them.
ROAD = re.compile(r'''^(view\s(north|south|east|west|northbound|southbound|eastbound|westbound|along|up|down|across|from\sthe)\b.*
    (route|interstate|highway|road|ramp|milepost|overpass|exit|boulevard|avenue|street|parkway|beltway|lane|drive|line\b))|
    \b(milepost|overpass|on-?ramp|off-?ramp|the\sramp|junction\swith|interchange|signs?\s(for|at|along|near|on)|reassurance\ssign|street\ssigns?|exit\s\d+)\b''', re.X | re.I)

FOREIGN = re.compile(r'\b(vue\ssur|periferia|condado\sde|en\s20\d\d|ciudad|calle|stra(ss|ß)e|blick\sauf|vista\sde|ansicht|veduta|panorama\sdi)\b', re.I)
CAMERA = re.compile(r'^(dsc|img|p\d{3,}|dscn|dscf|pict|photo|image|sam|gopr|dji|mvimg|pxl|wp_)[\s_-]*\d', re.I)


def clean(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or '')).strip()


def score(file, caption, name):
    """None = never show. Higher = better."""
    file, cap = clean(file), clean(caption)
    if cap and sum(ord(ch) > 0x24F for ch in cap) > len(cap) * 0.3:
        return None                                   # caption in a non-Latin script
    text = f'{file} {cap}'
    stem = re.sub(r'\.(jpe?g|png|tiff?|webp)$', '', file, flags=re.I)
    if BAD.search(text) or FOREIGN.search(cap) or cap.startswith(('“', '"')):
        return None
    shown = cap or stem
    if CAMERA.match(stem) and (not cap or CAMERA.match(cap)):
        return None                                   # DSC_0019 with no real caption
    words = re.findall(r"[A-Za-z][A-Za-z'’-]+", shown)
    has_name = name.lower() in text.lower()
    if len(words) < 3 and not has_name:
        return None                                   # "gotta go", "loner", "ding ding"
    s = 0.0
    if has_name: s += 2
    s += min(3, len(GOOD.findall(text)))
    if ROAD.search(cap or stem): s -= 3
    if re.match(r'^\(?\d+ in a \d+-picture set\)?', cap, re.I): s -= 1
    if len(cap) > 220: s -= 0.5                       # long Wikipedia-style blurbs truncate badly
    return s


def pick(photos, name, get, limit=6, exclude=()):
    """photos: list; get(p) -> (file, caption). Returns up to `limit` photos, best first, deduplicated."""
    excl = {re.sub(r'[\s_]+', ' ', x).strip().lower() for x in exclude}
    ranked, seen_cap = [], set()
    for i, p in enumerate(photos):
        f, c = get(p)
        if re.sub(r'[\s_]+', ' ', f or '').strip().lower() in excl:
            continue
        sc = score(f or '', c or '', name)
        if sc is None:
            continue
        key = re.sub(r'\W+', '', clean(c or f).lower())[:32]
        if key in seen_cap:
            continue
        seen_cap.add(key)
        ranked.append((sc, i, p))
    ranked.sort(key=lambda t: (-t[0], t[1]))
    out, roads = [], 0
    for sc, i, p in ranked:
        f, c = get(p)
        if ROAD.search(clean(c) or f or ''):
            if roads >= 1:
                continue
            roads += 1
        out.append(p)
        if len(out) >= limit:
            break
    return out


def tidy(caption):
    """Readable caption: drops archive boilerplate and wiki markup."""
    c = clean(caption)
    m = re.match(r'^Image:\s*(.+?)\s+Location:', c)
    if m: c = m.group(1)
    c = re.sub(r'^\(\d+ in a \d+-picture set\)\s*', '', c)
    c = re.sub(r'\b(w|en):(?=[A-Z])', '', c)
    c = re.sub(r'Category:', '', c)
    c = re.sub(r'\s*\(\d{6,}\)\s*$', '', c)
    c = re.sub(r'\.(jpe?g|png)$', '', c, flags=re.I)
    return c[:1].upper() + c[1:] if c else c
