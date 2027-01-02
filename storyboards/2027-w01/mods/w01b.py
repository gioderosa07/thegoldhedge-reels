"""Reels of 4-7 Jan 2027, second version (topics picked from what worked in December): gold rush 1974, 17 hikes, Britain 1999, gold vs miners.
Hooks, middle and closing pictures. One gold focal point per scene, the rest in black line; timing follows the spoken words (marks)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from hooks import head
from w01 import kick, grow, gline, squig, legend, arc_pts

def megaphone(pg, x, y, sd, s=1., rot=0., a=1.):
    def d(p):
        cone = [(x - 70 * s, y - 34 * s), (x + 84 * s, y - 104 * s), (x + 84 * s, y + 104 * s), (x - 70 * s, y + 34 * s)]
        p.stroke(cone + [cone[0]], 11 * s, 'k', 1., sd, wa=.5, tin=.01, tout=.01)
        p.stroke([(x - 70 * s, y - 34 * s), (x - 112 * s, y - 30 * s), (x - 112 * s, y + 30 * s), (x - 70 * s, y + 34 * s)], 11 * s, 'k', 1., sd + 1, wa=.3, tin=.01, tout=.01)
        p.stroke([(x - 46 * s, y + 46 * s), (x - 30 * s, y + 118 * s), (x + 8 * s, y + 116 * s), (x - 2 * s, y + 66 * s)], 10 * s, 'k', 1., sd + 2, wa=.3, tin=.01, tout=.01)
    xform(pg, d, x - 60 * s, y + 60 * s, rot=rot, a=a)
def waves(pg, u, t0, x, y, sd, s=1.):
    for j in range(3):
        t = t0 + .13 * j
        if u > t: pg.stroke(arc_pts(x, y, (64 + 44 * j) * s, -34 + 2 * j, 33 - 3 * j), 9 - j, 'k', pn(u, t, t + .2), sd + j, wa=.5)
def endnum(pg, u, t, x, y, txt, size): slam(pg, u, t, lambda p: p.text('k', x, y + size * .31, txt, Fn('serif', size, 700), 'ms'), x, y, .15, 1.25)
def base(pg, u, y, sd, x0=190, x1=890): pg.stroke([(x0, y + 3), (x1, y)], 9, 'k', pn(u, .05, .4), sd, wa=.6)

# =================================================================== 4/1  1974
def half_t(b): return mk(b, 'gold2', .5), mk(b, 'half', .8)
RUSH = [(310, 0), (770, 1), (246, 2), (834, 3), (182, 4), (898, 5)]
def person(pg, x, y, sd, lean=0., a=1.):
    pg.stroke([(x, y), (x + 34 * lean, y - 74)], 30, 'k', 1., sd, wa=.3, tin=.01, tout=.01, a=a); kdot(pg, x + 46 * lean, y - 114, 18)
def rush_in(j): return .25 + .27 * j
def sc_h_rush(pg, u, D, b, sd):
    head(pg, u, 'EVERYONE EXPECTED', 'A GOLD RUSH', sd, 372, 500, 104, 140)
    t2, th = half_t(b); by, w = 1040, 400; k = w / 76; L, R = 540 - 34 * k, 540 + 34 * k; top = by - 40 * k
    pg.stroke([(146, by + 9), (936, by + 6)], 8, 'k', 1., sd + 2, wa=.7)
    q = ease(clamp((u - t2) / max(.5, th + .15 - t2))); cut = lerp(R + 4, L + (R - L) * .53, q)
    if q > 0: ingot_out(pg, 540, by, w, sd + 3, 1., 7, 'k', dashed=True)
    clip_draw(pg, lambda p: ingot2(p, 540, by, w, 0., 'g'), (L - 8, top - 8, cut, by + 6))
    for x, j in RUSH:
        side = -1 if x < 540 else 1; t = rush_in(j); tl = t2 + .08 * (5 - j)
        if u < t: continue
        k = eout(clamp((u - t) / .55)); o = ein(clamp((u - tl - .12) / .6)); hop = 26 * abs(math.sin(math.pi * 2 * k)) * (k < 1) + 22 * abs(math.sin(math.pi * 3 * o))
        if o < 1: person(pg, x + side * (320 * (1 - k) + 420 * o) - side * 10 * math.sin(math.pi * clamp((u - tl) / .12)), by - hop, sd + 20 + 2 * j, lean=-side * .5 * (1 - k) + side * .6 * min(1, 3 * o))
    if u > th: thand(pg, u, th, 540, 1190, 'gold lost almost half', 92, sd + 9, 760)
def cue_h_rush(D, b, sd):
    t2, th = half_t(b)
    return cue_stamp0(sd) + [(rush_in(j) + .5, wood(210 + 24 * j, .12, sd + j)) for j in range(6)] + [(t2 + .15, X.whoosh(.5, 300, 3000, .07))] + [(t2, X.scratch(max(.5, th + .15 - t2), 700, 3000, .12, 0, sd)), (th, X.stamp(.8, 52)), (th + .02, X.thud(52, .6, .55))]

def sc_bars(pg, u, D, b, sd):
    tc = mk(b, "couldn't", .4)
    kick(pg, u, 'for forty years', sd, size=96)
    ingot2(pg, 540, 960, 300 * max(.01, grow(u, .08, .4, 1.3)), 0., 'g')
    pg.stroke([(236, 972), (846, 969)], 9, 'k', pn(u, .05, .35), sd + 1, wa=.6)
    for i in range(7):
        x = 276 + 88 * i + (-1) ** i * 3; t = tc - .25 + .075 * ((i * 3) % 7)
        if u > t:
            k = ein(clamp((u - t) / .2)); y1 = lerp(620, 1040, k) + ring(u, t + .2, 5, 34, 12)
            pg.stroke([(x, 580), (x + 1, y1)], 15, 'k', 1., sd + 3 + i, wa=.4)
    pg.stroke([(238, 582), (844, 579)], 17, 'k', pn(u, .2, .5), sd + 12, wa=.4)
    note(pg, 540, 1150, '1933 to 1974', 92, sd + 13, a=pn(u, tc + .5, tc + .8), kind='serif', wght=700)
def cue_bars(D, b, sd):
    tc = mk(b, "couldn't", .4)
    return [(.08, X.pop(480, .12)), (.2, X.scratch(.3, 1500, 5000, .05, 0, sd))] + [(tc - .05 + .075 * ((i * 3) % 7), clank(520 + 40 * i, .1, sd + i)) for i in range(7)] + [(tc + .5, X.tap(1200, .06, sd))]

def sc_cal(pg, u, D, b, sd):
    td = mk(b, 'december', .3); ty = mk(b, 'nineteen', .6)
    kick(pg, u, 'legal again', sd, size=96)
    x0, x1, y0, y1 = 318, 762, 540, 1060
    def body(p, big, sm, g):
        poly(p, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 'k', 0); poly(p, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 'g', 0)
        p.stroke(box_loop((x0, y0, x1, y1), sd + 2, 3), 11, 'k', 1., sd + 2, wa=.6, tin=.01, tout=.01)
        p.stroke([(x0 + 4, y0 + 130), (x1 - 4, y0 + 128)], 8, 'k', 1., sd + 3, wa=.4)
        p.text('k', 540, y0 + 96, sm, Fn('serif', 84, 700), 'ms')
        if g: slab_word(p, 540, y0 + 320, big, 230, 1, 1, sd + 4, -4, pad=30)
        else: p.text('k', 540, y0 + 390, big, Fn('serif', 230, 700), 'ms')
    a = pn(u, .05, .2)
    q = ein(clamp((u - td - .1) / .45))
    tp = Page(pg.bs); body(tp, '31', 'DEC', True)
    if a > 0: xform(pg, lambda p: body(p, '31', 'DEC', True) if u > td + .1 else body(p, '30', 'DEC', False), 540, 800, a=a)
    if 0 < q < 1:
        def old(p):
            p.stroke(box_loop((x0, y0, x1, y1), sd + 6, 3), 9, 'k', 1., sd + 6, wa=.6, tin=.01, tout=.01)
            p.text('k', 540, y0 + 390, '30', Fn('serif', 230, 700), 'ms')
        xform(pg, old, x1, y1, rot=.55 * q, dx=330 * q, dy=560 * q, a=1 - q)
    for x in (420, 660): pg.stroke([(x, 506), (x + 1, 572)], 16, 'k', pn(u, .1, .25), sd + 7, wa=.2)
    endnum(pg, u, ty, 540, 1180, '1974', 150)
def cue_cal(D, b, sd):
    td = mk(b, 'december', .3); ty = mk(b, 'nineteen', .6)
    return [(.05, page(.1, sd)), (td + .08, tear(.4, .16, sd)), (td + .3, X.stamp(.6, 62)), (ty, X.stamp(.8, 54)), (ty, X.thud(60, .5, .5))]

def sc_peak(pg, u, D, b, sd):
    tr = mk(b, 'record', .45); th = mk(b, 'hundred', .65)
    kick(pg, u, 'the day before', sd, size=92)
    base(pg, u, 1170, sd + 1)
    t0 = .3; t1 = max(t0 + .7, tr + .1)
    gline(pg, [(224, 1120), (350, 1066), (450, 1086), (560, 960), (650, 890), (760, 740)], pn(u, t0, t1, ease), 'k', 43, 13)
    if u > t1: kdot(pg, 760, 740, 19 * grow(u, t1, .25, 2.2)); pg.circle(760, 740, 40, 40, pn(u, t1 + .05, t1 + .4), 7, 'k', sd + 2)
    note(pg, 760, 1226, 'Dec 30, 1974', 58, sd + 3, a=pn(u, .5, .75))
    slam(pg, u, th, lambda p: slab_word(p, 400, 680, '$195', 170, 1, 1, sd + 4, -5, pad=34), 400, 680, .17, 1.25)
def cue_peak(D, b, sd):
    tr = mk(b, 'record', .45); th = mk(b, 'hundred', .65); t1 = max(1., tr + .1)
    return [(.05, X.tap(1300, .07, sd)), (.3, X.scratch(t1 - .3, 1700, 6400, .09, 0, sd)), (t1, X.pop(900, .2)), (th, X.hlswipe(.16, .1, sd)), (th + .02, X.stamp(.85, 58)), (th + .02, X.thud(62, .5, .5)), (th + .15, X.chime(1318, 1., .08))]

def sc_queue(pg, u, D, b, sd):
    tc = mk(b, 'crowd', .3); tn = mk(b, 'never', .5)
    kick(pg, u, 'the line for gold', sd, size=92)
    pg.stroke([(176, 1122), (906, 1119)], 10, 'k', pn(u, .05, .4), sd + 1, wa=.7)
    pg.stroke([(664, 1116), (664, 880), (900, 878), (900, 1116)], 11, 'k', pn(u, .05, .4), sd + 2, wa=.6, tin=.01, tout=.01)
    ingot2(pg, 782, 872, 190 * max(.01, grow(u, .2, .35, 1.5)), 0., 'g')
    note(pg, 782, 1000, 'open', 74, sd + 3, a=pn(u, .35, .6), kind='serif', wght=700)
    xs = (206, 346, 486, 620)
    for i, x in enumerate(xs):
        t = .15 + .13 * (3 - i); k = grow(u, t, .3, 1.5)
        if k <= 0: continue
        pg.stroke([(x, 1116), (x, 1116 - 190 * k)], 12, 'k', 1., sd + 5 + i, wa=.3); kdot(pg, x, 1116 - 196 * k, 15); pg.stroke([(x - 32, 1117), (x + 32, 1116)], 12, 'k', 1., sd + 10 + i, wa=.2)
        if i: pg.stroke(bezier((xs[i - 1], 944), ((xs[i - 1] + x) / 2, 1026 + ring(u, tn, 12, 12, 4)), (x, 944), 20), 8, 'k', pn(u, .6, .9), sd + 15 + i, wa=.4)
    thand(pg, u, tn + .12, 400, 748, 'nobody', 124, sd + 30, 420, rot=-4)
def cue_queue(D, b, sd):
    tn = mk(b, 'never', .5)
    return [(.2, X.pop(560, .12))] + [(.27 + .13 * i, clank(820 + 70 * i, .07, sd + i)) for i in range(4)] + [(tn, gust(1.2, .12, sd)), (tn + .12, X.stamp(.6, 60))]

def sc_slide76(pg, u, D, b, sd):
    ta = mk(b, 'august', .1); tg = mk(b, 'just', .6); th = mk(b, 'hundred', .85)
    kick(pg, u, 'twenty months later', sd, size=92)
    kdot(pg, 236, 610, 17, pn(u, .15, .3)); note(pg, 392, 572, '$195', 90, sd + 1, a=pn(u, .25, .5), kind='serif', wght=700)
    base(pg, u, 1190, sd + 2)
    t1 = tg + .1
    gline(pg, [(236, 610), (340, 700), (430, 676), (540, 800), (640, 880), (720, 966), (800, 1066)], pn(u, .35, t1, ease), 'k', 91, 13)
    if u > t1: kdot(pg, 800, 1066, 19); specks(pg, u, t1, 800, 1066, sd + 3, n=5, spread=54); pg.circle(800, 1066, 40, 40, pn(u, t1 + .05, t1 + .4), 7, 'k', sd + 4)
    note(pg, 774, 1244, 'Aug 1976', 58, sd + 5, a=pn(u, ta + .2, ta + .5))
    slam(pg, u, th, lambda p: slab_word(p, 392, 1040, 'just over $100', fit('just over $100', 'serif', 700, 400, 120), 1, 1, sd + 6, -4, pad=26), 392, 1040, .17, 1.25)
def cue_slide76(D, b, sd):
    tg = mk(b, 'just', .6); th = mk(b, 'hundred', .85); t1 = tg + .1
    return [(.15, X.tap(1200, .07, sd)), (.35, X.scratch(t1 - .35, 800, 3200, .11, 0, sd)), (t1, X.thud(48, .7, .6)), (th, X.hlswipe(.16, .1, sd)), (th + .02, X.stamp(.75, 60))]

def sc_tag(pg, u, D, b, sd):
    tb = mk(b, 'buyer', .3); ta = mk(b, 'already', .75); tp = mk(b, 'price', .9)
    kick(pg, u, 'everyone knows?', sd, size=92)
    sw = .10 * math.cos(2 * math.pi * .8 * u) * math.exp(-u * 1.1)
    def tg(p):
        pts = [(540, 520), (806, 680), (804, 1180), (276, 1182), (274, 680)]
        p.stroke(pts + [pts[0]], 12, 'k', 1., sd + 1, wa=.6, tin=.01, tout=.01)
        p.circle(540, 606, 24, 24, 1., 8, 'k', sd + 2, turns=1.02)
        p.hand('k', 540, 752, 'the price', 'serif-i', 84, 600, rot=-1, seed=sd + 3, jit=.7)
        p.dashed([(330, 1060), (750, 1058)], 7, 'k', 1., sd + 4, dash=(18, 14))
        if u > ta: slam(p, u, ta, lambda q: slab_word(q, 540, 918, 'ALREADY IN?', fit('ALREADY IN?', 'serif', 700, 420, 120), 1, 1, sd + 5, -4, pad=26), 540, 918, .17, 1.25)
        p.hand('k', 540, 1118, 'that big buyer', 'serif-i', 66, 600, rot=-.6, seed=sd + 6, jit=.6, a=pn(u, tb, tb + .3))
    xform(pg, tg, 540, 500, rot=sw, a=pn(u, .05, .2))
def cue_tag(D, b, sd):
    tb = mk(b, 'buyer', .3); ta = mk(b, 'already', .75)
    return [(.05, page(.12, sd)), (.2, creak(.5, 200, .05, sd)), (tb, X.tap(1200, .06, sd)), (ta, X.hlswipe(.16, .1, sd)), (ta + .02, X.stamp(.85, 56)), (ta + .02, X.thud(60, .5, .5)), (ta + .6, X.chime(988, 1.2, .09))]

# =================================================================== 5/1  seventeen hikes
ST = [(176 + 40.5 * i, 1216 - 24 * i) for i in range(18)]
def sc_h_17(pg, u, D, b, sd):
    head(pg, u, 'THE FED HIKED', '17 TIMES', sd, 366, 502, 118, 168)
    tg = mk(b, 'gold', .55); tf = mk(b, 'fifty', .8)
    t0, t1 = .3, max(1.3, tg - .1)
    def tk(i): return t0 + (t1 - t0) * (i / 17) ** .85
    pts = [ST[0]]
    for i in range(17):
        if u < tk(i): break
        k = eout(clamp((u - tk(i)) / .12)); x, y = ST[i]; pts += [(x, y - 24 * k), (x + 40.5, y - 24 * k)]
    if len(pts) > 1: pg.stroke(pts, 11, 'k', 1., sd + 2, wa=.4, tin=.01, tout=.01)
    n = clamp((u - t0) / (t1 - t0)) ** (1 / .85) * 17; i = min(16, int(n)); f = clamp(n - i)
    if u < t0: x, y = 196, 1216
    else: x = ST[i][0] + 20 + (40.5 * ease(f) if i < 16 else 0); y = ST[i][1] - 24 - (24 * ease(f) if i < 16 else 0) - 26 * math.sin(math.pi * f) * (i < 16)
    if i >= 16: y = ST[17][1]; x = ST[16][0] + 20
    ingot2(pg, x, y - 6, 118, ring(u, t1, .08, 14, 5) - .12 * math.sin(math.pi * f) * (i < 16), 'g')
    if u < tg: slam(pg, u, -1., lambda p: p.text('k', 372, 920, str(min(17, i + 1)), Fn('serif', 250, 700), 'ms'), 372, 860, .1, 1.)
    thand(pg, u, tg + .05, 372, 742, 'gold rose', 92, sd + 5, 420)
    endnum(pg, u, tf - .1, 356, 862, 'almost 50%', 82)
def cue_h_17(D, b, sd):
    tg = mk(b, 'gold', .55); tf = mk(b, 'fifty', .8); t0, t1 = .3, max(1.3, tg - .1)
    return cue_stamp0(sd) + [(t0 + (t1 - t0) * (i / 17) ** .85, wood(170 + 22 * i, .12, sd + i)) for i in range(17)] + [(t1, ting(2600, .1)), (tg + .05, X.stamp(.6, 60)), (tf - .1, X.stamp(.85, 56)), (tf - .1, X.thud(58, .5, .5))]

def sc_from_to(pg, u, D, b, sd):
    t4 = mk(b, 'four', .4); t6 = mk(b, 'six', .9)
    kick(pg, u, "the Fed's rate", sd, size=92)
    by = 1130; base(pg, u, by, sd + 1)
    for x, h, t, lab, yr, g in ((350, 84, t4 - .3, '1%', 'June 2004', 0), (720, 441, t6 - .55, '5.25%', 'June 2006', 1)):
        hh = h * grow(u, t, .55, .9)
        if hh > 6:
            pts = [(x - 95, by), (x - 94, by - hh), (x + 95, by - hh + 2), (x + 94, by)]
            if g: poly(pg, pts, 'g')
            else: hatch(pg, x - 88, by - hh + 6, x + 88, by - 6, sd + 2, p=pn(u, t + .2, t + .5), gap=30)
            pg.stroke(pts, 9, 'k', 1., sd + 3 + g, wa=.5, tin=.01, tout=.01)
        endnum(pg, u, t + .4, x, by - h - 62, lab, 112)
        note(pg, x, 1204, yr, 64, sd + 6 + g, a=pn(u, t, t + .3))
def cue_from_to(D, b, sd):
    t4 = mk(b, 'four', .4); t6 = mk(b, 'six', .9)
    return [(.05, X.tap(1300, .07, sd)), (t4 - .3, X.scratch(.3, 1600, 5600, .06, 0, sd)), (t4 + .1, X.stamp(.55, 64)), (t6 - .55, pour(.55, .1, sd)), (t6 - .15, X.stamp(.8, 56)), (t6 - .15, X.thud(64, .5, .45))]

def sc_nointerest(pg, u, D, b, sd):
    th = mk(b, 'hurt', .35); tp = mk(b, 'pays', .7); tn = mk(b, 'no', .8)
    kick(pg, u, 'the usual story', sd, size=92)
    pg.stroke([(540, 560), (538, 1190)], 7, 'k', pn(u, .05, .4), sd + 1, wa=.8)
    note(pg, 342, 590, 'savings', 76, sd + 2, a=pn(u, .1, .35), kind='serif', wght=700); note(pg, 738, 590, 'gold', 76, sd + 3, a=pn(u, .2, .45), kind='serif', wght=700)
    for j in range(4):
        t = .4 + max(.28, (tp - .4) / 4.4) * j; y = 1090 - 106 * j
        if u > t: note_bill(pg, 342 + (-1) ** j * 8, y - 60 * (1 - eout(clamp((u - t) / .25))), 196, sd + 10 + 3 * j, .03 * (-1) ** j + ring(u, t + .2, .04, 16, 6), a=pn(u, t, t + .1))
    ingot2(pg, 738, 1150, 250 * max(.01, grow(u, .25, .4, 1.4)), ring(u, tn, .05, 15, 5), 'g')
    note(pg, 342, 1222, 'pays interest', 56, sd + 30, a=pn(u, th, th + .3), width=330)
    slam(pg, u, tn, lambda p: p.text('k', 738, 870, '0%', Fn('serif', 170, 700), 'ms'), 738, 815, .16, 1.3)
def cue_nointerest(D, b, sd):
    tp = mk(b, 'pays', .7); tn = mk(b, 'no', .8)
    return [(.05, X.scratch(.3, 1600, 5600, .05, 0, sd)), (.25, X.pop(480, .1))] + [(.4 + max(.28, (tp - .4) / 4.4) * j, page(.12, sd + j, 600 + 150 * j, 3600)) for j in range(4)] + [(tn, X.stamp(.8, 54)), (tn, X.thud(56, .5, .5))]

def small_t(ts, i): return .3 + i * max(.5, ts) / 5
def sc_signal(pg, u, D, b, sd):
    ts = mk(b, 'small', .25); tg = mk(b, 'signaled', .7)
    kick(pg, u, 'small steps, no surprise', sd, size=84)
    x0, y0 = 196, 800; pts = [(x0, y0)]
    for i in range(5):
        t = small_t(ts, i)
        if u < t: break
        k = eout(clamp((u - t) / .14)); pts += [(x0 + 140 * i, y0 - 46 * (i + k)), (x0 + 140 * (i + 1), y0 - 46 * (i + k))]
    if len(pts) > 1: pg.stroke(pts, 12, 'k', 1., sd + 1, wa=.4, tin=.01, tout=.01)
    note(pg, 730, 772, '+0.25% each', 70, sd + 2, a=pn(u, ts + .3, ts + .6), kind='serif', wght=700, width=390)
    a = pn(u, tg - .35, tg - .2)
    if a > 0: megaphone(pg, 460, 980, sd + 5, 1., rot=-.05 + ring(u, tg, .06, 18, 5), a=a)
    waves(pg, u, tg, 556, 972, sd + 9)
    slam(pg, u, tg + .25, lambda p: slab_word(p, 540, 1200, "here's the next one", fit("here's the next one", 'serif', 700, 600, 104), 1, 1, sd + 12, -4, pad=28), 540, 1200, .17, 1.2)
def cue_signal(D, b, sd):
    ts = mk(b, 'small', .25); tg = mk(b, 'signaled', .7)
    return [(small_t(ts, i), wood(200 + 40 * i, .15, sd + i)) for i in range(5)] + [(tg - .3, X.tap(900, .07, sd)), (tg, clank(980, .1, sd)), (tg + .05, X.hlswipe(.3, .09, sd)), (tg + .25, X.stamp(.7, 62))]

def sc_surprise(pg, u, D, b, sd):
    ta = mk(b, 'ask2', .55); tm = mk(b, 'more', .75); te = mk(b, 'expected', .92)
    kick(pg, u, 'next time the Fed hikes', sd, size=84)
    by = 1176; base(pg, u, by, sd + 1)
    lv = 812
    h1 = (by - lv) * grow(u, .25, .7, .7); ex = 170 * back(clamp((u - tm + .1) / .5), .08, .2) if u > tm - .1 else 0.
    if h1 > 6:
        pts = [(430, by), (431, by - h1), (651, by - h1 + 2), (650, by)]
        pg.stroke(pts, 11, 'k', 1., sd + 2, wa=.5, tin=.01, tout=.01); hatch(pg, 440, by - h1 + 10, 642, by - 8, sd + 3, p=pn(u, .6, 1.2), gap=34)
    pg.dashed([(206, lv), (884, lv - 3)], 8, 'k', pn(u, ta - .1, ta + .4), sd + 4, dash=(22, 16))
    if u > ta: note(pg, 306, lv + 52, 'expected', 64, sd + 5, a=pn(u, ta + .2, ta + .5), width=220)
    if ex > 4:
        pts = [(431, lv - 6), (432, lv - ex), (651, lv - ex + 2), (651, lv - 6)]
        poly(pg, pts, 'g'); pg.stroke(pts + [pts[0]], 9, 'k', 1., sd + 6, wa=.4, tin=.01, tout=.01)
    endnum(pg, u, te, 540, 552, 'the surprise', 104)
def cue_surprise(D, b, sd):
    ta = mk(b, 'ask2', .55); tm = mk(b, 'more', .75); te = mk(b, 'expected', .92)
    return [(.25, X.scratch(.6, 1400, 5000, .07, 0, sd)), (ta - .1, X.scratch(.45, 1900, 6500, .06, 16., sd)), (tm - .1, pour(.45, .11, sd)), (tm + .3, X.pop(880, .18)), (te, X.stamp(.85, 56)), (te, X.thud(60, .5, .5)), (te + .3, X.chime(1175, 1.2, .09))]

# =================================================================== 6/1  Britain 1999
PILE = [(330, 1196), (540, 1198), (750, 1195), (434, 1076), (646, 1078), (540, 957)]
def sc_h_pile(pg, u, D, b, sd):
    tline(pg, u, 0., 540, 360, 'BRITAIN SOLD', fit('BRITAIN SOLD', 'serif', 700, 740, 124), sd)
    tline(pg, u, .14, 540, 494, 'HALF ITS GOLD', fit('HALF ITS GOLD', 'serif', 700, 770, 130), sd + 1)
    te = mk(b, 'told', .65)
    pg.stroke([(188, 1206), (896, 1203)], 9, 'k', 1., sd + 2, wa=.7)
    for i, (x, y) in enumerate(PILE):
        j = {5: 0, 4: 1, 2: 2}.get(i)
        if j is None: ingot2(pg, x, y, 212, 0., 'g'); continue
        t = .55 + .34 * j; q = (u - t) / .55
        if q <= 0: ingot2(pg, x, y, 212, 0., 'g'); continue
        ingot_out(pg, x, y, 200, sd + 5 + i, pn(u, t + .1, t + .4), 6, 'k', dashed=True)
        if q < 1: 
            k = ein(clamp(q)); xx = x - 14 * math.sin(math.pi * clamp(q / .3)) + 620 * k
            ingot2(pg, xx, y - 60 * math.sin(math.pi * clamp(q)), 212, .12 * k, 'g')
    thand(pg, u, te, 540, 650, 'and told everyone first', 92, sd + 20, 760)
def cue_h_pile(D, b, sd):
    te = mk(b, 'told', .65); o = cue_stamp0(sd)
    for j in range(3): o += [(.57 + .34 * j, clank(640 + 90 * j, .14, sd + j)), (.66 + .34 * j, X.whoosh(.4, 400, 4200, .1))]
    return o + [(te, X.stamp(.75, 56)), (te, X.thud(64, .4, .4))]

def sc_announce(pg, u, D, b, sd):
    ta = mk(b, 'announced', .35); tm = mk(b, 'may', .55)
    kick(pg, u, 'the announcement', sd, size=92)
    a = pn(u, .05, .2)
    megaphone(pg, 400, 740, sd + 1, 1.55, rot=-.04 + ring(u, ta, .07, 17, 5), a=a)
    waves(pg, u, ta, 552, 740, sd + 5, 1.5)
    slam(pg, u, tm, lambda p: slab_word(p, 540, 1046, 'MAY 7, 1999', fit('MAY 7, 1999', 'serif', 700, 620, 130), 1, 1, sd + 9, -4, pad=36), 540, 1046, .17, 1.2)
    note(pg, 540, 1204, 'gold: $282 an ounce', 76, sd + 10, a=pn(u, tm + .5, tm + .8), kind='serif', wght=700)
def cue_announce(D, b, sd):
    ta = mk(b, 'announced', .35); tm = mk(b, 'may', .55)
    return [(.05, X.tap(900, .08, sd)), (ta, clank(760, .16, sd)), (ta + .02, X.hlswipe(.4, .1, sd)), (tm, X.stamp(.9, 56)), (tm, X.thud(58, .5, .5)), (tm + .5, X.scratch(.3, 1900, 6500, .05, 0, sd))]

def sc_presale(pg, u, D, b, sd):
    ta = mk(b, 'auction', .25); td = mk(b, 'dropped', .7); tt = mk(b, 'ten', .85)
    kick(pg, u, 'before the first sale', sd, size=88)
    base(pg, u, 1160, sd + 1)
    kdot(pg, 250, 640, 17, pn(u, .15, .3)); note(pg, 262, 1220, 'May 7', 62, sd + 2, a=pn(u, .2, .45))
    pg.dashed([(768, 560), (770, 1150)], 7, 'k', pn(u, ta - .1, ta + .3), sd + 3, dash=(20, 15)); note(pg, 768, 1220, 'July 6', 62, sd + 4, a=pn(u, ta, ta + .3))
    note(pg, 768, 520, 'first auction', 62, sd + 5, a=pn(u, ta, ta + .3), width=320)
    t1 = td + .15
    gline(pg, [(250, 640), (340, 742), (440, 730), (560, 860), (660, 880), (768, 1000)], pn(u, .4, t1, ease), 'k', 37, 13)
    if u > t1: kdot(pg, 768, 1000, 19); specks(pg, u, t1, 768, 1000, sd + 6, n=4, spread=50)
    slam(pg, u, tt, lambda p: slab_word(p, 396, 1012, 'about −10%', fit('about −10%', 'serif', 700, 370, 120), 1, 1, sd + 7, -4, pad=28), 396, 1012, .17, 1.28)
def cue_presale(D, b, sd):
    ta = mk(b, 'auction', .25); td = mk(b, 'dropped', .7); tt = mk(b, 'ten', .85)
    return [(.15, X.tap(1200, .07, sd)), (ta, wood(260, .2, sd)), (ta + .18, wood(240, .14, sd + 1)), (.4, X.scratch(td - .25, 800, 3300, .1, 0, sd)), (td + .15, X.thud(50, .6, .55)), (tt, X.hlswipe(.16, .1, sd)), (tt + .02, X.stamp(.8, 58))]

def sc_cap400(pg, u, D, b, sd):
    ta = mk(b, 'agreed', .55); tl = mk(b, 'limit', .75)
    kick(pg, u, 'September 1999', sd, size=92)
    pg.stroke([(188, 1186), (892, 1183)], 9, 'k', pn(u, .05, .4), sd + 1, wa=.7)
    r = random.Random(sd)
    for i in range(4):
        t = .25 + max(.2, (ta - .3) / 4) * i
        drop_ingot(pg, u, t, 540 + r.uniform(-14, 14), 1180 - 98 * i, 178, sd + 2 + i, fall=170, ink='k', fade=.06, outline=0)
    if u > tl - .1:
        y = lerp(560, 734, ein(clamp((u - tl + .1) / .24))) + ring(u, tl + .14, 8, 26, 8)
        pg.hl(216, 866, y, 62, 1., seed=sd + 8, tilt=-2); pg.stroke([(216, y + 34), (866, y + 31)], 9, 'k', 1., sd + 9, wa=.4)
        pg.text('k', 540, y + 17, 'THE LIMIT', Fn('serif', 54, 700), 'ms')
    note(pg, 540, 590, '400 tonnes a year', 84, sd + 12, a=pn(u, tl + .35, tl + .65), kind='serif', wght=700)
def cue_cap400(D, b, sd):
    ta = mk(b, 'agreed', .55); tl = mk(b, 'limit', .75)
    return [(.65 + max(.2, (ta - .3) / 4) * i, clank(560 + 60 * i, .14, sd + i)) for i in range(4)] + [(tl + .14, X.thud(54, .7, .6)), (tl + .14, wood(130, .22, sd)), (tl + .35, X.tap(1300, .06, sd))]

def sc_jump99(pg, u, D, b, sd):
    tj = mk(b, 'jumped', .6); tq = mk(b, 'quarter', .88)
    kick(pg, u, 'two weeks', sd, size=92)
    base(pg, u, 1170, sd + 1)
    kdot(pg, 250, 1066, 17, pn(u, .1, .25)); note(pg, 306, 990, 'about $260', 64, sd + 2, a=pn(u, .2, .45), width=300)
    t0 = max(.5, tj - .3); t1 = tq - .05
    gline(pg, [(250, 1066), (400, 1076), (500, 1050), (590, 900), (680, 850), (790, 664)], pn(u, t0, max(t0 + .5, t1), ease), 'k', 29, 14)
    if u > t1: kdot(pg, 790, 664, 20 * grow(u, t1, .25, 2.2)); pg.circle(790, 664, 42, 42, pn(u, t1 + .05, t1 + .4), 7, 'k', sd + 3)
    note(pg, 790, 556, '$325', 88, sd + 4, a=pn(u, t1, t1 + .2), kind='serif', wght=700)
    slam(pg, u, tq, lambda p: slab_word(p, 388, 760, '+25%', 168, 1, 1, sd + 5, -5, pad=32), 388, 760, .17, 1.28)
def cue_jump99(D, b, sd):
    tj = mk(b, 'jumped', .6); tq = mk(b, 'quarter', .88); t0 = max(.5, tj - .3)
    return [(.1, X.tap(1200, .07, sd)), (t0, X.scratch(max(.5, tq - .05 - t0), 1900, 7000, .11, 0, sd)), (tq - .05, X.pop(940, .2)), (tq, X.stamp(.85, 58)), (tq, X.thud(60, .5, .5)), (tq + .1, X.chime(1318, 1.1, .1))]

def sc_unsold(pg, u, D, b, sd):
    ta = mk(b, 'announcement', .35); tm = mk(b, 'move', .55); ts = mk(b, 'single', .8)
    kick(pg, u, 'watch the words first', sd, size=88)
    a = pn(u, .1, .25); megaphone(pg, 290, 660, sd + 1, .95, rot=ring(u, ta, .07, 17, 5), a=a); waves(pg, u, ta, 376, 652, sd + 5, .85)
    gline(pg, [(560, 560), (640, 604), (700, 590), (780, 690), (880, 790)], pn(u, tm - .1, tm + .5, ease), 'k', 23, 12)
    if u > tm + .45:
        for s in (-1, 1): pg.stroke([(880, 790), (880 + (-46 if s < 0 else -6), 790 + (-14 if s < 0 else -50))], 12, 'k', pn(u, tm + .45, tm + .55), sd + 8 + s, wa=.2)
    note(pg, 640, 742, 'price', 66, sd + 11, a=pn(u, tm + .2, tm + .5))
    pg.stroke([(210, 1204), (872, 1201)], 10, 'k', pn(u, .05, .35), sd + 12, wa=.6)
    ingot2(pg, 470, 1196, 330 * max(.01, grow(u, .3, .4, 1.3)), 0., 'g')
    if u > ts - .05:
        sw = .5 * math.cos(2 * math.pi * 1.2 * (u - ts + .05)) * math.exp(-(u - ts + .05) * 2.)
        def tg(p):
            p.stroke([(594, 1080), (664, 1040)], 5, 'k', 1., sd + 13, wa=.4)
            pts = [(640, 1076), (668, 1036), (888, 1038), (886, 1122), (668, 1120)]
            p.stroke(pts + [pts[0]], 9, 'k', 1., sd + 14, wa=.5, tin=.01, tout=.01); p.hand('k', 776, 1079, 'unsold', 'serif', 60, 700, rot=-1, seed=sd + 15, jit=.4)
        xform(pg, tg, 594, 1080, rot=sw * .4, a=pn(u, ts - .05, ts + .07))
def cue_unsold(D, b, sd):
    ta = mk(b, 'announcement', .35); tm = mk(b, 'move', .55); ts = mk(b, 'single', .8)
    return [(.1, X.tap(900, .08, sd)), (.3, clank(520, .1, sd)), (ta, clank(820, .14, sd)), (ta + .02, X.hlswipe(.35, .08, sd)), (tm - .1, X.scratch(.6, 900, 3600, .1, 0, sd)), (tm + .5, X.thud(56, .5, .45)), (ts, X.tick(2200, .08)), (ts + .5, X.chime(880, 1.2, .09))]

# =================================================================== 7/1  gold vs miners
GR = 2.
def sc_h_race(pg, u, D, b, sd):
    tm = mk(b, 'miners', .6); t7 = mk(b, 'seventy-six', .8)
    tline(pg, u, 0., 540, 356, 'GOLD ROSE 183%', fit('GOLD ROSE 183%', 'serif', 700, 770, 118), sd)
    thand(pg, u, max(.9, tm - .1), 540, 480, 'the miners rose 76%', 92, sd + 1, 760)
    by = 1180; pg.stroke([(190, by + 4), (890, by)], 10, 'k', 1., sd + 2, wa=.7)
    h = lerp(150, 560, over(clamp((u - .12) / GR), .5)) if u > .12 else 150 - 10 * math.sin(math.pi * clamp(u / .12))
    pts = [(266, by), (267, by - h), (467, by - h + 2), (466, by)]; poly(pg, pts, 'g'); pg.stroke(pts, 9, 'k', 1., sd + 3, wa=.5, tin=.01, tout=.01)
    pg.text('k', 366, by - h + 84, '+%d%%' % min(183, round(183 * clamp((h - 150) / 410))), Fn('serif', 56, 700), 'ms')
    h2 = 90 if u < tm - .1 else lerp(90, 233, over(clamp((u - tm + .1) / .7), 1.2))
    pts = [(614, by), (615, by - h2), (815, by - h2 + 2), (814, by)]; pg.stroke(pts, 10, 'k', 1., sd + 4, wa=.5, tin=.01, tout=.01); hatch(pg, 624, by - h2 + 10, 806, by - 8, sd + 5, p=1., gap=32)
    note(pg, 366, 1246, 'gold', 72, sd + 6, kind='serif', wght=700); note(pg, 714, 1246, 'miners', 72, sd + 7, kind='serif', wght=700)
    pk(pg, 714, by - h2 - 14, sd + 8, ring(u, tm + .55, .1, 16, 5))
def pk(pg, x, y, sd, rot=0.):
    def d(p):
        p.stroke([(x - 56, y), (x + 34, y - 100)], 14, 'k', 1., sd, wa=.3); p.stroke(bezier((x - 26, y - 128), (x + 46, y - 128), (x + 78, y - 48), 16), 15, 'k', 1., sd + 1, wa=.3, tin=.3, tout=.3)
    xform(pg, d, x, y, rot=rot)
def cue_h_race(D, b, sd):
    tm = mk(b, 'miners', .6)
    return cue_stamp0(sd, None) + [(.12, pour(1.9, .12, sd)), (1.95, X.chime(1318, 1., .09)), (max(.9, tm - .1), X.stamp(.7, 60)), (tm - .1, X.scratch(.5, 900, 3600, .08, 0, sd)), (tm + .5, clank(700, .14, sd)), (tm + .5, X.thud(66, .4, .4))]

def sc_funds(pg, u, D, b, sd):
    tt = mk(b, 'two', .2); tf = mk(b, 'five', .5); ta = mk(b, 'august', .8)
    kick(pg, u, 'how they were measured', sd, size=86)
    for j, (x, nm, tk) in enumerate(((342, 'gold fund', 'GLD'), (738, 'miners fund', 'GDX'))):
        t = tt - .1 + .22 * j; k = eout(clamp((u - t) / .3))
        if u < t: continue
        def cert(p, x=x, nm=nm, tk=tk, j=j):
            p.stroke(box_loop((x - 180, 540, x + 180, 850), sd + 2 + j, 3), 10, 'k', 1., sd + 2 + j, wa=.6, tin=.01, tout=.01)
            if j == 0: p.hl(x - 120, x + 120, 660, 110, 1., seed=sd + 4, tilt=-3)
            p.text('k', x, 696, tk, Fn('serif', 108, 700), 'ms'); p.hand('k', x, 792, nm, 'serif-i', 50, 600, rot=-1, seed=sd + 6 + j, jit=.7)
        xform(pg, cert, x, 850, dy=-90 * (1 - k), rot=ring(u, t + .28, .05 * (-1) ** j, 14, 6), a=pn(u, t, t + .1))
    y = 1060; pg.stroke([(220, y + 2), (862, y)], 10, 'k', pn(u, tf - .2, tf + .5, ease), sd + 8, wa=.6)
    for i in range(6): t = tf - .1 + .1 * i; x = 232 + 124 * i; pg.stroke([(x, y - 20), (x + 1, y + 22)], 9, 'k', pn(u, t, t + .1), sd + 9 + i, wa=.2)
    note(pg, 240, 1142, '2006', 66, sd + 20, a=pn(u, tf, tf + .3), kind='serif', wght=700); note(pg, 800, 1142, 'Aug 2011', 66, sd + 21, a=pn(u, ta, ta + .3), kind='serif', wght=700)
def cue_funds(D, b, sd):
    tt = mk(b, 'two', .2); tf = mk(b, 'five', .5)
    return [(tt - .1, page(.13, sd)), (tt + .18, wood(200, .14, sd)), (tt + .12, page(.12, sd + 1)), (tt + .4, wood(170, .14, sd + 1))] + [(tf - .1 + .1 * i, X.tick(1700 + 110 * i, .07)) for i in range(6)]

def sc_updown(pg, u, D, b, sd):
    tl = mk(b, 'less', .05); tm = mk(b, 'more', .5)
    kick(pg, u, 'miners against gold', sd, size=88)
    y = 850; pg.stroke([(186, y + 2), (896, y - 1)], 8, 'k', pn(u, .05, .35), sd + 1, wa=.6)
    def arr(x, h, t, ink, w, sdd):
        k = back(clamp((u - t) / .5), .06, .2) if u > t else 0.
        if k <= 0.02: return
        L = h * k; sg = 1 if h > 0 else -1; y0 = y - 16 * sg; y1 = y0 - L
        pg.stroke([(x, y0), (x + 2, y1 + 12 * sg)], w, ink, 1., sdd, wa=.5, tin=.01, tout=.01)
        for s in (-1, 1): pg.stroke([(x + 2, y1), (x + 2 + s * 44, y1 + 46 * sg)], w * .8, ink, 1., sdd + 2 + s, wa=.3, tin=.01, tout=.05)
    arr(306, 290, .15, 'g', 30, sd + 3); arr(426, 126, tl + .05, 'k', 24, sd + 8)
    arr(654, -140, tm - .25, 'g', 30, sd + 13); arr(774, -300, tm + .05, 'k', 24, sd + 18)
    note(pg, 366, 920, 'less up', 76, sd + 25, a=pn(u, tl + .3, tl + .55), kind='serif', wght=700); note(pg, 714, 780, 'more down', 76, sd + 26, a=pn(u, tm + .3, tm + .55), kind='serif', wght=700, width=340)
    a = pn(u, .3, .55)
    pg.stroke([(206, 1214), (262, 1211)], 24, 'g', 1., sd + 27, wa=.4, a=a); pg.hand('k', 284, 1212, 'gold', 'serif-i', 62, 600, rot=-.6, seed=sd + 28, anchor='lm', jit=.7, a=a)
    pg.stroke([(206, 1142), (262, 1139)], 20, 'k', 1., sd + 29, wa=.4, a=a); pg.hand('k', 284, 1140, 'miners', 'serif-i', 62, 600, rot=-.6, seed=sd + 30, anchor='lm', jit=.7, a=a)
def cue_updown(D, b, sd):
    tl = mk(b, 'less', .05); tm = mk(b, 'more', .5)
    return [(.15, X.scratch(.4, 1900, 6800, .09, 0, sd)), (tl + .15, X.scratch(.35, 1200, 4400, .08, 0, sd + 1)), (tl + .5, X.pop(600, .14)), (tm - .2, X.scratch(.35, 900, 3400, .08, 0, sd + 2)), (tm + .1, X.scratch(.45, 600, 2600, .12, 0, sd + 3)), (tm + .5, X.thud(46, .7, .6))]

def sc_weights2(pg, u, D, b, sd):
    ts = (mk(b, 'costs', .7), mk(b, 'debt', .9)); tb = mk(b, 'business', .4)
    kick(pg, u, 'a miner is a business', sd, y=392, size=88)
    off = sum((60 * eout(clamp((u - t) / .14)) + ring(u, t + .1, 22, 17, 5)) if u > t else 0. for t in ts)
    pg.stroke([(420, 486), (662, 483)], 15, 'k', pn(u, .05, .25), sd + 1, wa=.4)
    hook = 600 + off; n = 9; zig = [(540, 490)] + [(540 + (36 if i % 2 else -36), lerp(506, hook - 16, (i + .5) / n)) for i in range(n)] + [(540, hook)]
    pg.stroke(zig, 9, 'k', pn(u, .1, .4), sd + 2, wa=.2, tin=.01, tout=.01)
    a = pn(u, .25, .5); y = hook
    fac = [(400, y + 150), (400, y + 50), (470, y + 10), (470, y + 50), (540, y + 10), (540, y + 50), (610, y + 10), (610, y + 50), (640, y + 50), (644, y - 20), (676, y - 20), (680, y + 150)]
    poly(pg, fac, 'g', int(255 * a)); pg.stroke(fac + [fac[0]], 9, 'k', pn(u, .2, .6), sd + 3, wa=.5, tin=.01, tout=.01)
    for j, (lab, wd, t) in enumerate((('costs', 300, ts[0]), ('debt', 270, ts[1]))):
        if u < t - .16: continue
        k = eout(clamp((u - t + .16) / .18)); yc = y + 262 + 148 * j + 70 * (1 - k)
        def wt(p, yc=yc, wd=wd, lab=lab, j=j):
            body = [(540 - wd / 2 + 26, yc - 52), (540 + wd / 2 - 26, yc - 50), (540 + wd / 2, yc + 54), (540 - wd / 2, yc + 52)]
            p.stroke(body + [body[0]], 11, 'k', 1., sd + 10 + j, wa=.5, tin=.01, tout=.01); p.stroke([(540, yc - 54), (540, yc - (108 if j == 0 else 92))], 9, 'k', 1., sd + 14 + j, wa=.1)
            p.hand('k', 540, yc + 2, lab, 'serif', 76, 700, rot=-.8, seed=sd + 18 + j, jit=.4)
        xform(pg, wt, 540, yc - 90, rot=ring(u, t + .02, .09 * (-1) ** j, 11, 3.5), a=pn(u, t - .16, t - .06))
def cue_weights2(D, b, sd):
    o = [(.05, X.tap(1300, .07, sd)), (.2, X.scratch(.4, 1500, 5200, .06, 0, sd))]
    for j, t in enumerate((mk(b, 'costs', .7), mk(b, 'debt', .9))): o += [(t, clank(720 - 170 * j, .18, sd + j)), (t + .08, boing(270 - 60 * j, .5, .1)), (t + .02, X.thud(86 - 20 * j, .4, .45))]
    return o

def sc_check2(pg, u, D, b, sd):
    tc = mk(b, 'check', .5); tt = mk(b, 'two', .75)
    kick(pg, u, 'before you buy a miner', sd, size=86)
    for j, (lab, t) in enumerate((('costs', tc), ('debt', tt))):
        y = 720 + 290 * j
        pg.stroke(box_loop((236, y - 88, 412, y + 88), sd + 2 + j, 4), 13, 'k', pn(u, .1 + .15 * j, .5 + .15 * j, eout), sd + 2 + j, wa=.6, tin=.01, tout=.01)
        pg.hand('k', 476, y, lab, 'serif', 150, 700, rot=-1, seed=sd + 4 + j, anchor='lm', jit=.5, a=pn(u, .2 + .15 * j, .45 + .15 * j))
        if u > t: pg.stroke([(266, y - 6), (316, y + 52), (440, y - 116)], 30, 'g', pn(u, t, t + .28, eout), sd + 6 + j, wa=.6, tin=.02, tout=.04)
    if u > tt + .35: pg.under(476, 830, 1116, pn(u, tt + .35, tt + .7), 9, 'k', sd + 9, bow=5)
def cue_check2(D, b, sd):
    tc = mk(b, 'check', .5); tt = mk(b, 'two', .75)
    return [(.1, X.scratch(.4, 1600, 5600, .06, 0, sd)), (.25, X.scratch(.4, 1600, 5600, .05, 0, sd + 1)), (tc, X.scratch(.28, 1800, 7000, .13, 0, sd + 2)), (tc + .26, X.pop(700, .15)), (tt, X.scratch(.28, 1900, 7200, .13, 0, sd + 3)), (tt + .26, X.pop(880, .17)), (tt + .5, X.chime(1175, 1.2, .1))]
