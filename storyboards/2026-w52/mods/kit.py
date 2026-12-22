"""Week 52 motion kit (RUNBOOK 3c): anticipation, follow-through, damped settles, ink specks, rotated ingots, warped sub-drawings,
and the extra sound families of this week. Every move here is eased; nothing runs at a constant speed."""
import math, random
import numpy as np, cv2
from PIL import Image
from build import *

# ------------------------------------------------------------------ timing
def seg(b, k, default=None):
    s = b.get('_segs', [])
    if k < len(s): return s[k]
    d = default if default is not None else (s[-1][1] if s else 0.)
    return (d, d + .5)

def dv(b, D):
    """closing pictures: the length they would have without the sign-off (voice end + .55 s), never D"""
    s = b.get('_segs'); return s[-1][1] + .55 if s else D

def say_end(b, D): s = b.get('_segs'); return s[-1][1] if s else D

# ------------------------------------------------------------------ curves
def back(x, a=.1, lead=.22):
    """anticipation: a small pull the other way, then an ease-out to 1"""
    x = clamp(x)
    if x < lead: return -a * math.sin(math.pi * x / lead)
    return eout((x - lead) / (1 - lead))

def over(x, c=1.25):
    """ease-out that overshoots a little and comes back (arrowheads, bars, needles)"""
    x = clamp(x); y = x - 1; return 1 + (c + 1) * y ** 3 + c * y ** 2

def ring(u, t0, amp, freq=15., dec=6.):
    """damped wobble after a landing; 0 before t0"""
    if u < t0: return 0.
    j = u - t0; return amp * math.exp(-j * dec) * math.sin(j * freq)

def pnb(u, a, b, f=back): return f((u - a) / max(.001, b - a))

# ------------------------------------------------------------------ drawing helpers
def kdot(pg, x, y, r, p=1.):
    """a black dot (dot() in the engine is gold: keep gold for the one focal point)"""
    r = r * p
    if r > 0: pg.d['k'].ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)

def poly(pg, pts, ink='k', v=255): pg.d[ink].polygon([(x * S, y * S) for x, y in pts], fill=v)

def rot_pts(pts, cx, cy, ang):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]

def ingot_pts(cx, cy, w, sx=1., sy=1.):
    """trapezoid of the brand ingot; (cx, cy) = centre of its base line"""
    k = w / 76; h = 40 * k
    return [(cx + (-22 * k) * sx, cy - h * sy), (cx + 22 * k * sx, cy - h * sy), (cx + 34 * k * sx, cy), (cx - 34 * k * sx, cy)]

def ingot2(pg, cx, cy, w, ang=0., ink='g', sx=1., sy=1., a=1., piv=None, outline=0., sd=1):
    """an ingot standing on (cx, cy) (base centre), rotated by ang (rad) around piv (default: base centre), with the bevel line;
    outline > 0 draws it as a marker outline of that width instead of a filled shape"""
    k = w / 76; pts = ingot_pts(cx, cy, w, sx, sy); px, py = piv or (cx, cy)
    pts = rot_pts(pts, px, py, ang); v = int(255 * clamp(a))
    h = 40 * k * sy; l0 = (cx - 26 * k * sx, cy - h + 12 * k * sy); l1 = (cx + 26 * k * sx, cy - h + 12 * k * sy)
    l0, l1 = rot_pts([l0, l1], px, py, ang)
    if outline:
        pg.stroke(pts + [pts[0]], outline, ink, 1., sd, wa=.5, boil=.4, a=a, tin=.01, tout=.01)
        l0, l1 = rot_pts([(cx - 20 * k * sx, cy - h + 12 * k * sy), (cx + 20 * k * sx, cy - h + 12 * k * sy)], px, py, ang)
        pg.stroke([l0, l1], outline * .7, ink, 1., sd + 1, wa=.3, boil=.3, a=a); return
    poly(pg, pts, ink, v)
    pg.d[ink].line([(l0[0] * S, l0[1] * S), (l1[0] * S, l1[1] * S)], fill=0, width=max(1, int(3 * k * S)))

def ingot_out(pg, cx, cy, w, sd, p=1., wd=7, ink='k', dashed=False):
    pts = ingot_pts(cx, cy, w); loop = pts + [pts[0]]
    if dashed: pg.dashed(loop, wd, ink, p, sd, dash=(22, 14))
    else: pg.stroke(loop, wd, ink, p, sd, wa=.8, tin=.01, tout=.01)

def drop_ingot(pg, u, t0, x, y, w, sd, fall=300., ink='g', lift=10., dur=.3, rock=.05, outline=0., fade=0.):
    """lifts a hair (anticipation), falls accelerating, lands with a squash, then rocks once (follow-through). returns landing time"""
    tl = t0 + .1 + dur
    if u < t0: return tl
    if u < t0 + .1: yy = y - fall - lift * eout((u - t0) / .1)
    elif u < tl: yy = lerp(y - fall - lift, y, ein((u - t0 - .1) / dur))
    else: yy = y
    sq = 1. - ring(u, tl, .07, 22, 9) if u >= tl else 1.
    ang = ring(u, tl + .03, rock * (1 if sd % 2 else -1), 13, 5.5)
    piv = (x + (34 * w / 76) * (1 if ang > 0 else -1), y)
    a = 1. if fade <= 0 else clamp((u - t0) / fade)
    ingot2(pg, x, yy, w, ang, ink, sx=2 - sq, sy=sq, piv=piv if u >= tl else None, outline=outline, sd=sd, a=a)
    return tl

def specks(pg, u, t0, x, y, sd, n=4, spread=60., ink='k', up=1.):
    """ink specks thrown off by a landing: they fly out, slow down and drop a little (they stay, like real splatter)"""
    if u < t0: return
    r = random.Random(sd * 31 + 7); k = eout(clamp((u - t0) / .45)); g = ein(clamp((u - t0 - .15) / .5))
    for i in range(n):
        ang = math.radians(r.uniform(200, 340) if up else r.uniform(0, 360)); d = spread * r.uniform(.55, 1.2); rr = r.uniform(2.2, 5.2)
        px = x + math.cos(ang) * d * k; py = y + math.sin(ang) * d * k + 14 * g
        pg.d[ink].ellipse([(px - rr) * S, (py - rr) * S, (px + rr) * S, (py + rr) * S], fill=255)

def xform(pg, draw, cx, cy, sx=1., sy=1., rot=0., dx=0., dy=0., a=1.):
    """draw into a scratch page, then scale/rotate it around (cx, cy) and move it by (dx, dy): signs that flip, notes that swing"""
    tp = Page(pg.bs); draw(tp)
    M = cv2.getRotationMatrix2D((cx * S, cy * S), -math.degrees(rot), 1.)
    A = np.array([[sx, 0, (1 - sx) * cx * S], [0, sy, (1 - sy) * cy * S], [0, 0, 1]])
    M = np.vstack([M, [0, 0, 1]]) @ A; M[0, 2] += dx * S; M[1, 2] += dy * S
    for ink in ('k', 'g'):
        arr = np.asarray(tp.m[ink])
        if not arr.any(): continue
        wv = cv2.warpAffine(arr, M[:2], (W * S, H * S), flags=cv2.INTER_LINEAR)
        if a < 1: wv = (wv * a).astype(np.uint8)
        pg.m[ink].paste(255, (0, 0), Image.fromarray(wv))

def clip_draw(pg, draw, box):
    """draw only inside box = (x0, y0, x1, y1): digits rolling in a window"""
    tp = Page(pg.bs); draw(tp); bx = tuple(int(v * S) for v in box)
    for ink in ('k', 'g'):
        c = tp.m[ink].crop(bx)
        if c.getbbox(): pg.m[ink].paste(255, bx[:2], c)

def knock(pg, x, y, txt, font, ink='k', anchor='ms'):
    """text cut out of a filled shape (paper shows through)"""
    pg.d[ink].text((x * S, y * S), txt, font=font, fill=0, anchor=anchor)

def rbox(pts_box, sd, j=3.):
    """a hand-cut rectangle outline: corners jittered"""
    x0, y0, x1, y1 = pts_box; r = random.Random(sd)
    q = lambda: r.uniform(-j, j)
    return [(x0 + q(), y0 + q()), (x1 + q(), y0 + q()), (x1 + q(), y1 + q()), (x0 + q(), y1 + q()), None]

def box_loop(pts_box, sd, j=3.):
    b = rbox(pts_box, sd, j); return b[:4] + [b[0]]

# ------------------------------------------------------------------ sound families of week 52
def crack(peak=.32, sd=0):
    """a dry crack: a sharp broadband snap and a short splintering tail"""
    r = np.random.default_rng(sd + 300); t = X.tt(.32); n = r.standard_normal(len(t))
    snap = X.hp(n, 2500) * np.exp(-t / .004)
    tail = X.bp(n, 1500, 7000) * np.exp(-t / .05) * (r.random(len(t)) > .82) * 1.6
    return X.fadeio(X.norm(snap + .5 * tail, peak), .0003, .03)

def creak(d=.5, f0=180, peak=.07, sd=0):
    """slow strain: a low, rough, slightly rising buzz"""
    r = np.random.default_rng(sd + 400); t = X.tt(d); fr = f0 * (1 + .25 * t / d)
    ph = 2 * np.pi * np.cumsum(fr) / X.SR; s = np.sign(np.sin(ph)) * (.6 + .4 * r.random(len(t)))
    env = np.minimum(1, t / .08) * np.minimum(1, (d - t) / .1)
    return X.fadeio(X.norm(X.lp(s, 1400) * env, peak), .01, .05)

def plop(f=320, peak=.22):
    """a drop into liquid: a quick upward pitch sweep"""
    t = X.tt(.18); fr = f * (1 + 1.8 * (1 - np.exp(-t / .03)))
    s = np.sin(2 * np.pi * np.cumsum(fr) / X.SR) * np.exp(-t / .05)
    return X.fadeio(X.norm(s, peak), .001, .03)

def pour(d=1.2, peak=.07, sd=0):
    """liquid filling: soft band noise with bubbling"""
    r = np.random.default_rng(sd + 500); t = X.tt(d); n = X.bp(r.standard_normal(len(t)), 300, 1800)
    bub = .6 + .4 * np.sin(2 * np.pi * (9 + 4 * t / d) * t) ** 2
    env = np.minimum(1, t / .15) * np.minimum(1, (d - t) / .25)
    return X.fadeio(X.norm(n * bub * env, peak), .01, .05)

def clack(f=1900, peak=.12, sd=0):
    """split-flap / mechanical counter clack"""
    a = X.tap(f, peak, sd); b = X.tick(f * 1.6, peak * .6); out = np.zeros(max(len(a), len(b) + 300)); out[:len(a)] += a; out[300:300 + len(b)] += b
    return out

def bell(f=2093, d=1.1, peak=.12, rate=18.):
    """an alarm clock ringing: a fast tremolo of a small bell, dying away"""
    t = X.tt(d); s = np.zeros_like(t)
    for m, a_, dec in [(1, 1, .5), (2.76, .4, .2), (5.4, .2, .1)]: s += a_ * np.sin(2 * np.pi * f * m * t) * np.exp(-t / (d * dec + .1))
    trem = .5 + .5 * np.sign(np.sin(2 * np.pi * rate * t)); env = np.exp(-t / (d * .55))
    return X.fadeio(X.norm(s * (.35 + .65 * trem) * env, peak), .002, .1)

def coin(f=2400, peak=.13):
    """a coin landing on a stack: clink plus a tiny rattle"""
    a = X.clink(f, peak); b = X.clink(f * 1.07, peak * .45); out = np.zeros(len(a) + 2600); out[:len(a)] += a; out[2600:2600 + len(b)] += b
    return out

def page(peak=.1, sd=0, lo=500, hi=4200): return X.flick(.16, peak, lo, hi, sd)

def tear(d=.35, peak=.1, sd=0): return X.scratch(d, 2200, 9000, peak, 30., sd)

def hiss(d=1., peak=.05, sd=0):
    r = np.random.default_rng(sd + 600); t = X.tt(d); n = X.hp(r.standard_normal(len(t)), 4000)
    env = np.minimum(1, t / .1) * np.exp(-t / (d * .5)); return X.fadeio(X.norm(n * env, peak), .01, .05)
