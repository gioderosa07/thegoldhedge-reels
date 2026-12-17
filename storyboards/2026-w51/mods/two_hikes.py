"""2026-12-18 two hikes in eight days: hand-made scenes"""
from build import *

def seg(b, k, default=0.):
    s = b.get('_segs', []); return s[k] if k < len(s) else (default, default + .5)

# hook: the text lands first (stamped), then the two dates and the 8-day arc are drawn under it
def sc_hike8(pg, u, D, b, sd):
    kk = 'two central banks hiked in'; ks = hfit(kk, 'serif-i', 78, 600, 800)
    slam(pg, u, 0., lambda p: p.hand('k', 540, 400, kk, 'serif-i', ks, 600, rot=-1.6, seed=sd, jit=.8), 540, 400, .14, 1.16)
    s8 = fit('8 DAYS', 'serif', 700, 620, 250)
    slam(pg, u, .2, lambda p: slab_word(p, 540, 620, '8 DAYS', s8, 1, 1, sd + 1, -5), 540, 620, .17, 1.22)
    t0 = .85
    for x, d, who, tk in ((270, 'Dec 9', 'Fed', t0), (810, 'Dec 17', 'ECB', t0 + .35)):
        pg.hand('k', x, 960, d, 'serif', 76, 700, rot=-1.5, seed=sd + 3 + x % 7, jit=.6, a=pn(u, tk, tk + .25))
        pg.hand('k', x, 1040, who, 'serif-i', 60, 600, rot=-1, seed=sd + 5 + x % 5, jit=.8, a=pn(u, tk + .1, tk + .35))
    if u > t0 + .5:
        arc = bezier((360, 910), (540, 790), (720, 910), 40)
        pg.dashed(arc, 8, 'g', pn(u, t0 + .5, t0 + 1.1), sd + 7, dash=(22, 14))
def cue_hike8(D, b, sd):
    return [(0., X.stamp(.55, 60)), (0., X.tap(1350, .14, sd)), (.19, X.hlswipe(.16, .1, sd)), (.2, X.stamp(.95, 56)), (.2, X.thud(58, .5, .5)),
            (.85, X.tap(1200, .09, sd + 1)), (1.2, X.tap(1500, .09, sd + 2)), (1.35, X.scratch(.6, 1900, 6500, .06, 14., sd))]

# Fed: the range lands on the slab, "+0.25" is written next to an up arrow
def sc_fed(pg, u, D, b, sd):
    kicker(pg, u, 'Dec 9, the Fed', 420, .05, sd)
    s1, s2, s3 = seg(b, 0), seg(b, 1), seg(b, 2)
    t1 = s3[0]; s = fit('4.00–4.25%', 'serif', 700, 700, 200)
    if u > t1: slab_word(pg, 540, 700, '4.00–4.25%', s, pn(u, t1, t1 + .35, eout), pn(u, t1 + .1, t1 + .35), sd + 1, -4)
    t2 = t1 + 1.1
    pg.arrow((430, 1090), (430, 960), 0., pn(u, t2, t2 + .35), 8, 'k', sd + 2, head=26)
    pg.hand('k', 600, 1025, '+0.25', 'serif', 96, 700, rot=-1.5, seed=sd + 3, jit=.6, a=pn(u, t2 + .2, t2 + .45))
def cue_fed(D, b, sd):
    t1 = seg(b, 2)[0]
    return [(.05, X.tap(1300, .09, sd)), (t1, X.hlswipe(.38, .08, sd)), (t1 + .18, X.thud(76, .5, .5)), (t1 + 1.1, X.scratch(.35, 1800, 6300, .07, 0, sd)), (t1 + 1.32, X.tap(1600, .09, sd + 1))]

# ECB: a hand-drawn staircase 2.00 -> 2.25 -> 2.50 -> 2.75, the last landing gets the slab
LAD = [(170, 1150), (330, 1150), (334, 1020), (500, 1018), (504, 890), (670, 888), (674, 760), (910, 758)]
LBL = [('2.00', 250, 1150), ('2.25', 417, 1018), ('2.50', 587, 888)]
def ladder(pg, u, t0, dur, sd, final_slab=True, tl=None):
    pg.stroke(LAD, 12, 'k', pn(u, t0, t0 + dur, ease), sd, wa=1.2, tin=.02, tout=.03)
    for k, (v, x, y) in enumerate(LBL):
        tk = t0 + dur * (k + .4) / 4
        pg.hand('k', x, y - 52, v, 'serif-i', 54, 600, rot=-1, seed=sd + 10 + k, jit=.7, a=pn(u, tk, tk + .25))
    te = t0 + dur if tl is None else tl
    if final_slab and u > te:
        slab_word(pg, 792, 690, '2.75%', 112, pn(u, te, te + .3, eout), pn(u, te + .08, te + .3), sd + 4, -3, pad=26)
def sc_ecb(pg, u, D, b, sd):
    kicker(pg, u, 'Dec 17, the ECB', 420, .05, sd)
    ladder(pg, u, seg(b, 0)[0] + .1, 1.6, sd + 1, True, seg(b, 2)[0] + .1)
def cue_ecb(D, b, sd):
    t0 = seg(b, 0)[0] + .1; tl = seg(b, 2)[0] + .1
    return [(.05, X.tap(1300, .09, sd)), (t0, X.scratch(1.6, 1700, 6200, .08, 0, sd))] + [(t0 + 1.6 * (k + .4) / 4, X.tap(1100 + 150 * k, .07, sd + k)) for k in range(3)] + \
           [(tl, X.hlswipe(.3, .08, sd)), (tl + .2, X.thud(80, .5, .5))]

# third hike: same staircase, the three steps get numbered, "3rd hike this year" on top
def sc_third(pg, u, D, b, sd):
    ladder(pg, 99., 0., 1., sd - 1001 + 1001, True)
    for k, (x, y) in enumerate(((434, 1092), (604, 960), (774, 830))):
        tk = .15 + k * .25
        if u > tk: pg.circle(x - 46, y, 30, 30, pn(u, tk, tk + .25), 6, 'k', sd + 20 + k)
        pg.hand('k', x - 46, y + 2, str(k + 1), 'serif', 46, 700, rot=0, seed=sd + 30 + k, jit=.4, a=pn(u, tk + .05, tk + .2))
    t2 = .9; s = fit('3RD HIKE', 'serif', 700, 600, 170)
    if u > t2: slab_word(pg, 540, 470, '3RD HIKE', s, pn(u, t2, t2 + .3, eout), pn(u, t2 + .08, t2 + .3), sd + 2, -4)
    pg.hand('k', 540, 590, 'this year', 'serif-i', 72, 600, rot=-1.2, seed=sd + 3, jit=.8, a=pn(u, t2 + .3, t2 + .55))
def cue_third(D, b, sd):
    return [(.15 + k * .25, X.pop(700 + 110 * k, .16)) for k in range(3)] + [(.9, X.hlswipe(.3, .08, sd)), (1.1, X.stamp(.6, 62))]

# the cost of waiting: cash pays (arrow up), gold pays a circled zero
def sc_cost(pg, u, D, b, sd):
    s = fit('COST OF WAITING', 'serif', 700, 700, 120)
    slab_word(pg, 540, 470, 'COST OF WAITING', s, pn(u, .05, .4, eout), pn(u, .12, .4), sd, -3, pad=34)
    t1 = seg(b, 2)[0] if len(b.get('_segs', [])) > 2 else D * .5; t2 = seg(b, 3)[0] if len(b.get('_segs', [])) > 3 else D * .7
    pg.hand('k', 330, 790, 'cash', 'serif', 104, 700, rot=-1.5, seed=sd + 1, jit=.6, a=pn(u, t1, t1 + .25))
    pg.hand('k', 600, 790, 'pays', 'serif-i', 72, 600, rot=-1, seed=sd + 3, jit=.8, a=pn(u, t1 + .2, t1 + .45))
    pg.arrow((780, 860), (780, 715), 0., pn(u, t1 + .4, t1 + .75), 9, 'k', sd + 2, head=30)
    pg.hand('k', 330, 1060, 'gold', 'serif', 104, 700, rot=-1.5, seed=sd + 4, jit=.6, a=pn(u, t2, t2 + .25))
    pg.hand('k', 600, 1060, 'pays', 'serif-i', 72, 600, rot=-1, seed=sd + 6, jit=.8, a=pn(u, t2 + .15, t2 + .4))
    if u > t2 + .3:
        pg.text('k', 780, 1060 + 150 * .33, '0', Fn('serif', 150, 700), 'ms', a=pn(u, t2 + .3, t2 + .5))
        pg.circle(780, 1050, 95, 105, pn(u, t2 + .45, t2 + .9), 9, 'g', sd + 5)
def cue_cost(D, b, sd):
    n = len(b.get('_segs', [])); t1 = seg(b, 2)[0] if n > 2 else D * .5; t2 = seg(b, 3)[0] if n > 3 else D * .7
    return [(.05, X.hlswipe(.36, .08, sd)), (.25, X.thud(72, .5, .5)), (t1, X.tap(1300, .08, sd)), (t1 + .25, X.scratch(.35, 1800, 6300, .07, 0, sd)),
            (t2, X.tap(1100, .08, sd + 1)), (t2 + .2, X.thud(64, .4, .4)), (t2 + .35, X.scratch(.45, 1900, 6500, .07, 0, sd + 1))]
