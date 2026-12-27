"""Week 1 of 2027 (1-7 Jan): seven openings, each drawn for its topic and inked from frame 0.
The spoken line is the headline; one gold thing per picture; every move is eased and every hit has its sound."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

def head(pg, u, l1, l2, sd, y1=372, y2=500, m1=108, m2=122):
    tline(pg, u, 0., 540, y1, l1, fit(l1, 'serif', 700, 750, m1), sd)
    tline(pg, u, .14, 540, y2, l2, fit(l2, 'serif', 700, 770, m2), sd + 1)

# =================================================================== 1/1  nobody can take your gold? a claw grips the ingot and lifts it
def claw(pg, cx, hy, op, sd, top=588):
    pg.stroke([(cx, top), (cx + 2, hy - 28)], 8, 'k', 1., sd, wa=.4)
    pg.stroke(box_loop((cx - 42, hy - 30, cx + 42, hy + 14), sd + 1, 3), 10, 'k', 1., sd + 1, wa=.4, tin=.01, tout=.01)
    tip = lerp(134, 214, op)
    for s in (-1, 1):
        el = (cx + s * (tip + 24), hy + 54); end = (cx + s * tip, hy + 128)
        pg.stroke([(cx + s * 32, hy + 10), el], 13, 'k', 1., sd + 3 + s, wa=.4)
        pg.stroke([el, end], 13, 'k', 1., sd + 5 + s, wa=.4)
        pg.stroke([end, (end[0] - s * 30, end[1] + 16)], 11, 'k', 1., sd + 7 + s, wa=.3)
        kdot(pg, el[0], el[1], 11, 1.)

TK_BASE, TK_W = 1250, 360
def take_times(b):
    tg = max(.95, mk(b, 'take', .55)); return .45, tg, tg + .24
def sc_h_take(pg, u, D, b, sd):
    head(pg, u, 'THINK NOBODY CAN', 'TAKE YOUR GOLD?', sd)
    t0, tg, tl = take_times(b); cx = 540; top = TK_BASE - 40 * TK_W / 76
    hy1 = top - 48
    hy = 680 - 16 * math.sin(math.pi * clamp((u - t0) / .2)) if u < t0 + .2 else lerp(680, hy1, ease(clamp((u - t0 - .2) / max(.2, tg - t0 - .2))))
    op = 1. - eout(clamp((u - tg) / .18))
    lift = 140 * back(clamp((u - tl) / .65), .09, .2) if u > tl else 0.
    sw = ring(u, tl + .65, .05, 8, 2.2)
    pg.stroke([(330, TK_BASE + 8), (750, TK_BASE + 10)], 7, 'k', 1., sd + 2, wa=.6)
    if lift > 30: ingot_out(pg, cx, TK_BASE, TK_W, sd + 3, pn(u, tl + .25, tl + .7), 6, 'k', dashed=True)
    def d(p):
        ingot2(p, cx, TK_BASE - lift, TK_W, 0., 'g'); claw(p, cx, hy - lift, op, sd + 4)
    if sw: xform(pg, d, cx, 588, rot=sw)
    else: d(pg)
    specks(pg, u, tl + .05, 400, TK_BASE, sd + 5, n=3, spread=46); specks(pg, u, tl + .1, 690, TK_BASE, sd + 6, n=3, spread=40)
def cue_h_take(D, b, sd):
    t0, tg, tl = take_times(b)
    o = cue_stamp0(sd) + [(t0 + .2 + (tg - t0 - .2) * (j / 6) ** .8, X.tick(1500 + 60 * j, .05)) for j in range(6)]
    return o + [(tg + .12, clank(560, .2, sd)), (tl, creak(.6, 150, .07, sd)), (tl + .05, X.thud(70, .4, .35)), (tl + .68, clank(720, .08, sd + 1))]

# =================================================================== 2/1  your gold ring isn't all gold: gold runs round the band and stops at 58%
def donut_gold(pg, cx, cy, ro, ri, frac):
    if frac <= 0: return
    pg.d['g'].pieslice([(cx - ro) * S, (cy - ro) * S, (cx + ro) * S, (cy + ro) * S], -90, -90 + 360 * min(frac, .999), fill=255)
    pg.d['g'].ellipse([(cx - ri) * S, (cy - ri) * S, (cx + ri) * S, (cy + ri) * S], fill=0)
def sc_h_ring(pg, u, D, b, sd):
    head(pg, u, 'YOUR GOLD RING', "ISN'T ALL GOLD", sd)
    cx, cy, ro, ri = 540, 985, 232, 158
    fr = .583 * over(clamp((u - .3) / 1.05), .9) if u > .3 else 0.
    donut_gold(pg, cx, cy, ro - 6, ri + 6, fr)
    pg.circle(cx, cy, ro, ro, 1., 10, 'k', sd + 2, turns=1.03); pg.circle(cx, cy, ri, ri, 1., 9, 'k', sd + 3, turns=1.03)
    top = cy - ro
    gem = [(540, top - 92), (600, top - 48), (540, top + 8), (480, top - 48), (540, top - 92)]
    poly(pg, gem, 'k', 0); pg.stroke(gem, 8, 'k', 1., sd + 4, wa=.4, tin=.01, tout=.01)
    pg.stroke([(480, top - 48), (600, top - 48)], 5, 'k', 1., sd + 5, wa=.3); pg.stroke([(514, top - 48), (540, top + 6), (566, top - 48)], 4, 'k', 1., sd + 6, wa=.3)
    if u > 1.4:
        r = random.Random(sd); degs = np.arange(-90 + 360 * .583 + 9, 262, 14.)
        for i, a in enumerate(degs):
            tt = 1.4 + .045 * i
            if u < tt: break
            th = math.radians(a + r.uniform(-2, 2))
            pg.stroke([(cx + (ri + 14) * math.cos(th - .09), cy + (ri + 14) * math.sin(th - .09)), (cx + (ro - 14) * math.cos(th + .05), cy + (ro - 14) * math.sin(th + .05))], 6, 'k', pn(u, tt, tt + .1), sd + 20 + i, wa=.5)
def cue_h_ring(D, b, sd):
    return cue_stamp0(sd) + [(.3, pour(1.0, .08, sd)), (1.33, ting(2900, .12))] + [(1.4 + .1 * i, X.scratch(.08, 2200, 7500, .06, 0, sd + i)) for i in range(5)]

# =================================================================== 3/1  trade for years, own none: the safe swings open on 0 g
def safe_times(b): return .55, max(1.45, mk(b, 'never', .6))
def sc_h_safe(pg, u, D, b, sd):
    tline(pg, u, 0., 540, 345, 'TRADE GOLD FOR YEARS', fit('TRADE GOLD FOR YEARS', 'serif', 700, 700, 80), sd)
    tline(pg, u, .14, 540, 462, 'NEVER OWN', fit('NEVER OWN', 'serif', 700, 720, 136), sd + 1)
    tline(pg, u, .28, 540, 588, 'A GRAM', fit('A GRAM', 'serif', 700, 520, 136), sd + 2)
    t0, tz = safe_times(b); q = pnb(u, t0, t0 + .8, lambda x: back(x, .035, .2)); th = 1.93 * q + ring(u, t0 + .8, .06, 12, 5)
    sx = math.cos(th); hx, y0, y1, dw = 352, 750, 1226, 376
    xf = hx + dw * sx
    pg.stroke(box_loop((330, 728, 750, 1248), sd + 2, 3), 14, 'k', 1., sd + 2, wa=.6, tin=.01, tout=.01)
    pg.stroke([(372, 1248), (356, 1288), (404, 1288), (412, 1250)], 9, 'k', 1., sd + 3, wa=.4)
    pg.stroke([(708, 1248), (724, 1288), (676, 1288), (668, 1250)], 9, 'k', 1., sd + 4, wa=.4)
    def inside(p):
        p.stroke(box_loop((hx, y0, hx + dw, y1), sd + 5, 2), 6, 'k', 1., sd + 5, wa=.4, tin=.01, tout=.01)
        p.stroke([(hx + 14, 1108), (hx + dw - 14, 1111)], 7, 'k', 1., sd + 6, wa=.4)
        if u > tz: slam(p, u, tz, lambda p2: slab_word(p2, 545, 973, '0 g', 158, 1, 1, sd + 7, -4, pad=36), 545, 973, .17, 1.3)
    if sx <= .02: inside(pg)
    else: clip_draw(pg, inside, (max(hx - 6, xf + 4), 708, 760, 1258))
    s = math.sin(min(th, 1.93)); e = 24 * abs(s)
    door = [(hx, y0), (xf, y0 - e), (xf, y1 + e), (hx, y1)]
    pg.stroke(door + [door[0]], 12, 'k', 1., sd + 8, wa=.4, tin=.01, tout=.01)
    wx = hx + dw * sx * .72; rx = 62 * max(.16, abs(sx)); wy = 988
    pg.circle(wx, wy, rx, 62, 1., 10, 'k', sd + 9, turns=1.02)
    for k in range(3):
        a = math.radians(20 + 60 * k + 110 * clamp((u - t0 + .2) / .3))
        pg.stroke([(wx - rx * math.cos(a), wy - 62 * math.sin(a)), (wx + rx * math.cos(a), wy + 62 * math.sin(a))], 7, 'k', 1., sd + 10 + k, wa=.2)
    kdot(pg, wx, wy, 13, 1.)
    for j, yy in enumerate((816, 1160)): pg.stroke([(hx - 16, yy), (hx + 14, yy)], 16, 'k', 1., sd + 14 + j, wa=.2)
def cue_h_safe(D, b, sd):
    t0, tz = safe_times(b)
    return cue_stamp0(sd) + [(.28, X.stamp(.7, 60)), (t0 - .1, X.tick(1900, .08)), (t0 - .02, X.tick(1700, .08)), (t0 + .15, creak(.65, 110, .09, sd)), (t0 + .8, X.thud(64, .45, .4)), (t0 + .82, clank(480, .1, sd)),
            (tz, X.stamp(.9, 58)), (tz, X.thud(58, .45, .45))]

# =================================================================== 4/1  gold miners are not gold: the pick strikes rock, the ingot sits apart
PV, PL = (242, 1222), 350
def pick(pg, pv, L, phi, sd, s=1.):
    """a pickaxe pivoting at the foot of its handle; phi = angle from vertical, clockwise"""
    a = math.radians(phi); dx, dy = math.sin(a), -math.cos(a); px, py = math.cos(a), math.sin(a)
    hx, hy = pv[0] + L * dx, pv[1] + L * dy
    pg.stroke([pv, (hx + 12 * s * dx, hy + 12 * s * dy)], 20 * s, 'k', 1., sd, wa=.5)
    head = [(hx + px * o * s - dx * d * s, hy + py * o * s - dy * d * s) for o, d in ((-118, 38), (-60, 4), (0, -6), (60, 4), (118, 38))]
    pg.stroke(head, 22 * s, 'k', 1., sd + 1, wa=.4, tin=.35, tout=.35)
def pick_phi(u):
    if u < .42: return 8.
    if u < .7: return lerp(8, -20, ease((u - .42) / .28))
    if u < .95: return lerp(-20, 40, ein((u - .7) / .25))
    if u < 1.3: return 40 - 46 * eout(clamp((u - .99) / .26))
    if u < 1.55: return lerp(-6, 40, ein((u - 1.3) / .25))
    return 40 - 8 * eout(clamp((u - 1.62) / .4)) + ring(u, 1.55, 3, 24, 8)
def sc_h_neq(pg, u, D, b, sd):
    head(pg, u, 'GOLD MINERS', 'ARE NOT GOLD', sd, 385, 515, 132, 126)
    pg.stroke([(160, 1230), (918, 1227)], 8, 'k', 1., sd + 2, wa=.7)
    rock = [(470, 1222), (486, 1126), (528, 1096), (578, 1110), (604, 1160), (614, 1222)]
    poly(pg, rock, 'k', 255)
    for t_ in (.95, 1.55):
        specks(pg, u, t_, 522, 1094, sd + int(t_ * 10), n=5, spread=74)
    if u > 1.55: pg.d['k'].line([(532 * S, 1098 * S), (548 * S, 1140 * S), (534 * S, 1164 * S), (556 * S, 1218 * S)], fill=0, width=8 * S)
    pick(pg, PV, PL, pick_phi(u), sd + 3)
    tn = max(1.0, mk(b, 'not', .5))
    slam(pg, u, tn, lambda p: p.text('k', 640, 866 + 62, '≠', Fn('semi', 220), 'ms'), 640, 890, .16, 1.35)
    ingot2(pg, 772, 1222, 276, 0., 'g')
def cue_h_neq(D, b, sd):
    tn = max(1.0, mk(b, 'not', .5))
    o = cue_stamp0(sd) + [(.45, X.hlswipe(.25, .05, sd)), (.95, crack(.26, sd)), (.95, clank(900, .13, sd)), (1.55, crack(.3, sd + 1)), (1.55, clank(1000, .15, sd + 1)), (1.56, X.thud(70, .4, .4))]
    return o + [(tn, X.stamp(.7, 62))]

# =================================================================== 5/1  taxed more than stocks: scissors snip a slice off the ingot
def scissors(pg, x, y, al, sd):
    """pivot (x, y), blades pointing down, opened by al degrees each side"""
    a = math.radians(al)
    for s in (-1, 1):
        tip = (x + s * 165 * math.sin(a), y + 165 * math.cos(a))
        pg.stroke([(x - s * 6, y - 8), tip], 17, 'k', 1., sd + 1 + s, wa=.3, tin=.02, tout=.5)
        hx, hy = x - s * (30 + 74 * math.sin(a)), y - 62
        pg.stroke([(x, y), (hx, hy + 26)], 13, 'k', 1., sd + 4 + s, wa=.3)
        pg.circle(hx - s * 8, hy - 4, 30, 34, 1., 12, 'k', sd + 7 + s, turns=1.03)
    kdot(pg, x, y, 13, 1.)
SN_CX, SN_BASE, SN_W, SN_X = 540, 1205, 470, 628
def snip_state(u):
    if u < .35: return 800., 26.
    if u < .6: return 800., lerp(26, 40, eout((u - .35) / .25))
    if u < .78: return lerp(800, 850, ein((u - .6) / .18)), lerp(40, 3, ein((u - .6) / .18))
    if u < 1.12: q = ease((u - .84) / .26); return lerp(850, 935, q), lerp(3, 34, q)
    if u < 1.3: return lerp(935, 990, ein((u - 1.12) / .18)), lerp(34, 3, ein((u - 1.12) / .18))
    q = ease(clamp((u - 1.42) / .5)); return lerp(990, 790, q), lerp(3, 22, q)
def sc_h_snip(pg, u, D, b, sd):
    tline(pg, u, 0., 540, 366, 'GOLD CAN BE', fit('GOLD CAN BE', 'serif', 700, 620, 104), sd)
    tline(pg, u, .14, 540, 494, 'TAXED MORE', fit('TAXED MORE', 'serif', 700, 760, 140), sd + 1)
    thand(pg, u, .28, 540, 622, 'than your stocks', 82, sd + 2)
    k = SN_W / 76; h = 40 * k; top = SN_BASE - h
    TL, TR, BR, BL = ingot_pts(SN_CX, SN_BASE, SN_W)
    cut_done = SN_BASE if u >= 1.3 else (top + h * .5 * clamp((u - .66) / .12) if u < 1.12 else top + h * (.5 + .5 * clamp((u - 1.12) / .18)))
    q = eout(clamp((u - 1.34) / .4)) if u > 1.34 else 0.
    ang = .13 * q + ring(u, 1.74, .02, 13, 6); dx = 40 * q
    bev = top + 12 * k
    def bevel(pts_l, pts_r, pg_):
        pg_.d['g'].line([(pts_l[0] * S, pts_l[1] * S), (pts_r[0] * S, pts_r[1] * S)], fill=0, width=int(3 * k * S))
    poly(pg, [TL, (SN_X, top), (SN_X, SN_BASE), BL], 'g'); bevel((SN_CX - 26 * k, bev), (SN_X, bev), pg)
    def right(p):
        poly(p, [(SN_X, top), TR, BR, (SN_X, SN_BASE)], 'g'); bevel((SN_X, bev), (SN_CX + 26 * k, bev), p)
        if q: p.stroke([(SN_X, top), (SN_X, SN_BASE)], 7, 'k', 1., sd + 5, wa=.3)
    if q: xform(pg, right, BR[0], BR[1], rot=ang, dx=dx)
    else: right(pg)
    if u > .66: pg.stroke([(SN_X, top), (SN_X, cut_done)], 7, 'k', 1., sd + 4, wa=.3)
    y, al = snip_state(u); scissors(pg, SN_X, y - (0 if u < 1.42 else 0), al, sd + 6)
    specks(pg, u, 1.74, 770, SN_BASE, sd + 8, n=4, spread=50)
def cue_h_snip(D, b, sd):
    return cue_stamp0(sd) + [(.36, X.tick(2000, .07)), (.76, snip(.26, sd)), (1.0, X.tick(2100, .06)), (1.28, snip(.3, sd + 1)), (1.74, clank(820, .14, sd)), (1.75, X.thud(80, .4, .35))]

# =================================================================== 6/1  behind from the first moment: the coin rolls back behind the even line
RL_X0, RL_X1, RL_R, RL_Y = 700, 320, 138, 1122
def roll_x(u):
    if u < .5: return RL_X0
    if u < .75: return RL_X0 + 26 * math.sin(math.pi * (u - .5) / .25)
    x = lerp(RL_X0, RL_X1, ease(clamp((u - .75) / .95)))
    return x + ring(u, 1.7, -18, 14, 5)
def sc_h_roll(pg, u, D, b, sd):
    tline(pg, u, 0., 540, 385, "YOU'RE BEHIND", fit("YOU'RE BEHIND", 'serif', 700, 760, 150), sd)
    thand(pg, u, .14, 540, 508, 'the moment you buy', 96, sd + 1, 800)
    thand(pg, u, .24, 540, 604, 'a gold coin', 96, sd + 7, 800)
    pg.stroke([(165, RL_Y + 6), (915, RL_Y + 3)], 10, 'k', 1., sd + 2, wa=.7)
    x = roll_x(u); ang = -2 * math.pi * clamp((RL_X0 - x) / (RL_X0 - RL_X1))
    bottom = RL_Y if abs(x - RL_X0) > RL_R + 12 else RL_Y - 2 * RL_R - 22
    pg.dashed([(RL_X0, 752), (RL_X0, bottom)], 7, 'k', 1., sd + 3, dash=(22, 16))
    note(pg, RL_X0, 716, 'even', 70, sd + 4)
    coin_face(pg, x, RL_Y - RL_R - 2, RL_R, sd + 5, ang, '1 oz')
    if x < 640:
        pg.arrow((660, 1185), (max(x + 10, RL_X1 + 10), 1185), 0., 1., 9, 'k', sd + 6, head=30, a=pn(u, .95, 1.15))
def cue_h_roll(D, b, sd):
    o = cue_stamp0(sd) + [(.62, X.tap(900, .07, sd))]
    o += [(.75 + .95 * (.5 - math.cos(math.pi * j / 9) / 2), X.tick(2100 - 50 * j, .05)) for j in range(1, 9)]
    return o + [(1.7, coin(1900, .14)), (1.86, coin(2150, .07))]

# =================================================================== 7/1  gold won't always save you: the gold umbrella flips inside out
def umb_state(u):
    tf = 1.08
    if u < tf - .18: return 1.
    if u < tf: return 1 + .08 * math.sin(math.pi / 2 * (u - tf + .18) / .18)
    return 1.08 - 1.08 * over(clamp((u - tf) / .28), 1.6) + ring(u, tf + .28, .09, 22, 4.5)
def sc_h_umbrella(pg, u, D, b, sd):
    head(pg, u, "GOLD WON'T ALWAYS", 'SAVE YOU IN A CRASH', sd, 372, 498, 104, 100)
    cx, cy = 540, 945; k = umb_state(u); dip = 14 * math.sin(math.pi * clamp((u - .45) / .4)); sway = ring(u, 1.36, .045, 9, 2.0)
    rx = lerp(236, 282, clamp(k)); top_y = lerp(cy - 36, cy - 222, k) + dip; end_y = lerp(cy - 196, cy, k) + dip
    def um(p):
        prof = [(cx - rx + 2 * rx * s, end_y + (top_y - end_y) * math.sin(math.pi * s) ** (.7 if k > .5 else 1.)) for s in np.linspace(0, 1, 40)]
        sg = -1 if k > .4 else 1
        rim = [(cx + rx - 2 * rx * s, end_y + sg * 30 * abs(math.sin(4 * math.pi * s))) for s in np.linspace(0, 1, 64)]
        poly(p, prof + rim, 'g')
        p.stroke(prof, 10, 'k', 1., sd + 2, wa=.4, tin=.02, tout=.02); p.stroke(rim, 8, 'k', 1., sd + 3, wa=.3, tin=.02, tout=.02)
        for j, s in enumerate((.25, .5, .75)):
            p.stroke([(cx, top_y + 6), (cx - rx + 2 * rx * s, end_y - (4 if k > .4 else -4))], 4, 'k', 1., sd + 4 + j, wa=.3)
        p.stroke([(cx, top_y - 34), (cx, top_y)], 12, 'k', 1., sd + 8, wa=.2)
        st = max(end_y, top_y) - 26 if k > .4 else max(top_y, end_y)
        p.stroke([(cx, st), (cx, 1182)] + bezier((cx, 1182), (cx - 4, 1232), (cx - 36, 1232), 8) + bezier((cx - 36, 1232), (cx - 70, 1228), (cx - 68, 1190), 8), 13, 'k', 1., sd + 9, wa=.3)
    if sway: xform(pg, um, cx, 1200, rot=sway)
    else: um(pg)
    r = random.Random(sd)
    for j in range(24):
        x = 176 + j * 32.6 + r.uniform(-10, 10); ph = r.uniform(0, 420); y = 610 + (u * (520 + r.uniform(-60, 60)) + ph) % 430
        if not (abs(x - cx) < rx + 26 and y + 36 > min(top_y, end_y) - 44):
            pg.stroke([(x, y), (x - 13, y + 48)], 6, 'k', 1., sd + 20 + j, wa=.2, a=pn(y, 610, 660))
    for j, (yy, L) in enumerate(((760, 150), (862, 196), (1066, 170))):
        t_ = .86 + .07 * j
        if u > t_:
            pg.stroke(bezier((158, yy + 6), (158 + L * .7, yy - 22), (158 + L, yy + 2), 16) + bezier((158 + L, yy + 2), (158 + L + 22, yy + 16), (158 + L - 4, yy + 26), 8), 7, 'k', pn(u, t_, t_ + .25), sd + 40 + j, wa=.4, a=1 - pn(u, 1.7, 2.1))
def cue_h_umbrella(D, b, sd):
    return cue_stamp0(sd) + [(0., rain(2.4, .06, sd)), (.82, gust(.75, .13, sd)), (1.1, crack(.26, sd)), (1.11, boing(170, .45, .12)), (1.38, creak(.5, 140, .06, sd))]
