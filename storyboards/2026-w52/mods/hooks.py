"""Week 52 (25-31 Dec 2026): seven openings, each drawn for its topic and inked from frame 0, and seven closing pictures.
Closings time themselves on the voice (dv / segs), never on D, because the follow sign-off comes after them."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

def tline(pg, u, t0, x, y, txt, size, sd, ink='k'):
    """a bold serif line stamped onto the page"""
    slam(pg, u, t0, lambda p: p.text(ink, x, y + size * .31, txt, Fn('serif', size, 700), 'ms'), x, y, .15, 1.22)

def tslab(pg, u, t0, x, y, txt, size, sd, tilt=-5, pad=40):
    slam(pg, u, t0, lambda p: slab_word(p, x, y, txt, size, 1, 1, sd, tilt, pad=pad), x, y, .17, 1.2)

def thand(pg, u, t0, x, y, txt, size, sd, width=800, rot=-1.5):
    sz = hfit(txt, 'serif-i', size, 600, width)
    slam(pg, u, t0, lambda p: p.hand('k', x, y, txt, 'serif-i', sz, 600, rot=rot, seed=sd, jit=.8), x, y, .14, 1.16)

def cue_stamp0(sd, second=.14, slab=True):
    o = [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5))]
    if second is not None: o += [(second - .01, X.hlswipe(.16, .1, sd)) if slab else (second, X.tap(1300, .1, sd)), (second, X.stamp(.85, 57)), (second, X.thud(62, .45, .45))]
    return o

# =================================================================== 25/12  your stop: the price jumps the closed gap, straight through the stop line
G_PRE = bridge([(170, 830), (260, 862), (350, 845), (470, 905)], seed=251, vol=3., per=10)
G_X, G_Y0, G_Y1, G_STOP = 690, 905, 1175, 1010
def gap_dot_y(u, t0, lift=14., dur=.32):
    if u < t0: return G_Y0
    if u < t0 + .1: return G_Y0 - lift * eout((u - t0) / .1)
    return lerp(G_Y0 - lift, G_Y1, ein((u - t0 - .1) / dur))
def gap_pass_t(t0, lift=14., dur=.32): return t0 + .1 + dur * math.sqrt((G_STOP - G_Y0 + lift) / (G_Y1 - G_Y0 + lift))
def stop_line(pg, u, p, t_pass, sd, x0=170, x1=910, y=G_STOP, xc=G_X, amp=10.):
    pts = []
    for x in np.linspace(x0, x1, 80):
        off = ring(u, t_pass, amp, 34, 6.5) * math.exp(-((x - xc) / 110) ** 2)
        pts.append((x, y + off))
    pg.dashed(pts, 7, 'k', p, sd, dash=(20, 14))
def sc_h_gap(pg, u, D, b, sd):
    tslab(pg, u, 0., 540, 410, 'YOUR STOP', fit('YOUR STOP', 'serif', 700, 680, 180), sd, -5, 42)
    thand(pg, u, .12, 540, 600, 'may not fill where you set it', 72, sd + 1, 800)
    pg.stroke(G_PRE, 10, 'k', pn(u, .35, 1.05, ease), sd + 2)
    if u > 1.05: kdot(pg, *G_PRE[-1], 15, pn(u, 1.05, 1.18, eout))
    t0 = 1.35; tp = gap_pass_t(t0); tl = t0 + .42
    stop_line(pg, u, pn(u, .55, 1.0), tp, sd + 3)
    pg.hand('k', 170, 1062, 'your stop', 'serif-i', 50, 600, rot=-1, seed=sd + 4, anchor='lm', jit=.8, a=pn(u, .9, 1.15))
    pg.hand('k', 582, 870, 'closed', 'serif-i', 46, 600, rot=-2, seed=sd + 5, jit=.8, a=pn(u, 1.1, 1.3))
    if u > t0:
        yy = gap_dot_y(u, t0) + (ring(u, tl, -9, 20, 8) if u > tl else 0)
        kdot(pg, G_X, yy, 17, 1.)
        if u > tl:
            pg.circle(G_X, G_Y1, 34, 34, pn(u, tl + .05, tl + .4), 6, 'k', sd + 6)
            specks(pg, u, tl, G_X, G_Y1, sd + 7, n=4, spread=55)
            pg.stroke(bridge([(G_X, G_Y1), (790, 1150), (900, 1162)], seed=sd + 8, vol=2., per=10), 10, 'k', pn(u, tl + .25, tl + .8, ease), sd + 9)
def cue_h_gap(D, b, sd):
    t0 = 1.35; tp = gap_pass_t(t0); tl = t0 + .42
    return cue_stamp0(sd) + [(.36, X.tick(2600, .08)), (.58, X.tick(2450, .07)), (.83, X.tick(2700, .06)), (1.05, X.tick(2300, .08)), (1.1, X.tap(1200, .06, sd)),
            (t0, X.flick(.08, .06, 900, 3000, sd)), (tp, X.pop(430, .18)), (tl, X.thud(74, .5, .5)), (tl + .01, X.clink(2200, .08)), (tl + .25, X.scratch(.5, 1800, 6300, .06, 0, sd))]

# =================================================================== 26/12  same gold, four times the fee: two ingots drop, their price tags swing
def tag(pg, tx, ty, txt, sd, k=1.):
    pts = [(tx - 80 * k, ty + 34 * k), (tx, ty), (tx + 80 * k, ty + 34 * k), (tx + 78 * k, ty + 126 * k), (tx - 82 * k, ty + 124 * k), (tx - 80 * k, ty + 34 * k)]
    pg.stroke(pts, 7, 'k', 1., sd, wa=.6, tin=.01, tout=.01)
    pg.circle(tx, ty + 26 * k, 8 * k, 8 * k, 1., 4, 'k', sd + 1, turns=1.)
    pg.text('k', tx, ty + 84 * k + 18 * k, txt, Fn('serif', int(44 * k), 700), 'ms')
def sc_h_fee(pg, u, D, b, sd):
    tline(pg, u, 0., 540, 380, 'SAME GOLD', fit('SAME GOLD', 'serif', 700, 700, 160), sd)
    tslab(pg, u, .14, 540, 552, '4× THE FEE', fit('4× THE FEE', 'serif', 700, 600, 120), sd + 1, -4, 36)
    for j, (x, w, t0, txt, k) in enumerate(((320, 286, .45, '0.10%', 1.08), (752, 294, .62, '0.40%', 1.3))):
        tl = drop_ingot(pg, u, t0, x, 880, w, sd + 3 + j, fall=110, ink='k', outline=8, fade=.12, rock=.04)
        if u > tl + .05:
            hx = x + 66 * (1 if j else -1); sw = ring(u, tl + .05, .22 + .06 * j, 9 + j, 3.2)
            def dr(p, hx=hx, txt=txt, k=k, j=j):
                p.stroke([(hx, 880), (hx, 932)], 4, 'k', 1., sd + 9 + j, wa=.3)
                tag(p, hx, 932, txt, sd + 11 + j, k)
            xform(pg, dr, hx, 880, rot=sw, a=pn(u, tl + .05, tl + .2))
def cue_h_fee(D, b, sd):
    o = cue_stamp0(sd)
    for j, t0 in enumerate((.45, .62)):
        tl = t0 + .4; o += [(tl, X.thud(88 - 10 * j, .35, .4)), (tl + .01, coin(1900 + 300 * j, .09)), (tl + .2, X.tick(3200 + 300 * j, .05)), (tl + .55, X.tick(3000 + 200 * j, .04))]
    return o

# =================================================================== 27/12  this week: five day boxes, three rings
WEEK = [('MON', '28'), ('TUE', '29'), ('WED', '30'), ('THU', '31'), ('FRI', '1')]
def wx(j): return 210 + 165 * j
def weekrow(pg, u, t0, sd, y=830, alpha=1.):
    r = random.Random(sd)
    for j, (dn, d) in enumerate(WEEK):
        x = wx(j); tj = t0 + .1 * j + .04 * r.random()
        if u > tj: pg.stroke(box_loop((x - 50, y - 75, x + 50, y + 75), sd + j, 3.5), 7, 'k', pn(u, tj, tj + .28, eout), sd + j, wa=.8, tin=.01, tout=.01, a=alpha)
        pg.hand('k', x, y - 40, dn, 'serif-i', 38, 600, rot=-1, seed=sd + 10 + j, jit=.8, a=pn(u, tj + .1, tj + .3) * alpha)
        pg.hand('k', x, y + 22, d, 'serif', 70, 700, rot=-1, seed=sd + 20 + j, jit=.5, a=pn(u, tj + .14, tj + .34) * alpha)
RINGS = [(0, 1.0, 76, 104, -6, 1.1), (2, 1.24, 72, 98, 4, 1.14), (3, 1.42, 75, 106, -2, 1.08)]
def sc_h_week(pg, u, D, b, sd):
    tline(pg, u, 0., 540, 400, 'THIS WEEK', fit('THIS WEEK', 'serif', 700, 720, 170), sd)
    tslab(pg, u, .14, 540, 590, '3 DATES', fit('3 DATES', 'serif', 700, 500, 150), sd + 1, -5, 42)
    weekrow(pg, u, .4, sd + 2)
    for j, t, rx, ry, rot, turns in RINGS:
        pg.circle(wx(j), 830, rx, ry, pn(u, t, t + .32, eout), 8, 'k', sd + 40 + j, turns=turns, rot=rot)
    t = seg(b, 0)[1] - .5
    pg.hand('k', 540, 1060, 'can move gold', 'serif-i', 76, 600, rot=-1.5, seed=sd + 50, jit=.8, a=pn(u, max(1.7, t), max(1.7, t) + .3))
def cue_h_week(D, b, sd):
    o = cue_stamp0(sd) + [(.4 + .1 * j, X.flick(.07, .05, 700 + 120 * j, 3600, sd + j)) for j in range(5)]
    o += [(t, X.scratch(.32, 1600 + 300 * j, 6000 + 200 * j, .08, 0, sd + j)) for j, t, *_ in RINGS]
    return o

# =================================================================== 28/12  have to buy: an empty ingot fills with gold
def fill_ingot(pg, cx, cy, w, level, t_wave, u, sd, ink='g', inset=9, amp=9.):
    """gold fill of an ingot outline up to `level` (0-1 of its height), the surface sloshing and settling"""
    if level <= 0: return
    k = w / 76; h = 40 * k; yb = cy - inset; yt = cy - h + inset; y = lerp(yb, yt, clamp(level))
    def xl(yy): f = (cy - yy) / h; return lerp(cx - 34 * k, cx - 22 * k, f) + inset * 1.3
    def xr(yy): f = (cy - yy) / h; return lerp(cx + 34 * k, cx + 22 * k, f) - inset * 1.3
    A = amp * math.exp(-max(0, u - t_wave) * 2.6); top = []
    for i in range(25):
        x = lerp(xl(y), xr(y), i / 24); top.append((x, y + A * math.sin(i / 24 * 6.3 + u * 9) * math.sin(math.pi * i / 24)))
    poly(pg, top + [(xr(yb), yb), (xl(yb), yb)], ink)
def sc_h_forced(pg, u, D, b, sd):
    thand(pg, u, 0., 540, 360, 'in January, some funds', 76, sd, 760)
    s = fit('HAVE TO BUY', 'serif', 700, 760, 150)
    tline(pg, u, .12, 540, 540, 'HAVE TO BUY', s, sd + 1)
    if u > .32: pg.under(220, 860, 640, pn(u, .32, .75), 9, 'k', sd + 2, bow=4)
    pg.hand('k', 540, 760, 'whatever the price', 'serif-i', 72, 600, rot=-1.5, seed=sd + 3, jit=.8, a=pn(u, .55, .85))
    cx, cy, w = 540, 1255, 470
    ingot_out(pg, cx, cy, w, sd + 4, pn(u, .7, 1.25), 8, 'k', dashed=True)
    t0 = 1.15; lv = pn(u, t0, t0 + 1.3, ease)
    fill_ingot(pg, cx, cy, w, lv * .97, t0 + 1.3, u, sd + 5)
def cue_h_forced(D, b, sd):
    return cue_stamp0(sd, .12, slab=False) + [(.32, X.scratch(.42, 1700, 6200, .06, 0, sd)), (.55, X.tap(1200, .07, sd)), (.7, X.scratch(.5, 1900, 6500, .05, 14., sd + 1)),
            (1.15, pour(1.4, .08, sd)), (1.3, plop(300, .12)), (1.75, plop(380, .1)), (2.2, plop(340, .09)), (2.5, plop(260, .16))]

# =================================================================== 29/12  the Fed's notes: a notebook flips open, lines get written
NB_Y0, NB_Y1 = 800, 1170
def nb_lines(pg, u, t0, x0, sd, n=4, w=230):
    r = random.Random(sd)
    for i in range(n):
        ti = t0 + .22 * i + .05 * r.random(); L = w * r.uniform(.6, 1.) if i < n - 1 else w * .45; y = NB_Y0 + 80 + 66 * i
        pts = [(x0 + q, y + 7 * math.sin(q / 9 + i) * r.uniform(.6, 1.2)) for q in np.linspace(0, L, 40)]
        pg.stroke(pts, 6, 'k', pn(u, ti, ti + .32, eout), sd + i, wa=1.6)
def sc_h_notes(pg, u, D, b, sd):
    thand(pg, u, 0., 540, 375, 'tomorrow, gold gets to read', 74, sd, 800)
    tslab(pg, u, .14, 540, 560, "THE FED'S NOTES", fit("THE FED'S NOTES", 'serif', 700, 760, 120), sd + 1, -4, 36)
    # right page (always there), drawn first
    pg.stroke(box_loop((540, NB_Y0, 830, NB_Y1), sd + 2, 3), 8, 'k', pn(u, .3, .7, eout), sd + 2, wa=.7, tin=.01, tout=.01)
    t0 = .85; q = pnb(u, t0, t0 + .55, lambda x: back(x, .05, .25)); sx = 1 - 2 * q + ring(u, t0 + .55, .06, 18, 7)
    if sx > 0:
        def cover(p):
            poly(p, [(546, NB_Y0 + 4), (828, NB_Y0 + 6), (826, NB_Y1 - 4), (548, NB_Y1 - 6)], 'k')
            knock(p, 690, 1015, 'FOMC', Fn('serif', 70, 700))
        xform(pg, cover, 540, 1000, sx=max(sx, .01), a=pn(u, .3, .55))
    else:
        def left(p): p.stroke(box_loop((250, NB_Y0, 540, NB_Y1), sd + 3, 3), 8, 'k', 1., sd + 3, wa=.7, tin=.01, tout=.01)
        xform(pg, left, 540, 1000, sx=-sx)
        if u > t0 + .6: nb_lines(pg, u, t0 + .6, 280, sd + 10)
    for j in range(5): pg.circle(540, NB_Y0 + 50 + 66 * j + 3 * (j % 2), 10, 13, pn(u, .55 + .06 * j, .75 + .06 * j), 4, 'k', sd + 20 + j, turns=1.)
    if u > t0 + 1.0: nb_lines(pg, u, t0 + 1.0, 570, sd + 30, 3)
def cue_h_notes(D, b, sd):
    t0 = .85
    return cue_stamp0(sd) + [(.3, X.scratch(.4, 1800, 6300, .06, 0, sd)), (t0, page(.14, sd, 300, 3000)), (t0 + .5, X.thud(80, .25, .25)),
            (t0 + .6, X.scratch(.7, 2000, 7000, .05, 22., sd + 1)), (t0 + 1.0, X.scratch(.6, 2100, 7200, .05, 20., sd + 2))]

# =================================================================== 30/12  one bad day: a crack runs through the gold ingot, the halves part
CRACK = [(552, 0.), (528, .18), (560, .36), (522, .55), (548, .74), (530, 1.)]
def sc_h_crack(pg, u, D, b, sd):
    tline(pg, u, 0., 540, 395, 'ONE BAD DAY', fit('ONE BAD DAY', 'serif', 700, 760, 170), sd)
    thand(pg, u, .12, 540, 575, 'can wipe out a leveraged trade', 70, sd + 1, 820)
    cx, cy, w = 540, 1200, 480; k = w / 76; h = 40 * k
    TL, TR, BR, BL = ingot_pts(cx, cy, w)
    cpts = [(x, cy - h + f * h) for x, f in CRACK]
    t1 = 1.05; ts = 1.45
    if u < ts:
        y_off = -10 * eout(clamp((u - .45) / .15)) + 10 * ein(clamp((u - .6) / .15)) if u < .75 else 0.     # a small lift and set-down before the crack
        ingot2(pg, cx, cy + y_off, w, 0., 'g')
        if u > t1: pg.stroke([(x, y + y_off) for x, y in cpts], 9, 'k', pn(u, t1, ts - .05, eout), sd + 3, wa=.3)
    else:
        for side in (-1, 1):
            ang = side * (.07 * eout(clamp((u - ts) / .25)) + ring(u, ts + .25, .025, 12, 4.5)); dx = side * 16 * eout(clamp((u - ts) / .3))
            piv = BL if side < 0 else BR
            pts = [TL] + cpts + [BL] if side < 0 else [TR, BR] + cpts[::-1]
            pts = [(x + dx, y) for x, y in rot_pts(pts, piv[0], piv[1], ang)]
            poly(pg, pts, 'g')
            edge = [(x + dx, y) for x, y in rot_pts(cpts, piv[0], piv[1], ang)]
            pg.stroke(edge, 6, 'k', 1., sd + 4 + side, wa=.2)
        specks(pg, u, ts, 545, cy - h, sd + 6, n=5, spread=70, ink='g')
def cue_h_crack(D, b, sd):
    return cue_stamp0(sd, .12, slab=False) + [(.45, X.tap(900, .05, sd)), (.72, X.thud(90, .3, .3)), (1.05, crack(.22, sd)), (1.05, creak(.38, 150, .06, sd)), (1.45, crack(.32, sd + 1)), (1.46, X.thud(56, .5, .45)), (1.55, creak(.4, 120, .07, sd + 1))]

# =================================================================== 31/12  the first number of 2027: the counter rolls 6 -> 7, JAN 8 slams in
OD_X = [255, 425, 595, 765]; OD_Y0, OD_Y1 = 555, 745
def odo_digit(pg, x, d0, d1, k, sd, y0=OD_Y0, y1=OD_Y1, size=150):
    """digit d0 scrolling up to d1 inside its window (k 0..1, may overshoot a hair)"""
    hgt = y1 - y0; cy = (y0 + y1) / 2 + size * .33
    def dr(p):
        p.text('k', x, cy - k * hgt, d0, Fn('serif', size, 700), 'ms'); p.text('k', x, cy + (1 - k) * hgt, d1, Fn('serif', size, 700), 'ms')
    clip_draw(pg, dr, (x - 80, y0 + 6, x + 80, y1 - 6))
def sc_h_2027(pg, u, D, b, sd):
    thand(pg, u, 0., 540, 400, 'the first big number of', 78, sd, 780)
    t0 = 1.0; k = over(clamp((u - t0) / .55), 1.4) if u > t0 else 0.
    def frame(p):
        odo_digit(p, OD_X[3], '6', '7', k, sd)
        for j, x in enumerate(OD_X): p.stroke(box_loop((x - 76, OD_Y0, x + 76, OD_Y1), sd + j, 3), 7, 'k', 1., sd + j, wa=.6, tin=.01, tout=.01)
        for x, d in zip(OD_X[:3], '202'): p.text('k', x, (OD_Y0 + OD_Y1) / 2 + 150 * .33, d, Fn('serif', 150, 700), 'ms')
    slam(pg, u, 0., frame, 540, 650, .16, 1.12)
    t = max(1.8, seg(b, 0)[1] - .9)
    tslab(pg, u, t, 540, 960, 'JAN 8', fit('JAN 8', 'serif', 700, 420, 170), sd + 6, -5, 44)
def cue_h_2027(D, b, sd):
    t0 = 1.0; t = max(1.8, seg(b, 0)[1] - .9)
    ticks = [(t0 + .55 * (1 - (1 - j / 6) ** 2), X.tick(2600 - 80 * j, .07 - .006 * j)) for j in range(6)]
    return [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5)), (0., X.tap(1350, .12, sd))] + ticks + [(t0 + .5, clack(1500, .14, sd)), (t0 + .52, X.thud(96, .25, .3)),
            (t - .01, X.hlswipe(.16, .1, sd)), (t, X.stamp(.9, 56)), (t, X.thud(60, .5, .5))]

# =================================================================== closings
def ctaword(pg, u, w, sd, y=430, t0=.1, size=90):
    pg.hand('k', 540, y, w, 'serif-i', hfit(w, 'serif-i', size, 600, 800), 600, rot=-1.6, seed=sd, jit=.8, a=pn(u, t0, t0 + .3))

# 25/12  check your stops: a box, a gold check that lands, a small moon that rocks once
def sc_f_check(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]
    ctaword(pg, u, 'before Sunday night', sd, 1110, s0 + .9, 82)
    bx, by, r = 540, 740, 150
    pg.stroke(box_loop((bx - r, by - r, bx + r, by + r), sd + 1, 4), 10, 'k', pn(u, .1, .55, eout), sd + 1, wa=.8, tin=.01, tout=.01)
    t = s0 + .25; ck = [(bx - 95, by + 5), (bx - 25, by + 85), (bx + 175, by - 165)]
    pg.stroke(ck, 26, 'g', pnb(u, t, t + .45, lambda x: back(x, .04, .2)), sd + 2, wa=1., tin=.02, tout=.05)
    if u > t + .45: specks(pg, u, t + .45, bx + 175, by - 165, sd + 3, n=3, spread=40, ink='g')
    mx, my = 865, 470; ang = ring(u, t + .5, .25, 10, 3.5)
    def moon(p):
        p.d['k'].ellipse([(mx - 46) * S, (my - 46) * S, (mx + 46) * S, (my + 46) * S], fill=255)
        p.d['k'].ellipse([(mx - 20) * S, (my - 60) * S, (mx + 66) * S, (my + 26) * S], fill=0)
    if u > .3: xform(pg, moon, mx, my, rot=ang, a=pn(u, .3, .55))
    pg.hand('k', 540, 990, 'your stops', 'serif', 92, 700, rot=-1.2, seed=sd + 4, jit=.5, a=pn(u, s0 + .55, s0 + .8))
def cue_f_check(D, b, sd):
    s0 = seg(b, 0)[0]; t = s0 + .25
    return [(.1, X.scratch(.45, 1800, 6300, .06, 0, sd)), (t, X.scratch(.4, 1600, 5600, .09, 0, sd + 1)), (t + .45, X.chime(1568, 1.0, .07)), (t + .47, X.tick(2900, .05)),
            (s0 + .55, X.tap(1200, .07, sd)), (s0 + .9, X.tap(1050, .07, sd + 2))]

# 26/12  check the fee: a fund-facts card, the expense ratio row gets the gold swipe, an arrow points at it
def sc_f_label(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]
    ctaword(pg, u, 'check the fee', sd, 400, .1)
    x0, x1, y0, y1 = 235, 845, 520, 1170
    pg.stroke(box_loop((x0, y0, x1, y1), sd + 1, 4), 9, 'k', pn(u, .15, .65, eout), sd + 1, wa=.8, tin=.01, tout=.01)
    pg.hand('k', 540, 600, 'fund facts', 'serif', 72, 700, rot=-1, seed=sd + 2, jit=.5, a=pn(u, .5, .75))
    pg.stroke([(x0 + 30, 655), (x1 - 30, 652)], 6, 'k', pn(u, .6, .85), sd + 3, wa=.4)
    rows = [('holdings', 'physical gold', 760), ('price', 'tracks gold', 880), ('expense ratio', '', 1020)]
    for j, (l, r_, y) in enumerate(rows):
        tj = .8 + .22 * j + .05 * (j == 1)
        if j == 2 and u > s0 + .55: pg.hl(x0 + 25, x1 - 25, y, 92, pn(u, s0 + .55, s0 + .95, eout), seed=sd + 9, tilt=-2)
        pg.hand('k', x0 + 40, y, l, 'serif', 60 if j == 2 else 54, 700, rot=-.8, seed=sd + 4 + j, anchor='lm', jit=.5, a=pn(u, tj, tj + .25))
        if r_: pg.hand('k', x1 - 40, y, r_, 'serif-i', 46, 600, rot=-.8, seed=sd + 7 + j, anchor='rm', jit=.8, a=pn(u, tj + .08, tj + .3))
    t = s0 + .95
    if u > t: pg.arrow((918, 1230), (866, 1040), -16, over(clamp((u - t) / .4), 1.1), 9, 'k', sd + 12, head=30)
def cue_f_label(D, b, sd):
    s0 = seg(b, 0)[0]
    return [(.1, X.tap(1300, .08, sd)), (.15, X.scratch(.5, 1800, 6300, .06, 0, sd)), (.5, X.tap(1500, .06, sd + 1))] + [(.8 + .22 * j, X.tap(1100 + 150 * j, .05, sd + j)) for j in range(3)] + \
           [(s0 + .55, X.hlswipe(.4, .09, sd + 2)), (s0 + .95, X.flick(.1, .08, 900, 4000, sd)), (s0 + 1.3, coin(2500, .08))]

# 27/12  watch Wednesday: an alarm clock rings
def sc_f_alarm(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]
    ctaword(pg, u, 'watch', sd, 400, .1)
    tr = s0 + .2; shake = ring(u, tr, 5., 55, 3.2) if u > tr else 0.
    cx, cy, R = 540 + shake, 800, 175
    pg.circle(cx, cy, R, R, pn(u, .15, .6, eout), 10, 'k', sd + 1, turns=1.03)
    for sgn, ph in ((-1, 0.), (1, 1.3)):
        bang = sgn * .62 + (ring(u, tr + .02 * (sgn > 0), .12, 48, 3.) if u > tr else 0)
        bx, by = 540 + math.sin(bang) * (R + 30), cy - math.cos(bang) * (R + 30)
        pg.circle(bx, by, 52, 40, pn(u, .45, .7), 9, 'k', sd + 2 + (sgn > 0), turns=.55, rot=math.degrees(bang), t0=math.pi)
        if u > tr + .05 and u < tr + 1.4:
            for m in range(2):
                a_ = bang + sgn * (.35 + .18 * m); r0 = R + 95 + 26 * m
                pg.stroke([(540 + math.sin(a_) * r0, cy - math.cos(a_) * r0), (540 + math.sin(a_ + sgn * .12) * (r0 + 30), cy - math.cos(a_ + sgn * .12) * (r0 + 30))], 6, 'k', pn(u, tr + .05 + .1 * m, tr + .2 + .1 * m), sd + 30 + m + sgn, wa=.3,
                          a=1 - pn(u, tr + .9, tr + 1.4))
    pg.stroke([(cx - 120, cy + R - 10), (cx - 150, cy + R + 40)], 9, 'k', pn(u, .55, .7), sd + 5, wa=.3)
    pg.stroke([(cx + 120, cy + R - 10), (cx + 150, cy + R + 40)], 9, 'k', pn(u, .55, .7), sd + 6, wa=.3)
    if u > .6:
        pg.stroke([(cx, cy), (cx, cy - 120)], 10, 'k', pn(u, .6, .8), sd + 7, wa=.3)                   # minute hand on 12
        pg.stroke([(cx, cy), (cx + 70, cy - 40)], 13, 'k', pn(u, .7, .9), sd + 8, wa=.3)               # hour hand on 2
        kdot(pg, cx, cy, 13, 1.)
    tslab(pg, u, s0 + .55, 540, 1170, 'WEDNESDAY', fit('WEDNESDAY', 'serif', 700, 640, 130), sd + 9, -4, 38)
def cue_f_alarm(D, b, sd):
    s0 = seg(b, 0)[0]; tr = s0 + .2
    return [(.1, X.tap(1300, .08, sd)), (.15, X.scratch(.45, 1800, 6300, .06, 0, sd)), (.6, X.tick(2400, .05)), (.7, X.tick(2100, .05)), (tr, bell(2093, 1.3, .13)),
            (s0 + .54, X.hlswipe(.16, .1, sd)), (s0 + .55, X.stamp(.7, 58))]

# 28/12  watch the second week: four week blocks, the second one rises and turns gold
def sc_f_weeks(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]
    ctaword(pg, u, 'watch the second week', sd, 420, .1)
    r = random.Random(sd)
    for j in range(4):
        x = 255 + 190 * j + r.uniform(-6, 6); wdt = 140 + r.uniform(-8, 8); hgt = 300 + r.uniform(-14, 14); t0 = .3 + .14 * j + .04 * r.random()
        lift = 0.
        if j == 1: lift = 120 * pnb(u, s0 + .35, s0 + .95, lambda q: back(q, .12, .25)) + ring(u, s0 + .95, 8, 16, 6)
        yb = 1050 - lift
        if u > t0:
            k = pn(u, t0, t0 + .3, eout); yy = yb - (1 - k) * 40
            pts = [(x - wdt / 2, yy - hgt), (x + wdt / 2, yy - hgt + 2), (x + wdt / 2 + 2, yy), (x - wdt / 2 + 1, yy - 1)]
            if j == 1 and u > s0 + .6: poly(pg, pts, 'g', int(255 * pn(u, s0 + .6, s0 + .85)))
            pg.stroke(pts + [pts[0]], 8, 'k', 1., sd + j, wa=.7, tin=.01, tout=.01, a=k)
            pg.hand('k', x, yy - hgt / 2, f'wk {j + 1}', 'serif', 46, 700, rot=-1, seed=sd + 10 + j, jit=.5, a=k)
    pg.stroke([(160, 1062), (920, 1060)], 7, 'k', pn(u, .2, .5), sd + 20, wa=.5)
    pg.hand('k', 540, 1190, 'of January', 'serif-i', 70, 600, rot=-1.4, seed=sd + 21, jit=.8, a=pn(u, s0 + .9, s0 + 1.2))
def cue_f_weeks(D, b, sd):
    s0 = seg(b, 0)[0]
    return [(.1, X.tap(1300, .08, sd)), (.2, X.scratch(.3, 1800, 6300, .05, 0, sd))] + [(.3 + .14 * j, X.tap(900 + 110 * j, .06, sd + j)) for j in range(4)] + \
           [(s0 + .35, pour(.6, .06, sd)), (s0 + .95, plop(360, .14)), (s0 + .9, X.tap(1100, .06, sd + 5))]

# 29/12  how many wanted more hikes: tally marks, the last group ends on a question mark
def sc_f_tally(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]
    ctaword(pg, u, 'watch how many wanted', sd, 410, .1)
    tslab(pg, u, .35, 540, 590, 'MORE HIKES', fit('MORE HIKES', 'serif', 700, 640, 130), sd + 1, -4, 38)
    r = random.Random(sd + 5); t = .9; y0, y1 = 820, 1040
    for g in range(3):
        gx = 225 + 215 * g
        for m in range(5):
            if g == 2 and m > 2: break
            dt = r.uniform(.09, .15)
            if m < 4:
                x = gx + 36 * m + r.uniform(-4, 4); pts = [(x + r.uniform(-6, 6), y0 + r.uniform(-8, 8)), (x + r.uniform(-6, 6), y1 + r.uniform(-8, 8))]
            else:
                pts = [(gx - 25, y1 - 30 + r.uniform(-6, 6)), (gx + 140, y0 + 40 + r.uniform(-6, 6))]
            pg.stroke(pts, 9, 'k', pn(u, t, t + .12, eout), sd + 10 + g * 5 + m, wa=.6); t += dt
        t += .12
    tq = max(t + .1, s0 + 1.2)
    pg.text('k', 225 + 215 * 2 + 140, 960 + 140 * .33, '?', Fn('serif', 160, 700), 'ms', a=pn(u, tq, tq + .25))
def cue_f_tally(D, b, sd):
    s0 = seg(b, 0)[0]; r = random.Random(sd + 5); t = .9; o = [(.1, X.tap(1300, .08, sd)), (.34, X.hlswipe(.16, .1, sd)), (.35, X.stamp(.8, 57)), (.35, X.thud(62, .45, .45))]
    for g in range(3):
        for m in range(5):
            if g == 2 and m > 2: break
            dt = r.uniform(.09, .15); o.append((t, X.scratch(.1, 1500 + 150 * m, 5000 + 300 * g, .07, 0, sd + g * 5 + m))); t += dt
        t += .12
    tq = max(t + .1, s0 + 1.2); o.append((tq, X.pop(620, .14)))
    return o

# 30/12  size it: a big gold ingot shrinks to fit the marks on a ruler
def sc_f_ruler(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]
    ctaword(pg, u, 'size it', sd, 420, .1)
    t0 = s0 + .25; k = pnb(u, t0, t0 + .7, lambda q: back(q, .06, .22)); w = lerp(430, 230, k) + ring(u, t0 + .7, 6, 18, 7)
    ingot2(pg, 540, 860, w, 0., 'g')
    ry = 930
    pg.stroke(box_loop((200, ry, 880, ry + 90), sd + 1, 2.5), 8, 'k', pn(u, .2, .55, eout), sd + 1, wa=.5, tin=.01, tout=.01)
    for i in range(17):
        x = 220 + 40 * i; L = 50 if i % 4 == 0 else 28
        pg.stroke([(x, ry + 2), (x + random.Random(sd + i).uniform(-1.5, 1.5), ry + L)], 5, 'k', pn(u, .4 + .02 * i, .5 + .02 * i), sd + 30 + i, wa=.2)
    half = (34 * w / 76) + 6
    for sgn in (-1, 1):
        if u > t0 + .3:
            xm = 540 + sgn * half
            pg.stroke([(xm, ry - 40), (xm, ry - 4)], 7, 'k', pn(u, t0 + .3, t0 + .45), sd + 50 + sgn, wa=.2)
    pg.hand('k', 540, 1160, "so one bad day can't end it", 'serif-i', hfit("so one bad day can't end it", 'serif-i', 66, 600, 780), 600, rot=-1.3, seed=sd + 60, jit=.8, a=pn(u, s0 + 1.1, s0 + 1.4))
def cue_f_ruler(D, b, sd):
    s0 = seg(b, 0)[0]; t0 = s0 + .25
    return [(.1, X.tap(1300, .08, sd)), (.2, X.scratch(.35, 1800, 6300, .05, 0, sd))] + [(.4 + .08 * i, X.tick(2500 + 60 * i, .03)) for i in range(0, 17, 4)] + \
           [(t0, creak(.6, 170, .06, sd)), (t0 + .7, X.tap(1700, .09, sd + 1)), (t0 + .72, X.thud(90, .25, .3)), (s0 + 1.1, X.tap(1100, .06, sd + 2))]

# 31/12  watch the unemployment rate: Nov 4.0% -> a dashed box that rattles through digits and lands on "?"
def sc_f_next(pg, u, D, b, sd):
    s0 = seg(b, 0)[0]
    ctaword(pg, u, 'watch the', sd, 400, .1)
    s = fit('UNEMPLOYMENT RATE', 'serif', 700, 760, 96)
    tslab(pg, u, .3, 540, 560, 'UNEMPLOYMENT RATE', s, sd + 1, -3, 32)
    pg.hand('k', 300, 800, 'Nov', 'serif-i', 58, 600, rot=-1, seed=sd + 2, jit=.8, a=pn(u, s0 + .4, s0 + .6))
    pg.hand('k', 300, 900, '4.0%', 'serif', 100, 700, rot=-1, seed=sd + 3, jit=.5, a=pn(u, s0 + .45, s0 + .7))
    t = s0 + .75
    if u > t: pg.arrow((440, 900), (590, 900), -18, over(clamp((u - t) / .35), 1.2), 9, 'k', sd + 4, head=28)
    pg.hand('k', 760, 785, 'Dec', 'serif-i', 58, 600, rot=-1, seed=sd + 5, jit=.8, a=pn(u, t + .2, t + .4))
    jit = ring(u, t + .4, 3, 50, 5)
    pg.dashed(box_loop((660 + jit, 838, 860 + jit, 975), sd + 6, 2), 7, 'k', pn(u, t + .2, t + .55), sd + 6, dash=(18, 12))
    tq = t + 1.2
    if t + .5 < u < tq:
        digs = ['3.9', '4.1', '4.0', '4.2', '3.8', '4.1']; i = min(len(digs) - 1, int(ein((u - t - .5) / .7) * len(digs)))
        pg.text('k', 760 + jit, 902 + 70 * .33, digs[i], Fn('serif', 70, 700), 'ms', a=.55)
    if u >= tq: pg.text('k', 760, 902 + 110 * .33 + ring(u, tq, -6, 20, 8), '?', Fn('serif', 110, 700), 'ms')
def cue_f_next(D, b, sd):
    s0 = seg(b, 0)[0]; t = s0 + .75; tq = t + 1.2
    return [(.1, X.tap(1300, .08, sd)), (.29, X.hlswipe(.16, .1, sd)), (.3, X.stamp(.8, 57)), (.3, X.thud(62, .45, .45)), (s0 + .45, X.tap(1200, .06, sd + 1)), (t, X.flick(.1, .07, 900, 4000, sd))] + \
           [(t + .5 + .7 * math.sqrt(j / 6), X.tick(2700 - 70 * j, .05)) for j in range(6)] + [(tq, X.pop(700, .16)), (tq + .02, clack(1300, .1, sd))]
