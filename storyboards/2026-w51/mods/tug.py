"""2026-12-18 the ECB's tug of war: hand-made scenes"""
from build import *

def seg(b, k, default=None):
    s = b.get('_segs', [])
    if k < len(s): return s[k]
    d = default if default is not None else (s[-1][1] if s else 0.)
    return (d, d + .5)

# hook: the text lands first, then a hand-drawn arrow climbs out of the slab
def sc_fhook(pg, u, D, b, sd):
    kk = 'Europe just raised its'
    slam(pg, u, 0., lambda p: p.hand('k', 540, 380, kk, 'serif-i', 80, 600, rot=-1.6, seed=sd, jit=.8), 540, 380, .14, 1.16)
    s1 = fit('INFLATION', 'serif', 700, 640, 210); s2 = fit('FORECAST', 'serif', 700, 640, 210)
    slam(pg, u, .15, lambda p: p.text('k', 540, 560 + s1 * .31, 'INFLATION', Fn('serif', s1, 700), 'ms'), 540, 560, .16, 1.24)
    slam(pg, u, .32, lambda p: slab_word(p, 540, 760, 'FORECAST', s2, 1, 1, sd + 1, -6), 540, 760, .17, 1.2)
    t = .9
    pg.arrow((300, 1180), (780, 960), -60., pn(u, t, t + .6), 11, 'k', sd + 2, head=40)
def cue_fhook(D, b, sd):
    return [(0., X.stamp(.55, 60)), (0., X.tap(1350, .14, sd)), (.15, X.stamp(.8, 54)), (.15, X.thud(72, .32, .4)), (.31, X.hlswipe(.14, .1, sd)),
            (.32, X.stamp(.95, 58)), (.32, X.thud(58, .5, .5)), (.9, X.scratch(.6, 1700, 6200, .08, 0, sd))]

# 2027 inflation forecast: two hand-drawn bars, September (dashed) and now (gold)
BASE = 1180; K = 150        # px per percentage point
def bar(pg, x, v, p, solid, sd):
    top = BASE - v * K * p
    if solid: pg.d['g'].rectangle([(x - 80) * S, top * S, (x + 80) * S, BASE * S], fill=255)
    else: pg.dashed([(x - 80, BASE), (x - 80, top), (x + 80, top), (x + 80, BASE)], 7, 'k', 1. if p >= 1 else p, sd, dash=(20, 12))
def frame_axis(pg, u, sd, p=1.):
    pg.stroke([(180, BASE), (900, BASE + 2)], 8, 'k', p, sd, wa=1.)
    pg.hand('k', 540, 420, 'ECB staff, 2027 inflation', 'serif-i', 70, 600, rot=-1.4, seed=sd + 1, jit=.8, a=min(1., p * 3))
def sc_bars_now(pg, u, D, b, sd):
    frame_axis(pg, u, sd, pn(u, .05, .45))
    t = seg(b, 0)[0] + .6
    if u > t: bar(pg, 680, 3.1, pn(u, t, t + .6, eout), True, sd + 2)
    pg.hand('k', 680, 1240, 'now', 'serif-i', 60, 600, rot=-1, seed=sd + 3, jit=.8, a=pn(u, t + .2, t + .45))
    t2 = t + .8
    if u > t2: slab_word(pg, 680, BASE - 3.1 * K - 80, '3.1%', 110, pn(u, t2, t2 + .3, eout), pn(u, t2 + .08, t2 + .3), sd + 4, -3, pad=24)
def cue_bars_now(D, b, sd):
    t = seg(b, 0)[0] + .6
    return [(.05, X.scratch(.4, 1700, 6000, .07, 0, sd)), (t, X.hlswipe(.5, .07, sd)), (t + .8, X.hlswipe(.3, .08, sd + 1)), (t + 1., X.thud(80, .5, .5))]
def sc_bars_sep(pg, u, D, b, sd):
    frame_axis(pg, 9, sd - 0, 1.)
    bar(pg, 680, 3.1, 1., True, sd + 2); pg.hand('k', 680, 1240, 'now', 'serif-i', 60, 600, rot=-1, seed=sd + 3, jit=.8)
    slab_word(pg, 680, BASE - 3.1 * K - 80, '3.1%', 110, 1, 1, sd + 4, -3, pad=24)
    t = .15
    if u > t: bar(pg, 400, 2.5, pn(u, t, t + .6, eout), False, sd + 5)
    pg.hand('k', 400, 1240, 'September', 'serif-i', 60, 600, rot=-1, seed=sd + 6, jit=.8, a=pn(u, t + .2, t + .45))
    pg.hand('k', 400, BASE - 2.5 * K - 60, '2.5%', 'serif', 76, 700, rot=-1.5, seed=sd + 7, jit=.6, a=pn(u, t + .6, t + .85))
    t2 = seg(b, 0)[1] - .2
    pg.arrow((480, BASE - 2.5 * K - 30), (590, BASE - 3.1 * K + 10), -30., pn(u, t2, t2 + .4), 7, 'k', sd + 8, head=22)
def cue_bars_sep(D, b, sd):
    t2 = seg(b, 0)[1] - .2
    return [(.15, X.scratch(.6, 1900, 6500, .06, 14., sd)), (.75, X.tap(1200, .08, sd)), (t2, X.scratch(.35, 1800, 6300, .07, 0, sd + 1)), (t2 + .35, X.tap(1600, .09, sd + 2))]

# yesterday's hike: the staircase 2.00 -> 2.25 -> 2.50 -> 2.75
LAD = [(170, 1150), (330, 1150), (334, 1020), (500, 1018), (504, 890), (670, 888), (674, 760), (910, 758)]
LBL = [('2.00', 250, 1150), ('2.25', 417, 1018), ('2.50', 587, 888)]
def sc_ladder(pg, u, D, b, sd):
    kicker(pg, u, 'Dec 17, the ECB', 420, .05, sd)
    t0 = .3; dur = 1.5
    pg.stroke(LAD, 12, 'k', pn(u, t0, t0 + dur, ease), sd + 1, wa=1.2, tin=.02, tout=.03)
    for k, (v, x, y) in enumerate(LBL):
        tk = t0 + dur * (k + .4) / 4
        pg.hand('k', x, y - 52, v, 'serif-i', 54, 600, rot=-1, seed=sd + 10 + k, jit=.7, a=pn(u, tk, tk + .25))
    te = max(t0 + dur, seg(b, 0)[1] - 1.0)
    if u > te: slab_word(pg, 792, 690, '2.75%', 112, pn(u, te, te + .3, eout), pn(u, te + .08, te + .3), sd + 4, -3, pad=26)
    pg.hand('k', 792, 600, '3rd hike this year', 'serif-i', 50, 600, rot=-1, seed=sd + 5, jit=.8, a=pn(u, te + .35, te + .6))
def cue_ladder(D, b, sd):
    t0 = .3; dur = 1.5; te = max(t0 + dur, seg(b, 0)[1] - 1.0)
    return [(.05, X.tap(1300, .09, sd)), (t0, X.scratch(dur, 1700, 6200, .08, 0, sd))] + [(t0 + dur * (k + .4) / 4, X.tap(1100 + 150 * k, .07, sd + k)) for k in range(3)] + \
           [(te, X.hlswipe(.3, .08, sd)), (te + .2, X.thud(80, .5, .5))]

# tug of war: the ingot on a rope, rates pulling down-left, inflation pulling up-right
def sc_tug(pg, u, D, b, sd):
    s = fit('TUG OF WAR', 'serif', 700, 640, 150)
    slab_word(pg, 540, 430, 'TUG OF WAR', s, pn(u, .1, .45, eout), pn(u, .18, .45), sd, -4)
    t1 = seg(b, 1)[0]; t2 = seg(b, 2)[0]
    sway = 0.
    if u > t1: sway -= 26 * pn(u, t1, t1 + .5, eout)
    if u > t2: sway += 52 * pn(u, t2, t2 + .5, eout)
    sway += 4 * math.sin(u * 5.3)
    cx, cy = 540 + sway, 860 - sway * .6
    pg.stroke([(170, 1000), (cx - 70, cy)], 9, 'k', pn(u, .4, .8), sd + 1, wa=1.)
    pg.stroke([(cx + 70, cy), (910, 720)], 9, 'k', pn(u, .4, .8), sd + 2, wa=1.)
    if u > .6: pg.ingot(cx, cy, 150)
    pg.hand('k', 300, 1090, 'higher rates', 'serif', 64, 700, rot=-1.5, seed=sd + 3, jit=.6, a=pn(u, t1, t1 + .3))
    pg.arrow((200, 1160), (200, 1260), 0., pn(u, t1 + .2, t1 + .5), 8, 'k', sd + 4, head=24)
    pg.hand('k', 715, 640, 'sticky inflation', 'serif', 64, 700, rot=-1.5, seed=sd + 5, jit=.6, a=pn(u, t2, t2 + .3))
    pg.arrow((880, 610), (880, 520), 0., pn(u, t2 + .2, t2 + .5), 8, 'g', sd + 6, head=24) if False else None
def cue_tug(D, b, sd):
    t1 = seg(b, 1)[0]; t2 = seg(b, 2)[0]
    return [(.1, X.hlswipe(.34, .08, sd)), (.3, X.thud(72, .5, .5)), (.4, X.scratch(.4, 1600, 5600, .07, 0, sd)), (.6, X.thud(96, .25, .3)),
            (t1, X.thud(60, .45, .4)), (t1 + .2, X.scratch(.3, 1800, 6300, .06, 0, sd + 1)), (t2, X.thud(84, .4, .35)), (t2 + .1, X.tap(1500, .09, sd + 2))]
