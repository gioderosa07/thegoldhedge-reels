"""Week 52 (25-31 Dec 2026): the middle scenes of the seven reels, each drawn for its sentence.
One gold focal point per scene, everything else in black line; every move eased; landings followed through; every hit has its sound."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

# =================================================================== 25/12 reopen gap
# eve: a clock, the hands sweep to 1:45; the cut-off afternoon (1:45 -> 5:00) fills gold
def sc_eve(pg, u, D, b, sd):
    kicker(pg, u, 'Thursday, Christmas Eve', 400, .05, sd)
    cx, cy, R = 540, 800, 210
    pg.circle(cx, cy, R, R, pn(u, .15, .7, eout), 10, 'k', sd + 1, turns=1.03)
    for h in range(12):
        th = .45 + h * .035 + .01 * (h % 3)
        if u > th:
            a = math.radians(h * 30); L = 26 if h % 3 else 40
            pg.stroke([(cx + (R - 14 - L) * math.sin(a), cy - (R - 14 - L) * math.cos(a)), (cx + (R - 14) * math.sin(a), cy - (R - 14) * math.cos(a))], 6, 'k', 1., sd + 20 + h, wa=.2)
    t = .8; k = over(clamp((u - t) / .9), 1.1) if u > t else 0.
    am = math.radians(270 * k) + ring(u, t + .9, .06, 20, 7); ah = math.radians(52.5 * k)                       # minute to :45, hour to 1:45
    tw = seg(b, 0)[0] + 1.9
    if u > tw:
        p = pn(u, tw, tw + .5, ease); a0, a1 = 52.5, 52.5 + (150 - 52.5) * p
        pg.d['g'].pieslice([(cx - R + 22) * S, (cy - R + 22) * S, (cx + R - 22) * S, (cy + R - 22) * S], a0 - 90, a1 - 90, fill=255)
    if u > t:
        pg.stroke([(cx, cy), (cx + 115 * math.sin(ah), cy - 115 * math.cos(ah))], 15, 'k', 1., sd + 2, wa=.3)
        pg.stroke([(cx, cy), (cx + 165 * math.sin(am), cy - 165 * math.cos(am))], 9, 'k', 1., sd + 3, wa=.3)
        kdot(pg, cx, cy, 14, 1.)
    pg.hand('k', 540, 1120, 'closed early', 'serif', 92, 700, rot=-1.2, seed=sd + 4, jit=.5, a=pn(u, tw + .3, tw + .55))
def cue_eve(D, b, sd):
    t = .8; tw = seg(b, 0)[0] + 1.9
    return [(.05, X.tap(1300, .08, sd)), (.15, X.scratch(.5, 1800, 6300, .06, 0, sd))] + [(t + .9 * math.sqrt(j / 7), X.tick(2600 + 50 * (j % 3), .07)) for j in range(1, 8)] + \
           [(t + .9, X.tick(2000, .08)), (tw, X.scratch(.45, 900, 3500, .06, 0, sd + 1)), (tw + .48, X.thud(80, .4, .4)), (tw + .49, X.clink(1800, .07)), (tw + .3, X.tap(1100, .06, sd + 2))]

# sign: CLOSED flips to OPEN and swings on its nail; SUN 6 PM ET slab
def _sign(p, txt, sd, sz=120):
    p.stroke([(540, 610), (395, 760)], 5, 'k', 1., sd, wa=.4); p.stroke([(540, 610), (685, 760)], 5, 'k', 1., sd + 1, wa=.4)
    p.stroke(box_loop((330, 760, 750, 1010), sd + 2, 3), 9, 'k', 1., sd + 2, wa=.6, tin=.01, tout=.01)
    p.text('k', 540, 885 + sz * .33, txt, Fn('serif', sz, 700), 'ms')
def sc_sign(pg, u, D, b, sd):
    kicker(pg, u, 'they reopen', 420, .0, sd)
    kdot(pg, 540, 604, 11, 1.)
    t0 = .55; q = pnb(u, t0, t0 + .5, lambda x: back(x, .08, .25)); sx = math.cos(math.pi * q)
    sw = ring(u, t0 + .5, .09, 8, 2.6)
    txt = 'CLOSED' if sx > 0 else 'OPEN'
    xform(pg, lambda p: _sign(p, txt, sd + 1, 86 if txt == 'CLOSED' else 128), 540, 885, sx=max(abs(sx), .02))  if u < t0 + .5 else \
        xform(pg, lambda p: _sign(p, 'OPEN', sd + 1, 128), 540, 607, rot=sw)
    t = seg(b, 0)[0] + .75
    tslab(pg, u, t, 540, 1200, 'SUN 6 PM ET', fit('SUN 6 PM ET', 'serif', 700, 620, 120), sd + 5, -4, 36)
def tslab(pg, u, t0, x, y, txt, size, sd, tilt=-5, pad=40):
    slam(pg, u, t0, lambda p: slab_word(p, x, y, txt, size, 1, 1, sd, tilt, pad=pad), x, y, .17, 1.2)
def cue_sign(D, b, sd):
    t0 = .55; t = seg(b, 0)[0] + .75
    return [(.05, X.tap(1300, .08, sd)), (t0, X.flick(.06, .05, 600, 2500, sd)), (t0 + .2, page(.12, sd, 400, 3600)), (t0 + .5, X.clink(2500, .06)), (t0 + .9, X.clink(2350, .04)),
            (t - .01, X.hlswipe(.16, .1, sd)), (t, X.stamp(.75, 58)), (t, X.thud(64, .45, .45))]

# news: headline sheets drop in around a gold padlock that snaps shut
SHEETS = [(225, 1150, 160, -.09, .5), (430, 1175, 180, .05, .78), (650, 1140, 150, -.04, 1.02), (845, 1165, 140, .08, 1.3)]
def _sheet(p, x, y, w, sd):
    h = w * 1.25; p.stroke(box_loop((x - w / 2, y - h / 2, x + w / 2, y + h / 2), sd, 2.5), 6, 'k', 1., sd, wa=.5, tin=.01, tout=.01)
    p.d['k'].rectangle([(x - w / 2 + 14) * S, (y - h / 2 + 16) * S, (x + w / 2 - 14) * S, (y - h / 2 + 40) * S], fill=255)
    r = random.Random(sd)
    for i in range(4):
        yy = y - h / 2 + 62 + i * (h - 80) / 4; L = (w - 30) * r.uniform(.55, 1.)
        p.stroke([(x - w / 2 + 15, yy), (x - w / 2 + 15 + L, yy + r.uniform(-2, 2))], 4, 'k', 1., sd + i + 1, wa=.4)
def sc_news(pg, u, D, b, sd):
    kicker(pg, u, 'while the market is shut', 400, .0, sd)
    cx, cy = 540, 760; ts = seg(b, 0)[1] - .55
    q = pnb(u, ts, ts + .3, lambda x: back(x, .3, .3)); lift = 46 * (1 - q) + ring(u, ts + .3, 5, 22, 9)
    pg.stroke(bezier((cx - 62, cy - 30 - lift), (cx, cy - 175 - lift), (cx + 62, cy - 30 - lift), 30), 16, 'k', pn(u, .1, .45), sd + 1, wa=.4)
    if u > .25:
        poly(pg, [(cx - 110, cy - 30), (cx + 112, cy - 28), (cx + 108, cy + 130), (cx - 106, cy + 128)], 'g', int(255 * pn(u, .25, .45)))
        pg.d['k'].ellipse([(cx - 15) * S, (cy + 30) * S, (cx + 15) * S, (cy + 60) * S], fill=255)
        pg.stroke([(cx, cy + 55), (cx, cy + 92)], 9, 'k', 1., sd + 2, wa=.2)
    if u > ts + .3: specks(pg, u, ts + .3, cx, cy - 40, sd + 3, n=3, spread=50)
    for j, (x, y, w, ang, t0) in enumerate(SHEETS):
        if u < t0: continue
        fall = 160; k = ein(clamp((u - t0) / .3)); yy = y - fall * (1 - k); tl = t0 + .3
        a = ang * (1 - k) * 2.5 + ang + ring(u, tl, .05 * (1 if j % 2 else -1), 14, 6)
        xform(pg, lambda p, x=x, w=w, j=j: _sheet(p, x, y, w, sd + 10 + 7 * j), x, y, rot=a, dy=yy - y, a=pn(u, t0, t0 + .1))
def cue_news(D, b, sd):
    ts = seg(b, 0)[1] - .55
    o = [(.1, X.scratch(.35, 1600, 5500, .06, 0, sd)), (.25, X.tap(900, .06, sd))]
    o += [(t0 + .3, page(.09 + .01 * j, sd + j, 400 + 150 * j, 3000 + 300 * j)) for j, (*_, t0) in enumerate(SHEETS)]
    o += [(ts + .27, X.thud(84, .35, .4)), (ts + .28, X.clink(1700, .1)), (ts + .3, X.tick(3200, .05))]
    return o

# fill: the price jumps the gap along a dashed arc, through the stop line, and lands below it
F_STOP = 860; F_CLOSE = (440, 720); F_FILL = (660, 1075)
F_PRE = bridge([(170, 640), (260, 690), (350, 665), F_CLOSE], seed=261, vol=3., per=10)
def sc_fill(pg, u, D, b, sd):
    pg.stroke(F_PRE, 10, 'k', 1., sd); kdot(pg, *F_CLOSE, 15, 1.)
    pg.hand('k', 170, 790, 'your stop', 'serif-i', 56, 600, rot=-1, seed=sd + 1, anchor='lm', jit=.8)
    t0 = .3; t1 = seg(b, 0)[0] + 1.3; p = pn(u, t0, t1, lambda x: ein(x) * .5 + ease(x) * .5)
    arc = bezier(F_CLOSE, (600, 640), F_FILL, 60)
    ip = int(p * (len(arc) - 1)); tpass = t0 + (t1 - t0) * .62
    pts = [(x, F_STOP + ring(u, tpass, 10, 34, 6.5) * math.exp(-((x - 610) / 120) ** 2)) for x in np.linspace(170, 910, 80)]
    pg.dashed(pts, 7, 'k', 1., sd + 2, dash=(20, 14))
    if p > 0: pg.dashed(arc[:max(2, ip + 1)], 6, 'k', 1., sd + 3, dash=(12, 12))
    if 0 < p < 1: kdot(pg, *arc[ip], 15, 1.)
    if p >= 1:
        kdot(pg, F_FILL[0], F_FILL[1] + ring(u, t1, -8, 20, 8), 17, 1.)
        pg.circle(*F_FILL, 34, 34, pn(u, t1 + .05, t1 + .4), 6, 'k', sd + 4); specks(pg, u, t1, *F_FILL, sd + 5, n=4, spread=55)
        tn = seg(b, 0)[0] + 1.6 if len(b.get('_segs', [])) < 2 else seg(b, 1)[0] + .2
        tn = max(tn, t1 + .3)
        tslab(pg, u, tn, 640, 1230, 'NEXT PRICE', fit('NEXT PRICE', 'serif', 700, 560, 100), sd + 6, -3, 34)
        pg.hand('k', 910, 812, 'yours', 'serif-i', 56, 600, rot=-1, seed=sd + 7, anchor='rm', jit=.8, a=pn(u, tn + .5, tn + .75))
def cue_fill(D, b, sd):
    t0 = .3; t1 = seg(b, 0)[0] + 1.3; tpass = t0 + (t1 - t0) * .62
    tn = seg(b, 0)[0] + 1.6 if len(b.get('_segs', [])) < 2 else seg(b, 1)[0] + .2; tn = max(tn, t1 + .3)
    return [(t0, X.whoosh(t1 - t0, 300, 3000, .05, .8)), (tpass, X.pop(430, .16)), (t1, X.thud(74, .5, .5)), (t1 + .01, X.clink(2100, .07)), (tn - .01, X.hlswipe(.16, .1, sd)), (tn, X.stamp(.7, 58)),
            (tn + .5, X.tap(1100, .06, sd))]

# =================================================================== 26/12 fee gap
# fee1: a receipt feeds out of a slot; 0.40% lands on the slab
def sc_fee1(pg, u, D, b, sd):
    pg.stroke([(300, 520), (780, 522)], 12, 'k', pn(u, .05, .35), sd, wa=.4)
    t0 = .25; feed = 680 * eout(clamp((u - t0) / 1.1)); x0, x1 = 330, 750; y0 = 528; yb = y0 + feed
    dx = 260 * ring(u, t0 + 1.1, .03, 12, 4)                       # the paper's free end sways once after the feed stops
    def rec(p):
        zig = [(x0 + dx + (x1 - x0) * i / 12, yb + (10 if i % 2 else 0)) for i in range(13)]
        p.stroke([(x0, y0)] + zig + [(x1, y0)], 6, 'k', 1., sd + 1, wa=.4, tin=.01, tout=.01)
        def row(y, f): return y < yb - 20
        if row(620, 1): p.text('k', 540, 620 + 90 * .33, 'GLD', Fn('serif', 90, 700), 'ms')
        if row(700, 1): p.dashed([(x0 + 25, 700), (x1 - 25, 700)], 4, 'k', 1., sd + 2, dash=(10, 8))
        if row(770, 1): p.hand('k', 540, 770, 'fee, per year', 'serif-i', 50, 600, rot=-.8, seed=sd + 3, jit=.8)
    clip_draw(pg, rec, (300, 524, 790, 1260))
    t = seg(b, 0)[0] + 1.1
    if u > t: slab_word(pg, 540, 960, '0.40%', 116, pn(u, t, t + .3, eout), pn(u, t + .06, t + .3), sd + 4, -3, pad=34)
def cue_fee1(D, b, sd):
    t0 = .25; t = seg(b, 0)[0] + 1.1
    return [(.05, X.scratch(.3, 1500, 5000, .05, 0, sd))] + [(t0 + 1.1 * (1 - (1 - j / 12) ** .5) , X.tick(3000 - 60 * j, .045)) for j in range(12)] + \
           [(t, X.hlswipe(.3, .08, sd)), (t + .22, coin(2300, .11)), (t + .25, X.thud(80, .3, .3))]

# fee2: two bars; the short gold GLDM bar overshoots and comes back
def sc_fee2(pg, u, D, b, sd):
    kicker(pg, u, 'same company, same gold', 420, .0, sd)
    X0 = 440; L = 270
    pg.hand('k', 170, 700, 'GLD', 'serif', 84, 700, rot=-1, seed=sd + 1, anchor='lm', jit=.5, a=pn(u, .3, .5))
    k1 = over(clamp((u - .45) / .6), .9) if u > .45 else 0
    if k1 > 0: pg.stroke([(X0, 700), (X0 + L * k1, 702)], 46, 'k', 1., sd + 2, wa=.8, tin=.01, tout=.01)
    pg.hand('k', X0 + L + 28, 700, '0.40%', 'serif', 62, 700, rot=-1, seed=sd + 3, anchor='lm', jit=.5, a=pn(u, 1.0, 1.2))
    t2 = seg(b, 0)[0] + .1
    pg.hand('k', 170, 960, 'GLDM', 'serif', 84, 700, rot=-1, seed=sd + 4, anchor='lm', jit=.5, a=pn(u, t2, t2 + .2))
    t3 = max(t2 + .3, seg(b, 0)[1] - .9); k2 = over(clamp((u - t3) / .5), 2.2) if u > t3 else 0
    if k2 > 0: pg.stroke([(X0, 960), (X0 + L / 4 * k2, 962)], 52, 'g', 1., sd + 5, wa=.8, tin=.01, tout=.01)
    pg.hand('k', X0 + L / 4 + 34, 960, '0.10%', 'serif', 62, 700, rot=-1, seed=sd + 6, anchor='lm', jit=.5, a=pn(u, t3 + .4, t3 + .6))
    if u > t3 + .7: pg.hand('k', 540, 1160, 'a quarter of the fee', 'serif-i', 62, 600, rot=-1.3, seed=sd + 7, jit=.8, a=pn(u, t3 + .7, t3 + 1.))
def cue_fee2(D, b, sd):
    t2 = seg(b, 0)[0] + .1; t3 = max(t2 + .3, seg(b, 0)[1] - .9)
    return [(.3, X.tap(1200, .06, sd)), (.45, X.pop(520, .14)), (.45, X.scratch(.5, 1200, 4500, .06, 0, sd)), (1.0, coin(2000, .08)), (t2, X.tap(1350, .06, sd + 1)),
            (t3, X.pop(760, .15)), (t3 + .4, coin(2700, .1)), (t3 + .7, X.tap(1000, .05, sd + 2))]

# coins: $40 against $10 a year on $10,000
CW, CH = 220, 62
def coin_draw(pg, x, y, sd, a=1.):
    pg.circle(x, y, CW / 2, CH / 2, 1., 6, 'k', sd, turns=1.02, a=a)
    pg.stroke(bezier((x - CW / 2, y), (x, y + CH * .95), (x + CW / 2, y), 20), 5, 'k', 1., sd + 1, wa=.3, a=a)
def sc_coins(pg, u, D, b, sd):
    kicker(pg, u, 'on $10,000, every year', 400, .0, sd)
    base = 1010; r = random.Random(sd)
    def stack(x, n, t0s, sdx):
        for i in range(n):
            t0 = t0s[i]
            if u < t0: continue
            k = ein(clamp((u - t0) / .25)); y = base - i * 48; yy = y - 260 * (1 - k)
            if u > t0 + .25: yy += ring(u, t0 + .25, -5, 24, 9)
            xo = 3 * math.sin(i * 2.1 + sdx)
            coin_draw(pg, x + xo, yy, sdx + i, pn(u, t0, t0 + .08))
    t1 = seg(b, 0)[0] + .9
    stack(330, 4, [t1, t1 + .22, t1 + .4, t1 + .62], sd + 10)
    stack(750, 1, [t1 + 1.0], sd + 20)
    ts = t1 + .95
    if u > ts: slab_word(pg, 330, 1150, '$40', 110, pn(u, ts, ts + .3, eout), pn(u, ts + .06, ts + .3), sd + 30, -3, pad=34)
    pg.text('k', 750, 1150 + 110 * .31, '$10', Fn('serif', 110, 700), 'ms', a=pn(u, t1 + 1.25, t1 + 1.45))
    pg.hand('k', 330, 1265, 'GLD', 'serif-i', 52, 600, rot=-1, seed=sd + 31, jit=.8, a=pn(u, ts + .2, ts + .4))
    pg.hand('k', 750, 1265, 'GLDM', 'serif-i', 52, 600, rot=-1, seed=sd + 32, jit=.8, a=pn(u, t1 + 1.3, t1 + 1.5))
def cue_coins(D, b, sd):
    t1 = seg(b, 0)[0] + .9
    return [(.05, X.tap(1300, .08, sd))] + [(t1 + d + .25, coin(2200 + 140 * j, .11)) for j, d in enumerate((0, .22, .4, .62))] + [(t1 + 1.25, coin(1700, .12)),
            (t1 + .95, X.hlswipe(.3, .08, sd)), (t1 + 1.2, X.thud(80, .3, .3))]

# =================================================================== 27/12 three dates
# gavel: lifts back as if to strike, holds; an X is drawn through it; NO AUCTION
def _gavel(p, sd):
    hx0, hy0 = 470, 700
    p.stroke(box_loop((hx0 - 120, hy0 - 60, hx0 + 120, hy0 + 60), sd, 3), 10, 'k', 1., sd, wa=.6, tin=.01, tout=.01)
    p.stroke([(hx0 - 120, hy0 - 30), (hx0 - 150, hy0 - 30), (hx0 - 150, hy0 + 30), (hx0 - 120, hy0 + 30)], 8, 'k', 1., sd + 1, wa=.4)
    p.stroke([(hx0 + 120, hy0 - 30), (hx0 + 150, hy0 - 30), (hx0 + 150, hy0 + 30), (hx0 + 120, hy0 + 30)], 8, 'k', 1., sd + 2, wa=.4)
    p.stroke([(hx0 + 10, hy0 + 60), (hx0 + 210, hy0 + 290)], 18, 'k', 1., sd + 3, wa=.5)
def sc_gavel(pg, u, D, b, sd):
    kicker(pg, u, 'Monday, London', 400, .0, sd)
    pg.stroke(bezier((300, 1010), (540, 1050), (780, 1010), 30), 9, 'k', pn(u, .1, .45), sd + 1, wa=.6)
    pg.stroke([(330, 1012), (330, 1060), (750, 1062), (750, 1012)], 8, 'k', pn(u, .3, .55), sd + 2, wa=.6)
    lift = -.2 * pnb(u, .5, 1.3, lambda x: back(x, .15, .3)) + ring(u, 1.3, .03, 10, 5)
    xform(pg, lambda p: _gavel(p, sd + 3), 680, 990, rot=lift, a=pn(u, .1, .35))
    t = seg(b, 0)[0] + 1.6
    if u > t: pg.cross(540, 800, 190, pn(u, t, t + .45), 14, 'k', sd + 4)
    t2 = max(t + .5, seg(b, 0)[1] - .8)
    tslab(pg, u, t2, 540, 1210, 'NO AUCTION', fit('NO AUCTION', 'serif', 700, 600, 120), sd + 5, -4, 36)
def cue_gavel(D, b, sd):
    t = seg(b, 0)[0] + 1.6; t2 = max(t + .5, seg(b, 0)[1] - .8)
    return [(.1, X.scratch(.4, 1500, 5000, .05, 0, sd)), (.5, X.tap(700, .07, sd)), (1.3, X.tap(520, .05, sd + 1)), (t, X.scratch(.22, 1500, 6500, .13, 0, sd + 2)), (t + .23, X.scratch(.22, 1500, 6500, .13, 0, sd + 3)),
            (t2 - .01, X.hlswipe(.16, .1, sd)), (t2, X.stamp(.75, 58)), (t2, X.thud(62, .45, .45))]

# minutes: a notepad, rings land one by one, lines of writing; 2 PM ET
def sc_minutes(pg, u, D, b, sd):
    kicker(pg, u, 'Wednesday', 400, .0, sd)
    x0, x1, y0, y1 = 300, 780, 540, 1060
    pg.stroke(box_loop((x0, y0, x1, y1), sd + 1, 3), 9, 'k', pn(u, .1, .5, eout), sd + 1, wa=.7, tin=.01, tout=.01)
    r = random.Random(sd)
    for j in range(6):
        tj = .4 + .08 * j + .03 * r.random(); x = x0 + 50 + j * 76
        if u > tj: pg.circle(x, y0 + ring(u, tj + .12, -4, 25, 10), 14, 22, pn(u, tj, tj + .14), 6, 'k', sd + 10 + j, turns=1.)
    pg.hand('k', 540, 640, 'Fed minutes', 'serif', 72, 700, rot=-1, seed=sd + 2, jit=.5, a=pn(u, .6, .85))
    for i in range(3):
        ti = .9 + .3 * i + .06 * r.random(); y = 750 + 90 * i; L = 380 * (r.uniform(.7, 1.) if i < 2 else .45)
        pts = [(x0 + 40 + q, y + 7 * math.sin(q / 10 + i * 2)) for q in np.linspace(0, L, 45)]
        pg.stroke(pts, 6, 'k', pn(u, ti, ti + .3, eout), sd + 20 + i, wa=1.6)
    t = seg(b, 0)[0] + 1.0
    tslab(pg, u, t, 540, 1200, '2 PM ET', fit('2 PM ET', 'serif', 700, 460, 130), sd + 4, -4, 38)
def cue_minutes(D, b, sd):
    t = seg(b, 0)[0] + 1.0
    return [(.05, page(.1, sd)), (.1, X.scratch(.4, 1700, 6000, .05, 0, sd))] + [(.4 + .08 * j + .1, X.tap(1600 + 70 * j, .04, sd + j)) for j in range(6)] + \
           [(.6, X.tap(1200, .05, sd + 7))] + [(.9 + .3 * i, X.scratch(.3, 2000, 7000, .05, 20., sd + 8 + i)) for i in range(3)] + [(t - .01, X.hlswipe(.16, .1, sd)), (t, X.stamp(.75, 58)), (t, X.thud(64, .45, .45))]

# tearoff: DEC 31 tears off and flies right, JAN 1 underneath; LAST SESSION
def _calpage(p, top, num, sub, sd):
    x0, x1, y0, y1 = 360, 720, 540, 960
    p.d['k'].rectangle([x0 * S, y0 * S, x1 * S, (y0 + 6) * S], fill=0)
    p.stroke(box_loop((x0, y0, x1, y1), sd, 2.5), 8, 'k', 1., sd, wa=.5, tin=.01, tout=.01)
    poly(p, [(x0 + 4, y0 + 4), (x1 - 4, y0 + 4), (x1 - 4, y0 + 96), (x0 + 4, y0 + 96)], 'k')
    knock(p, 540, y0 + 50 + 56 * .33, top, Fn('serif', 56, 700))
    p.text('k', 540, 790 + 190 * .33, num, Fn('serif', 190, 700), 'ms')
    if sub: p.hand('k', 540, 905, sub, 'serif-i', 50, 600, rot=-1, seed=sd + 1, jit=.8)
def sc_tearoff(pg, u, D, b, sd):
    kicker(pg, u, 'Thursday', 400, .0, sd)
    t0 = seg(b, 0)[0] + 1.5
    if u > t0: _calpage(pg, 'JAN', '1', 'day off', sd + 1)
    q = clamp((u - t0) / .6)
    if q < 1:
        lift = -14 * eout(clamp((u - t0) / .12)) if u > t0 else 0.
        k = ein(clamp((u - t0 - .12) / .48)); dx = 760 * k; rot = .5 * k; dy = lift - 120 * k + 260 * k * k
        xform(pg, lambda p: _calpage(p, 'DEC', '31', 'last session', sd + 2), 720, 540, rot=rot, dx=dx, dy=dy, a=pn(u, .05, .3))
    for j in range(5):
        x = 400 + j * 70 + (j % 2) * 6
        pg.circle(x, 536, 10, 13, pn(u, .3 + .05 * j, .45 + .05 * j), 5, 'k', sd + 20 + j, turns=1.)
    t2 = max(.9, seg(b, 0)[0] + .3)
    tslab(pg, u, t2, 540, 1180, 'LAST SESSION', fit('LAST SESSION', 'serif', 700, 660, 120), sd + 5, -4, 36)
def cue_tearoff(D, b, sd):
    t0 = seg(b, 0)[0] + 1.5; t2 = max(.9, seg(b, 0)[0] + .3)
    return [(.05, page(.09, sd)), (.3, X.tap(1500, .04, sd))] + [(t2 - .01, X.hlswipe(.16, .1, sd)), (t2, X.stamp(.7, 58)), (t2, X.thud(66, .4, .45)),
            (t0, tear(.3, .12, sd)), (t0 + .25, page(.12, sd + 1, 300, 2500))]

# feather: a gold feather drifts onto a pan; the beam tips far and settles
def _feather(p, x, y, ang, s=1.5):
    spine = rot_pts([(x - 70 * s, y + 20 * s), (x, y), (x + 70 * s, y - 22 * s)], x, y, ang)
    p.stroke(bezier(*spine, 20), 8, 'g', 1., 7, wa=.3)
    for i in range(9):
        f = .12 + i * .09; bx, by = lerp(x - 70 * s, x + 70 * s, f), lerp(y + 20 * s, y - 22 * s, f)
        for sg in (-1, 1):
            e = rot_pts([(bx, by), (bx - 16 * s, by + sg * 34 * s * math.sin(math.pi * (f * .9 + .05)))], x, y, ang)
            p.stroke(e, 6, 'g', 1., 30 + i * 2 + sg, wa=.2)
def sc_feather(pg, u, D, b, sd):
    kicker(pg, u, 'in a thin market', 400, .0, sd)
    px, py = 540, 900; L = 320
    tl = seg(b, 0)[0] + 1.25
    tilt = math.radians(15) * pn(u, tl, tl + .5, eout) + (ring(u, tl + .5, .05, 9, 3.) if u > tl + .5 else 0)
    lx, ly = px - L * math.cos(tilt), py + L * math.sin(tilt); rx, ry = px + L * math.cos(tilt), py - L * math.sin(tilt)
    pg.stroke([(px, py + 8), (px - 70, 1150), (px + 70, 1152), (px, py + 8)], 8, 'k', pn(u, .1, .45), sd + 1, wa=.6, tin=.01, tout=.01)
    pg.stroke([(px - 200, 1154), (px + 200, 1156)], 9, 'k', pn(u, .2, .45), sd + 2, wa=.5)
    pg.stroke([(lx, ly), (rx, ry)], 14, 'k', pn(u, .3, .6), sd + 3, wa=.6)
    kdot(pg, px, py, 14, pn(u, .3, .45))
    t0 = .6; fx0, fy0 = 300, 560
    ex_, ey_ = px - (L - 70) * math.cos(tilt), py + (L - 70) * math.sin(tilt) - 30
    if u > t0:
        k = clamp((u - t0) / (tl - t0)); fx = lerp(fx0, ex_, eout(k)) + 45 * math.sin(k * 7.5) * (1 - k); fy = lerp(fy0, ey_, ease(k))
        fa = .35 * math.sin(k * 7.5) * (1 - k)
        if u > tl: fx, fy, fa = ex_, ey_, -tilt
        _feather(pg, fx, fy, fa)
def cue_feather(D, b, sd):
    tl = seg(b, 0)[0] + 1.25
    return [(.1, X.scratch(.4, 1500, 5000, .05, 0, sd)), (.6, X.hlswipe(tl - .6, .025, sd)), (tl, X.tap(1800, .05, sd)), (tl + .03, creak(.5, 140, .07, sd)), (tl + .45, X.thud(60, .45, .4))]

# =================================================================== 28/12 forced buyers
JAN = [(d, (d + 3) % 7, (d + 3) // 7) for d in range(1, 32)]          # Jan 2027: the 1st is a Friday (Mon-first column 4)
def jxy(d):
    col = (d + 3) % 7; row = (d + 3) // 7; return 210 + col * 110, 700 + row * 95
def sc_jancal(pg, u, D, b, sd):
    kicker(pg, u, 'January 2027', 410, .0, sd)
    for j, dn in enumerate('MTWTFSS'): pg.hand('k', 210 + j * 110, 610, dn, 'serif-i', 42, 600, rot=-1, seed=sd + j, jit=.8, a=pn(u, .1 + .03 * j, .3 + .03 * j))
    r = random.Random(sd)
    t = seg(b, 0)[0] + 1.6
    for row_days, t_hl in (((8, 10), t), ((11, 14), t + .45)):
        a_, b_ = row_days; (xa, y), (xb, _) = jxy(a_), jxy(b_)
        if u > t_hl: pg.hl(xa - 50, xb + 50, y - 2, 74, pn(u, t_hl, t_hl + .45, eout), seed=sd + 40 + a_, tilt=-2)
    for d in range(1, 32):
        x, y = jxy(d); td = .3 + .028 * d + .06 * r.random()
        pg.text('k', x, y + 52 * .33, str(d), Fn('serif', 52, 700 if 8 <= d <= 14 else 500), 'ms', a=pn(u, td, td + .15))
def cue_jancal(D, b, sd):
    t = seg(b, 0)[0] + 1.6
    return [(.05, X.tap(1300, .07, sd))] + [(.3 + .028 * d, plop(260 + 9 * d, .03)) for d in range(1, 32, 4)] + [(t, X.hlswipe(.45, .09, sd + 1)), (t + .45, X.hlswipe(.5, .08, sd + 2)), (t + .95, plop(340, .1))]

# target: the gold level waits under the dashed target line, then rises to it
def sc_target(pg, u, D, b, sd):
    kicker(pg, u, "gold's weight in the index", 400, .0, sd)
    x0, x1, y0, y1 = 470, 670, 640, 1220; ty = 760
    pg.stroke([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], 9, 'k', pn(u, .1, .55, eout), sd + 1, wa=.6, tin=.01, tout=.01)
    pg.dashed([(380, ty), (750, ty)], 7, 'k', pn(u, .4, .8), sd + 2, dash=(20, 14))
    pg.hand('k', 770, ty, 'target', 'serif-i', 58, 600, rot=-1, seed=sd + 3, anchor='lm', jit=.8, a=pn(u, .7, .95))
    t1 = seg(b, 1)[0] if len(b.get('_segs', [])) > 1 else seg(b, 0)[0] + 1.6
    lv0 = 985; lvl = lerp(y1 - 10, lv0, pn(u, .3, 1.0, eout))
    if u > t1: lvl = lerp(lv0, ty, over(clamp((u - t1) / .8), 1.0))
    A = 7 * math.exp(-max(0, u - (t1 + .8 if u > t1 else 1.0)) * 2.4)
    top = [(lerp(x0 + 12, x1 - 12, i / 16), lvl + A * math.sin(i / 16 * 6.3 + u * 8) * math.sin(math.pi * i / 16)) for i in range(17)]
    poly(pg, top + [(x1 - 12, y1 - 10), (x0 + 12, y1 - 10)], 'g')
    if u > .9: pg.hand('k', 370, lv0, 'now', 'serif-i', 54, 600, rot=-1, seed=sd + 4, anchor='rm', jit=.8, a=pn(u, .9, 1.1) * (1 - pn(u, t1, t1 + .3)))
def cue_target(D, b, sd):
    t1 = seg(b, 1)[0] if len(b.get('_segs', [])) > 1 else seg(b, 0)[0] + 1.6
    return [(.1, X.scratch(.45, 1700, 6000, .05, 0, sd)), (.3, pour(.7, .05, sd)), (.4, X.scratch(.4, 1900, 6500, .05, 16., sd + 1)), (t1, pour(.85, .08, sd + 2)), (t1 + .5, plop(300, .1)), (t1 + .82, plop(420, .13))]

# est: three small ingots on a 3-to-5 line (3.3, 3.8, 5.0); $3-5 BILLION
def ex(v): return 220 + (v - 3) / 2 * 640
def sc_est(pg, u, D, b, sd):
    kicker(pg, u, 'bank estimates', 400, .0, sd)
    pg.stroke([(200, 1000), (880, 1002)], 8, 'k', pn(u, .1, .45), sd + 1, wa=.5)
    for v in (3, 4, 5):
        pg.stroke([(ex(v), 990), (ex(v), 1030)], 6, 'k', pn(u, .35 + .05 * v, .5 + .05 * v), sd + v, wa=.2)
        pg.hand('k', ex(v), 1085, f'${v}B', 'serif-i', 50, 600, rot=-1, seed=sd + 10 + v, jit=.8, a=pn(u, .5 + .05 * v, .7 + .05 * v))
    for j, (v, t0) in enumerate(((3.3, .75), (3.8, 1.02), (5.0, 1.38))):
        drop_ingot(pg, u, t0, ex(v), 996, 140, sd + 20 + j, fall=150, ink='k', outline=7, fade=.1, rock=.07)
    t = max(1.9, seg(b, 0)[0] + 1.2)
    tslab(pg, u, t, 540, 640, '$3–5 BILLION', fit('$3–5 BILLION', 'serif', 700, 680, 130), sd + 30, -4, 36)
    pg.hand('k', 540, 790, 'of gold buying', 'serif-i', 64, 600, rot=-1.3, seed=sd + 31, jit=.8, a=pn(u, t + .3, t + .55))
def cue_est(D, b, sd):
    t = max(1.9, seg(b, 0)[0] + 1.2)
    return [(.1, X.scratch(.35, 1600, 5500, .05, 0, sd))] + [(t0 + .4, plop(f, .12)) for t0, f in ((.75, 300), (1.02, 360), (1.38, 250))] + \
           [(t - .01, X.hlswipe(.16, .1, sd)), (t, X.stamp(.8, 57)), (t, X.thud(62, .45, .45)), (t + .3, X.tap(1100, .05, sd + 1))]

# pinned: a gold note pinned up; two eyes slide over and blink
def sc_pinned(pg, u, D, b, sd):
    nx, ny = 640, 700
    t0 = .15; sw = (.5 * (1 - eout(clamp((u - t0) / .5))) if u > t0 else .5) + ring(u, t0 + .55, .06, 9, 3.5)
    def note(p):
        poly(p, [(nx - 160, ny), (nx + 158, ny + 4), (nx + 154, ny + 300), (nx - 156, ny + 296)], 'g')
        p.text('k', nx, ny + 125 + 78 * .33, 'JAN', Fn('serif', 78, 700), 'ms'); p.text('k', nx, ny + 225 + 78 * .33, '8–14', Fn('serif', 78, 700), 'ms')
    if u > t0: xform(pg, note, nx, ny + 10, rot=sw, dy=-(1 - eout(clamp((u - t0) / .4))) * 60, a=pn(u, t0, t0 + .15))
    tp = t0 + .5; py = ny + 14 - 40 * (1 - ein(clamp((u - tp) / .2)))
    if u > tp - .05: kdot(pg, nx, py, 15, 1.); pg.stroke([(nx, py), (nx + 4, py - 44)], 7, 'k', 1., sd + 1, wa=.2)
    te = seg(b, 0)[0] + .9; look = eout(clamp((u - te - .3) / .5))
    for j, ex_ in enumerate((290, 480)):
        ey = 1150 + 6 * j
        if u > te:
            k = pn(u, te + .05 * j, te + .3 + .05 * j)
            blink = 1 - .9 * math.exp(-((u - (te + 1.3)) / .06) ** 2)
            pg.stroke(bezier((ex_ - 82, ey), (ex_, ey - 74 * blink), (ex_ + 82, ey), 20), 7, 'k', k, sd + 3 + j, wa=.3)
            pg.stroke(bezier((ex_ - 82, ey), (ex_, ey + 60 * blink), (ex_ + 82, ey), 20), 7, 'k', k, sd + 5 + j, wa=.3)
            if blink > .4: pg.d['k'].ellipse([(ex_ - 34 + 40 * look) * S, (ey - 21 - 16 * look) * S, (ex_ + 4 + 40 * look) * S, (ey + 17 - 16 * look) * S], fill=255)
    pg.hand('k', 540, 470, 'on the calendar', 'serif-i', 80, 600, rot=-1.5, seed=sd + 9, jit=.8, a=pn(u, .05, .3))
def cue_pinned(D, b, sd):
    te = seg(b, 0)[0] + .9
    return [(.05, X.tap(1300, .07, sd)), (.15, page(.08, sd)), (.65, X.tap(2200, .1, sd + 1)), (.67, X.thud(110, .2, .25)), (te, X.scratch(.3, 1900, 6500, .04, 0, sd)), (te + 1.3, X.tick(3400, .04))]

# =================================================================== 29/12 minutes tomorrow
# stamp2: the minutes sheet slides up; 2 PM ET stamped on it with specks
def sc_stamp2(pg, u, D, b, sd):
    k = eout(clamp((u - .05) / .55)); dy = 420 * (1 - k); rot = -.05 * (1 - k) + ring(u, .6, .02, 12, 6) - .015
    def doc(p):
        p.stroke(box_loop((270, 470, 810, 1180), sd, 2.5), 8, 'k', 1., sd, wa=.5, tin=.01, tout=.01)
        p.text('k', 540, 570 + 84 * .33, 'MINUTES', Fn('serif', 84, 700), 'ms')
        p.hand('k', 540, 650, 'December 8–9 meeting', 'serif-i', 44, 600, rot=-.6, seed=sd + 1, jit=.8)
        r = random.Random(sd)
        for i in range(4):
            y = 740 + 52 * i; L = 380 * r.uniform(.6, 1.)
            p.stroke([(320, y), (320 + L, y + r.uniform(-2, 2))], 5, 'k', 1., sd + 2 + i, wa=.5)
    xform(pg, doc, 540, 820, rot=rot, dy=dy, a=pn(u, .05, .2))
    t = seg(b, 0)[0] + 1.6
    if u > t:
        kk = pn(u, t, t + .14, eout)
        def st(p):
            slab_word(p, 545, 1040, '2 PM ET', 110, 1, 1, sd + 8, -7, pad=34)
            p.stroke(box_loop((320, 960, 770, 1125), sd + 9, 4), 7, 'g', 1., sd + 9, wa=.8, tin=.01, tout=.01)
        xform(pg, st, 545, 1040, sx=lerp(1.25, 1, kk), sy=lerp(1.25, 1, kk))
        specks(pg, u, t + .14, 545, 1040, sd + 10, n=6, spread=230, ink='g', up=0)
def cue_stamp2(D, b, sd):
    t = seg(b, 0)[0] + 1.6
    return [(.05, X.scratch(.5, 600, 2500, .07, 0, sd)), (.6, X.tap(900, .05, sd)), (t + .12, X.thud(70, .55, .55)), (t + .12, X.flick(.06, .1, 300, 2500, sd)), (t + .25, X.tick(3300, .03)), (t + .32, X.tick(3600, .025))]

# odds80: a ring fills to 82 and settles at 80, the number counts up eased
def sc_odds80(pg, u, D, b, sd):
    kicker(pg, u, 'odds of a hike on Jan 27', 410, .0, sd)
    cx, cy, R, r0 = 540, 840, 250, 160
    pg.circle(cx, cy, R, R, pn(u, .1, .55, eout), 7, 'k', sd + 1, turns=1.02)
    pg.circle(cx, cy, r0, r0, pn(u, .2, .6, eout), 6, 'k', sd + 2, turns=1.02)
    t = seg(b, 0)[0] + 1.6; q = over(clamp((u - t) / 1.1), 1.0) if u > t else 0.; ang = 360 * .8 * q
    if ang > 1:
        pg.d['g'].pieslice([(cx - R + 10) * S, (cy - R + 10) * S, (cx + R - 10) * S, (cy + R - 10) * S], -90, -90 + ang, fill=255)
        pg.d['g'].ellipse([(cx - r0 - 8) * S, (cy - r0 - 8) * S, (cx + r0 + 8) * S, (cy + r0 + 8) * S], fill=0)
    if u > t: pg.text('k', cx, cy + 120 * .33, f'{int(round(80 * eout(clamp((u - t) / 1.1))))}%', Fn('serif', 120, 700), 'ms')
    pg.hand('k', 540, 1185, 'CME FedWatch', 'serif-i', 52, 600, rot=-1, seed=sd + 3, jit=.8, a=pn(u, t + 1.1, t + 1.35))
def cue_odds80(D, b, sd):
    t = seg(b, 0)[0] + 1.6
    return [(.05, X.tap(1300, .07, sd)), (.1, X.scratch(.45, 1800, 6300, .05, 0, sd)), (.2, X.scratch(.4, 2000, 6800, .04, 0, sd + 1))] + cue_roll(t, t + 1.1, sd, 8) + [(t + 1.1, X.thud(78, .35, .4)), (t + 1.1, X.stamp(.4, 64))]

# updown: the 80% slab nudges up, then down; arrows draw with overshooting heads
def sc_updown(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]; tu = s0 + 1.2; td = tu + .55
    off = -24 * math.sin(math.pi * clamp((u - tu) / .45)) + 24 * math.sin(math.pi * clamp((u - td) / .45))
    slab_word(pg, 540, 800 + off, '80%', 200, 1, 1, sd, -4, pad=46)
    if u > tu: pg.arrow((850, 1000), (850, 650), 0., over(clamp((u - tu) / .4), 1.2), 11, 'k', sd + 1, head=34)
    if u > td: pg.arrow((230, 650), (230, 1000), 0., over(clamp((u - td) / .4), 1.2), 11, 'k', sd + 2, head=34)
    pg.hand('k', 850, 1070, 'up', 'serif-i', 62, 600, rot=-1, seed=sd + 3, jit=.8, a=pn(u, tu + .2, tu + .4))
    pg.hand('k', 230, 590, 'down', 'serif-i', 62, 600, rot=-1, seed=sd + 4, jit=.8, a=pn(u, td + .2, td + .4))
    kicker(pg, u, 'the minutes can push it', 430, .0, sd + 5, 76)
def cue_updown(D, b, sd):
    s0 = seg(b, 0)[0]; tu = s0 + 1.2; td = tu + .55
    return [(.05, X.tap(1300, .07, sd)), (tu, X.flick(.12, .09, 1200, 5000, sd)), (tu + .4, X.tap(1700, .05, sd + 1)), (td, X.flick(.12, .09, 500, 2500, sd + 2)), (td + .4, X.tap(900, .06, sd + 3))]

# weight: an iron weight drops onto the gold ingot, which squashes; specks fly
def sc_weight(pg, u, D, b, sd):
    kicker(pg, u, 'higher odds of a hike', 410, .0, sd)
    pg.stroke([(240, 1152), (840, 1150)], 8, 'k', pn(u, .05, .35), sd + 1, wa=.5)
    t0 = seg(b, 0)[0] + .9; tl = t0 + .37
    sq = 1 - (.12 * math.exp(-(u - tl) * 5) * (1 + .3 * math.sin((u - tl) * 25)) if u > tl else 0)
    ingot2(pg, 540, 1148, 420 * (1 + (1 - sq) * .3), 0., 'g', sx=1., sy=.72 * sq) if u > .2 else None
    top = 1148 - 40 * 420 / 76 * .72 * sq
    if u < t0: wy = 760
    elif u < t0 + .12: wy = 760 - 16 * eout((u - t0) / .12)
    elif u < tl: wy = lerp(744, top, ein((u - t0 - .12) / .25))
    else: wy = top - abs(ring(u, tl, 16, 16, 7))
    def wt(p):
        poly(p, [(540 - 72, wy - 150), (540 + 72, wy - 148), (540 + 100, wy), (540 - 98, wy - 2)], 'k')
        p.stroke(bezier((540 - 42, wy - 150), (540, wy - 220), (540 + 42, wy - 150), 20), 13, 'k', 1., sd + 2, wa=.3)
        knock(p, 540, wy - 72 + 54 * .33, 'odds', Fn('serif', 54, 700))
    if u > .25: wt(pg) if u > .4 else xform(pg, wt, 540, wy, a=pn(u, .25, .4))
    if u > tl: specks(pg, u, tl, 540, top, sd + 3, n=6, spread=150, ink='g')
    pg.hand('k', 540, 1245, 'weigh on gold', 'serif-i', 66, 600, rot=-1.3, seed=sd + 4, jit=.8, a=pn(u, tl + .3, tl + .6))
def cue_weight(D, b, sd):
    t0 = seg(b, 0)[0] + .9; tl = t0 + .37
    return [(.05, X.tap(1300, .07, sd)), (.25, X.thud(110, .2, .2)), (t0, X.tap(700, .04, sd)), (tl, X.thud(48, .8, .65)), (tl, X.clink(900, .12)), (tl + .02, X.tick(3200, .04)), (tl + .3, X.tap(1100, .05, sd + 1))]

# =================================================================== 30/12 leverage
# drop33: one down candle grows past its close and comes back; -3.3%
def sc_drop33(pg, u, D, b, sd):
    kicker(pg, u, 'December 10, one session', 410, .0, sd)
    cx, top, bot = 330, 640, 1090
    t0 = .45; k = over(clamp((u - t0) / .9), 1.0) if u > t0 else 0
    if k > 0:
        yb = lerp(top, bot, k)
        poly(pg, [(cx - 62, top), (cx + 62, top + 2), (cx + 60, yb), (cx - 60, yb - 1)], 'k')
        wk = pn(u, t0 + .7, t0 + 1.1, eout)
        pg.stroke([(cx, top - 50), (cx, top)], 7, 'k', pn(u, t0, t0 + .2), sd + 1, wa=.2)
        if wk > 0: pg.stroke([(cx, yb), (cx, yb + 60 * wk)], 7, 'k', 1., sd + 2, wa=.2)
    pg.dashed([(cx + 90, top), (900, top)], 5, 'k', pn(u, .2, .5), sd + 3, dash=(14, 12))
    t = seg(b, 0)[0] + 1.3
    roll(pg, u, t, t + .9, 0., -3.3, lambda v: f'−{abs(v):.1f}%' if v < -.05 else '0.0%', 680, 900, 150, sd + 4, tilt=-4, pad=36)
    pg.hand('k', 680, 1060, 'spot gold', 'serif-i', 56, 600, rot=-1, seed=sd + 5, jit=.8, a=pn(u, t + .9, t + 1.15))
def cue_drop33(D, b, sd):
    t0 = .45; t = seg(b, 0)[0] + 1.3
    return [(.05, X.tap(1300, .07, sd)), (t0, creak(.8, 110, .07, sd)), (t0 + .75, X.thud(70, .4, .4))] + cue_roll(t, t + .9, sd, 6) + [(t + .9, X.thud(82, .3, .3))]

# x20: 3.3% x 20 = 66%; the gold in the money bar drains
def sc_x20(pg, u, D, b, sd):
    segs = b.get('_segs', []); s0 = seg(b, 0)[0]; e = say_end(b, D)
    pg.text('k', 360, 560 + 110 * .33, '3.3%', Fn('serif', 110, 700), 'ms', a=pn(u, .05, .25))
    tline_ = lambda p: p.text('k', 360, 730 + 130 * .33, '× 20', Fn('serif', 130, 700), 'ms')
    slam(pg, u, s0 + .5, tline_, 360, 730, .16, 1.22)
    pg.hand('k', 360, 830, 'UK retail max', 'serif-i', 50, 600, rot=-1, seed=sd + 1, jit=.8, a=pn(u, s0 + 1.6, s0 + 1.9))
    tq = max(s0 + 2.6, e - 2.4)
    pg.stroke([(200, 890), (520, 892)], 8, 'k', pn(u, tq - .3, tq), sd + 2, wa=.4)
    slam(pg, u, tq, lambda p: p.text('k', 360, 1010 + 130 * .33, '66%', Fn('serif', 130, 700), 'ms'), 360, 1010, .16, 1.22)
    if u > tq + .2: pg.under(250, 470, 1090, pn(u, tq + .2, tq + .5), 8, 'k', sd + 3)
    bx0, bx1, by0, by1 = 680, 840, 560, 1180
    pg.hand('k', 760, 500, 'your money', 'serif-i', 54, 600, rot=-1, seed=sd + 4, jit=.8, a=pn(u, .1, .35))
    full = by0 + 14; drained = by1 - 14 - (by1 - by0 - 28) * .34
    td = tq + .15; lv = lerp(full, drained, pn(u, td, td + 1.1, ease)) if u > td else full
    A = 8 * (math.sin(math.pi * clamp((u - td) / 1.1)) + math.exp(-max(0, u - td - 1.1) * 3) * (u > td + 1.1))
    top = [(lerp(bx0 + 12, bx1 - 12, i / 12), lv + A * math.sin(i / 12 * 6.3 + u * 9) * math.sin(math.pi * i / 12)) for i in range(13)]
    if u > .15: poly(pg, top + [(bx1 - 12, by1 - 12), (bx0 + 12, by1 - 12)], 'g', int(255 * pn(u, .15, .35)))
    pg.stroke(box_loop((bx0, by0, bx1, by1), sd + 5, 2.5), 8, 'k', pn(u, .1, .45, eout), sd + 5, wa=.5, tin=.01, tout=.01)
    if u > td + 1.1: pg.hand('k', 760, (full + drained) / 2, 'gone', 'serif-i', 50, 600, rot=-4, seed=sd + 6, jit=.8, a=pn(u, td + 1.1, td + 1.35))
def cue_x20(D, b, sd):
    s0 = seg(b, 0)[0]; e = say_end(b, D); tq = max(s0 + 2.6, e - 2.4); td = tq + .15
    return [(.1, X.tap(1300, .07, sd)), (s0 + .5, X.stamp(.85, 56)), (s0 + .5, X.thud(60, .5, .5)), (s0 + 1.6, X.tap(1100, .05, sd + 1)), (tq - .3, X.scratch(.3, 1700, 6000, .05, 0, sd)),
            (tq, X.stamp(.8, 58)), (tq, X.thud(64, .45, .45)), (td, hiss(1.2, .05, sd)), (td + .1, pour(1.0, .05, sd + 1)), (td + 1.1, crack(.12, sd + 2))]

# ice: a small ingot on a thin ice line; cracks branch out one after another
BR = [(-.3, 210, .0), (-2.6, 240, .18), (-1.2, 150, .34), (-2.0, 130, .5), (-.75, 120, .7)]
def sc_ice(pg, u, D, b, sd):
    kicker(pg, u, 'holiday markets are', 390, .0, sd)
    tslab(pg, u, .25, 540, 560, 'THIN', fit('THIN', 'serif', 700, 380, 190), sd + 1, -5, 46)
    iy = 1000
    pg.stroke(bridge([(160, iy), (540, iy + 3), (920, iy)], seed=sd + 2, vol=1.2, per=12), 7, 'k', pn(u, .2, .6), sd + 2, wa=.4)
    tl = .75; tl2 = drop_ingot(pg, u, tl, 540, iy - 4, 190, sd + 3, fall=200, ink='k', outline=8, fade=.1, rock=.03)
    t0 = seg(b, 0)[0] + .7
    r = random.Random(sd)
    for j, (ang, L, dt) in enumerate(BR):
        tj = max(t0, tl2 + .1) + dt
        if u > tj:
            p = pn(u, tj, tj + .35, eout); pts = [(540, iy + 6)]; x, y = 540, iy + 6
            for s in range(6):
                a = -ang + r.uniform(-.25, .25); x += math.cos(a) * L / 6; y += abs(math.sin(a)) * L / 6 * .8; pts.append((x, y))
            pg.stroke(pts, 4, 'k', p, sd + 20 + j, wa=.3)
def cue_ice(D, b, sd):
    t0 = seg(b, 0)[0] + .7; tl2 = .75 + .4
    o = [(.05, X.tap(1300, .07, sd)), (.24, X.hlswipe(.16, .1, sd)), (.25, X.stamp(.75, 58)), (.25, X.thud(64, .45, .45)), (tl2, X.thud(100, .25, .3)), (tl2, X.tap(1500, .05, sd))]
    o += [(max(t0, tl2 + .1) + dt, crack(.1 + .03 * (j % 3), sd + j)) for j, (_, _, dt) in enumerate(BR)] + [(max(t0, tl2 + .1), creak(.6, 160, .05, sd))]
    return o

# =================================================================== 31/12 jobs report
# flaps: split-flap tiles flip in: 8:30 ET (gold tiles)
FLAPS = ['8', ':', '3', '0', 'E', 'T']
def fx_(j): return 205 + j * 116 + (50 if j >= 4 else 0)
def sc_flaps(pg, u, D, b, sd):
    s = fit('JOBS REPORT', 'serif', 700, 760, 130)
    slam(pg, u, .0, lambda p: p.text('k', 540, 460 + s * .31, 'JOBS REPORT', Fn('serif', s, 700), 'ms'), 540, 460, .16, 1.2)
    r = random.Random(sd); t = seg(b, 0)[0] + .9
    for j, ch in enumerate(FLAPS):
        tj = t + .11 * j + .05 * r.random(); x = fx_(j); y0, y1 = 690, 860
        if u < tj: continue
        k = over(clamp((u - tj) / .22), 1.6)
        def tile(p, x=x, ch=ch):
            poly(p, [(x - 50, y0), (x + 50, y0 + 2), (x + 50, y1), (x - 50, y1 - 1)], 'g')
            p.d['g'].line([((x - 50) * S, (y0 + y1) / 2 * S), ((x + 50) * S, (y0 + y1) / 2 * S)], fill=0, width=4)
            p.text('k', x, (y0 + y1) / 2 + 110 * .34, ch, Fn('serif', 110, 700), 'ms')
        xform(pg, tile, x, (y0 + y1) / 2, sy=max(k, .02))
    pg.hand('k', 540, 990, 'New York time', 'serif-i', 66, 600, rot=-1.2, seed=sd + 2, jit=.8, a=pn(u, t + 1.0, t + 1.3))
def cue_flaps(D, b, sd):
    r = random.Random(sd); t = seg(b, 0)[0] + .9
    return [(0., X.stamp(.6, 58)), (.0, X.thud(66, .4, .4))] + [(t + .11 * j + .05 * r.random(), clack(1500 + 120 * (j % 3), .11, sd + j)) for j in range(6)] + [(t + 1.0, X.tap(1000, .05, sd))]

# timeline: a gold dot travels from Jan 8 to Jan 27
def sc_timeline(pg, u, D, b, sd):
    kicker(pg, u, 'the last one before the Fed', 420, .0, sd)
    x0, x1, y = 320, 760, 860
    pg.stroke([(170, y), (900, y + 2)], 8, 'k', pn(u, .1, .5), sd + 1, wa=.4)
    for x, lab, top, t0 in ((x0, 'Jan 8', 'jobs report', .35), (x1, 'Jan 27', 'Fed decision', .55)):
        pg.stroke([(x, y - 22), (x, y + 22)], 7, 'k', pn(u, t0, t0 + .15), sd + int(x), wa=.2)
        pg.hand('k', x, 960, lab, 'serif', 70, 700, rot=-1, seed=sd + int(x) + 1, jit=.5, a=pn(u, t0 + .1, t0 + .3))
        pg.hand('k', x, 770, top, 'serif-i', 54, 600, rot=-1, seed=sd + int(x) + 2, jit=.8, a=pn(u, t0 + .15, t0 + .35))
    t = seg(b, 0)[0] + .9; k = over(clamp((u - t) / 1.4), .8) if u > t else 0.
    xd = lerp(x0, x1, k)
    if u > t: pg.dashed([(x0, y), (min(xd, x1), y)], 7, 'g', 1., sd + 3, dash=(16, 12))
    dot(pg, xd, y, 22, pn(u, .7, .85, eout))
def cue_timeline(D, b, sd):
    t = seg(b, 0)[0] + .9
    return [(.1, X.scratch(.4, 1700, 6000, .05, 0, sd)), (.35, X.tap(1300, .05, sd)), (.55, X.tap(1100, .05, sd + 1)), (.7, X.pop(700, .1))] + \
           [(t + 1.4 * (1 - (1 - j / 7) ** 2), X.tick(2400 + 40 * j, .05)) for j in range(7)] + [(t + 1.3, X.chime(1318, 1.0, .07))]

# u4: unemployment counts up eased to 4.0%
def sc_u4(pg, u, D, b, sd):
    kicker(pg, u, 'unemployment, November', 460, .0, sd)
    t = .4; roll(pg, u, t, t + 1.2, 0., 4.0, lambda v: f'{v:.1f}%', 540, 760, 220, sd + 1, tilt=-5, pad=46)
    if u > t + 1.3: pg.under(330, 750, 900, pn(u, t + 1.3, t + 1.65), 9, 'k', sd + 2, bow=5)
    pg.hand('k', 540, 1030, 'BLS, Dec 4', 'serif-i', 52, 600, rot=-1, seed=sd + 3, jit=.8, a=pn(u, t + 1.5, t + 1.75))
def cue_u4(D, b, sd):
    t = .4
    return [(.05, X.tap(1300, .07, sd))] + cue_roll(t, t + 1.2, sd, 8) + [(t + 1.2, clack(1200, .12, sd)), (t + 1.3, X.scratch(.35, 1800, 6300, .05, 0, sd))]

# cool: unemployment arrow up on the left; the hike-bets thermometer drops on the right
def sc_cool(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]
    lx = 320
    if u > s0 + .1: pg.arrow((lx, 1000), (lx, 680), 0., over(clamp((u - s0 - .1) / .45), 1.2), 12, 'k', sd + 1, head=36)
    pg.hand('k', lx, 1080, 'unemployment', 'serif-i', 56, 600, rot=-1, seed=sd + 2, jit=.8, a=pn(u, .1, .35))
    tx, y0, yb = 720, 600, 1050
    pg.stroke([(tx - 40, yb), (tx - 40, y0 + 40)] + bezier((tx - 40, y0 + 40), (tx, y0 - 20), (tx + 40, y0 + 40), 12) + [(tx + 40, yb)], 8, 'k', pn(u, .1, .5), sd + 3, wa=.5, tin=.01, tout=.01)
    pg.circle(tx, yb + 50, 62, 62, pn(u, .3, .6), 8, 'k', sd + 4, turns=.86, t0=-1.)
    tc = seg(b, 1)[0] if len(b.get('_segs', [])) > 1 else s0 + 1.0
    lvl = lerp(650, 900, over(clamp((u - tc) / .9), .9)) if u > tc else 650
    if u > .3:
        pg.d['g'].rectangle([(tx - 26) * S, lvl * S, (tx + 26) * S, (yb + 20) * S], fill=int(255 * pn(u, .3, .5)))
        pg.d['g'].ellipse([(tx - 48) * S, (yb + 2) * S, (tx + 48) * S, (yb + 98) * S], fill=int(255 * pn(u, .3, .5)))
    for v in range(4): pg.stroke([(tx + 40, 680 + 100 * v), (tx + 66, 680 + 100 * v)], 5, 'k', pn(u, .5 + .04 * v, .6 + .04 * v), sd + 10 + v, wa=.2)
    pg.hand('k', tx, 1200, 'hike bets', 'serif-i', 56, 600, rot=-1, seed=sd + 5, jit=.8, a=pn(u, .2, .45))
    pg.hand('k', 540, 480, 'room for gold', 'serif', 80, 700, rot=-1.2, seed=sd + 6, jit=.5, a=pn(u, tc + 1.0, tc + 1.3))
def cue_cool(D, b, sd):
    s0 = seg(b, 0)[0]; tc = seg(b, 1)[0] if len(b.get('_segs', [])) > 1 else s0 + 1.0
    return [(.1, X.scratch(.4, 1700, 6000, .05, 0, sd)), (s0 + .1, X.flick(.12, .09, 1200, 5000, sd)), (tc, hiss(1.0, .05, sd)), (tc + .9, X.tap(900, .05, sd + 1)), (tc + 1.0, X.tap(1200, .06, sd + 2))]
