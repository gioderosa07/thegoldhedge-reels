"""Week 51 (Dec 18-24, 2026): hand-made scenes shared by this week's reels."""
from build import *

def seg(b, k, default=None):
    s = b.get('_segs', [])
    if k < len(s): return s[k]
    d = default if default is not None else (s[-1][1] if s else 0.)
    return (d, d + .5)

# ---------------- gold ingots
ING_W = 130
PYR = [(r, k) for r, n in enumerate((4, 3, 2, 1)) for k in range(n)]
def pyr_xy(r, k, cx=540): n = 4 - r; return cx + (k - (n - 1) / 2) * 142, 1150 - r * 70
def pyramid(pg, u, t0, dur, cx=540):
    for j, (r, k) in enumerate(PYR):
        tj = t0 + dur * j / len(PYR)
        if u > tj:
            x, y = pyr_xy(r, k, cx); kk = pn(u, tj, tj + .12, eout); pg.ingot(x, y - 30 * (1 - kk), ING_W * (1.15 - .15 * kk))
def cue_pyr(t0, dur, sd): return [(t0 + dur * j / len(PYR), X.tap(900 + 60 * j, .07, sd + j)) for j in range(len(PYR))]

def sc_stillbuy(pg, u, D, b, sd):
    slam(pg, u, 0., lambda p: p.hand('k', 540, 400, 'rates are rising.', 'serif-i', 80, 600, rot=-1.6, seed=sd, jit=.8), 540, 400, .14, 1.16)
    t1 = seg(b, 1)[0]
    slam(pg, u, t1, lambda p: p.text('k', 540, 580 + 200 * .31, 'STILL', Fn('serif', 200, 700), 'ms'), 540, 580, .16, 1.24)
    s2 = fit('BUYING', 'serif', 700, 600, 220)
    slam(pg, u, t1 + .9, lambda p: slab_word(p, 540, 790, 'BUYING', s2, 1, 1, sd + 1, -6), 540, 790, .17, 1.2)
    for j in range(3):
        tj = t1 + 1.6 + .18 * j
        if u > tj: pg.ingot(540, 1120 - 70 * j, ING_W)
def cue_stillbuy(D, b, sd):
    t1 = seg(b, 1)[0]
    return [(0., X.stamp(.55, 60)), (0., X.tap(1350, .14, sd)), (t1, X.stamp(.8, 54)), (t1, X.thud(72, .32, .4)), (t1 + .89, X.hlswipe(.16, .1, sd)),
            (t1 + .9, X.stamp(.95, 58)), (t1 + .9, X.thud(58, .5, .5))] + [(t1 + 1.6 + .18 * j, X.tap(1000 + 120 * j, .08, sd + j)) for j in range(3)]

def sc_321(pg, u, D, b, sd):
    kicker(pg, u, 'Q3 2026, central banks', 400, .05, sd)
    pyramid(pg, u, .3, 1.5)
    t = 1.9
    if u > t: slab_word(pg, 540, 620, '321 t', 200, pn(u, t, t + .32, eout), pn(u, t + .08, t + .32), sd + 2, -4)
def cue_321(D, b, sd): return [(.05, X.tap(1300, .09, sd))] + cue_pyr(.3, 1.5, sd) + [(1.9, X.hlswipe(.32, .08, sd)), (2.1, X.stamp(.7, 58))]

def sc_avg(pg, u, D, b, sd):
    slab_word(pg, 540, 620, '321 t', 200, 1, 1, sd, -4)
    pyramid(pg, 99, 0, 1, cx=370)
    pg.dashed([(150, 1062), (930, 1062)], 9, 'k', pn(u, .15, .75), sd + 3, dash=(26, 16))
    pg.hand('k', 930, 1112, '5-yr average', 'serif-i', 50, 600, rot=-1, seed=sd + 4, anchor='rm', jit=.8, a=pn(u, .6, .9))
    t = .9
    pg.arrow((850, 1035), (850, 905), 0., pn(u, t, t + .35), 8, 'k', sd + 5, head=26)
    pg.hand('k', 930, 860, 'well above', 'serif-i', 56, 600, rot=-1.5, seed=sd + 6, anchor='rm', jit=.8, a=pn(u, t + .2, t + .45))
def cue_avg(D, b, sd): return [(.15, X.scratch(.6, 1900, 6500, .06, 16., sd)), (.9, X.scratch(.35, 1800, 6300, .07, 0, sd + 1)), (1.25, X.chime(1046, 1.2, .09))]

# ---------------- opportunity cost (cash pays, gold pays 0)
def sc_cost(pg, u, D, b, sd):
    title = b.get('title', 'COST OF HOLDING'); s = fit(title, 'serif', 700, 700, 120)
    slab_word(pg, 540, 470, title, s, pn(u, .05, .4, eout), pn(u, .12, .4), sd, -3, pad=34)
    t1 = seg(b, 0)[0] + .2; t2 = seg(b, 1)[0]
    pg.hand('k', 330, 790, 'cash', 'serif', 104, 700, rot=-1.5, seed=sd + 1, jit=.6, a=pn(u, t1, t1 + .25))
    pg.hand('k', 600, 790, 'pays', 'serif-i', 72, 600, rot=-1, seed=sd + 3, jit=.8, a=pn(u, t1 + .2, t1 + .45))
    pg.arrow((780, 860), (780, 715), 0., pn(u, t1 + .4, t1 + .75), 9, 'k', sd + 2, head=30)
    pg.hand('k', 330, 1060, 'gold', 'serif', 104, 700, rot=-1.5, seed=sd + 4, jit=.6, a=pn(u, t2, t2 + .25))
    pg.hand('k', 600, 1060, 'pays', 'serif-i', 72, 600, rot=-1, seed=sd + 6, jit=.8, a=pn(u, t2 + .15, t2 + .4))
    if u > t2 + .3:
        pg.text('k', 790, 1060 + 150 * .33, '0', Fn('serif', 150, 700), 'ms', a=pn(u, t2 + .3, t2 + .5))
        pg.circle(790, 1050, 76, 90, pn(u, t2 + .45, t2 + .9), 9, 'g', sd + 5)
def cue_cost(D, b, sd):
    t1 = seg(b, 0)[0] + .2; t2 = seg(b, 1)[0]
    return [(.05, X.hlswipe(.36, .08, sd)), (.25, X.thud(72, .5, .5)), (t1, X.tap(1300, .08, sd)), (t1 + .4, X.scratch(.35, 1800, 6300, .07, 0, sd)),
            (t2, X.tap(1100, .08, sd + 1)), (t2 + .3, X.thud(64, .4, .4)), (t2 + .45, X.scratch(.45, 1900, 6500, .07, 0, sd + 1))]

def sc_nothing(pg, u, D, b, sd):
    slam(pg, u, 0., lambda p: p.hand('k', 540, 430, 'gold pays you', 'serif-i', 84, 600, rot=-1.6, seed=sd, jit=.8), 540, 430, .14, 1.16)
    s = fit('NOTHING', 'serif', 700, 680, 230)
    slam(pg, u, .25, lambda p: slab_word(p, 540, 650, 'NOTHING', s, 1, 1, sd + 1, -6), 540, 650, .17, 1.22)
    t = seg(b, 1)[0]
    pg.hand('k', 540, 900, "that's the problem", 'serif-i', 76, 600, rot=-1.4, seed=sd + 2, jit=.8, a=pn(u, t, t + .3))
    if u > t + .3: pg.under(330, 750, 950, pn(u, t + .3, t + .7), 8, 'k', sd + 3)
def cue_nothing(D, b, sd):
    t = seg(b, 1)[0]
    return [(0., X.stamp(.55, 60)), (0., X.tap(1350, .14, sd)), (.24, X.hlswipe(.16, .1, sd)), (.25, X.stamp(.95, 56)), (.25, X.thud(58, .5, .5)),
            (t, X.tap(1200, .08, sd + 1)), (t + .3, X.scratch(.4, 1900, 6500, .07, 0, sd))]

# ---------------- seesaw: left side up, right side down
def seesaw(pg, u, t0, left, right, sd, kick=None):
    a = math.radians(11) * pn(u, t0, t0 + .6, lambda x: 1 - (1 - clamp(x)) ** 3 * math.cos(clamp(x) * 9) if x < 1 else 1)
    cx, cy, L = 540, 960, 330
    lx, ly = cx - L * math.cos(a), cy - L * math.sin(a); rx, ry = cx + L * math.cos(a), cy + L * math.sin(a)
    pg.stroke([(lx, ly), (rx, ry)], 14, 'k', 1., sd, wa=.8)
    pg.stroke([(cx, cy + 8), (cx - 60, cy + 120), (cx + 60, cy + 120), (cx, cy + 8)], 9, 'k', 1., sd + 1, wa=.8)
    for x, y, (txt, ink_up), up in ((lx, ly, left, True), (rx, ry, right, False)):
        lx_ = x + (150 if up else -140)
        pg.hand('k', lx_, y - 135, txt, 'serif', 84, 700, rot=-1.5, seed=sd + 2 + int(up), jit=.6)
        if u > t0 + .5:
            ax = lx_ + (hw(txt, 'serif', 84, 700) / 2 + 64) * (-1 if up else 1)       # arrows on the outer sides, away from the pivot
            if up: pg.arrow((ax, y - 85), (ax, y - 205), 0., pn(u, t0 + .5, t0 + .8), 8, 'k', sd + 5, head=24)
            else: pg.arrow((ax, y - 205), (ax, y - 85), 0., pn(u, t0 + .5, t0 + .8), 8, 'g', sd + 6, head=24)
def sc_ratesgold(pg, u, D, b, sd):
    kicker(pg, u, b.get('kicker', 'when rates rise'), 420, 0., sd)
    seesaw(pg, u, seg(b, 0)[0] + .6, ('rates', 'k'), ('gold', 'g'), sd + 10)
def cue_ratesgold(D, b, sd):
    t0 = seg(b, 0)[0] + .6
    return [(0., X.tap(1400, .08, sd)), (t0, X.thud(70, .45, .45)), (t0 + .05, X.scratch(.3, 1500, 5000, .07, 0, sd)), (t0 + .5, X.scratch(.3, 1900, 6500, .06, 0, sd + 1)), (t0 + .7, X.thud(56, .4, .35))]
def sc_usdgold(pg, u, D, b, sd):
    kicker(pg, u, b.get('kicker', 'demand can cool'), 420, 0., sd)
    seesaw(pg, u, .3, ('dollar', 'k'), ('gold', 'g'), sd + 10)
    t = seg(b, 1)[0] + .3
    if u > t: slab_word(pg, 540, 1240, 'PRESSURE', 120, pn(u, t, t + .3, eout), pn(u, t + .08, t + .3), sd + 3, -3, pad=30)
def cue_usdgold(D, b, sd):
    t = seg(b, 1)[0] + .3
    return [(0., X.tap(1400, .08, sd)), (.3, X.thud(70, .45, .45)), (.35, X.scratch(.3, 1500, 5000, .07, 0, sd)), (.8, X.scratch(.3, 1900, 6500, .06, 0, sd + 1)),
            (t, X.hlswipe(.3, .08, sd)), (t + .2, X.stamp(.6, 58))]

# ---------------- one ounce, two currencies
def sc_fxtags(pg, u, D, b, sd):
    kicker(pg, u, 'for buyers in euros or yen', 400, 0., sd, 78)
    if u > .3: pg.ingot(540, 700, 230 * (1.1 - .1 * pn(u, .3, .45, eout)))
    pg.hand('k', 540, 860, 'the same ounce', 'serif-i', 66, 600, rot=-1, seed=sd + 1, jit=.8, a=pn(u, .45, .7))
    for j, (sym, x) in enumerate((('€', 290), ('¥', 790))):
        tj = seg(b, 0)[0] + .5 + .35 * j
        pg.text('k', x, 1050 + 130 * .33, sym, Fn('serif', 130, 700), 'ms', a=pn(u, tj, tj + .25))
        pg.arrow((x + 120, 1100), (x + 120, 975), 0., pn(u, tj + .2, tj + .5), 8, 'k', sd + 2 + j, head=24)
    t = seg(b, 1)[0] + .6
    if u > t: slab_word(pg, 540, 1250, 'MORE EXPENSIVE', fit('MORE EXPENSIVE', 'serif', 700, 680, 110), pn(u, t, t + .3, eout), pn(u, t + .08, t + .3), sd + 4, -3, pad=28)
def cue_fxtags(D, b, sd):
    t0 = seg(b, 0)[0] + .5; t = seg(b, 1)[0] + .6
    return [(0., X.tap(1400, .08, sd)), (.3, X.thud(90, .3, .3)), (t0, X.tap(1200, .08, sd)), (t0 + .35, X.tap(1500, .08, sd + 1)), (t0 + .2, X.scratch(.3, 1900, 6500, .06, 0, sd)),
            (t, X.hlswipe(.3, .08, sd)), (t + .2, X.thud(76, .5, .5))]

# ---------------- clock 8:30
def sc_clock(pg, u, D, b, sd):
    kicker(pg, u, 'Dec 23, the PCE report', 400, .05, sd)
    cx, cy, R = 540, 820, 190
    pg.circle(cx, cy, R, R, pn(u, .2, .8), 10, 'k', sd + 1, turns=1.03)
    for h in range(12):
        if u > .5 + h * .03:
            a = math.radians(h * 30); pg.stroke([(cx + (R - 30) * math.sin(a), cy - (R - 30) * math.cos(a)), (cx + (R - 12) * math.sin(a), cy - (R - 12) * math.cos(a))], 6, 'k', 1., sd + 20 + h, wa=.3)
    t = .9; ah = math.radians(255); am = math.radians(180)
    pg.stroke([(cx, cy), (cx + 100 * math.sin(ah), cy - 100 * math.cos(ah))], 14, 'k', pn(u, t, t + .3), sd + 2, wa=.4)
    pg.stroke([(cx, cy), (cx + 150 * math.sin(am), cy - 150 * math.cos(am))], 9, 'g', pn(u, t + .2, t + .5), sd + 3, wa=.4)
    t2 = seg(b, 0)[0] + 1.4
    if u > t2: slab_word(pg, 540, 1160, '8:30 ET', 150, pn(u, t2, t2 + .3, eout), pn(u, t2 + .08, t2 + .3), sd + 4, -3)
def cue_clock(D, b, sd):
    t2 = seg(b, 0)[0] + 1.4
    return [(.05, X.tap(1300, .09, sd)), (.2, X.scratch(.6, 1700, 6200, .07, 0, sd))] + [(.5 + h * .06, X.tap(2400, .03, sd + h)) for h in range(0, 12, 3)] + \
           [(.9, X.tap(1000, .1, sd + 5)), (1.1, X.tap(1500, .1, sd + 6)), (t2, X.hlswipe(.3, .08, sd)), (t2 + .2, X.thud(80, .5, .5))]

# ---------------- thermometer: inflation now vs the target
def ty(v): return 1150 - v * 107.5
def thermo(pg, u, t_fill, level, sd, show_target=None, t_target=0.):
    x0, x1 = 490, 590
    pg.stroke([(x0, ty(0) + 10), (x0, 690), (x1, 690), (x1, ty(0) + 10)], 9, 'k', 1., sd, wa=.6, tin=.01, tout=.01)
    pg.circle(540, 1200, 72, 72, 1., 9, 'k', sd + 1, turns=.86, t0=-1.0)
    dot(pg, 540, 1200, 58, 1.)
    yl = ty(level * pn(u, t_fill, t_fill + .8, ease))
    pg.d['g'].rectangle([(x0 + 12) * S, yl * S, (x1 - 12) * S, (ty(0) + 40) * S], fill=255)
    for v in (1, 2, 3, 4):
        pg.stroke([(x1, ty(v)), (x1 + 26, ty(v))], 5, 'k', 1., sd + 10 + v, wa=.2)
    if show_target is not None and u > t_target:
        pg.dashed([(330, ty(show_target)), (860, ty(show_target))], 8, 'k', pn(u, t_target, t_target + .5), sd + 4, dash=(20, 14))
        pg.hand('k', 870, ty(show_target), "the Fed's 2%", 'serif-i', 50, 600, rot=-1, seed=sd + 5, anchor='rm', jit=.8, a=pn(u, t_target + .3, t_target + .55)) if False else None
        pg.hand('k', 760, ty(show_target) + 48, 'target 2%', 'serif-i', 54, 600, rot=-1, seed=sd + 5, jit=.8, a=pn(u, t_target + .3, t_target + .55))
def sc_cpi(pg, u, D, b, sd):
    kicker(pg, u, 'November CPI', 400, .05, sd)
    thermo(pg, u, .3, 3.7, sd + 1)
    t = seg(b, 0)[0] + 2.0
    if u > t: slab_word(pg, 790, ty(3.7), '3.7%', 110, pn(u, t, t + .3, eout), pn(u, t + .08, t + .3), sd + 2, -3, pad=26)
    pg.hand('k', 815, ty(3.7) + 114, 'year over year', 'serif-i', 50, 600, rot=-1, seed=sd + 3, jit=.8, a=pn(u, t + .4, t + .65))
def cue_cpi(D, b, sd):
    t = seg(b, 0)[0] + 2.0
    return [(.05, X.tap(1300, .09, sd)), (.3, X.scratch(.8, 1200, 4000, .06, 0, sd)), (t, X.hlswipe(.3, .08, sd)), (t + .2, X.thud(80, .5, .5))]
def sc_target(pg, u, D, b, sd):
    kicker(pg, u, 'November CPI', 400, 0., sd - 7 + 7)
    thermo(pg, u, -5, 3.7, sd + 1, 2., .2)
    slab_word(pg, 790, ty(3.7), '3.7%', 110, 1, 1, sd + 2, -3, pad=26)
    t = .9
    if u > t:
        pg.stroke([(360, ty(2) - 8), (360, ty(3.7) + 8)], 8, 'g', pn(u, t, t + .35), sd + 6, wa=.5)
        pg.hand('k', 300, (ty(2) + ty(3.7)) / 2, 'gap', 'serif-i', 60, 600, rot=-2, seed=sd + 7, anchor='rm', jit=.8, a=pn(u, t + .3, t + .55))
def cue_target(D, b, sd): return [(.2, X.scratch(.5, 1900, 6500, .06, 16., sd)), (.5, X.tap(1300, .08, sd)), (.9, X.scratch(.35, 1700, 6000, .07, 0, sd + 1)), (1.2, X.chime(988, 1.1, .09))]

# ---------------- the week before Christmas
def sc_calweek(pg, u, D, b, sd):
    kicker(pg, u, 'US markets', 400, .05, sd)
    days = [('Mon', 21), ('Tue', 22), ('Wed', 23), ('Thu', 24), ('Fri', 25)]
    for j, (dn, d) in enumerate(days):
        x = 210 + 165 * j; tj = .2 + .12 * j
        if u > tj:
            pg.stroke([(x - 66, 720), (x + 66, 718), (x + 68, 880), (x - 64, 882), (x - 66, 720)], 7, 'k', pn(u, tj, tj + .3), sd + j, wa=.8, tin=.01, tout=.01)
        pg.hand('k', x, 670, dn, 'serif-i', 46, 600, rot=-1, seed=sd + 10 + j, jit=.8, a=pn(u, tj + .1, tj + .3))
        pg.hand('k', x, 800, str(d), 'serif', 70, 700, rot=-1, seed=sd + 20 + j, jit=.5, a=pn(u, tj + .15, tj + .35))
    t = seg(b, 0)[0] + 1.6
    if u > t: pg.cross(210 + 165 * 4, 800, 70, pn(u, t, t + .4), 12, 'g', sd + 30)
    if u > t + .4: slab_word(pg, 540, 1060, 'CLOSED', 160, pn(u, t + .4, t + .7, eout), pn(u, t + .48, t + .7), sd + 31, -4)
    pg.hand('k', 540, 1210, 'on Christmas Day', 'serif-i', 66, 600, rot=-1.2, seed=sd + 32, jit=.8, a=pn(u, t + .7, t + .95))
def cue_calweek(D, b, sd):
    t = seg(b, 0)[0] + 1.6
    return [(.05, X.tap(1300, .09, sd))] + [(.2 + .12 * j, X.tap(1000 + 100 * j, .06, sd + j)) for j in range(5)] + \
           [(t, X.scratch(.2, 1500, 6500, .14, 0, sd)), (t + .2, X.scratch(.2, 1500, 6500, .14, 0, sd + 1)), (t + .4, X.hlswipe(.3, .08, sd)), (t + .6, X.stamp(.7, 58))]

# ---------------- forecast vs today
P_NOW = (540, 1130); P_TGT = (880, 830)
NOWLINE = bridge([(170, 1170), (250, 1100), (330, 1145), (400, 1070), (470, 1160), (540, 1130)], seed=331, vol=2.6, per=12)
def sc_tgt1(pg, u, D, b, sd):
    kicker(pg, u, 'mid-December', 400, .05, sd)
    pg.stroke(NOWLINE, 11, 'k', pn(u, .2, 1.3, ease), sd + 1)
    if u > 1.3: dot(pg, *P_NOW, 19, pn(u, 1.3, 1.45, eout)); pg.circle(*P_NOW, 30, 30, pn(u, 1.33, 1.65), 6, 'k', sd + 2)
    t = seg(b, 0)[0] + 2.2
    if u > t: slab_word(pg, 540, 620, '~$3,700', 170, pn(u, t, t + .3, eout), pn(u, t + .08, t + .3), sd + 3, -4)
def cue_tgt1(D, b, sd):
    t = seg(b, 0)[0] + 2.2
    return [(.05, X.tap(1300, .09, sd)), (.2, X.scratch(1.1, 1700, 6200, .08, 0, sd)), (1.3, X.tap(1600, .1, sd + 1)), (t, X.hlswipe(.3, .08, sd)), (t + .2, X.thud(76, .5, .5))]
def sc_tgt2(pg, u, D, b, sd):
    pg.stroke(NOWLINE, 11, 'k', 1., sd + 1); dot(pg, *P_NOW, 19, 1.); pg.circle(*P_NOW, 30, 30, 1., 6, 'k', sd + 2)
    pg.dashed([P_NOW, (P_TGT[0], P_NOW[1])], 7, 'k', pn(u, .1, .5), sd + 4, dash=(18, 14))
    pg.dashed([(P_TGT[0], P_NOW[1]), P_TGT], 9, 'g', pn(u, .4, .9), sd + 5, dash=(22, 14))
    if u > .9: dot(pg, *P_TGT, 19, pn(u, .9, 1.05, eout)); pg.circle(*P_TGT, 30, 30, pn(u, .93, 1.25), 6, 'k', sd + 6)
    pg.hand('k', P_TGT[0] - 50, P_TGT[1] - 20, '$4,650', 'serif', 76, 700, rot=-1.5, seed=sd + 7, anchor='rm', jit=.6, a=pn(u, 1.0, 1.25))
    pg.hand('k', P_TGT[0] - 50, P_TGT[1] + 52, 'Goldman, end-2027', 'serif-i', 48, 600, rot=-1, seed=sd + 8, anchor='rm', jit=.8, a=pn(u, 1.1, 1.35))
    t = seg(b, 0)[0] + 1.4
    if u > t: slab_word(pg, 540, 560, '+25%', 190, pn(u, t, t + .3, eout), pn(u, t + .08, t + .3), sd + 9, -4)
    pg.hand('k', 540, 1240, 'gold, mid-December: ~$3,700', 'serif-i', 50, 600, rot=-1, seed=sd + 10, jit=.8, a=pn(u, .3, .55))
def cue_tgt2(D, b, sd):
    t = seg(b, 0)[0] + 1.4
    return [(.1, X.scratch(.4, 1900, 6500, .06, 14., sd)), (.4, X.scratch(.5, 1900, 6500, .06, 16., sd + 1)), (.9, X.pop(820, .18)), (t, X.hlswipe(.3, .08, sd)), (t + .2, X.stamp(.7, 58))]
