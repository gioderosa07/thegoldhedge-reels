"""Week 1 of 2027 (1-7 Jan): the middle and closing pictures of the seven reels, each drawn for its sentence.
One gold focal point per scene, everything else in black line. Timing follows the spoken words (marks), never the scene length."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from hooks import pick

def kick(pg, u, txt, sd, y=420, t0=.05, size=80):
    note(pg, 540, y, txt, size, sd, a=pn(u, t0, t0 + .3), width=780, rot=-1.5)

def grow(u, t0, dur=.55, c=1.1): return over(clamp((u - t0) / dur), c) if u > t0 else 0.

# =================================================================== 1/1  1933
def fcoin(pg, x, y, r, sq, sd):
    rx = r * max(.3, abs(sq))
    pg.d['g'].ellipse([(x - rx) * S, (y - r) * S, (x + rx) * S, (y + r) * S], fill=255)
    pg.circle(x, y, rx, r, 1., 6, 'k', sd, turns=1.02)
    if rx > r * .55: pg.circle(x, y, rx * .68, r * .68, 1., 3, 'k', sd + 1, turns=1.)

def handin_times(b): th = mk(b, 'hand', .6); return mk(b, 'nineteen', .1), [th - .36 + .27 * i + (.03 if i % 2 else 0) for i in range(5)]
def sc_handin(pg, u, D, b, sd):
    t19, ts = handin_times(b)
    tline(pg, u, t19, 540, 432, '1933', fit('1933', 'serif', 700, 420, 196), sd)
    note(pg, 540, 588, 'Executive Order 6102', 70, sd + 8, a=pn(u, t19 + .45, t19 + .75), width=700, kind='serif', wght=700)
    bump = sum(ring(u, t + .4, 5, 30, 12) for t in ts)
    def coins(p):
        for i, t in enumerate(ts):
            if u < t or u > t + .46: continue
            q = clamp((u - t) / .42); x = lerp(540 + (-1) ** i * (48 + 9 * i), 540, eout(q))
            y = 718 - 14 * math.sin(math.pi * clamp(q / .25)) + (990 - 718) * ein(q)
            fcoin(p, x, y, 58, math.cos(q * 5.2 + i), sd + 10 + i)
    clip_draw(pg, coins, (360, 560, 720, 916 + bump))
    y0 = 884 + bump
    pg.stroke(box_loop((268, y0, 812, 1196 + bump * .4), sd + 2, 4), 12, 'k', pn(u, .1, .5, eout), sd + 2, wa=.7, tin=.01, tout=.01)
    if u > .35: pg.stroke([(448, y0 + 34), (632, y0 + 33)], 19, 'k', pn(u, .35, .5), sd + 3, wa=.2)
    pg.hand('k', 540, 1038 + bump, 'FEDERAL', 'serif', 84, 700, rot=-.6, seed=sd + 4, jit=.4, a=pn(u, .4, .65))
    pg.hand('k', 540, 1130 + bump, 'RESERVE', 'serif', 84, 700, rot=-.6, seed=sd + 5, jit=.4, a=pn(u, .48, .73))
    note(pg, 540, 1262, 'by May 1', 76, sd + 6, a=pn(u, ts[-1] + .4, ts[-1] + .65))
def cue_handin(D, b, sd):
    t19, ts = handin_times(b)
    o = [(.1, X.scratch(.4, 1500, 5200, .06, 0, sd)), (t19, X.stamp(.85, 56)), (t19, X.thud(60, .45, .45))]
    for i, t in enumerate(ts): o += [(t + .34, coin(1800 + 190 * ((i * 3) % 5), .12)), (t + .42, wood(150 + 12 * i, .1, sd + i))]
    return o + [(ts[-1] + .42, X.tap(1100, .06, sd))]

def sc_paid(pg, u, D, b, sd):
    tn = mk(b, 'twenty', .35); to = mk(b, 'ounce', .85)
    kick(pg, u, 'the government paid', sd)
    k = eout(clamp((u - .05) / .5)); rot = .06 * (1 - k) + ring(u, .55, .025, 11, 5) - .012
    def doc(p):
        x0, x1, y0, y1 = 285, 795, 515, 1150
        zig = [(x1 - (x1 - x0) * i / 14, y1 + (13 if i % 2 else 0)) for i in range(15)]
        p.stroke([(x0, y1), (x0, y0), (x1, y0), (x1, y1)] , 7, 'k', 1., sd + 2, wa=.5, tin=.01, tout=.01)
        p.stroke(zig, 6, 'k', 1., sd + 3, wa=.3, tin=.01, tout=.01)
        p.hand('k', 540, 604, '1 troy ounce', 'serif', 66, 700, rot=-.8, seed=sd + 4, jit=.5, a=pn(u, .3, .55))
        p.dashed([(x0 + 40, 684), (x1 - 40, 684)], 5, 'k', pn(u, .45, .7), sd + 5, dash=(14, 10))
        p.hand('k', 540, 962, 'in paper money', 'serif-i', 56, 600, rot=-.8, seed=sd + 6, jit=.8, a=pn(u, tn + .45, tn + .7))
    xform(pg, doc, 540, 540, rot=rot, dy=-150 * (1 - k), a=pn(u, .05, .25))
    slam(pg, u, tn, lambda p: slab_word(p, 540, 822, '$20.67', fit('$20.67', 'serif', 700, 370, 170), 1, 1, sd + 7, -4, pad=36), 540, 822, .17, 1.22)
    if u > to:
        kk = pn(u, to, to + .14, eout)
        def st(p):
            p.stroke(box_loop((552, 1018, 772, 1114), sd + 8, 3), 9, 'k', 1., sd + 8, wa=.7, tin=.01, tout=.01)
            p.text('k', 662, 1066 + 72 * .32, 'PAID', Fn('serif', 72, 700), 'ms')
        xform(pg, st, 662, 1066, sx=lerp(1.45, 1, kk), sy=lerp(1.45, 1, kk), rot=-.17)
        specks(pg, u, to + .14, 662, 1066, sd + 9, n=5, spread=130, up=0)
def cue_paid(D, b, sd):
    tn = mk(b, 'twenty', .35); to = mk(b, 'ounce', .85)
    return [(.05, page(.13, sd)), (.3, X.tick(2400, .05)), (.45, X.scratch(.25, 2000, 6800, .05, 18., sd)), (tn, X.hlswipe(.16, .11, sd)), (tn + .02, X.stamp(.7, 62)),
            (tn + .45, X.tap(1200, .05, sd)), (to + .11, X.thud(60, .6, .5)), (to + .11, X.stamp(.75, 50))]

def sc_jump(pg, u, D, b, sd):
    tf = mk(b, 'thirty-five', .75)
    kick(pg, u, 'ten months later', sd)
    base = 1140
    pg.stroke([(200, base + 3), (882, base)], 9, 'k', pn(u, .05, .35), sd + 1, wa=.6)
    ha = 300 * grow(u, .15, .5)
    if ha > 8:
        pg.stroke([(270, base), (270, base - ha), (450, base - ha + 2), (450, base)], 9, 'k', 1., sd + 2, wa=.6, tin=.01, tout=.01)
        hatch(pg, 278, base - ha + 8, 442, base - 6, sd + 3, p=pn(u, .4, .8), gap=30, w=4)
    note(pg, 360, base - 357, '$20.67', 84, sd + 4, a=pn(u, .55, .8), kind='serif', wght=700)
    note(pg, 360, 1206, 'April 1933', 56, sd + 5, a=pn(u, .45, .7))
    t0 = .75; hb = 300 * grow(u, t0, .45)
    if u > tf - .42: hb = 300 - 34 * math.sin(math.pi * clamp((u - tf + .42) / .34)) if u < tf - .08 else 300 + 208 * over(clamp((u - tf + .08) / .42), 1.5)
    if hb > 8:
        poly(pg, [(630, base), (630, base - hb), (810, base - hb + 2), (810, base)], 'g')
        pg.stroke([(630, base), (630, base - hb), (810, base - hb + 2), (810, base)], 7, 'k', 1., sd + 6, wa=.5, tin=.01, tout=.01)
    note(pg, 720, 1206, 'Jan 1934', 56, sd + 7, a=pn(u, t0 + .2, t0 + .45))
    if u > tf + .12:
        slam(pg, u, tf + .12, lambda p: p.text('k', 720, base - hb - 50 + 6, '$35', Fn('serif', 118, 700), 'ms'), 720, base - hb - 90, .16, 1.3)
    if u > tf + .5:
        pg.arrow((478, 806), (608, 716), -18, over(clamp((u - tf - .5) / .35), 1.1), 8, 'k', sd + 8, head=26)
        note(pg, 492, 650, '+69%', 80, sd + 9, a=pn(u, tf + .65, tf + .85), rot=-6, kind='serif', wght=700)
def cue_jump(D, b, sd):
    tf = mk(b, 'thirty-five', .75)
    return [(.05, X.tap(1300, .07, sd)), (.15, X.scratch(.5, 1500, 5600, .07, 0, sd)), (.75, X.scratch(.45, 1700, 6000, .06, 0, sd + 1)), (tf - .42, X.tap(700, .07, sd + 2)),
            (tf - .08, pour(.45, .09, sd)), (tf + .14, X.thud(70, .5, .45)), (tf + .14, X.stamp(.7, 60)), (tf + .3, X.chime(1046, 1.1, .1)), (tf + .5, X.scratch(.3, 2000, 7000, .05, 0, sd + 3))]

def lock_times(b): return mk(b, 'restricted', .3), mk(b, 'nineteen', .45), mk(b, 'remember', .72)
def sc_lock(pg, u, D, b, sd):
    tr, t19, trm = lock_times(b)
    kick(pg, u, 'owning gold: restricted', sd)
    y = 910
    pg.stroke([(205, y + 2), (875, y)], 10, 'k', pn(u, .05, .45), sd + 1, wa=.6)
    for j, (x, t) in enumerate(((240, '1933'), (800, '1974'))):
        pg.stroke([(x, y - 22), (x, y + 24)], 9, 'k', pn(u, .3 + .1 * j, .45 + .1 * j), sd + 2 + j, wa=.2)
        note(pg, x, 990, t, 72, sd + 4 + j, a=pn(u, .35 + .1 * j, .6 + .1 * j), kind='serif', wght=700)
    q = ease(clamp((u - .7) / max(.4, t19 - .9)))
    if q > 0: hatch(pg, 244, 850, lerp(244, 728, q), 898, sd + 6, p=1., gap=26, w=5)
    note(pg, 470, 762, 'for 41 years', 92, sd + 7, a=pn(u, tr, tr + .3), width=420)
    shake = ring(u, t19 - .22, 6, 46, 9) if u > t19 - .22 else 0.
    lx, ly = 806 + shake, 792
    opn = over(clamp((u - t19) / .35), 1.8) if u > t19 else 0.
    lift = 26 * opn
    def shackle(p):
        p.stroke([(lx - 32, ly - 52 - lift), (lx - 32, ly - 92 - lift)] + bezier((lx - 32, ly - 92 - lift), (lx - 30, ly - 130 - lift), (lx, ly - 128 - lift), 8) +
                 bezier((lx, ly - 128 - lift), (lx + 30, ly - 130 - lift), (lx + 32, ly - 92 - lift), 8) + [(lx + 32, ly - 46)], 15, 'k', 1., sd + 8, wa=.2, tin=.01, tout=.01)
    if opn: xform(pg, shackle, lx + 32, ly - 50, rot=.5 * opn)
    else: shackle(pg)
    body = [(lx - 58, ly - 50), (lx + 58, ly - 48), (lx + 56, ly + 42), (lx - 56, ly + 44)]
    poly(pg, body, 'g', int(255 * pn(u, .2, .4)))
    pg.stroke(body + [body[0]], 9, 'k', pn(u, .2, .55), sd + 9, wa=.4, tin=.01, tout=.01)
    if u > .45: kdot(pg, lx, ly - 12, 13, 1.); pg.stroke([(lx, ly - 8), (lx + 1, ly + 20)], 10, 'k', 1., sd + 10, wa=.1)
    if u > t19: specks(pg, u, t19 + .1, lx, ly - 120, sd + 11, n=4, spread=60)
    note(pg, 540, 1135, 'the rules can change', 84, sd + 12, a=pn(u, trm, trm + .3), width=760)
    if u > trm + .35: pg.under(236, 846, 1196, pn(u, trm + .35, trm + .8), 9, 'k', sd + 13, bow=5)
def cue_lock(D, b, sd):
    tr, t19, trm = lock_times(b)
    o = [(.05, X.scratch(.45, 1600, 5600, .06, 0, sd)), (.45, X.tap(1000, .06, sd))]
    o += [(.7 + j * (max(.4, t19 - .9)) / 6, X.scratch(.1, 1800, 6800, .045, 0, sd + j)) for j in range(6)]
    return o + [(tr, X.tap(1350, .06, sd + 1)), (t19 - .2, X.tick(2200, .08)), (t19 - .08, X.tick(2400, .08)), (t19, clank(880, .2, sd)), (t19 + .02, X.thud(90, .3, .3)),
                (trm, X.hlswipe(.3, .06, sd)), (trm + .35, X.scratch(.45, 2000, 7000, .06, 0, sd + 9)), (trm + .8, X.chime(784, 1.2, .08))]

# =================================================================== 2/1  karats
def sc_beaker(pg, u, D, b, sd):
    t58 = mk(b, 'fifty-eight', .2); t9 = mk(b, 'nine', .55)
    lab = '14 KARAT' if u < t9 else '9 KARAT'; sq = 1. if u < t9 - .1 or u > t9 + .14 else max(.06, abs(u - t9) / .12)
    def lb(p): p.text('k', 540, 432 + 108 * .31, lab, Fn('serif', 108, 700), 'ms')
    if u > .05: xform(pg, lb, 540, 432, sy=min(1., sq), a=pn(u, .05, .25))
    x0, x1, y0, y1 = 400, 640, 540, 1150
    f = .583 * grow(u, .2, max(.5, t58 - .1), .9)
    if u > t9: f = .583 + (.375 - .583) * back(clamp((u - t9) / .65), .09, .2)
    ly = y1 - (y1 - y0) * f
    if f > .01:
        amp = 9 * math.exp(-max(0, u - (t9 + .65 if u > t9 else t58 + .2)) * 2.6)
        top = [(lerp(x0 + 12, x1 - 12, i / 20), ly + amp * math.sin(i / 20 * 6.3 + u * 9) * math.sin(math.pi * i / 20)) for i in range(21)]
        poly(pg, top + [(x1 - 12, y1 - 14), (x0 + 12, y1 - 14)], 'g')
    pg.stroke([(x0, y0 - 8), (x0 + 2, y1 - 30)] + bezier((x0 + 2, y1 - 30), (x0 + 6, y1), (x0 + 40, y1), 8) + [(x1 - 40, y1)] + bezier((x1 - 40, y1), (x1 - 4, y1), (x1, y1 - 30), 8) + [(x1 + 2, y0 - 8)],
              11, 'k', pn(u, .05, .5, eout), sd + 2, wa=.5, tin=.01, tout=.01)
    if u > t58 - .05:
        txt = '58.3%' if u < t9 + .3 else '37.5%'
        pg.hand('k', 802, ly, txt, 'serif', 84, 700, rot=-1, seed=sd + 6, jit=.4, a=pn(u, t58 - .05, t58 + .2))
    stampt = '585' if u < t9 + .3 else '375'; pop = 1 + .16 * math.sin(math.pi * clamp((u - t9 - .3) / .22))
    def st(p):
        p.circle(540, 1240, 96, 46, 1., 8, 'k', sd + 7, turns=1.02)
        p.text('k', 540, 1240 + 58 * .33, stampt, Fn('serif', 58, 700), 'ms')
    if u > .55: xform(pg, st, 540, 1240, sx=pop, sy=pop, a=pn(u, .55, .8))
def cue_beaker(D, b, sd):
    t58 = mk(b, 'fifty-eight', .2); t9 = mk(b, 'nine', .55)
    return [(.05, X.scratch(.4, 1500, 5600, .05, 0, sd)), (.2, pour(max(.6, t58 - .1), .1, sd)), (t58 + .2, plop(330, .13)), (t58 + .45, X.tap(1300, .05, sd)), (.55, X.tick(2200, .05)),
            (t9 - .08, X.flick(.08, .1, 700, 3200, sd)), (t9 + .06, X.pop(520, .14)), (t9 + .1, pour(.55, .08, sd + 1)), (t9 + .34, X.tick(2600, .07)), (t9 + .65, plop(240, .15))]

def sc_scale(pg, u, D, b, sd):
    ts = mk(b, 'sell', .15); tg = mk(b, 'gold', .55); tds = mk(b, 'design', .85)
    kick(pg, u, 'when you sell', sd)
    tl = max(.45, ts + .12)
    dip = 16 * math.exp(-max(0, u - tl) * 6) * math.cos((u - tl) * 22) if u > tl else 0.
    py = 936 + dip
    pg.stroke([(352, py), (730, py + 2)], 15, 'k', pn(u, .05, .3), sd + 2, wa=.4)
    pg.stroke([(505, py + 6), (505, 1000)], 12, 'k', pn(u, .2, .35), sd + 3, wa=.2); pg.stroke([(575, py + 6), (575, 1000)], 12, 'k', pn(u, .2, .35), sd + 4, wa=.2)
    pg.stroke([(382, 1000), (698, 1002), (732, 1172), (348, 1170), (382, 1000)], 10, 'k', pn(u, .1, .5, eout), sd + 5, wa=.6, tin=.01, tout=.01)
    pg.circle(540, 1086, 62, 62, pn(u, .3, .6), 8, 'k', sd + 6, turns=1.02)
    for i in range(7):
        a = math.radians(-140 + 47 * i)
        pg.stroke([(540 + 46 * math.sin(a), 1086 - 46 * math.cos(a)), (540 + 56 * math.sin(a), 1086 - 56 * math.cos(a))], 4, 'k', pn(u, .4, .6), sd + 20 + i, wa=.1)
    na = math.radians(-130 + 168 * over(clamp((u - tl) / .5), 2.4) if u > tl else -130)
    pg.stroke([(540, 1086), (540 + 48 * math.sin(na), 1086 - 48 * math.cos(na))], 8, 'k', pn(u, .45, .6), sd + 7, wa=.1); kdot(pg, 540, 1086, 9, pn(u, .45, .6))
    q = ein(clamp((u - tl + .26) / .26))
    if u > tl - .26:
        yy = lerp(705, py - 80, q); sq = 1 - ring(u, tl, .09, 24, 10)
        def rg(p):
            p.circle(540, yy, 72, 72, 1., 12, 'k', sd + 8, turns=1.02); p.circle(540, yy, 48, 48, 1., 9, 'k', sd + 9, turns=1.02)
            gem = [(540, yy - 122), (568, yy - 96), (540, yy - 70), (512, yy - 96), (540, yy - 122)]
            p.stroke(gem, 7, 'k', 1., sd + 10, wa=.3, tin=.01, tout=.01)
        xform(pg, rg, 540, yy + 76, sx=2 - sq, sy=sq, a=pn(u, tl - .26, tl - .16))
        specks(pg, u, tl, 470, py - 6, sd + 11, n=3, spread=56); specks(pg, u, tl, 610, py - 6, sd + 12, n=3, spread=56)
    slam(pg, u, tg, lambda p: slab_word(p, 540, 572, 'GOLD INSIDE', fit('GOLD INSIDE', 'serif', 700, 580, 112), 1, 1, sd + 13, -4, pad=34), 540, 572, .17, 1.2)
    note(pg, 540, 1248, 'design', 82, sd + 14, a=pn(u, tds - .35, tds - .1))
    if u > tds: pg.stroke([(410, 1262), (672, 1232)], 11, 'k', pn(u, tds, tds + .28, eout), sd + 15, wa=.8)
def cue_scale(D, b, sd):
    ts = mk(b, 'sell', .15); tg = mk(b, 'gold', .55); tds = mk(b, 'design', .85); tl = max(.45, ts + .12)
    return [(.05, X.scratch(.45, 1400, 5000, .06, 0, sd)), (tl, X.thud(88, .4, .45)), (tl + .01, boing(230, .5, .13)), (tl + .02, ting(2600, .07))] + \
           [(tl + .08 + .09 * j, X.tick(2900 - 120 * j, .04)) for j in range(4)] + [(tg, X.hlswipe(.16, .11, sd)), (tg + .02, X.stamp(.8, 58)), (tg + .02, X.thud(62, .45, .45)),
            (tds - .35, X.tap(1100, .05, sd)), (tds, X.scratch(.28, 1500, 6500, .15, 0, sd + 2))]

def sc_offer(pg, u, D, b, sd):
    tl = mk(b, 'less', .3); tf = mk(b, 'full', .7)
    kick(pg, u, 'what you get offered', sd)
    pg.hand('k', 172, 636, 'full value', 'serif', 70, 700, rot=-1, seed=sd + 1, anchor='lm', jit=.5, a=pn(u, .1, .35))
    w = 718 * grow(u, .15, .55, .6)
    if w > 10:
        pg.stroke(box_loop((172, 690, 172 + w, 784), sd + 2, 2.5), 9, 'k', 1., sd + 2, wa=.6, tin=.01, tout=.01)
        hatch(pg, 182, 698, 164 + w, 776, sd + 3, p=pn(u, .4, .85), gap=32, w=4)
    pg.hand('k', 172, 900, 'the offer', 'serif', 70, 700, rot=-1, seed=sd + 4, anchor='lm', jit=.5, a=pn(u, tl - .35, tl - .1))
    if u > tl - .12:
        g = 502 * back(clamp((u - tl + .12) / .6), .06, .22) + ring(u, tl + .48, 7, 18, 7)
        if g < 0: g = 0
        poly(pg, [(172, 952), (172 + g, 954), (172 + g + 3, 1048), (173, 1046)], 'g')
        pg.stroke([(172, 950), (172, 1050)], 9, 'k', 1., sd + 5, wa=.2)
    if u > tf:
        pg.dashed(box_loop((682, 952, 890, 1048), sd + 6, 2), 7, 'k', pn(u, tf, tf + .4), sd + 6, dash=(18, 13))
        slam(pg, u, tf + .2, lambda p: p.hand('k', 786, 1122, 'less', 'serif-i', 92, 600, rot=-3, seed=sd + 7, jit=.8), 786, 1122, .15, 1.25)
def cue_offer(D, b, sd):
    tl = mk(b, 'less', .3); tf = mk(b, 'full', .7)
    return [(.1, X.tap(1300, .07, sd)), (.15, X.scratch(.55, 1700, 6200, .08, 0, sd)), (tl - .35, X.tap(1100, .06, sd + 1)), (tl - .12, X.tick(900, .07)), (tl, X.scratch(.45, 800, 3000, .11, 0, sd + 1)),
            (tl + .48, wood(120, .18, sd)), (tf, X.scratch(.4, 1900, 6600, .06, 16., sd + 2)), (tf + .2, X.tap(600, .1, sd + 2)), (tf + .2, X.thud(80, .3, .3))]

def sc_math(pg, u, D, b, sd):
    ts = mk(b, 'stamp', .1); tw = mk(b, 'weigh', .45); tm = mk(b, 'math', .75)
    kick(pg, u, 'before you sell', sd)
    q = eout(clamp((u - ts + .25) / .45)); dx = -190 * (1 - q) + ring(u, ts + .2, 8, 14, 6)
    if u > ts - .25:
        def lens(p):
            p.d['g'].ellipse([(330 - 86) * S, (640 - 86) * S, (330 + 86) * S, (640 + 86) * S], fill=255)
            p.text('k', 330, 640 + 76 * .33, '585', Fn('serif', 76, 700), 'ms')
            p.circle(330, 640, 104, 104, 1., 15, 'k', sd + 2, turns=1.03)
            p.stroke([(404, 716), (462, 774)], 26, 'k', 1., sd + 3, wa=.2)
        xform(pg, lens, 330, 640, dx=dx, a=pn(u, ts - .25, ts - .1))
    note(pg, 668, 640, 'read the stamp', 70, sd + 4, a=pn(u, ts + .05, ts + .35), width=390)
    tl = drop = tw
    if u > tw - .18:
        k = ein(clamp((u - tw + .18) / .2)); dy = -90 * (1 - k)
        sq = 1 - ring(u, tw + .02, .12, 24, 10)
        def scl(p):
            p.stroke([(250, 878), (410, 880)], 12, 'k', 1., sd + 5, wa=.3)
            p.stroke([(330, 884), (330, 912)], 11, 'k', 1., sd + 6, wa=.2)
            p.stroke([(282, 912), (378, 914), (398, 962), (262, 960), (282, 912)], 9, 'k', 1., sd + 7, wa=.3, tin=.01, tout=.01)
            poly(p, [(304, 874), (312, 848), (348, 848), (356, 874)], 'k')
        xform(pg, scl, 330, 962, sx=1.34 * (2 - sq), sy=1.34 * sq, dy=dy, a=pn(u, tw - .18, tw - .08))
    note(pg, 668, 908, 'weigh it', 70, sd + 8, a=pn(u, tw + .05, tw + .35), width=390)
    note(pg, 540, 1068, 'grams × 0.585', 104, sd + 9, a=pn(u, tm - .15, tm + .2), width=740, kind='serif', wght=700)
    note(pg, 540, 1166, '× price per gram', 84, sd + 14, a=pn(u, tm + .15, tm + .5), width=740, kind='serif', wght=700)
    if u > tm + .4: pg.under(196, 884, 1214, pn(u, tm + .4, tm + .8), 8, 'k', sd + 10, bow=4)
    note(pg, 540, 1268, '= the gold in your piece', 68, sd + 11, a=pn(u, tm + .7, tm + 1.0), width=740)
def cue_math(D, b, sd):
    ts = mk(b, 'stamp', .1); tw = mk(b, 'weigh', .45); tm = mk(b, 'math', .75)
    return [(.05, X.tap(1300, .07, sd)), (ts - .25, X.scratch(.35, 600, 2400, .07, 0, sd)), (ts + .2, ting(3300, .12)), (ts + .25, X.tap(1500, .05, sd)),
            (tw + .02, X.thud(92, .3, .4)), (tw + .03, clank(1300, .07, sd)), (tm - .1, X.scratch(.45, 2100, 7400, .09, 22., sd + 1)), (tm + .25, X.scratch(.4, 1800, 6300, .06, 0, sd + 2)),
            (tm + .55, X.scratch(.3, 2100, 7400, .07, 20., sd + 3)), (tm + .9, X.chime(1318, 1.2, .09))]

# =================================================================== 3/1  CFD
def squig(pg, x0, x1, y, sd, p=1., amp=6., w=5, ph=0.):
    pts = [(x0 + q, y + amp * math.sin(q / 9.5 + ph)) for q in np.linspace(0, x1 - x0, max(8, int((x1 - x0) / 7)))]
    pg.stroke(pts, w, 'k', p, sd, wa=1.4)

def sc_contract(pg, u, D, b, sd):
    tc = mk(b, 'cfd', .1); tk = mk(b, 'contract', .35); tbr = mk(b, 'broker', .65); tm = mk(b, 'metal', .9)
    k = eout(clamp((u - .03) / .5)); rot = -.07 * (1 - k) + ring(u, .53, .022, 12, 5)
    def sheet(p):
        p.stroke(box_loop((275, 438, 805, 1082), sd + 1, 3), 9, 'k', 1., sd + 1, wa=.6, tin=.01, tout=.01)
        p.hand('k', 540, 668, 'contract', 'serif', 76, 700, rot=-1, seed=sd + 2, jit=.5, a=pn(u, tk - .05, tk + .2))
        for i, (a_, b_) in enumerate(((340, 742), (338, 706), (342, 640))):
            squig(p, a_, b_, 740 + 52 * i, sd + 3 + i, pn(u, tk + .15 + .14 * i, tk + .45 + .14 * i), ph=i)
        p.stroke([(326, 992), (492, 990)], 6, 'k', 1., sd + 7, wa=.3); p.stroke([(588, 992), (756, 990)], 6, 'k', 1., sd + 8, wa=.3)
        p.hand('k', 409, 1036, 'you', 'serif-i', 54, 600, rot=-1, seed=sd + 9, jit=.8, a=1.)
        p.hand('k', 672, 1036, 'broker', 'serif-i', 54, 600, rot=-1, seed=sd + 10, jit=.8, a=1.)
        for j, x in enumerate((346, 606)):
            t_ = tbr - .2 + .4 * j
            pts = [(x + q, 958 - 26 * math.sin(q / 13 + j) * math.exp(-q / 210) - 12 * math.sin(q / 5.5 + 2 * j) * (q < 60 + 20 * j)) for q in np.linspace(0, 124 - 12 * j, 60)]
            p.stroke(pts, 6, 'k', pn(u, t_, t_ + .42, ease), sd + 11 + j, wa=.8)
    xform(pg, sheet, 540, 760, rot=rot, dy=-110 * (1 - k), a=pn(u, .03, .2))
    slam(pg, u, tc, lambda p: slab_word(p, 540, 548, 'CFD', 140, 1, 1, sd + 13, -4, pad=40), 540, 548, .17, 1.25)
    ingot_out(pg, 402, 1262, 178, sd + 14, pn(u, tm - .55, tm - .15), 8)
    if u > tm: pg.cross(402, 1214, 66, pn(u, tm, tm + .34), 12, 'k', sd + 15)
    note(pg, 648, 1216, 'no metal', 80, sd + 16, a=pn(u, tm + .1, tm + .35))
def cue_contract(D, b, sd):
    tc = mk(b, 'cfd', .1); tk = mk(b, 'contract', .35); tbr = mk(b, 'broker', .65); tm = mk(b, 'metal', .9)
    return [(.03, page(.14, sd)), (tc, X.hlswipe(.16, .11, sd)), (tc + .02, X.stamp(.75, 58))] + [(tk + .15 + .14 * i, X.scratch(.28, 2000, 7000, .05, 22., sd + i)) for i in range(3)] + \
           [(tbr - .2, X.scratch(.42, 2400, 8000, .09, 0, sd + 5)), (tbr + .2, X.scratch(.42, 2200, 7600, .09, 0, sd + 6)), (tm - .5, X.scratch(.38, 1500, 5000, .05, 0, sd + 7)),
            (tm, X.scratch(.16, 1500, 6500, .14, 0, sd + 8)), (tm + .17, X.scratch(.16, 1500, 6500, .14, 0, sd + 9)), (tm + .34, X.thud(70, .4, .4))]

def moon_shape(p, x, y, r):
    p.d['k'].ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    p.d['k'].ellipse([(x - r * .42) * S, (y - r * 1.3) * S, (x + r * 1.44) * S, (y + r * .56) * S], fill=0)
def night_times(b):
    to = mk(b, 'overnight', .2); te = mk(b, 'every', .75)
    step = max(.3, (te - to) / 3.4)
    return [to + step * i for i in range(3)] + [te, te + .34]
def sc_nights(pg, u, D, b, sd):
    ts = night_times(b)
    kick(pg, u, 'held overnight', sd)
    r = random.Random(sd)
    for i, t in enumerate(ts):
        x = 262 + 139 * i + r.uniform(-6, 6); y = 566 + r.uniform(-16, 16); rr = 38 + r.uniform(-4, 5)
        if u > t:
            k = grow(u, t, .28, 1.8)
            def md(p, x=x, y=y, rr=rr): moon_shape(p, x, y, rr)
            xform(pg, md, x, y, sx=k, sy=k, rot=-.3 * (1 - clamp(k)))
    pg.stroke([(446, 748), (446, 792)] + bezier((446, 792), (392, 800), (390, 852), 10) + [(392, 1150)] + bezier((392, 1150), (394, 1198), (446, 1198), 8) +
              [(636, 1200)] + bezier((636, 1200), (688, 1198), (688, 1150), 8) + [(690, 852)] + bezier((690, 852), (688, 800), (634, 792), 10) + [(634, 748)],
              10, 'k', pn(u, .1, .6, eout), sd + 2, wa=.5, tin=.01, tout=.01)
    pg.stroke([(422, 746), (658, 744)], 15, 'k', pn(u, .4, .6), sd + 3, wa=.3)
    for i, t in enumerate(ts):
        tc = t + .1
        if u < tc: continue
        q = ein(clamp((u - tc) / .24)); yl = 1164 - 45 * i; y = lerp(770, yl, q)
        if u > tc + .24: y += ring(u, tc + .24, -6, 30, 12)
        x = 540 + (-1) ** i * (8 + 4 * i)
        pg.d['g'].ellipse([(x - 96) * S, (y - 25) * S, (x + 96) * S, (y + 25) * S], fill=255)
        pg.circle(x, y, 96, 25, 1., 6, 'k', sd + 10 + i, turns=1.02)
    note(pg, 800, 1010, 'fees', 86, sd + 20, a=pn(u, ts[1], ts[1] + .3))
def cue_nights(D, b, sd):
    ts = night_times(b)
    o = [(.1, X.scratch(.5, 1600, 5600, .05, 0, sd))]
    for i, t in enumerate(ts): o += [(t, X.pop(380 + 40 * i, .09)), (t + .34, coin(1700 + 160 * i, .12)), (t + .34, ting(2000 + 130 * i, .05))]
    return o

def sc_stairs(pg, u, D, b, sd):
    tl = mk(b, 'longer', .2); ta = mk(b, 'adds', .75)
    kick(pg, u, 'the fees so far', sd)
    base = 1150
    pg.stroke([(178, base + 4), (902, base)], 10, 'k', pn(u, .05, .4), sd + 1, wa=.6)
    r = random.Random(sd)
    for i in range(6):
        x = 196 + 118 * i; h = 74 + 92 * i + (r.uniform(-14, 14) if i < 5 else 0)
        t = tl + .2 * i if i < 5 else ta
        k = grow(u, t, .4 if i < 5 else .5, 1.3 if i < 5 else 1.9)
        if k <= 0: continue
        hh = h * k; pts = [(x, base), (x + r.uniform(-3, 3), base - hh), (x + 92, base - hh + r.uniform(-3, 3)), (x + 92, base)]
        if i == 5: poly(pg, pts, 'g')
        pg.stroke(pts, 8, 'k', 1., sd + 2 + i, wa=.6, tin=.01, tout=.01)
    note(pg, 242, 1214, '1 night', 52, sd + 10, a=pn(u, tl + .1, tl + .35))
    note(pg, 830, 1214, 'months', 52, sd + 11, a=pn(u, ta + .2, ta + .45))
def cue_stairs(D, b, sd):
    tl = mk(b, 'longer', .2); ta = mk(b, 'adds', .75)
    return [(.05, X.scratch(.35, 1600, 5600, .05, 0, sd))] + [(tl + .2 * i + .12, wood(170 + 45 * i, .15, sd + i)) for i in range(5)] + [(ta, X.tick(900, .08)), (ta + .18, wood(440, .22, sd + 7)), (ta + .2, X.thud(58, .55, .5))]

SQ = 'my broker overnight rate'
def search_times(b): tc = mk(b, 'check', .1); to = mk(b, 'overnight', .45); return tc + .1, max(to + .35, tc + 1.15)
def sc_search(pg, u, D, b, sd):
    t0, t1 = search_times(b)
    kick(pg, u, 'before you hold it', sd)
    pg.stroke(rrect(178, 596, 902, 728, 66), 10, 'k', pn(u, .05, .45, eout), sd + 1, wa=.4, tin=.01, tout=.01)
    f = Fn('semi', fit(SQ, 'semi', None, 512, 50))
    n = int(len(SQ) * clamp((u - t0) / max(.3, t1 - t0 - .12)))
    typed = SQ[:n]
    if typed: pg.text('k', 228, 662 + f.size / S * .34, typed, f, 'ls')
    if u > .4 and (u < t1 or int(u * 3) % 2 == 0):
        cx = 228 + tw(typed, f) + 8
        pg.stroke([(cx, 632), (cx, 694)], 6, 'k', 1., sd + 2, wa=.1, boil=.1)
    press = 1 - .16 * math.sin(math.pi * clamp((u - t1) / .22))
    r = 50 * press * grow(u, .25, .3, 1.6)
    if r > 0:
        pg.d['g'].ellipse([(838 - r) * S, (662 - r) * S, (838 + r) * S, (662 + r) * S], fill=255)
        pg.circle(833, 657, 18 * press, 18 * press, 1., 7, 'k', sd + 3, turns=1.02)
        pg.stroke([(846, 670), (861, 685)], 8, 'k', 1., sd + 4, wa=.1)
    for j in range(3):
        tj = t1 + .25 + .2 * j; y = 812 + 138 * j
        if u > tj:
            squig(pg, 200, (640, 590, 660)[j], y, sd + 5 + 3 * j, pn(u, tj, tj + .3), amp=4, w=13, ph=j)
            squig(pg, 200, (846, 866, 806)[j], y + 46, sd + 6 + 3 * j, pn(u, tj + .08, tj + .38), ph=j + 1)
            squig(pg, 200, (712, 760, 668)[j], y + 86, sd + 7 + 3 * j, pn(u, tj + .16, tj + .46), ph=j + 2)
def cue_search(D, b, sd):
    t0, t1 = search_times(b); r = random.Random(sd)
    n = len(SQ); o = [(.05, X.scratch(.35, 1600, 5600, .06, 0, sd)), (.28, X.pop(600, .1))]
    o += [(t0 + (t1 - t0 - .12) * i / n, keyclick(.11 if SQ[i] != ' ' else .15, sd + i)) for i in range(n)]
    o += [(t1, clank(1500, .1, sd)), (t1 + .02, X.pop(900, .18))] + [(t1 + .25 + .2 * j, X.flick(.09, .09, 900 + 200 * j, 4200, sd + j)) for j in range(3)]
    return o + [(t1 + .9, X.chime(1175, 1.2, .09))]

# =================================================================== 4/1  miners
def legend(pg, u, t0, sd, y=1224):
    a = pn(u, t0, t0 + .3)
    if a <= 0: return
    pg.stroke([(268, y), (342, y - 4)], 13, 'g', 1., sd, wa=.5, a=a)
    pg.hand('k', 368, y, 'gold fund (GLD)', 'serif-i', 54, 600, rot=-.8, seed=sd + 1, anchor='lm', jit=.7, a=a)
    pg.stroke([(268, y + 66), (342, y + 62)], 13, 'k', 1., sd + 2, wa=.5, a=a)
    pg.hand('k', 368, y + 66, 'miners fund (GDX)', 'serif-i', 54, 600, rot=-.8, seed=sd + 3, anchor='lm', jit=.7, a=a)

def gline(pg, wp, p, ink, sd, w=14, vol=3.2):
    pts = bridge(wp, seed=sd, vol=vol, per=12); pg.stroke(pts, w, ink, p, sd, wa=.8, tin=.02, tout=.03)

def sc_rise(pg, u, D, b, sd):
    tg = mk(b, 'gold', .15); tn = mk(b, 'one', .4); tm = mk(b, 'miners', .65); ts = mk(b, 'seventy-six', .85)
    kick(pg, u, '5 years to August 2011', sd)
    pg.stroke([(198, 1124), (884, 1121)], 7, 'k', pn(u, .05, .4), sd + 1, wa=.6)
    kdot(pg, 232, 1118, 13, pn(u, .2, .35))
    note(pg, 248, 1152, '2006', 48, sd + 2, a=pn(u, .25, .5))
    note(pg, 750, 1152, '2011', 48, sd + 3, a=pn(u, .45, .7))
    g0, g1 = .35, max(tg + .8, tn + .25)
    gline(pg, [(232, 1118), (370, 1000), (480, 942), (600, 790), (750, 590)], pn(u, g0, g1, ease), 'g', 31)
    if u > g1:
        dot(pg, 750, 590, 19, grow(u, g1, .25, 2.2))
        slam(pg, u, g1, lambda p: p.text('k', 750, 526 + 30, '+183%', Fn('serif', 92, 700), 'ms'), 750, 526, .15, 1.25)
    m0, m1 = tm - .1, max(tm + .6, ts + .1)
    gline(pg, [(232, 1118), (370, 1080), (480, 1052), (600, 968), (750, 902)], pn(u, m0, m1, ease), 'k', 47, 11)
    if u > m1:
        kdot(pg, 750, 902, 15, pn(u, m1, m1 + .15))
        slam(pg, u, m1, lambda p: p.text('k', 752, 838 + 26, '+76%', Fn('serif', 80, 700), 'ms'), 752, 838, .15, 1.25)
    legend(pg, u, .2, sd + 9)
def cue_rise(D, b, sd):
    tg = mk(b, 'gold', .15); tn = mk(b, 'one', .4); tm = mk(b, 'miners', .65); ts = mk(b, 'seventy-six', .85)
    g0, g1 = .35, max(tg + .8, tn + .25); m0, m1 = tm - .1, max(tm + .6, ts + .1)
    return [(.05, X.tap(1300, .07, sd)), (g0, X.scratch(g1 - g0, 1900, 6800, .09, 0, sd)), (g1, X.pop(860, .2)), (g1 + .02, X.chime(1318, 1., .08)),
            (m0, X.scratch(m1 - m0, 1100, 4200, .08, 0, sd + 1)), (m1, X.pop(520, .18)), (m1 + .02, wood(200, .1, sd))]

def sc_drop(pg, u, D, b, sd):
    tf = mk(b, 'forty-three', .25); tm = mk(b, 'miners', .6); t7 = mk(b, 'seventy-seven', .8)
    kick(pg, u, 'the next four years', sd)
    pg.dashed([(196, 604), (884, 602)], 7, 'k', pn(u, .05, .45), sd + 1, dash=(22, 16))
    kdot(pg, 232, 604, 13, pn(u, .2, .35))
    note(pg, 250, 556, '2011', 48, sd + 2, a=pn(u, .25, .5))
    note(pg, 722, 556, '2015', 48, sd + 3, a=pn(u, .45, .7))
    g0, g1 = .3, tf + .2
    gline(pg, [(232, 604), (340, 628), (450, 720), (590, 752), (722, 862)], pn(u, g0, g1, ease), 'g', 53)
    if u > g1:
        dot(pg, 722, 862, 19, grow(u, g1, .25, 2.2))
        slam(pg, u, g1, lambda p: p.text('k', 838, 862 + 24, '−43%', Fn('serif', 72, 700), 'ms'), 838, 862, .15, 1.25)
    m0, m1 = max(g1 + .1, tm - .15), max(tm + .7, t7 + .05)
    gline(pg, [(232, 604), (340, 700), (450, 760), (590, 940), (722, 1066)], pn(u, m0, m1, lambda x: ein(x) * .4 + ease(x) * .6), 'k', 61, 11)
    if u > m1:
        kdot(pg, 722, 1066, 17, pn(u, m1, m1 + .12)); specks(pg, u, m1, 706, 1058, sd + 4, n=4, spread=46)
        slam(pg, u, m1, lambda p: p.text('k', 842, 1066 + 28, '−77%', Fn('serif', 80, 700), 'ms'), 842, 1066, .15, 1.3)
    legend(pg, u, .2, sd + 9)
def cue_drop(D, b, sd):
    tf = mk(b, 'forty-three', .25); tm = mk(b, 'miners', .6); t7 = mk(b, 'seventy-seven', .8)
    g0, g1 = .3, tf + .2; m0, m1 = max(g1 + .1, tm - .15), max(tm + .7, t7 + .05)
    return [(.05, X.scratch(.4, 1900, 6500, .05, 16., sd)), (g0, X.scratch(g1 - g0, 1500, 5500, .09, 0, sd + 1)), (g1, X.thud(84, .4, .45)), (g1, X.tap(900, .07, sd)),
            (m0, X.scratch(m1 - m0, 700, 2800, .12, 0, sd + 2)), (m1, X.thud(46, .75, .65)), (m1, crack(.14, sd))]

def weights_times(b): return mk(b, 'costs', .25), mk(b, 'debt', .5), mk(b, 'company', .75)
def sc_weights(pg, u, D, b, sd):
    ts = weights_times(b)
    kick(pg, u, 'miners also carry', sd)
    off = sum((46 * eout(clamp((u - t) / .14)) + ring(u, t + .1, 20, 17, 5)) if u > t else 0. for t in ts)
    pg.stroke([(442, 480), (640, 478)], 14, 'k', pn(u, .05, .25), sd + 1, wa=.4)
    top, hook = 484, 562 + off
    n = 9; zig = [(540, top)] + [(540 + (34 if i % 2 else -34), lerp(top + 14, hook - 16, (i + .5) / n)) for i in range(n)] + [(540, hook)]
    pg.stroke(zig, 8, 'k', pn(u, .1, .4), sd + 2, wa=.2, tin=.01, tout=.01)
    nug = [(470, 614), (488, 590), (532, 576), (582, 586), (620, 612), (610, 658), (566, 682), (505, 674), (474, 650)]
    nug = [(x, y + off) for x, y in nug]
    poly(pg, nug, 'g', int(255 * pn(u, .2, .35)))
    pg.stroke(nug + [nug[0]], 9, 'k', pn(u, .2, .5), sd + 3, wa=.6, tin=.01, tout=.01)
    pg.stroke([(510, 618 + off), (540, 600 + off), (578, 612 + off)], 5, 'k', pn(u, .4, .55), sd + 4, wa=.3)
    pg.stroke([(540, hook), (540, 578 + off)], 8, 'k', pn(u, .3, .45), sd + 5, wa=.1)
    for j, (lab, wd, t) in enumerate((('costs', 262, ts[0]), ('debt', 236, ts[1]), ('company risk', 446, ts[2]))):
        if u < t - .16: continue
        k = eout(clamp((u - t + .16) / .18)); yc = 778 + 132 * j + off + 70 * (1 - k)
        sw = ring(u, t + .02, .08 * (1 if j % 2 else -1), 11, 3.5)
        def wt(p, yc=yc, wd=wd, lab=lab, j=j):
            body = [(540 - wd / 2 + 24, yc - 46), (540 + wd / 2 - 24, yc - 44), (540 + wd / 2, yc + 48), (540 - wd / 2, yc + 46)]
            poly(p, body, 'k', 0); p.stroke(body + [body[0]], 10, 'k', 1., sd + 10 + j, wa=.5, tin=.01, tout=.01)
            p.stroke([(540, yc - 48), (540, yc - 84)], 8, 'k', 1., sd + 14 + j, wa=.1)
            p.hand('k', 540, yc + 2, lab, 'serif', 60, 700, rot=-.8, seed=sd + 18 + j, jit=.4)
        xform(pg, wt, 540, yc - 84, rot=sw, a=pn(u, t - .16, t - .06))
def cue_weights(D, b, sd):
    ts = weights_times(b)
    o = [(.05, X.tap(1300, .07, sd)), (.1, X.scratch(.3, 1600, 5600, .05, 0, sd))]
    for j, t in enumerate(ts): o += [(t, clank(760 - 150 * j, .18, sd + j)), (t + .08, boing(280 - 55 * j, .5, .1)), (t + .02, X.thud(92 - 16 * j, .3 + .08 * j, .4))]
    return o

def sc_pointer(pg, u, D, b, sd):
    tw_ = mk(b, 'which', .35); to = mk(b, 'own', .85)
    kick(pg, u, 'check your holdings', sd)
    k1 = grow(u, .12, .35, 1.6)
    if k1 > 0: ingot2(pg, 318, 760, 226 * k1, ring(u, .5, .04, 14, 6), 'g')
    note(pg, 318, 834, 'gold', 76, sd + 2, a=pn(u, .3, .55), kind='serif', wght=700)
    if u > .3: xform(pg, lambda p: pick(p, (696, 790), 176, 33, sd + 3, .76), 696, 790, a=pn(u, .3, .55))
    note(pg, 764, 834, 'miners', 76, sd + 5, a=pn(u, .45, .7), kind='serif', wght=700)
    t0 = max(.55, tw_ - .35)
    th = -.68 if u < t0 else -.68 * math.cos(2 * math.pi * .95 * (u - t0)) * math.exp(-(u - t0) * 1.15)
    px, py, L = 540, 1152, 232
    tip = (px + L * math.sin(th), py - L * math.cos(th))
    if u > .45: pg.arrow((px, py), tip, 0., pn(u, .45, .75, eout), 14, 'k', sd + 6, head=44)
    kdot(pg, px, py, 22, pn(u, .45, .6))
    pg.circle(px, py, 250, 250, 1., 5, 'k', sd + 7, turns=.19, t0=math.radians(-124), a=pn(u, .5, .8) * .9)
    tq = max(to + .15, t0 + 1.4)
    slam(pg, u, tq, lambda p: p.text('k', 540, 1232 + 46, '?', Fn('serif', 120, 700), 'ms'), 540, 1240, .16, 1.4)
def cue_pointer(D, b, sd):
    tw_ = mk(b, 'which', .35); to = mk(b, 'own', .85); t0 = max(.55, tw_ - .35); tq = max(to + .15, t0 + 1.4)
    o = [(.12, X.pop(560, .13)), (.3, X.tap(1200, .05, sd)), (.45, X.scratch(.3, 1800, 6300, .05, 0, sd))]
    o += [(t0 + j / .95 / 2, wood(330 - 30 * j, .16 * .72 ** j, sd + j)) for j in range(1, 5)]
    return o + [(tq, X.pop(720, .2)), (tq + .02, X.thud(72, .4, .4))]

# =================================================================== 5/1  tax
def _row(pg, u, b, sd):
    tg = mk(b, 'gold', .35); tf = mk(b, 'funds', .6)
    pg.stroke([(170, 1064), (912, 1060)], 16, 'k', pn(u, .05, .4), sd + 2, wa=.5)
    for j, x in enumerate((244, 838)): pg.stroke([(x, 1072), (x, 1132), (x + (44 if j == 0 else -44), 1072)], 8, 'k', pn(u, .25 + .08 * j, .45 + .08 * j), sd + 3 + j, wa=.4)
    a1 = pn(u, .25, .45); dy1 = -30 * (1 - eout(clamp((u - .25) / .25))) + ring(u, .5, 4, 28, 10)
    if a1 > 0:
        def frame(p):
            p.stroke(box_loop((188, 876, 330, 1052), sd + 5, 3), 11, 'k', 1., sd + 5, wa=.5, tin=.01, tout=.01)
            p.stroke(box_loop((208, 896, 310, 1032), sd + 6, 2), 4, 'k', 1., sd + 6, wa=.3, tin=.01, tout=.01)
            p.stroke([(210, 1010), (248, 950), (268, 984), (286, 962), (308, 1006)], 6, 'k', 1., sd + 7, wa=.4)
            kdot(p, 282, 928, 11, 1.)
        xform(pg, frame, 259, 964, dy=dy1, a=a1)
    a2 = pn(u, .45, .65); dy2 = -34 * (1 - eout(clamp((u - .45) / .25))) + ring(u, .7, 4, 30, 10)
    if a2 > 0:
        def vase(p):
            L = [(386, 892), (398, 924), (372, 968), (366, 1006), (388, 1052)]; R = [(440, 892), (428, 924), (456, 968), (462, 1006), (440, 1052)]
            p.stroke([(378, 890), (448, 890)], 10, 'k', 1., sd + 8, wa=.3); p.stroke(L, 9, 'k', 1., sd + 9, wa=.4); p.stroke(R, 9, 'k', 1., sd + 10, wa=.4)
            p.stroke([(388, 1052), (440, 1052)], 9, 'k', 1., sd + 11, wa=.2); p.stroke([(376, 966), (452, 970)], 5, 'k', 1., sd + 12, wa=.6)
        xform(pg, vase, 413, 972, dy=dy2, a=a2)
    tl = drop_ingot(pg, u, tg - .25, 586, 1052, 224, sd + 13, fall=190, fade=.08)
    specks(pg, u, tl, 500, 1046, sd + 14, n=3, spread=44); specks(pg, u, tl, 672, 1046, sd + 15, n=3, spread=44)
    if u > tf - .2:
        k = ein(clamp((u - tf + .2) / .22))
        def cert(p):
            p.stroke(box_loop((722, 884, 884, 1052), sd + 16, 2.5), 8, 'k', 1., sd + 16, wa=.5, tin=.01, tout=.01)
            p.text('k', 803, 938, 'FUND', Fn('serif', 46, 700), 'ms')
            for i in range(3): squig(p, 742, (866, 850, 832)[i], 968 + 27 * i, sd + 17 + i, amp=3, w=4, ph=i)
        xform(pg, cert, 803, 1052, dy=-170 * (1 - k), rot=ring(u, tf + .02, .07, 14, 6), a=pn(u, tf - .2, tf - .1))

def sc_shelf(pg, u, D, b, sd):
    tc = mk(b, 'collectibles', .9)
    kick(pg, u, 'in the US', sd, 430, size=96)
    note(pg, 540, 552, 'how the IRS sees it', 72, sd + 1, a=pn(u, .2, .45))
    tp = Page(pg.bs); _row(tp, u, b, sd)
    M = np.float32([[1.12, 0, (1 - 1.12) * 540 * S], [0, 1.12, (1150 - 1.12 * 1062) * S]])
    for ink in ('k', 'g'):
        arr = np.asarray(tp.m[ink])
        if arr.any(): pg.m[ink].paste(255, (0, 0), Image.fromarray(cv2.warpAffine(arr, M, (W * S, H * S), flags=cv2.INTER_LINEAR)))
    if u > tc:
        kk = pn(u, tc, tc + .14, eout); f = Fn('serif', fit('COLLECTIBLE', 'serif', 700, 580, 104), 700)
        def st(p):
            p.stroke(box_loop((214, 690, 866, 822), sd + 20, 4), 11, 'k', 1., sd + 20, wa=.9, tin=.01, tout=.01)
            p.text('k', 540, 756 + 34, 'COLLECTIBLE', f, 'ms')
        xform(pg, st, 540, 756, sx=lerp(1.35, 1, kk), sy=lerp(1.35, 1, kk), rot=-.07)
def cue_shelf(D, b, sd):
    tg = mk(b, 'gold', .35); tf = mk(b, 'funds', .6); tc = mk(b, 'collectibles', .9)
    return [(.05, X.scratch(.35, 1500, 5200, .06, 0, sd)), (.5, wood(240, .14, sd)), (.7, wood(310, .14, sd + 1)), (tg + .15, wood(130, .24, sd + 2)), (tg + .16, clank(520, .09, sd)),
            (tf - .2, page(.1, sd)), (tf + .02, wood(200, .13, sd + 3)), (tc + .1, X.thud(56, .65, .55)), (tc + .1, X.stamp(.85, 48))]

def sc_rates(pg, u, D, b, sd):
    t28 = mk(b, 'twenty-eight', .4); ts = mk(b, 'stocks', .75); t20 = mk(b, 'twenty', .9)
    kick(pg, u, 'top rate, held over a year', sd)
    base = 1150
    pg.stroke([(198, base + 3), (884, base)], 9, 'k', pn(u, .05, .4), sd + 1, wa=.6)
    t0 = max(.4, mk(b, 'top', .25) - .5); dur = max(.85, t28 + .2 - t0)
    h = 500 * over(clamp((u - t0) / dur), .5) if u > t0 else 0.
    if h > 6:
        poly(pg, [(270, base), (270, base - h), (450, base - h + 2), (450, base)], 'g')
        pg.stroke([(270, base), (270, base - h), (450, base - h + 2), (450, base)], 7, 'k', 1., sd + 2, wa=.5, tin=.01, tout=.01)
        v = int(round(28 * eout2(clamp((u - t0) / (dur * .92)))))
        pg.text('k', 360, base - h - 30, f'{v}%', Fn('serif', 112, 700), 'ms', a=pn(u, t0, t0 + .15))
    t1 = ts - .1; h2 = 357 * grow(u, t1, max(.45, t20 - t1), 1.2)
    if h2 > 6:
        pg.stroke([(630, base), (630, base - h2), (810, base - h2 + 2), (810, base)], 9, 'k', 1., sd + 3, wa=.6, tin=.01, tout=.01)
        hatch(pg, 640, base - h2 + 10, 800, base - 8, sd + 4, p=pn(u, t1 + .25, t1 + .65), gap=30, w=4)
        v = int(round(20 * eout(clamp((u - t1) / .5))))
        pg.text('k', 720, base - h2 - 30, f'{v}%', Fn('serif', 96, 700), 'ms', a=pn(u, t1, t1 + .15))
    note(pg, 360, 1214, 'gold', 72, sd + 5, a=pn(u, .2, .45), kind='serif', wght=700)
    note(pg, 720, 1214, 'stocks', 72, sd + 6, a=pn(u, .35, .6), kind='serif', wght=700)
def cue_rates(D, b, sd):
    t28 = mk(b, 'twenty-eight', .4); ts = mk(b, 'stocks', .75); t20 = mk(b, 'twenty', .9); t0 = max(.4, mk(b, 'top', .25) - .5); t1 = ts - .1
    dur = max(.85, t28 + .2 - t0)
    return [(.05, X.tap(1300, .07, sd))] + cue_roll(t0, t0 + dur * .92, sd, 12) + [(t0 + dur, X.thud(68, .55, .55)), (t0 + dur + .02, X.stamp(.55, 62))] + \
           [(t1 + .08 * j, X.tap(800 + 45 * j, .06, sd + 20 + j)) for j in range(5)] + [(max(t1 + .5, t20), wood(170, .2, sd))]

def board(p, txt, x0, x1, y, right, sd):
    h = 50
    pts = [(x0, y - h), (x1 - 46, y - h + 2), (x1, y), (x1 - 46, y + h), (x0 + 2, y + h - 2)] if right else [(x1, y - h), (x0 + 46, y - h + 2), (x0, y), (x0 + 46, y + h), (x1 - 2, y + h - 2)]
    poly(p, pts, 'k', 0); p.stroke(pts + [pts[0]], 9, 'k', 1., sd, wa=.6, tin=.01, tout=.01)
    p.hand('k', (x0 + x1) / 2 + (-12 if right else 12), y, txt, 'serif', 66, 700, rot=-.8, seed=sd + 1, jit=.4)
def post_times(b): return mk(b, 'tax', .2), mk(b, 'choose', .55), mk(b, 'own', .8)
def sc_post(pg, u, D, b, sd):
    tt, tch, to = post_times(b)
    kick(pg, u, 'before you choose', sd)
    pg.stroke([(392, 1232), (690, 1229)], 10, 'k', pn(u, .05, .3), sd + 1, wa=.7)
    r = random.Random(sd)
    for i in range(6): x = 400 + 52 * i + r.uniform(-8, 8); pg.stroke([(x, 1234), (x - 16, 1258 + r.uniform(-6, 6))], 5, 'k', pn(u, .2 + .03 * i, .35 + .03 * i), sd + 20 + i, wa=.2)
    pg.stroke([(542, 1230), (538, 548)], 20, 'k', pn(u, .1, .6, eout), sd + 2, wa=.6)
    for j, (txt, x0, x1, y, right, t) in enumerate((('coins', 512, 826, 626, True, tt), ('bars', 252, 566, 760, False, tch), ('funds', 512, 826, 894, True, to))):
        if u < t - .2: continue
        k = over(clamp((u - t + .2) / .34), 1.7)
        xform(pg, lambda p, txt=txt, x0=x0, x1=x1, y=y, right=right, j=j: board(p, txt, x0, x1, y, right, sd + 30 + 3 * j), 540, y, sx=max(.04, k), rot=ring(u, t + .12, .035 * (-1) ** j, 14, 5), a=pn(u, t - .2, t - .12))
    t_tag = .55
    if u > t_tag:
        sw = .5 * math.cos(2 * math.pi * 1.1 * (u - t_tag)) * math.exp(-(u - t_tag) * 1.6)
        def tg(p):
            p.stroke([(540, 978), (442, 1036)], 5, 'k', 1., sd + 40, wa=.3)
            pts = [(380, 1056), (442, 1028), (506, 1054), (502, 1152), (382, 1150)]
            poly(p, pts, 'g'); p.stroke(pts + [pts[0]], 7, 'k', 1., sd + 41, wa=.5, tin=.01, tout=.01)
            p.circle(442, 1056, 8, 8, 1., 4, 'k', sd + 42, turns=1.)
            p.text('k', 442, 1122, 'tax?', Fn('serif', 56, 700), 'ms')
        xform(pg, tg, 540, 978, sx=1.24, sy=1.24, rot=sw, a=pn(u, t_tag, t_tag + .15))
    kdot(pg, 540, 978, 11, pn(u, .5, .65))
def cue_post(D, b, sd):
    tt, tch, to = post_times(b)
    o = [(.05, X.scratch(.3, 1500, 5200, .05, 0, sd)), (.1, X.thud(100, .2, .2)), (.55, creak(.5, 210, .06, sd)), (.56, X.flick(.08, .08, 800, 3200, sd))]
    for j, t in enumerate((tt, tch, to)): o += [(t + .02, wood(210 + 60 * j, .22, sd + j)), (t + .14, X.tick(1800 + 200 * j, .05))]
    return o + [(to + .55, X.chime(880, 1.2, .09))]

# =================================================================== 6/1  coin premium
def sc_stack4(pg, u, D, b, sd):
    tm = mk(b, 'more', .25); tg = mk(b, 'gold', .55)
    kick(pg, u, 'what you pay', sd)
    base = 1166
    pg.stroke([(250, base + 4), (832, base + 1)], 10, 'k', pn(u, .05, .35), sd + 1, wa=.6)
    h = 372 * grow(u, .12, .6, 1.1)
    if h > 6:
        pts = [(400, base), (400, base - h), (680, base - h + 2), (680, base)]
        poly(pg, pts, 'g'); pg.stroke(pts, 8, 'k', 1., sd + 2, wa=.5, tin=.01, tout=.01)
    note(pg, 540, 982, 'gold inside', 66, sd + 3, a=pn(u, tg - .2, tg + .1), width=250, kind='serif', wght=700)
    tl = tm + .22
    if u > tm - .08:
        yb = base - 372; yy = lerp(yb - 150 - 12 * math.sin(math.pi * clamp((u - tm + .08) / .12)), yb, ein(clamp((u - tm - .02) / .2)))
        sq = 1 - ring(u, tl, .1, 24, 10)
        def mb(p):
            p.stroke(box_loop((402, yy - 134, 678, yy - 4), sd + 4, 2.5), 9, 'k', 1., sd + 4, wa=.6, tin=.01, tout=.01)
            hatch(p, 412, yy - 126, 668, yy - 12, sd + 5, p=1., gap=30, w=4)
        xform(pg, mb, 540, yy, sx=2 - sq, sy=sq, a=pn(u, tm - .08, tm + .02))
        specks(pg, u, tl, 678, yb - 4, sd + 7, n=3, spread=46)
    note(pg, 252, 724, 'markup', 76, sd + 8, a=pn(u, tl + .1, tl + .35), width=190)
    if u > tl + .3: pg.stroke([(364, 726), (394, 724)], 7, 'k', pn(u, tl + .3, tl + .45), sd + 9, wa=.2)
    tb = max(tl + .5, tg + .2)
    if u > tb:
        top = base - 372 - 134
        pg.stroke([(708, top), (736, top + 8), (736, base - 8), (708, base)], 8, 'k', pn(u, tb, tb + .45, eout), sd + 10, wa=.4)
        note(pg, 840, (top + base) / 2, 'you', 66, sd + 11, a=pn(u, tb + .25, tb + .5))
        note(pg, 840, (top + base) / 2 + 76, 'pay', 66, sd + 12, a=pn(u, tb + .3, tb + .55))
def cue_stack4(D, b, sd):
    tm = mk(b, 'more', .25); tg = mk(b, 'gold', .55); tl = tm + .22; tb = max(tl + .5, tg + .2)
    return [(.05, X.tap(1300, .07, sd)), (.12, pour(.6, .09, sd)), (tm - .08, X.tick(700, .08)), (tl, wood(95, .3, sd)), (tl, X.thud(52, .6, .55)), (tg - .2, X.tap(1500, .06, sd)),
            (tl + .3, X.tap(1100, .05, sd + 1)), (tb, X.scratch(.45, 1800, 6600, .08, 0, sd + 2)), (tb + .3, X.tap(900, .06, sd + 3))]

def sc_sellback(pg, u, D, b, sd):
    td = mk(b, 'dealers', .35); tu = mk(b, 'under', .85)
    kick(pg, u, 'selling it back', sd)
    pg.dashed([(188, 742), (892, 740)], 8, 'k', pn(u, .05, .5), sd + 1, dash=(24, 16))
    note(pg, 420, 672, "the gold's value", 80, sd + 2, a=pn(u, .3, .55), width=470)
    pg.stroke([(170, 1146), (912, 1142)], 13, 'k', pn(u, .1, .4), sd + 3, wa=.6)
    t0 = max(.35, td - .45)
    x = 262 + 500 * ease(clamp((u - t0) / .8)) - 20 * math.sin(math.pi * clamp((u - t0 + .18) / .18)) + ring(u, t0 + .8, 12, 16, 6)
    if u > .3: coin_face(pg, x, 1060, 80, sd + 4, (x - 262) / 80, '1 oz', fill=False, a=pn(u, .3, .45))
    ta = tu - .62
    if u > ta:
        q = back(clamp((u - ta) / .62), .12, .25)
        yy = 852 + ring(u, tu, 9, 20, 8); xx = lerp(1330, 636, q)
        slab_word(pg, xx, yy, 'THE OFFER', fit('THE OFFER', 'serif', 700, 390, 100), pn(u, ta, ta + .15), pn(u, ta, ta + .15), sd + 5, -3, pad=28)
    if u > tu + .12: pg.arrow((880, 748), (880, 884), 0., over(clamp((u - tu - .12) / .3), 1.2), 9, 'k', sd + 6, head=28)
    note(pg, 496, 928, 'a little under', 80, sd + 7, a=pn(u, tu + .15, tu + .4))
def cue_sellback(D, b, sd):
    td = mk(b, 'dealers', .35); tu = mk(b, 'under', .85); t0 = max(.35, td - .45); ta = tu - .62
    return [(.05, X.scratch(.45, 1900, 6500, .05, 16., sd)), (.3, coin(2000, .06)), (t0, X.scratch(.8, 500, 2200, .07, 0, sd + 1)), (t0 + .82, coin(1700, .12)),
            (ta, X.hlswipe(.16, .09, sd)), (ta + .15, X.scratch(.35, 800, 3000, .07, 0, sd + 2)), (tu, X.thud(78, .45, .45)), (tu, X.stamp(.55, 66)), (tu + .14, X.tap(650, .09, sd))]

def arc_pts(cx, cy, r, a0, a1, n=40):
    return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
def arrow_arc(pg, cx, cy, r, a0, a1, p, sd, w=12):
    if p <= 0: return
    pts = arc_pts(cx, cy, r, a0, a1); pg.stroke(pts, w, 'k', min(1, p / .9), sd, wa=.8, tout=.02)
    if p > .9:
        (x1, y1), (x0, y0) = pts[-1], pts[-4]; ang = math.atan2(y1 - y0, x1 - x0); hp = clamp((p - .9) / .1)
        for sg in (-1, 1):
            a2 = ang + math.pi + sg * .52; pg.stroke([(x1, y1), (x1 + 40 * math.cos(a2) * hp, y1 + 40 * math.sin(a2) * hp)], w, 'k', 1., sd + 3 + sg, wa=.3, tin=.01, tout=.2)
def sc_loop(pg, u, D, b, sd):
    t5 = mk(b, 'five', .25); ts = mk(b, 'small', .7)
    kick(pg, u, 'buy, then sell back', sd)
    cx, cy, R = 540, 778, 214
    a1 = pn(u, .1, .65, ease); a2 = pn(u, .7, min(t5 + .1, 1.5), ease)
    arrow_arc(pg, cx, cy, R, 202, 334, a1, sd + 2); arrow_arc(pg, cx, cy, R, 22, 154, a2, sd + 6)
    note(pg, 540, 516, 'buy', 76, sd + 8, a=pn(u, .2, .45), kind='serif', wght=700)
    note(pg, 540, 1044, 'sell', 76, sd + 9, a=pn(u, .75, 1.0), kind='serif', wght=700)
    slam(pg, u, t5, lambda p: slab_word(p, 540, 778, '5%+', 128, 1, 1, sd + 10, -5, pad=30), 540, 778, .18, 1.3)
    if u > ts - .12:
        k = grow(u, ts - .12, .25, 2.0)
        coin_face(pg, 262, 1170, 42 * k, sd + 11, 0, '', fill=False)
    if u > ts + .2:
        pg.arrow((314, 1170), (386, 1170), 0., pn(u, ts + .2, ts + .4), 9, 'k', sd + 12, head=24)
        kk = over(clamp((u - ts - .35) / .3), 1.8)
        def tag_(p):
            pts = [(404, 1170), (456, 1108), (920, 1110), (918, 1234), (456, 1232)]
            p.stroke(pts + [pts[0]], 10, 'k', 1., sd + 13, wa=.6, tin=.01, tout=.01)
            p.circle(440, 1170, 10, 10, 1., 5, 'k', sd + 14, turns=1.)
            p.hand('k', 686, 1170, 'bigger markup', 'serif', hfit('bigger markup', 'serif', 66, 700, 408), 700, rot=-1, seed=sd + 15, jit=.4)
        if kk > 0: xform(pg, tag_, 412, 1170, sx=kk, sy=kk, rot=ring(u, ts + .65, .04, 13, 5))
def cue_loop(D, b, sd):
    t5 = mk(b, 'five', .25); ts = mk(b, 'small', .7)
    return [(.1, X.scratch(.55, 1200, 4800, .09, 0, sd)), (.62, X.tap(1500, .06, sd)), (.7, X.scratch(max(.3, min(t5 + .1, 1.5) - .7), 900, 3800, .09, 0, sd + 1)),
            (t5, X.stamp(.95, 56)), (t5, X.thud(58, .55, .5)), (ts - .1, ting(3400, .1)), (ts + .2, X.tick(2000, .06)), (ts + .36, X.thud(66, .55, .5)), (ts + .36, wood(150, .18, sd))]

def bubble(p, box, tail, sd, fill=False):
    x0, y0, x1, y1 = box; pts = rrect(x0, y0, x1, y1, 56)
    tx, ty, side = tail
    if fill:
        poly(p, pts, 'g'); poly(p, [(side - 34, y1 - 6), (tx, ty), (side + 30, y1 - 6)], 'g')
    p.stroke(pts, 9, 'k', 1., sd, wa=.6, tin=.01, tout=.01)
    p.d['k'].line([((side - 30) * S, y1 * S), ((side + 28) * S, y1 * S)], fill=0, width=14 * S)
    p.stroke([(side - 32, y1), (tx, ty), (side + 30, y1)], 9, 'k', 1., sd + 1, wa=.3, tin=.01, tout=.01)
def sc_ask(pg, u, D, b, sd):
    ta = mk(b, 'ask', .05); tb = mk(b, 'both', .3); tb2 = mk(b, 'buy', .75)
    kick(pg, u, 'ask the dealer', sd)
    k1 = over(clamp((u - ta - .05) / .34), 2.0) if u > ta + .05 else 0.
    if k1 > 0:
        def b1(p):
            bubble(p, (172, 556, 800, 756), (228, 828, 300), sd + 2)
            p.hand('k', 486, 656, "what's your price?", 'serif', hfit("what's your price?", 'serif', 74, 700, 552), 700, rot=-1, seed=sd + 4, jit=.4)
        xform(pg, b1, 228, 828, sx=k1, sy=k1, rot=ring(u, ta + .4, .03, 12, 5))
    t2 = max(ta + .65, tb - .1)
    k2 = over(clamp((u - t2) / .36), 2.0) if u > t2 else 0.
    if k2 > 0:
        def b2(p):
            bubble(p, (236, 886, 912, 1090), (856, 1164, 784), sd + 6, fill=True)
            p.hand('k', 574, 988, 'what will you pay back?', 'serif', hfit('what will you pay back?', 'serif', 74, 700, 600), 700, rot=-1, seed=sd + 8, jit=.4)
        xform(pg, b2, 856, 1164, sx=k2, sy=k2, rot=ring(u, t2 + .36, -.03, 12, 5))
    note(pg, 470, 1232, 'both, before you buy', 74, sd + 10, a=pn(u, tb2 - .15, tb2 + .15), width=600)
    if u > tb2 + .2: pg.under(182, 756, 1280, pn(u, tb2 + .2, tb2 + .6), 8, 'k', sd + 11, bow=4)
def cue_ask(D, b, sd):
    ta = mk(b, 'ask', .05); tb = mk(b, 'both', .3); tb2 = mk(b, 'buy', .75); t2 = max(ta + .65, tb - .1)
    return [(.05, X.tap(1300, .07, sd)), (ta + .08, X.pop(520, .2)), (ta + .4, X.tap(1800, .05, sd)), (t2 + .03, X.pop(820, .22)), (t2 + .36, X.tap(2100, .06, sd + 1)),
            (tb2 - .15, X.scratch(.3, 1800, 6500, .06, 0, sd)), (tb2 + .2, X.scratch(.4, 2000, 7000, .06, 0, sd + 1)), (tb2 + .6, X.chime(1397, 1.1, .09))]

# =================================================================== 7/1  2008
def sc_fall08(pg, u, D, b, sd):
    tf = mk(b, 'fell', .25); t30 = mk(b, 'thirty', .55)
    slam(pg, u, .05, lambda p: p.text('k', 540, 426 + 42, '2008', Fn('serif', 136, 700), 'ms'), 540, 426, .15, 1.2)
    A, B_ = (252, 660), (808, 1036)
    kdot(pg, *A, 17, pn(u, .2, .35))
    note(pg, 350, 592, '$1,011 · March', 58, sd + 2, a=pn(u, .3, .55), width=380, kind='serif', wght=700)
    pts = bridge([A, (340, 700), (420, 668), (520, 790), (610, 772), (700, 930), B_], seed=73, vol=4., per=12)
    t0 = max(.35, tf - .15)
    p = .52 * pn(u, t0, t0 + .5, ein) + .48 * pn(u, t0 + .68, t0 + 1.2, ein)
    pg.stroke(pts, 13, 'k', p, sd + 3, wa=.5, tin=.02, tout=.03)
    if p >= 1:
        t1 = t0 + 1.2
        kdot(pg, *B_, 17, 1.); pg.circle(*B_, 34, 34, pn(u, t1 + .05, t1 + .4), 6, 'k', sd + 4); specks(pg, u, t1, *B_, sd + 5, n=4, spread=56)
    note(pg, 730, 1128, '$712 · October', 58, sd + 6, a=pn(u, t0 + 1.2, t0 + 1.45), width=360, kind='serif', wght=700)
    ts = max(t30, t0 + 1.2)
    slam(pg, u, ts, lambda p: slab_word(p, 362, 1208, '−29.5%', 108, 1, 1, sd + 7, -4, pad=28), 362, 1208, .17, 1.3)
def cue_fall08(D, b, sd):
    tf = mk(b, 'fell', .25); t30 = mk(b, 'thirty', .55); t0 = max(.35, tf - .15); ts = max(t30, t0 + 1.2)
    return [(.05, X.stamp(.8, 54)), (.05, X.thud(60, .45, .45)), (.3, X.tap(1200, .06, sd)), (t0, X.scratch(.5, 900, 3600, .11, 0, sd)), (t0 + .5, X.thud(72, .4, .45)),
            (t0 + .68, X.scratch(.52, 700, 2800, .13, 0, sd + 1)), (t0 + 1.2, X.thud(48, .7, .6)), (ts + .02, X.hlswipe(.16, .1, sd)), (ts + .03, X.stamp(.7, 62))]

def sc_cash(pg, u, D, b, sd):
    tf = mk(b, 'failing', .2); ts = mk(b, 'sold', .6); tc = mk(b, 'cash', .9)
    kick(pg, u, 'banks were failing', sd)
    sh = ring(u, tf, 7, 44, 6) if u > tf else 0.
    def bank(p):
        p.stroke([(318, 602), (540, 492), (764, 600), (318, 602)], 10, 'k', 1., sd + 1, wa=.6, tin=.01, tout=.01)
        p.stroke([(330, 630), (752, 628)], 10, 'k', 1., sd + 2, wa=.4)
        for j, x in enumerate((372, 478, 604, 710)):
            p.stroke([(x - 18, 648), (x - 15, 758)], 8, 'k', 1., sd + 3 + j, wa=.4); p.stroke([(x + 18, 646), (x + 16, 757)], 8, 'k', 1., sd + 8 + j, wa=.4)
        p.stroke(box_loop((314, 768, 768, 806), sd + 12, 3), 9, 'k', 1., sd + 12, wa=.4, tin=.01, tout=.01)
    xform(pg, bank, 540, 806, dx=sh, a=pn(u, .08, .35))
    crk = [(566, 496), (542, 560), (576, 604), (530, 668), (560, 716), (524, 806)]
    pg.stroke(crk, 9, 'k', pn(u, tf, tf + .3, ein), sd + 13, wa=.3, tin=.01, tout=.2)
    specks(pg, u, tf + .28, 528, 806, sd + 14, n=5, spread=54)
    k1 = grow(u, .3, .35, 1.6); mv = 42 * eout(clamp((u - ts) / .35))
    if k1 > 0: ingot2(pg, 330 + mv, 1052, 222 * k1, ring(u, ts + .02, .05, 16, 6), 'g')
    note(pg, 358, 1124, 'gold', 76, sd + 15, a=pn(u, .45, .7), kind='serif', wght=700)
    if u > ts: pg.arrow((508, 1000), (604, 1000), -14, over(clamp((u - ts) / .3), 1.2), 10, 'k', sd + 16, head=30)
    for j, (dy, ang, dt) in enumerate(((-112, -.14, .2), (2, .05, .34), (114, -.04, .48))):
        t = ts + dt
        if u < t: continue
        k = eout(clamp((u - t) / .35)); x = lerp(620, 752 + 8 * j, k); y = 990 + dy * k - 40 * math.sin(math.pi * k)
        note_bill(pg, x, y, 196, sd + 20 + 3 * j, ang * k + ring(u, t + .35, .08, 14, 5), a=pn(u, t, t + .1))
    note(pg, 752, 1216, 'cash', 82, sd + 30, a=pn(u, tc, tc + .25), kind='serif', wght=700)
def cue_cash(D, b, sd):
    tf = mk(b, 'failing', .2); ts = mk(b, 'sold', .6); tc = mk(b, 'cash', .9)
    return [(.08, X.thud(90, .25, .25)), (tf, crack(.28, sd)), (tf + .02, creak(.45, 120, .07, sd)), (tf + .28, X.thud(56, .5, .45)), (.3, X.pop(480, .1)), (ts, X.scratch(.35, 600, 2500, .08, 0, sd))] + \
           [(ts + dt, page(.13 - .02 * j, sd + j, 600 + 200 * j, 3600 + 300 * j)) for j, dt in enumerate((.2, .34, .48))] + [(tc, coin(2100, .11)), (tc + .02, X.tap(1100, .06, sd))]

def sc_record(pg, u, D, b, sd):
    tb = mk(b, 'back', .15); tr = mk(b, 'record', .6)
    kick(pg, u, 'within a year', sd)
    pg.dashed([(188, 766), (892, 764)], 8, 'k', pn(u, .05, .45), sd + 1, dash=(24, 16))
    note(pg, 318, 716, 'the old high', 60, sd + 2, a=pn(u, .3, .55), width=270)
    kdot(pg, 224, 1112, 16, pn(u, .2, .35))
    note(pg, 318, 1174, 'Oct 2008', 58, sd + 3, a=pn(u, .3, .55))
    wp = [(224, 1112), (340, 1040), (420, 1062), (520, 950), (610, 966), (700, 838), (752, 764), (846, 668)]
    pts = bridge(wp, seed=19, vol=3.5, per=12)
    t0 = max(.35, tb - .1); t1 = max(t0 + .9, tr + .15)
    p = pn(u, t0, t1, ease)
    pg.stroke(pts, 13, 'k', p, sd + 4, wa=.5, tin=.02, tout=.03)
    tx = t0 + (t1 - t0) * .72
    if u > tx:
        kdot(pg, 752, 764, 18, grow(u, tx, .22, 2.4)); pg.circle(752, 764, 40, 40, pn(u, tx + .05, tx + .4), 7, 'k', sd + 5)
    note(pg, 808, 872, 'Oct 2009', 58, sd + 6, a=pn(u, tx + .15, tx + .4), width=200)
    ts = max(tr, tx + .1)
    slam(pg, u, ts, lambda q: slab_word(q, 540, 578, 'NEW RECORD', fit('NEW RECORD', 'serif', 700, 600, 112), 1, 1, sd + 7, -4, pad=34), 540, 578, .18, 1.25)
def cue_record(D, b, sd):
    tb = mk(b, 'back', .15); tr = mk(b, 'record', .6); t0 = max(.35, tb - .1); t1 = max(t0 + .9, tr + .15); tx = t0 + (t1 - t0) * .72; ts = max(tr, tx + .1)
    return [(.05, X.scratch(.4, 1900, 6500, .05, 16., sd)), (t0, pour(t1 - t0, .1, sd)), (t0, X.scratch(t1 - t0, 1900, 6800, .07, 0, sd + 1)), (tx, X.pop(900, .2)),
            (ts, X.stamp(.85, 58)), (ts, X.thud(62, .5, .45)), (ts + .12, X.chime(1568, 1.3, .12))]

def aside_times(b): return mk(b, 'cash', .2), mk(b, 'panic', .55), mk(b, 'sell', .85)
def sc_aside(pg, u, D, b, sd):
    tc, tp, ts = aside_times(b)
    kick(pg, u, 'keep some cash aside', sd)
    pg.stroke([(212, 766), (868, 762)], 13, 'k', pn(u, .05, .35), sd + 1, wa=.5)
    k = grow(u, .15, .4, 1.4)
    if k > 0: ingot2(pg, 420, 758, 256 * k, 0., 'g')
    t_tag = tp - .1
    if u > t_tag:
        sw = .55 * math.cos(2 * math.pi * 1.2 * (u - t_tag)) * math.exp(-(u - t_tag) * 1.8)
        def tg(p):
            p.stroke([(530, 690), (618, 634)], 5, 'k', 1., sd + 2, wa=.4)
            pts = [(596, 668), (622, 632), (888, 634), (886, 714), (622, 712)]
            poly(p, pts, 'k', 0); p.stroke(pts + [pts[0]], 8, 'k', 1., sd + 3, wa=.5, tin=.01, tout=.01)
            p.hand('k', 748, 673, 'not for sale', 'serif', 48, 700, rot=-1, seed=sd + 4, jit=.4)
        xform(pg, tg, 530, 690, rot=sw * .5, a=pn(u, t_tag, t_tag + .12))
    nt = [tc - .25, tc + .15, tc + .55]
    def notes_in(p):
        for j, t in enumerate(nt):
            if u < t or u > t + .6: continue
            q = clamp((u - t) / .55); x0 = (200, 880, 250)[j]
            x = lerp(x0, 540 + (j - 1) * 30, eout(q)); y = 856 - 60 * math.sin(math.pi * clamp(q * 1.2)) + 190 * ein(q)
            note_bill(p, x, y, 190, sd + 10 + 3 * j, (-.35, .3, -.2)[j] * (1 - q) + .06 * j)
    clip_draw(pg, notes_in, (160, 780, 920, 918))
    bump = sum(ring(u, t + .52, 6, 30, 11) for t in nt)
    y0 = 920 + bump
    pg.stroke([(348, y0), (350, 1186), (730, 1188), (732, y0)], 11, 'k', pn(u, .1, .5, eout), sd + 5, wa=.6, tin=.01, tout=.01)
    pg.stroke([(348, y0), (288, y0 - 46)], 9, 'k', pn(u, .4, .55), sd + 6, wa=.4); pg.stroke([(732, y0), (792, y0 - 46)], 9, 'k', pn(u, .4, .55), sd + 7, wa=.4)
    pg.stroke([(348, y0), (732, y0)], 9, 'k', pn(u, .35, .55), sd + 8, wa=.3)
    pg.hand('k', 540, 1066 + bump, 'cash', 'serif', 104, 700, rot=-1.2, seed=sd + 9, jit=.4, a=pn(u, .45, .7))
    note(pg, 540, 1246, 'so you never have to sell', 66, sd + 20, a=pn(u, ts - .25, ts + .1), width=760)
def cue_aside(D, b, sd):
    tc, tp, ts = aside_times(b)
    o = [(.05, X.scratch(.35, 1500, 5200, .05, 0, sd)), (.2, clank(640, .08, sd))]
    for j, t in enumerate((tc - .25, tc + .15, tc + .55)): o += [(t, page(.11, sd + j, 500 + 150 * j, 3200 + 300 * j)), (t + .52, wood(120 + 15 * j, .14, sd + j))]
    return o + [(tp - .08, X.tick(2300, .07)), (tp + .12, X.tick(2000, .05)), (ts - .25, X.scratch(.35, 2000, 7000, .06, 0, sd)), (ts + .2, X.chime(1046, 1.4, .1))]
