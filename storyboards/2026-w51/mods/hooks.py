"""Week 51 hooks v2: seven different, fully-inked-from-frame-0 openings + varied endings"""
from build import *

def seg(b, k, default=None):
    s = b.get('_segs', [])
    if k < len(s): return s[k]
    d = default if default is not None else (s[-1][1] if s else 0.)
    return (d, d + .5)

def arrowup(pg, x, y0, y1, p, sd, w=12): pg.arrow((x, y0), (x, y1), 0., p, w, 'k', sd, head=38)

# ---------------- 18/12  Europe raised its inflation forecast: the forecast number rolls up 2.5 -> 3.1
def sc_h_tug(pg, u, D, b, sd):
    slam(pg, u, 0., lambda p: p.hand('k', 540, 370, 'Europe just raised its', 'serif-i', 80, 600, rot=-1.6, seed=sd, jit=.8), 540, 370, .14, 1.16)
    s1 = fit('INFLATION', 'serif', 700, 700, 200); s2 = fit('FORECAST', 'serif', 700, 700, 200)
    slam(pg, u, .12, lambda p: p.text('k', 540, 540 + s1 * .31, 'INFLATION', Fn('serif', s1, 700), 'ms'), 540, 540, .16, 1.24)
    slam(pg, u, .28, lambda p: slab_word(p, 540, 735, 'FORECAST', s2, 1, 1, sd + 1, -6), 540, 735, .17, 1.2)
    roll(pg, u, .7, 1.7, 2.5, 3.1, lambda v: f'{v:.1f}%', 540, 1030, 190, sd + 2, slab=False)
    if u > 1.7: arrowup(pg, 880, 1130, 930, pn(u, 1.7, 2.15), sd + 3, 13)
def cue_h_tug(D, b, sd):
    return [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5)), (0., X.tap(1350, .14, sd)), (.12, X.stamp(.8, 54)), (.12, X.thud(72, .32, .4)), (.28, X.hlswipe(.14, .1, sd)),
            (.29, X.stamp(.95, 58)), (.29, X.thud(58, .5, .5))] + cue_roll(.7, 1.7, sd) + [(1.7, X.scratch(.5, 1700, 6200, .08, 0, sd)), (2.1, X.thud(76, .35, .4))]

# ---------------- 19/12  rates rising (arrow) / central banks STILL BUYING (ingots fall in)
def drop(pg, u, t0, x, y, w, sd, fall=520, fade=.0):
    """an ingot falls from above, lands, squashes a little (fall = how far it travels; fade = fade-in time for short drops)"""
    if u < t0: return
    k = clamp((u - t0) / .26); a = 1. if fade <= 0 else clamp((u - t0) / fade)
    if k < 1: pg.ingot(x, lerp(y - fall, y, k * k), w, a=a); return
    j = u - t0 - .26; yy = y - 14 * math.exp(-j * 11) * abs(math.sin(j * 17))
    pg.ingot(x, yy, w)
def sc_h_still(pg, u, D, b, sd):
    s = fit('RATES', 'serif', 700, 560, 210)
    slam(pg, u, 0., lambda p: p.text('k', 470, 450 + s * .31, 'RATES', Fn('serif', s, 700), 'ms'), 470, 450, .14, 1.24)
    if u > .1: arrowup(pg, 905, 560, 335, pn(u, .1, .55), sd + 1, 13)
    pg.hand('k', 540, 600, 'are rising.', 'serif-i', 76, 600, rot=-1.5, seed=sd + 2, jit=.8, a=pn(u, .2, .5))
    t1 = seg(b, 1)[0]
    slam(pg, u, t1, lambda p: p.text('k', 540, 800 + 190 * .31, 'STILL', Fn('serif', 190, 700), 'ms'), 540, 800, .16, 1.24)
    s2 = fit('BUYING', 'serif', 700, 620, 200)
    slam(pg, u, t1 + .85, lambda p: slab_word(p, 540, 1010, 'BUYING', s2, 1, 1, sd + 3, -6), 540, 1010, .17, 1.2)
    for j, (x, y) in enumerate(((470, 1330), (610, 1330), (540, 1260))): drop(pg, u, t1 + .5 + .22 * j, x, y, 130, sd, fall=90, fade=.12)
def cue_h_still(D, b, sd):
    t1 = seg(b, 1)[0]
    o = [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5)), (0., X.tap(1350, .14, sd)), (.1, X.scratch(.45, 1700, 6200, .07, 0, sd)), (t1, X.stamp(.8, 54)), (t1, X.thud(72, .32, .4)),
         (t1 + .84, X.hlswipe(.16, .1, sd)), (t1 + .85, X.stamp(.95, 58)), (t1 + .85, X.thud(58, .5, .5))]
    for j in range(3): o += [(t1 + .76 + .22 * j, X.thud(95 - 8 * j, .22, .35)), (t1 + .78 + .22 * j, X.tap(1100 + 140 * j, .08, sd + j))]
    return o

# ---------------- 20/12  gold pays you NOTHING: a heavy ingot drops and just sits there
def sc_h_nothing(pg, u, D, b, sd):
    slam(pg, u, 0., lambda p: p.hand('k', 540, 400, 'gold pays you', 'serif-i', 84, 600, rot=-1.6, seed=sd, jit=.8), 540, 400, .14, 1.16)
    s = fit('NOTHING', 'serif', 700, 700, 240)
    slam(pg, u, .14, lambda p: slab_word(p, 540, 630, 'NOTHING', s, 1, 1, sd + 1, -6), 540, 630, .17, 1.22)
    t = seg(b, 1)[0]
    drop(pg, u, .5, 540, 1230, 360, sd, fall=300, fade=.1)
    if u > 1.2:                                              # a "0" in a ring: the interest it pays
        pg.text('k', 860, 1160 + 110 * .33, '0%', Fn('serif', 110, 700), 'ms', a=pn(u, 1.2, 1.4))
        pg.circle(860, 1150, 108, 72, pn(u, 1.3, 1.8), 8, 'g', sd + 5)
    pg.hand('k', 540, 885, "that's the problem", 'serif-i', 76, 600, rot=-1.4, seed=sd + 2, jit=.8, a=pn(u, t, t + .3))
    if u > t + .3: pg.under(330, 750, 940, pn(u, t + .3, t + .7), 8, 'k', sd + 3)
def cue_h_nothing(D, b, sd):
    t = seg(b, 1)[0]
    return [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5)), (0., X.tap(1350, .14, sd)), (.13, X.hlswipe(.16, .1, sd)), (.14, X.stamp(.95, 56)), (.14, X.thud(58, .5, .5)),
            (.72, X.thud(52, .6, .6)), (.74, X.tap(900, .1, sd + 2)), (1.2, X.tap(1250, .08, sd + 3)), (1.4, X.scratch(.45, 1900, 6500, .07, 0, sd)), (t, X.tap(1200, .08, sd + 1)), (t + .3, X.scratch(.4, 1900, 6500, .07, 0, sd + 4))]

# ---------------- 21/12  the dollar at a 20-month high: a rising line led by a gold dot, a dashed ceiling at the top
DOLLAR = bridge([(150, 1270), (330, 1215), (520, 1140), (700, 1010), (900, 800)], seed=71, vol=5., per=10)
def sc_h_dollar(pg, u, D, b, sd):
    s = fit('THE DOLLAR', 'serif', 700, 760, 150)
    slam(pg, u, 0., lambda p: p.text('k', 540, 400 + s * .31, 'THE DOLLAR', Fn('serif', s, 700), 'ms'), 540, 400, .14, 1.24)
    s2 = fit('20-MONTH HIGH', 'serif', 700, 700, 120)
    slam(pg, u, .14, lambda p: slab_word(p, 540, 580, '20-MONTH HIGH', s2, 1, 1, sd + 1, -4, pad=36), 540, 580, .17, 1.2)
    pd = pn(u, .45, 2.0, lambda x: x)
    pg.stroke([(150, 1320), (930, 1322)], 7, 'k', pn(u, .35, .7), sd + 2, wa=.6)
    pg.stroke(DOLLAR, 10, 'k', pd, sd + 3)
    if 0 < pd < 1: dot(pg, *DOLLAR[int(pd * (len(DOLLAR) - 1))], 14, 1.)
    if pd >= 1:
        dot(pg, *DOLLAR[-1], 14, 1.)
        pg.dashed([(150, DOLLAR[-1][1]), (DOLLAR[-1][0] - 85, DOLLAR[-1][1])], 6, 'g', pn(u, 2.0, 2.4), sd + 4, dash=(18, 14))
        pg.circle(DOLLAR[-1][0], DOLLAR[-1][1], 56, 56, pn(u, 2.15, 2.6), 8, 'k', sd + 5)
def cue_h_dollar(D, b, sd):
    return [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5)), (0., X.tap(1350, .14, sd)), (.13, X.hlswipe(.16, .1, sd)), (.14, X.stamp(.95, 56)), (.14, X.thud(58, .5, .5)),
            (.45, X.scratch(1.5, 2000, 7000, .05, 0, sd + 1)), (2.0, X.tap(1300, .08, sd + 2)), (2.15, X.scratch(.4, 1800, 6300, .07, 0, sd + 3)), (2.55, X.thud(76, .35, .4))]

# ---------------- 22/12  tomorrow: a calendar sheet, the 23rd circled
CX0, CX1, CY0, CY1 = 310, 770, 560, 1080
def sc_h_pce(pg, u, D, b, sd):
    s = fit('TOMORROW', 'serif', 700, 740, 170)
    slam(pg, u, 0., lambda p: slab_word(p, 540, 400, 'TOMORROW', s, 1, 1, sd, -4, pad=40), 540, 400, .17, 1.24)
    box = [(CX0, CY0), (CX1, CY0 + 2), (CX1 - 3, CY1), (CX0 + 2, CY1 - 3), (CX0, CY0)]
    pg.stroke(box, 10, 'k', pn(u, .12, .6), sd + 1, wa=1.)
    if u > .5:
        pg.hl(CX0 + 8, CX1 - 8, CY0 + 52, 92, pn(u, .5, .75, eout), seed=sd + 2, tilt=-1)
        pg.text('k', 540, CY0 + 52 + 62 * .31, 'DEC', Fn('serif', 62, 700), 'ms', a=pn(u, .62, .8))
    pg.text('k', 540, 905 + 250 * .31 - 30, '23', Fn('serif', 250, 700), 'ms', a=pn(u, .75, .95))
    if u > .95: pg.circle(540, 855, 178, 128, pn(u, 1.0, 1.55), 9, 'g', sd + 3)
    t = seg(b, 0)[0] + 1.35
    slam(pg, u, t, lambda p: p.text('k', 540, 1250 + 150 * .31, 'PCE', Fn('serif', 150, 700), 'ms'), 540, 1250, .16, 1.24)
def cue_h_pce(D, b, sd):
    t = seg(b, 0)[0] + 1.35
    return [(0., X.hlswipe(.3, .09, sd)), (.18, X.stamp(.95, 52)), (.18, X.thud(52, .55, .5)), (.12, X.scratch(.5, 1700, 6200, .07, 0, sd)), (.5, X.hlswipe(.2, .08, sd + 1)), (.62, X.tap(1500, .08, sd + 2)),
            (.8, X.tap(1100, .1, sd + 3)), (1.0, X.scratch(.5, 1800, 6300, .07, 0, sd + 4)), (t, X.stamp(.8, 58)), (t, X.thud(66, .4, .45))]

# ---------------- 23/12  Christmas week: a tree is drawn, the star lights, the line says it can fool you
def tree(pg, u, t0, sd):
    tiers = [[(540, 790), (410, 975), (670, 975), (540, 790)], [(540, 905), (370, 1110), (710, 1110), (540, 905)], [(540, 1030), (330, 1250), (750, 1250), (540, 1030)]]
    for j, tr in enumerate(tiers): pg.stroke(tr, 9, 'k', pn(u, t0 + .28 * j, t0 + .28 * j + .38), sd + j, wa=1.)
    pg.stroke([(540, 1250), (540, 1310)], 12, 'k', pn(u, t0 + .85, t0 + 1.0), sd + 5, wa=.6)
def sc_h_xmas(pg, u, D, b, sd):
    s = fit('CHRISTMAS', 'serif', 700, 760, 160)
    slam(pg, u, 0., lambda p: p.text('k', 540, 400 + s * .31, 'CHRISTMAS', Fn('serif', s, 700), 'ms'), 540, 400, .14, 1.24)
    s2 = fit('WEEK', 'serif', 700, 420, 160)
    slam(pg, u, .13, lambda p: slab_word(p, 540, 585, 'WEEK', s2, 1, 1, sd + 1, -5), 540, 585, .17, 1.2)
    tree(pg, u, .4, sd + 2)
    if u > 1.35:
        k = pn(u, 1.35, 1.5, eout); dot(pg, 540, 770, 26 * k, 1.)
    for j, (x, y) in enumerate(((540, 862), (468, 1058), (612, 1058), (480, 1200), (600, 1200))):
        tj = 1.5 + .22 * j
        if u > tj: dot(pg, x, y, 15, pn(u, tj, tj + .12, eout))
    t = seg(b, 0)[0] + 1.2
    pg.hand('k', 540, 1450, 'can fool you.', 'serif-i', 90, 600, rot=-1.6, seed=sd + 8, jit=.8, a=pn(u, t, t + .3))
    if u > t + .3: pg.under(300, 780, 1498, pn(u, t + .3, t + .7), 8, 'g', sd + 9)
def cue_h_xmas(D, b, sd):
    t = seg(b, 0)[0] + 1.2
    return [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5)), (0., X.tap(1350, .14, sd)), (.13, X.hlswipe(.16, .1, sd)), (.14, X.stamp(.95, 56)), (.14, X.thud(58, .5, .5)),
            (.4, X.scratch(.38, 1800, 6300, .07, 0, sd)), (.68, X.scratch(.38, 1800, 6300, .07, 0, sd + 1)), (.96, X.scratch(.38, 1800, 6300, .07, 0, sd + 2)),
            (1.35, X.pop(980, .22)), (1.38, X.chime(1318, 1.2, .1))] + [(1.5 + .22 * j, X.pop(700 + 80 * j, .12)) for j in range(5)] + [(t, X.tap(1200, .08, sd + 3)), (t + .3, X.scratch(.4, 1900, 6500, .07, 0, sd + 4))]

# ---------------- 24/12  Goldman's number rolls up to 4,650 and an arrow lands on the bullseye
def sc_h_gs(pg, u, D, b, sd):
    slam(pg, u, 0., lambda p: p.hand('k', 540, 370, 'Goldman still sees gold at', 'serif-i', 74, 600, rot=-1.6, seed=sd, jit=.8), 540, 370, .14, 1.16)
    v = lerp(3700, 4650, pn(u, .05, 1.6, eout)); f = Fn('serif', 200, 700); wf = tw('$4,650', f)
    pg.hl(540 - wf / 2 - 44, 540 + wf / 2 + 44, 600, 172, 1., seed=sd + 1, tilt=-5)
    pg.text('k', 540, 600 + 200 * .31, f'${int(round(v / 10) * 10):,}', f, 'ms')
    cx, cy = 540, 1060
    for j, r in enumerate((95, 175, 255)): pg.circle(cx, cy, r, r, pn(u, .6 + .13 * j, .6 + .13 * j + .4), 8, 'k', sd + 2 + j, turns=1.03)
    if u > 1.3: dot(pg, cx, cy, 34, pn(u, 1.3, 1.5, eout))
    pg.arrow((120, 1330), (cx - 6, cy + 8), 0., pn(u, 1.3, 1.55, lambda x: x), 10, 'k', sd + 6, head=36)
def cue_h_gs(D, b, sd):
    return [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5)), (0., X.tap(1350, .14, sd)), (.05, X.hlswipe(.2, .1, sd)), (.06, X.stamp(.9, 58))] + cue_roll(.1, 1.6, sd, 9) + \
           [(.6, X.scratch(.4, 1800, 6300, .06, 0, sd)), (.74, X.scratch(.4, 1800, 6300, .06, 0, sd + 1)), (.87, X.scratch(.4, 1800, 6300, .06, 0, sd + 2)),
            (1.3, X.tap(1300, .08, sd + 3)), (1.3, X.flick(.12, .12, 900, 4500, sd)), (1.55, X.thud(80, .5, .55)), (1.55, X.stamp(.6, 70)), (1.6, X.chime(1046, 1.2, .09))]

# =================================================================== endings: one different closing picture per reel
def dv(b, D):
    """the scene length this closing picture used to have (voice end + .55 s) now that a sign-off scene follows it"""
    s = b.get('_segs'); return s[-1][1] + .55 if s else D

def ctaword(pg, u, w, sd, y=430, t0=.1):
    pg.hand('k', 540, y, w, 'serif-i', 92, 600, rot=-1.6, seed=sd, jit=.8, a=pn(u, t0, t0 + .3))

# 18/12  a gauge: the needle swings and settles in the middle, January on the slab
def sc_f_gauge(pg, u, D, b, sd):
    ctaword(pg, u, 'watch which side wins', sd, 420)
    cx, cy, R = 540, 940, 300
    arc = [(cx + R * math.cos(math.pi * (1 - i / 40)), cy - R * math.sin(math.pi * (1 - i / 40))) for i in range(41)]
    pg.stroke(arc, 10, 'k', pn(u, .2, .8), sd + 1, wa=.8)
    pg.stroke([(cx - R - 14, cy), (cx + R + 14, cy)], 8, 'k', pn(u, .2, .6), sd + 2, wa=.5)
    pg.hand('k', cx - R + 20, cy + 70, 'down', 'serif-i', 56, 600, rot=-1, seed=sd + 3, jit=.8, a=pn(u, .6, .9))
    pg.hand('k', cx + R - 20, cy + 70, 'up', 'serif-i', 56, 600, rot=-1, seed=sd + 4, jit=.8, a=pn(u, .6, .9))
    ang = math.radians(90 + 62 * math.exp(-(max(u - .9, 0)) / .9) * math.cos(max(u - .9, 0) * 6.2)) if u > .9 else math.radians(90 + 62)
    pg.stroke([(cx, cy), (cx + (R - 40) * math.cos(ang), cy - (R - 40) * math.sin(ang))], 12, 'g', pn(u, .85, 1.0), sd + 5, wa=.4)
    dot(pg, cx, cy, 20, pn(u, .85, 1.0))
    t = max(dv(b, D) - 2.2, 1.8)
    slam(pg, u, t, lambda p: slab_word(p, 540, 1190, 'JANUARY', 120, 1, 1, sd + 6, -4), 540, 1190, .17, 1.22)
def cue_f_gauge(D, b, sd):
    t = max(dv(b, D) - 2.2, 1.8)
    return [(.1, X.tap(1300, .09, sd)), (.2, X.scratch(.6, 1700, 6200, .07, 0, sd)), (.9, X.flick(.14, .14, 800, 3500, sd)), (1.15, X.tap(900, .06, sd + 1)), (1.6, X.tap(1000, .05, sd + 2)),
            (t, X.hlswipe(.16, .1, sd + 3)), (t + .01, X.stamp(.8, 58)), (t + .01, X.thud(64, .45, .45))]

# 19/12  the next data: three solid bars and a dashed one with a question mark
def sc_f_bars(pg, u, D, b, sd):
    ctaword(pg, u, 'watch the next one', sd, 420)
    base = 1180; hs = (300, 360, 440)
    pg.stroke([(170, base), (910, base + 2)], 8, 'k', pn(u, .15, .5), sd + 1, wa=.6)
    for j, h in enumerate(hs):
        t0 = .5 + .3 * j; k = pn(u, t0, t0 + .35, eout); x = 280 + 160 * j
        pg.d['g'].rectangle([(x - 55) * S, (base - h * k) * S, (x + 55) * S, base * S], fill=255)
    t3 = .5 + .3 * 3 + .2
    pg.dashed([(840 - 55, base), (840 - 55, base - 380), (840 + 55, base - 380), (840 + 55, base)], 7, 'k', pn(u, t3, t3 + .5), sd + 2, dash=(20, 12))
    pg.text('k', 840, base - 190 + 120 * .33, '?', Fn('serif', 120, 700), 'ms', a=pn(u, t3 + .35, t3 + .6))
    t = max(dv(b, D) - 2.2, t3 + .6)
    slam(pg, u, t, lambda p: slab_word(p, 540, 1265, 'WGC DATA', 84, 1, 1, sd + 6, -3, pad=30), 540, 1265, .17, 1.22)
def cue_f_bars(D, b, sd):
    t3 = .5 + .3 * 3 + .2; t = max(dv(b, D) - 2.2, t3 + .6)
    return [(.1, X.tap(1300, .09, sd)), (.15, X.scratch(.35, 1700, 6200, .07, 0, sd))] + [(.5 + .3 * j, X.pop(500 + 90 * j, .2)) for j in range(3)] + \
           [(t3, X.scratch(.5, 1800, 6300, .06, 0, sd + 1)), (t3 + .45, X.tap(1500, .08, sd + 2)), (t, X.hlswipe(.14, .1, sd + 3)), (t + .01, X.stamp(.8, 58)), (t + .01, X.thud(64, .4, .4))]

# 20/12  real rates, not the headline: the headline is scribbled out, the slab stays
def sc_f_real(pg, u, D, b, sd):
    ctaword(pg, u, 'watch', sd, 430)
    s = fit('REAL RATES', 'serif', 700, 760, 160)
    slam(pg, u, .35, lambda p: slab_word(p, 540, 640, 'REAL RATES', s, 1, 1, sd + 1, -4, pad=40), 540, 640, .17, 1.22)
    t = .35 + 1.3
    pg.hand('k', 540, 930, 'not just the headline', 'serif-i', 76, 600, rot=-1.4, seed=sd + 2, jit=.8, a=pn(u, t, t + .3))
    if u > t + .35: pg.stroke([(240, 945), (850, 922)], 13, 'g', pn(u, t + .35, t + .65), sd + 3, wa=1.)
def cue_f_real(D, b, sd):
    t = .35 + 1.3
    return [(.1, X.tap(1300, .09, sd)), (.34, X.hlswipe(.3, .09, sd + 1)), (.36, X.stamp(.95, 56)), (.36, X.thud(60, .5, .5)), (t, X.tap(1200, .08, sd + 2)), (t + .35, X.scratch(.55, 1800, 6300, .07, 0, sd + 3))]

# 21/12  dollar index next to gold: two lines walk side by side, each led by a dot
A_LN = bridge([(150, 900), (330, 880), (520, 820), (700, 780), (900, 700)], seed=81, vol=5., per=10)
B_LN = bridge([(150, 1120), (330, 1090), (520, 1130), (700, 1060), (900, 1030)], seed=82, vol=5., per=10)
def sc_f_two(pg, u, D, b, sd):
    ctaword(pg, u, 'watch them together', sd, 430)
    pd = pn(u, .35, 2.2, lambda x: x)
    for pts, ink, name, y0 in ((A_LN, 'k', 'dollar index', 760), (B_LN, 'g', 'gold', 1190)):
        pg.stroke(pts, 11, ink, pd, sd + 1, wa=1.)
        if 0 < pd < 1: dot(pg, *pts[int(pd * (len(pts) - 1))], 15, 1.) if ink == 'g' else None
        if pd >= 1 and ink == 'g': dot(pg, *pts[-1], 15, 1.)
    pg.hand('k', 540, 640, 'dollar index', 'serif', 70, 700, rot=-1.2, seed=sd + 2, jit=.6, a=pn(u, 2.2, 2.5))
    pg.hand('k', 540, 1240, 'gold', 'serif', 70, 700, rot=-1.2, seed=sd + 3, jit=.6, a=pn(u, 2.35, 2.65))
def cue_f_two(D, b, sd):
    return [(.1, X.tap(1300, .09, sd)), (.35, X.scratch(1.85, 2000, 7000, .05, 0, sd + 1)), (2.2, X.tap(1300, .08, sd + 2)), (2.35, X.tap(1000, .08, sd + 3)), (2.4, X.chime(1046, 1.2, .08))]

# 22/12  watch the core number: a magnifier circles CORE
def sc_f_core(pg, u, D, b, sd):
    ctaword(pg, u, 'watch the', sd, 430)
    s = fit('CORE', 'serif', 700, 560, 260)
    slam(pg, u, .35, lambda p: slab_word(p, 540, 720, 'CORE', s, 1, 1, sd + 1, -5, pad=50), 540, 720, .17, 1.22)
    t = 1.2
    pg.circle(540, 720, 385, 185, pn(u, t, t + .55), 10, 'k', sd + 2, turns=1.05)
    pg.stroke([(800, 860), (900, 985)], 16, 'k', pn(u, t + .5, t + .75), sd + 3, wa=.5)
    pg.hand('k', 540, 1130, 'number', 'serif-i', 84, 600, rot=-1.6, seed=sd + 4, jit=.8, a=pn(u, t + .7, t + 1.0))
def cue_f_core(D, b, sd):
    return [(.1, X.tap(1300, .09, sd)), (.34, X.hlswipe(.3, .09, sd + 1)), (.36, X.stamp(.95, 56)), (.36, X.thud(60, .5, .5)), (1.2, X.scratch(.55, 1800, 6300, .07, 0, sd)), (1.75, X.tap(1400, .08, sd + 3)), (1.9, X.tap(1100, .08, sd + 4))]

# 23/12  thin volume vs January volume: bars are small, then grow
def sc_f_vol(pg, u, D, b, sd):
    ctaword(pg, u, 'wait for', sd, 430)
    slam(pg, u, .3, lambda p: slab_word(p, 540, 590, 'JANUARY VOLUME', 96, 1, 1, sd + 1, -3, pad=34), 540, 590, .17, 1.22) if False else None
    s = fit('JANUARY', 'serif', 700, 640, 170)
    slam(pg, u, .3, lambda p: slab_word(p, 540, 610, 'JANUARY', s, 1, 1, sd + 1, -4, pad=44), 540, 610, .17, 1.22)
    base = 1150; xs = [210 + 70 * j for j in range(10)]
    pg.stroke([(150, base), (930, base + 2)], 8, 'k', pn(u, .6, .9), sd + 2, wa=.6)
    for j, x in enumerate(xs):
        thin = 40 + 18 * ((j * 7) % 5); fat = 120 + 70 * ((j * 3) % 4)
        k = pn(u, .9 + .05 * j, 1.15 + .05 * j, eout); h = thin * k
        if u > 2.0: h = lerp(thin, fat, pn(u, 2.0 + .04 * j, 2.5 + .04 * j, eout))
        pg.d['g' if u > 2.0 else 'k'].rectangle([(x - 22) * S, (base - h) * S, (x + 22) * S, base * S], fill=255)
    pg.hand('k', 540, 1260, 'volume', 'serif-i', 76, 600, rot=-1.4, seed=sd + 5, jit=.8, a=pn(u, 2.4, 2.7))
def cue_f_vol(D, b, sd):
    return [(.1, X.tap(1300, .09, sd)), (.29, X.hlswipe(.3, .09, sd + 1)), (.31, X.stamp(.95, 56)), (.31, X.thud(60, .5, .5))] + [(.9 + .05 * j, X.tap(1800 + 60 * j, .04, sd + j)) for j in range(0, 10, 2)] + \
           [(2.0, X.swipe(.4, .12)), (2.05, X.thud(70, .5, .4)), (2.4, X.tap(1200, .08, sd + 3))]

# 24/12  forecasts change: a dashed path with a kink, circled; what bends it goes on the slab
KINK = bridge([(150, 1050), (400, 1030), (560, 960), (700, 1110), (920, 1180)], seed=91, vol=3., per=10)
def sc_f_kink(pg, u, D, b, sd):
    ctaword(pg, u, 'forecasts change.', sd, 430)
    pd = pn(u, .35, 1.7, lambda x: x)
    pg.dashed(KINK, 9, 'k', pd, sd + 1, dash=(24, 14))
    if 0 < pd < 1: dot(pg, *KINK[int(pd * (len(KINK) - 1))], 15, 1.)
    if pd >= 1: dot(pg, *KINK[-1], 15, 1.)
    pg.circle(560, 975, 95, 95, pn(u, 1.5, 2.0), 9, 'g', sd + 2)
    s = fit('WHAT CHANGES THEM', 'serif', 700, 800, 100)
    slam(pg, u, 2.1, lambda p: slab_word(p, 540, 760, 'WHAT CHANGES THEM', s, 1, 1, sd + 3, -3, pad=34), 540, 760, .17, 1.22)
def cue_f_kink(D, b, sd):
    return [(.1, X.tap(1300, .09, sd)), (.35, X.scratch(1.35, 2000, 7000, .05, 0, sd + 1)), (1.5, X.scratch(.45, 1800, 6300, .07, 0, sd + 2)), (2.1, X.hlswipe(.14, .1, sd + 3)), (2.11, X.stamp(.8, 58)), (2.11, X.thud(64, .4, .4))]
