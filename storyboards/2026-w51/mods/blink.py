"""2026-12-17 the ECB hiked, gold barely blinked: hand-made, animated scenes"""
from build import *

def seg(b, k, default=None):
    s = b.get('_segs', [])
    if k < len(s): return s[k]
    d = default if default is not None else (s[-1][1] if s else 0.)
    return (d, d + .5)

# ---------- a hand-drawn eye; lid = 0 open, 1 closed
def eye(pg, cx, cy, w, p_draw, lid, look, sd, ink='k'):
    h = w * .34
    top = bezier((cx - w / 2, cy), (cx, cy - h * 1.6), (cx + w / 2, cy), 30)
    bot = bezier((cx - w / 2, cy), (cx, cy + h * 1.5), (cx + w / 2, cy), 30)
    pg.stroke(top, 9, ink, p_draw, sd, wa=.8); pg.stroke(bot, 9, ink, p_draw, sd + 1, wa=.8)
    if p_draw >= 1:
        ix = cx + look * w * .16
        dot(pg, ix, cy + 4, h * .62, 1.)                                     # gold iris
        pg.d['k'].ellipse([(ix - h * .26) * S, (cy + 4 - h * .26) * S, (ix + h * .26) * S, (cy + 4 + h * .26) * S], fill=255)
        if lid > .02:                                                           # the lid comes down: paper colour can't be drawn, so ink the lid as a filled shape
            ly = cy - h * .8 + lid * h * 1.55
            lidc = bezier((cx - w / 2 + 6, cy), (cx, ly - h * .2 + lid * h * .4), (cx + w / 2 - 6, cy), 30)
            poly = top + lidc[::-1]
            pg.d['k'].polygon([(x * S, y * S) for x, y in poly], fill=255)
            pg.d['g'].polygon([(x * S, y * S) for x, y in poly], fill=0)

def sc_bhook(pg, u, D, b, sd):
    """frame 0 is already full: THE ECB / HIKED stamped, then a big eye that watches you and blinks exactly on 'blinked'"""
    slam(pg, u, 0., lambda p: p.text('k', 540, 360 + 120 * .31, 'THE ECB', Fn('serif', 120, 700), 'ms'), 540, 360, .12, 1.3)
    sH = fit('HIKED', 'serif', 700, 560, 230)
    slam(pg, u, .16, lambda p: slab_word(p, 540, 560, 'HIKED', sH, 1, 1, sd + 1, -6, pad=50), 540, 560, .16, 1.28)
    slam(pg, u, .42, lambda p: p.hand('k', 860, 455, '+0.25%', 'serif', 58, 700, rot=-9, seed=sd + 9, jit=.6), 860, 455, .12, 1.4)
    t1 = seg(b, 1)[0] if len(b.get('_segs', [])) > 1 else 2.
    tb = t1 + .95                                               # the blink lands on the word 'blinked'
    lid = .62 * math.sin(math.pi * clamp((u - tb) / .3)) if u > tb else 0.
    if u > .3:
        look = 0.
        if u > .9: look = -.9 * pn(u, .9, 1.1, eout)
        if u > 1.3: look = lerp(-.9, .9, pn(u, 1.3, 1.55, eout))
        if u > 1.85: look = lerp(.9, 0., pn(u, 1.85, 2.05, eout))
        eye(pg, 540, 930, 470, pn(u, .3, .75), lid, look, sd + 2)
    pg.hand('k', 540, 1200, 'gold barely blinked', 'serif-i', 84, 600, rot=-1.6, seed=sd + 3, jit=.8, a=pn(u, t1, t1 + .25))
    if u > tb: pg.under(330, 750, 1250, pn(u, tb, tb + .35), 9, 'g', sd + 4)
def cue_bhook(D, b, sd):
    t1 = seg(b, 1)[0] if len(b.get('_segs', [])) > 1 else 2.; tb = t1 + .95
    return [(0., X.stamp(.95, 50)), (0., X.thud(48, .6, .55)), (0., X.tap(1350, .14, sd)), (.16, X.hlswipe(.14, .12, sd)), (.17, X.stamp(.9, 58)), (.17, X.thud(62, .45, .45)),
            (.42, X.tap(1900, .1, sd + 1)), (.3, X.scratch(.45, 1900, 6500, .06, 0, sd)), (.9, X.tap(900, .05, sd + 2)), (1.3, X.tap(1000, .05, sd + 3)),
            (t1, X.tap(1250, .08, sd + 4)), (tb, X.pop(480, .2)), (tb + .14, X.pop(620, .12)), (tb, X.scratch(.35, 1900, 6500, .06, 0, sd + 5))]

# ---------- two hike days, stacked: a decision line, the price line led by a gold dot, a rolling number
PX0, PX1, XDEC = 170, 910, 520
def day_line(y0, shape, sd):
    pts = []
    for k in range(0, 23):
        x = lerp(PX0, PX1, k / 22); after = clamp((x - XDEC) / (PX1 - XDEC))
        pts.append((x, y0 + shape(after)))
    return bridge(pts, seed=sd, vol=2.2, per=9)
JUNE = day_line(700, lambda a: 0., 521)
SEPT = day_line(1035, lambda a: 70 * ease(clamp(a * 1.6)), 522)
def day_panel(pg, u, pts, yb, t0, name, sd, final, fmt, val_from, val_to, circle_dip=False):
    pg.stroke([(PX0, yb), (PX1, yb + 2)], 6, 'k', pn(u, t0, t0 + .35), sd, wa=.6)
    pg.hand('k', PX0, yb + 50, name, 'serif-i', 58, 600, rot=-1, seed=sd + 1, anchor='lm', jit=.8, a=pn(u, t0, t0 + .3))
    if u > t0 + .15:
        pg.dashed([(XDEC, yb - 190), (XDEC, yb)], 5, 'g', pn(u, t0 + .15, t0 + .45), sd + 2, dash=(12, 10))
        pg.hand('k', XDEC - 14, yb - 175, 'ECB decision', 'serif-i', 40, 600, rot=-1, seed=sd + 3, anchor='rm', jit=.8, a=pn(u, t0 + .3, t0 + .55))
    pd = pn(u, t0 + .3, t0 + 1.5, lambda x: x)
    pg.stroke(pts, 9, 'k', pd, sd + 4)
    if 0 < pd < 1: dot(pg, *pts[int(pd * (len(pts) - 1))], 12, 1.)
    if pd >= 1:
        dot(pg, *pts[-1], 12, 1.)
        roll(pg, u, t0 + 1.5, t0 + 2.2, val_from, val_to, fmt, 800, yb - 210 if not circle_dip else yb - 230, 92, sd + 5, pad=24)
        if circle_dip: pg.circle(800, pts[-6][1] + 6, 120, 46, pn(u, t0 + 1.9, t0 + 2.4), 6, 'k', sd + 6)
def fmt_pct(v): return ('−' if v < -0.05 else '≈' if abs(v) < .05 else '+') + f'{abs(v):.1f}%'.replace('0.0%', '0%')
def sc_june(pg, u, D, b, sd):
    pg.hand('k', 540, 400, 'gold in euros, on ECB hike days', 'serif-i', 64, 600, rot=-1.4, seed=sd, jit=.8, a=pn(u, .05, .35))
    day_panel(pg, u, JUNE, 760, .15, 'June', sd + 10, 0., fmt_pct, .4, 0.)
def cue_june(D, b, sd):
    return [(.05, X.tap(1300, .09, sd)), (.3, X.scratch(.3, 1900, 6500, .05, 12., sd)), (.45, X.scratch(1.2, 2200, 7000, .05, 0, sd + 1))] + cue_roll(1.65, 2.35, sd) + [(2.35, X.thud(80, .35, .35))]
def sc_sept(pg, u, D, b, sd):
    pg.hand('k', 540, 400, 'gold in euros, on ECB hike days', 'serif-i', 64, 600, rot=-1.4, seed=sd - 7 + 7, jit=.8)
    day_panel(pg, 99, JUNE, 760, .15, 'June', sd + 10 - 0, 0., fmt_pct, .4, 0.)
    day_panel(pg, u, SEPT, 1110, .1, 'September', sd + 30, -.6, fmt_pct, 0., -.6, circle_dip=True)
def cue_sept(D, b, sd):
    return [(.25, X.scratch(.3, 1900, 6500, .05, 12., sd)), (.4, X.scratch(1.2, 1800, 6500, .06, 0, sd + 1)), (1.1, X.thud(60, .35, .3))] + cue_roll(1.6, 2.3, sd) + \
           [(2.0, X.scratch(.45, 1900, 6500, .06, 0, sd + 2)), (2.3, X.thud(70, .4, .4))]

# ---------- the balance: a euro drops on one pan, a dollar on the other, the Fed side goes down
def coin(pg, x, y, r, sym, big):
    if big: dot(pg, x, y, r, 1.); pg.text('k', x, y + r * .45, sym, Fn('serif', int(r * 1.3), 700), 'ms')
    else: pg.circle(x, y, r, r, 1., 6, 'k', 7, turns=1.03); pg.text('k', x, y + r * .45, sym, Fn('serif', int(r * 1.2), 700), 'ms')
def sc_balance(pg, u, D, b, sd):
    kicker(pg, u, 'gold is priced in dollars', 400, .1, sd)
    tE, tD = .55, 1.25
    ang = 0.
    if u > tE: ang -= math.radians(3) * math.exp(-(u - tE) / .5) * math.cos((u - tE) * 12)
    if u > tD:
        k = clamp((u - tD) / .9); ang += math.radians(10) * (1 - math.exp(-k * 5) * math.cos(k * 14))
    cx, cy, L = 540, 720, 300
    lx, ly = cx - L * math.cos(ang), cy - L * math.sin(ang); rx, ry = cx + L * math.cos(ang), cy + L * math.sin(ang)
    pg.stroke([(cx, cy), (cx, 1190)], 10, 'k', 1., sd + 1, wa=.5); pg.stroke([(cx - 120, 1190), (cx + 120, 1192)], 10, 'k', 1., sd + 2, wa=.5)
    pg.stroke([(lx, ly), (rx, ry)], 12, 'k', 1., sd + 3, wa=.6); dot(pg, cx, cy, 14, 1.)
    for x, y, txt, big, tdrop, sym in ((lx, ly, 'ECB', False, tE, '€'), (rx, ry, 'Fed', True, tD, '$')):
        pg.stroke([(x, y), (x - 80, y + 150)], 5, 'k', 1., sd + 4, wa=.3); pg.stroke([(x, y), (x + 80, y + 150)], 5, 'k', 1., sd + 5, wa=.3)
        pg.stroke(bezier((x - 105, y + 150), (x, y + 215), (x + 105, y + 150), 20) + [(x - 105, y + 150)], 8, 'k', 1., sd + 6, wa=.4, tin=.01, tout=.01)
        if u > tdrop - .35:
            k = clamp((u - tdrop + .35) / .35); r = 58 if big else 40; yy = lerp(520, y + 140 - r, k ** 2)
            coin(pg, x, yy, r, sym, big)
        if big: slab_word(pg, x, y + 290, txt, 96, pn(u, tD + .4, tD + .7, eout), pn(u, tD + .48, tD + .7), sd + 7, -3, pad=22)
        else: pg.hand('k', x, y + 280, txt, 'serif', 84, 700, rot=-1, seed=sd + 8, jit=.6, a=pn(u, .3, .55))
def cue_balance(D, b, sd):
    return [(.1, X.tap(1400, .08, sd)), (.55, X.thud(110, .22, .25)), (.56, X.tap(2100, .07, sd + 1)), (1.25, X.thud(70, .55, .5)), (1.26, X.tap(1700, .1, sd + 2)),
            (1.3, X.scratch(.5, 900, 3500, .06, 0, sd)), (1.65, X.hlswipe(.3, .08, sd))]

# ---------- ending: Frankfurt crossed out, Washington on the slab, the eye looks at it
def sc_watchdc(pg, u, D, b, sd):
    pg.hand('k', 540, 420, 'watch', 'serif-i', 92, 600, rot=-1.6, seed=sd, jit=.8, a=pn(u, .05, .3))
    pg.hand('k', 540, 620, 'Frankfurt', 'serif', 96, 700, rot=-1.2, seed=sd + 1, jit=.6, a=pn(u, .25, .5))
    if u > .7: pg.stroke([(330, 628), (750, 610)], 12, 'g', pn(u, .7, 1.0), sd + 2, wa=1.)
    s = fit('Washington', 'serif', 700, 640, 150)
    slam(pg, u, seg(b, 0)[1] - .55, lambda p: slab_word(p, 540, 860, 'Washington', s, 1, 1, sd + 3, -4), 540, 860, .17, 1.22)
    te = seg(b, 0)[1] - .2
    if u > te: eye(pg, 540, 1110, 240, pn(u, te, te + .4), 0., -.8 * pn(u, te + .4, te + .8), sd + 4)
def cue_watchdc(D, b, sd):
    t = seg(b, 0)[1] - .55
    return [(.05, X.tap(1300, .08, sd)), (.25, X.tap(1100, .08, sd + 1)), (.7, X.scratch(.32, 1600, 6000, .1, 0, sd)), (t, X.hlswipe(.16, .1, sd)), (t + .01, X.stamp(.8, 58)),
            (t + .35, X.scratch(.4, 1900, 6500, .06, 0, sd + 2)), (t + .8, X.chime(1046, 1.4, .1))]
