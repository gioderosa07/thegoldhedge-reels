"""2026-12-17 the ECB hiked, gold barely blinked: hand-made scenes"""
from build import *

def seg(b, k, default=None):
    s = b.get('_segs', [])
    if k < len(s): return s[k]
    d = default if default is not None else (s[-1][1] if s else 0.)
    return (d, d + .5)

FLAT = bridge([(170, 1060), (300, 1056), (420, 1062), (540, 1058), (660, 1061), (780, 1057), (910, 1060)], seed=511, vol=1.4, per=11)
def sc_bhook(pg, u, D, b, sd):
    slam(pg, u, 0., lambda p: p.hand('k', 540, 400, 'the ECB just hiked.', 'serif-i', 84, 600, rot=-1.6, seed=sd, jit=.8), 540, 400, .14, 1.16)
    t1 = seg(b, 1)[0] if len(b.get('_segs', [])) > 1 else .9
    s1 = fit('GOLD BARELY', 'serif', 700, 680, 150); s2 = fit('BLINKED', 'serif', 700, 600, 200)
    slam(pg, u, t1, lambda p: p.text('k', 540, 580 + s1 * .31, 'GOLD BARELY', Fn('serif', s1, 700), 'ms'), 540, 580, .16, 1.22)
    slam(pg, u, t1 + .35, lambda p: slab_word(p, 540, 770, 'BLINKED', s2, 1, 1, sd + 1, -6), 540, 770, .17, 1.2)
    pg.stroke(FLAT, 10, 'k', pn(u, t1 + .6, t1 + 1.3, ease), sd + 2)
def cue_bhook(D, b, sd):
    t1 = seg(b, 1)[0] if len(b.get('_segs', [])) > 1 else .9
    return [(0., X.stamp(.55, 60)), (0., X.tap(1350, .14, sd)), (t1, X.stamp(.8, 54)), (t1, X.thud(72, .32, .4)), (t1 + .34, X.hlswipe(.14, .1, sd)),
            (t1 + .35, X.stamp(.95, 58)), (t1 + .35, X.thud(58, .5, .5)), (t1 + .6, X.scratch(.7, 1900, 6500, .06, 0, sd))]

# two hike days side by side: June (flat) and September (a small dip)
JUNE = bridge([(170, 960), (240, 954), (300, 966), (360, 958), (430, 962), (490, 960)], seed=521, vol=1.6, per=10)
SEPT = bridge([(590, 940), (650, 946), (700, 960), (760, 972), (820, 978), (910, 984)], seed=522, vol=1.6, per=10)
def panel(pg, u, pts, t0, label, val, x, sd, slab_gold=True):
    pg.stroke([(pts[0][0], 1060), (pts[-1][0], 1062)], 6, 'k', pn(u, t0, t0 + .3), sd, wa=.6)
    pg.hand('k', x, 1120, label, 'serif-i', 62, 600, rot=-1, seed=sd + 1, jit=.8, a=pn(u, t0, t0 + .3))
    pg.stroke(pts, 10, 'k', pn(u, t0 + .2, t0 + 1.0, ease), sd + 2)
    t2 = t0 + 1.1
    if u > t2: slab_word(pg, x, 820, val, 120, pn(u, t2, t2 + .3, eout), pn(u, t2 + .08, t2 + .3), sd + 3, -3, pad=24)
def sc_june(pg, u, D, b, sd):
    pg.hand('k', 540, 420, 'gold in euros, on ECB hike days', 'serif-i', 64, 600, rot=-1.4, seed=sd, jit=.8, a=pn(u, .05, .35))
    panel(pg, u, JUNE, .2, 'June', '≈0%', 330, sd + 10)
def cue_june(D, b, sd): return [(.05, X.tap(1300, .09, sd)), (.4, X.scratch(.8, 1900, 6500, .06, 0, sd)), (1.3, X.hlswipe(.3, .08, sd)), (1.5, X.thud(76, .45, .45))]
def sc_sept(pg, u, D, b, sd):
    pg.hand('k', 540, 420, 'gold in euros, on ECB hike days', 'serif-i', 64, 600, rot=-1.4, seed=sd - 7 + 7, jit=.8)
    panel(pg, 99, JUNE, .2, 'June', '≈0%', 330, sd + 10 - 0)
    panel(pg, u, SEPT, .15, 'September', '−0.6%', 750, sd + 20)
def cue_sept(D, b, sd): return [(.35, X.scratch(.8, 1700, 6000, .07, 0, sd)), (1.25, X.hlswipe(.3, .08, sd)), (1.45, X.thud(64, .45, .45))]

# the balance: the Fed side sits heavier than the ECB side
def sc_balance(pg, u, D, b, sd):
    kicker(pg, u, 'gold is priced in dollars', 400, 0., sd)
    a = math.radians(9) * pn(u, .6, 1.3, lambda x: 1 - (1 - clamp(x)) ** 3 * math.cos(clamp(x) * 9) if x < 1 else 1)
    cx, cy, L = 540, 720, 300
    lx, ly = cx - L * math.cos(a), cy - L * math.sin(a); rx, ry = cx + L * math.cos(a), cy + L * math.sin(a)
    pg.stroke([(cx, cy), (cx, 1190)], 10, 'k', 1., sd + 1, wa=.5)
    pg.stroke([(cx - 120, 1190), (cx + 120, 1192)], 10, 'k', 1., sd + 2, wa=.5)
    pg.stroke([(lx, ly), (rx, ry)], 12, 'k', 1., sd + 3, wa=.6)
    dot(pg, cx, cy, 14, 1.)
    for x, y, txt, big in ((lx, ly, 'ECB', False), (rx, ry, 'Fed', True)):
        pg.stroke([(x, y), (x - 80, y + 150)], 5, 'k', 1., sd + 4, wa=.3); pg.stroke([(x, y), (x + 80, y + 150)], 5, 'k', 1., sd + 5, wa=.3)
        pg.stroke(bezier((x - 105, y + 150), (x, y + 215), (x + 105, y + 150), 20) + [(x - 105, y + 150)], 8, 'k', 1., sd + 6, wa=.4, tin=.01, tout=.01)
        if big: slab_word(pg, x, y + 280, txt, 96, pn(u, 1.0, 1.3, eout), pn(u, 1.08, 1.3), sd + 7, -3, pad=22)
        else: pg.hand('k', x, y + 280, txt, 'serif', 84, 700, rot=-1, seed=sd + 8, jit=.6, a=pn(u, .3, .55))
def cue_balance(D, b, sd): return [(0., X.tap(1400, .08, sd)), (.6, X.thud(66, .5, .45)), (.65, X.scratch(.25, 1500, 5000, .07, 0, sd)), (1.05, X.tap(1600, .08, sd + 1))]
