"""Writes the storyboards of the second 4-7 Jan batch: word marks are read from the tightened timings (python3 make_w01b.py <dir with <id>.t.json>)."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); WD = sys.argv[1]
FOL = "follow | movement: FOLLOW slab stamps, handle writes, seven ingots drop in turn | light: the FOLLOW slab | camera: none | sound: the shared sign-off set"
R = []
R.append(dict(id='2027-01-04-gold-rush', beats=[
 ("Everyone expected a *gold rush.* Gold lost *almost half* its value.", 'h_rush', 'rush gold2=gold#2 half'),
 ("For forty years, Americans couldn't freely own *gold bullion.*", 'bars', "couldn't"),
 ("That ended on *December thirty-first, nineteen seventy-four.*", 'cal', 'december nineteen'),
 ("The day before, gold hit a *record:* a *hundred ninety-five dollars.*", 'peak', 'record hundred'),
 ("Then the crowd *never showed up.*", 'queue', 'crowd never'),
 ("By August nineteen seventy-six, gold was *just above a hundred.*", 'slide76', 'august just hundred'),
 ("When everyone knows a buyer is coming, ask how much is *already in the price.*", 'tag', 'buyer already price')],
 notes=["h_rush | movement: six people rush in around the ingot, then run off as it is rubbed away from the right until half is left, the line under it stamps | light: the ingot | camera: none | sound: two stamps, wooden footsteps, a long rub, a thud",
 "bars | movement: an ingot grows, seven bars slam down one after the other out of order | light: the ingot | camera: none | sound: metal clanks",
 "cal | movement: the 30 page tears off and falls away, 31 is under it, 1974 stamps | light: the 31 slab | camera: none | sound: paper tear, stamp",
 "peak | movement: a black line climbs, a dot pops, the price slab lands | light: $195 | camera: none | sound: marker climb, pop, stamp, chime",
 "queue | movement: rope posts pop up at an empty counter, the ropes sway in the wind | light: the ingot on the counter | camera: none | sound: small clanks, wind",
 "slide76 | movement: the line slides down and lands hard | light: the $100 slab | camera: none | sound: falling marker, thud",
 "tag | movement: a price tag swings and settles, the slab stamps on it | light: ALREADY IN? | camera: none | sound: paper, creak, stamp, chime"],
 ig_caption="""why did gold fall after 1974?

on december 31, 1974 americans could freely own gold bullion again. many analysts expected a wave of buying. gold hit a record above $195 the day before, then slid to just above $100 by august 1976.

the buyers everyone was waiting for mostly stayed home. when a big buyer is common knowledge, i try to ask how much of it is already in the price.

have you ever bought something because "everyone" was about to?

nfa, just how i read it.

#gold #goldprice #goldhistory #marketpsychology #investing""",
 sources=['record on 30 Dec 1974, the day before legalization (Mises Institute, "Happy New Year: a toast to 50 years of legalized gold")', 'expected buying wave and the August 1976 low (California Management Review, 1979, "New Gold Rush")']))
R.append(dict(id='2027-01-05-seventeen-hikes', beats=[
 ("The Fed raised rates *seventeen times* in a row. Gold rose *almost fifty percent.*", 'h_17', 'gold fifty'),
 ("That was June *two thousand four* to June *two thousand six.*", 'from_to', 'four six'),
 ("Higher rates are supposed to hurt gold, because gold pays *no interest.*", 'nointerest', 'hurt pays no'),
 ("But those hikes came in *small steps,* and the Fed *signaled them* in advance.", 'signal', 'small signaled'),
 ("So don't just ask if the Fed is hiking. Ask if it's hiking *more than people expected.*", 'surprise', 'ask2=ask#2 more expected')],
 notes=["h_17 | movement: an ingot hops up seventeen steps drawn one by one | light: the ingot | camera: none | sound: two stamps, seventeen wooden steps rising in pitch",
 "from_to | movement: a small hatched bar, then a tall one fills | light: the 5.25% bar | camera: none | sound: marker, pour, stamps",
 "nointerest | movement: banknotes stack on the savings side, the gold side stays at 0% | light: the ingot | camera: none | sound: paper notes, a stamp",
 "signal | movement: five even steps, a megaphone kicks back as it speaks | light: the slab it says | camera: none | sound: wooden steps, a clank",
 "surprise | movement: a bar fills to the dashed expected line, then a block pushes above it | light: the part above the line | camera: none | sound: marker, pour, pop, chime"],
 ig_caption="""does gold fall when the fed raises rates?

not always. from june 2004 to june 2006 the fed went from 1% to 5.25% in 17 straight hikes, and gold gained almost 50%.

it isn't a rule the other way either: one study of 11 hiking cycles since 1971 found gold rose in 6 and fell in 5. so i look at the surprise, not just the hike.

did you think rate hikes always hurt gold?

nfa, just how i read it.

#gold #goldprice #federalreserve #interestrates #ratehikes""",
 sources=['gold +48.9% in the 2004-2006 cycle (Fortune, 4 Dec 2026)', 'gold +49.6%, 17 hikes, 11 cycles since 1971 (Zeal LLC, "Gold in Fed-Rate-Hike Cycles")']))
R.append(dict(id='2027-01-06-britain-sold', beats=[
 ("Britain sold about *half its gold.* And it *told everyone* first.", 'h_pile', 'told'),
 ("The plan was *announced* on *May seventh, nineteen ninety-nine.*", 'announce', 'announced may'),
 ("By the first auction, two months later, gold had already dropped about *ten percent.*", 'presale', 'auction dropped ten'),
 ("Then in September, European central banks agreed to *limit their sales.*", 'cap400', 'agreed limit'),
 ("In two weeks, gold jumped about *a quarter.*", 'jump99', 'jumped quarter'),
 ("With big sellers, *the announcement* can move gold before *a single bar* is sold.", 'unsold', 'announcement move single')],
 notes=["h_pile | movement: three of six ingots slide out of the pyramid and leave dashed outlines | light: the ingots left | camera: none | sound: two stamps, metal slides",
 "announce | movement: a big megaphone kicks back, the date stamps | light: the date slab | camera: none | sound: clank, stamp",
 "presale | movement: the line falls to the dashed auction date | light: the 10% slab | camera: none | sound: falling marker, gavel, thud",
 "cap400 | movement: ingots stack up, a heavy bar drops on top and stops them | light: THE LIMIT bar | camera: none | sound: clanks, a deep thud",
 "jump99 | movement: a flat line, then it shoots up | light: the 25% slab | camera: none | sound: rising marker, pop, chime",
 "unsold | movement: the megaphone speaks, the price falls, the ingot sits still with a swinging tag | light: the ingot | camera: none | sound: clank, falling marker, tick, chime"],
 ig_caption="""why did the uk sell its gold in 1999?

the government wanted to spread its reserves, and announced the sales in advance. gold was $282 that day and about 10% lower by the first auction. the uk sold around 395 tonnes at an average of $275.

in september 1999 european central banks agreed to cap their sales, and gold went from about $260 to $325 or more in weeks.

what i take from it: read the announcement, not just the sale.

had you heard of the "brown bottom"?

nfa, just how i read it.

#gold #goldprice #centralbanks #goldreserves #goldhistory""",
 sources=['$282.40 on 7 May 1999, 17 auctions, 395 t, average about $275, about 10% lower by the 6 July auction, rebound after the Washington Agreement (Wikipedia, "1999-2002 sale of United Kingdom gold reserves")', 'October 1999 high of $325.50 (LBMA Alchemist 18, "Gold rollercoaster")', 'Washington Agreement on Gold, 26 Sep 1999: about 400 tonnes a year for five years']))
old = json.load(open(H + '/2027-01-04-miners.json'))
R.append(dict(id='2027-01-07-miners-gap', beats=[
 ("Gold rose *one hundred eighty-three percent.* The miners rose *seventy-six.*", 'h_race', 'miners seventy-six'),
 ("That's *two US funds,* over the five years to *August twenty eleven.*", 'funds', 'two five august'),
 ("Then gold turned. Over the next four years, the gold fund lost *forty-three percent.* The miners lost *seventy-seven.*", 'drop', 'forty-three miners seventy-seven'),
 ("*Less* on the way up, *more* on the way down.", 'updown', 'less more'),
 ("Because a miner is a *business,* with *costs* and *debt.*", 'weights2', 'business costs debt'),
 ("Before you buy one, *check those two* first.", 'check2', 'check two')],
 notes=["h_race | movement: two bars start together, gold shoots up, the miners bar stops early with a pick rocking on it | light: the gold bar | camera: none | sound: stamp, pour, chime, clank",
 "funds | movement: two fund cards drop on the table, a five year ruler draws | light: the GLD highlight | camera: none | sound: paper, wood, ticks",
 "drop | movement: both lines fall, the miners one keeps going | light: the gold line | camera: none | sound: falling marker strokes, two thuds",
 "updown | movement: four arrows push up and down from one line | light: the gold arrows | camera: none | sound: marker strokes, a thud",
 "weights2 | movement: two weights hook under a small factory, the spring stretches and bounces | light: the factory | camera: none | sound: clank and spring per weight",
 "check2 | movement: two boxes draw, two thick ticks land | light: the ticks | camera: none | sound: marker, two pops, chime"],
 ig_caption=old['ig_caption'], sources=old['sources']))
key = lambda t: re.sub(r"[^a-z0-9'\-]", '', t.lower())
for r in R:
    if not os.path.exists(f"{WD}/{r['id']}.t.json"): continue
    W = json.load(open(f"{WD}/{r['id']}.t.json")); i = 0; B = []
    for j, (say, sc, mks) in enumerate(r['beats']):
        n = len(say.split()); ws = W[i:i + n]; i += n
        assert [key(x) for x in say.split()] == [key(w['text']) for w in ws], (say, ws)
        m = {}
        for q in mks.split():
            nm, _, src = q.partition('='); src, _, k = (src or nm).partition('#')
            m[nm] = round([w for w in ws if key(w['text']) == src][int(k or 1) - 1]['start'] - ws[0]['start'], 3)
        b = dict(say=say, scene=sc, marks=m)
        if j: b['enter'] = ('push', 'wipe')[(j + 1) % 2]
        B.append(b)
    assert i == len(W)
    B.append(dict(say="*Follow* The Gold Hedge | for *one gold read,* every day.", scene='follow', enter=('push', 'wipe')[(len(B) + 1) % 2]))
    d = dict(id=r['id'], publish=r['id'][:10] + 'T21:00:00+01:00', camera='none', beats=B, notes=r['notes'] + [FOL], ig_caption=r['ig_caption'], sources=r['sources'],
             script=re.sub(r'[*|]', '', ' '.join(b['say'] for b in B)).replace('  ', ' '), module=['mods/kit.py', 'mods/hooks.py', 'mods/w01.py', 'mods/w01b.py', 'mods/follow.py'])
    json.dump(d, open(f"{H}/{r['id']}.json", 'w'), indent=1, ensure_ascii=False)
