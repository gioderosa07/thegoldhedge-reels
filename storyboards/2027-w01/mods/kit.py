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

# =================================================================== week 1, 2027
def at(b, frac):
    """time (inside the beat) at which this fraction of the beat's speech has been spoken"""
    s = b.get('_segs') or []
    if not s: return frac * 3.
    tot = sum(e - a for a, e in s); need = frac * tot
    for a, e in s:
        if need <= e - a: return a + need
        need -= e - a
    return s[-1][1]

def tline(pg, u, t0, x, y, txt, size, sd, ink='k'):
    """a bold serif line stamped onto the page"""
    slam(pg, u, t0, lambda p: p.text(ink, x, y + size * .31, txt, Fn('serif', size, 700), 'ms'), x, y, .15, 1.22)

def tslab(pg, u, t0, x, y, txt, size, sd, tilt=-4, pad=38):
    slam(pg, u, t0, lambda p: slab_word(p, x, y, txt, size, 1, 1, sd, tilt, pad=pad), x, y, .17, 1.2)

def thand(pg, u, t0, x, y, txt, size, sd, width=800, rot=-1.4):
    sz = hfit(txt, 'serif-i', size, 600, width)
    slam(pg, u, t0, lambda p: p.hand('k', x, y, txt, 'serif-i', sz, 600, rot=rot, seed=sd, jit=.8), x, y, .14, 1.16)

def note(pg, x, y, txt, size, sd, a=1., rot=-1.2, width=700, kind='serif-i', wght=600, anchor='mm'):
    """a hand-written label"""
    if a <= 0: return
    sz = hfit(txt, kind, size, wght, width)
    pg.hand('k', x, y, txt, kind, sz, wght, rot=rot, seed=sd, jit=.7, a=a, anchor=anchor)

def cue_stamp0(sd, second=.14):
    o = [(0., X.stamp(.95, 52)), (0., X.thud(50, .55, .5))]
    if second is not None: o += [(second, X.stamp(.85, 57)), (second, X.thud(62, .45, .45))]
    return o

def rrect(x0, y0, x1, y1, r=34, n=6):
    """outline points of a rounded rectangle (closed)"""
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        pts += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cy + r * math.sin(math.radians(a0 + 90 * i / n))) for i in range(n + 1)]
    return pts + [pts[0]]

def hatch(pg, x0, y0, x1, y1, sd, p=1., gap=34, w=4, a=1.):
    """diagonal marker hatching inside a box"""
    r = random.Random(sd); lines = []; c = x0 + y0 + gap
    while c < x1 + y1:
        xa = max(x0, c - y1); xb = min(x1, c - y0)
        if xb - xa > 6: lines.append([(xa + r.uniform(-2, 2), c - xa), (xb + r.uniform(-2, 2), c - xb)])
        c += gap * r.uniform(.85, 1.15)
    n = int(len(lines) * clamp(p) + .999) if p > 0 else 0
    for i in range(n): pg.stroke(lines[i], w, 'k', 1., sd + i, wa=.4, a=a)

def coin_face(pg, x, y, r, sd, ang=0., txt='', fill=True, a=1.):
    """a gold coin seen from the front: filled disc, inner rim, a stamped mark that shows rotation"""
    if fill: pg.d['g'].ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=int(255 * clamp(a)))
    pg.circle(x, y, r, r, 1., max(4, r * .07), 'k', sd, turns=1.02, a=a)
    pg.circle(x, y, r * .76, r * .76, 1., max(3, r * .035), 'k', sd + 1, turns=1., a=a)
    if txt:
        def t(p): p.text('k', x, y + r * .15, txt, Fn('serif', int(r * .44), 700), 'ms')
        xform(pg, t, x, y, rot=ang, a=a)

def note_bill(pg, x, y, w, sd, ang=0., a=1.):
    """a banknote: double outline, a round medallion and a $"""
    h = w * .52
    def d(p):
        p.stroke(box_loop((x - w / 2, y - h / 2, x + w / 2, y + h / 2), sd, 2.), 6, 'k', 1., sd, wa=.4, tin=.01, tout=.01)
        p.stroke(box_loop((x - w / 2 + 12, y - h / 2 + 12, x + w / 2 - 12, y + h / 2 - 12), sd + 1, 1.5), 3, 'k', 1., sd + 1, wa=.3, tin=.01, tout=.01)
        p.circle(x, y, h * .26, h * .26, 1., 4, 'k', sd + 2, turns=1.)
        p.text('k', x, y + h * .13, '$', Fn('serif', int(h * .38), 700), 'ms')
    xform(pg, d, x, y, rot=ang, a=a)

# ------------------------------------------------------------------ sound families of week 1, 2027
def clank(f=620, peak=.2, sd=0):
    t = X.tt(.45); s = sum(a_ * np.sin(2 * np.pi * f * m * t) * np.exp(-t / d_) for m, a_, d_ in [(1, 1, .09), (2.32, .7, .07), (3.9, .5, .05), (5.4, .3, .03)])
    r = np.random.default_rng(sd + 700); c = X.hp(r.standard_normal(len(t)), 2000) * np.exp(-t / .004) * .6
    return X.fadeio(X.norm(s + c, peak), .0005, .05)

def snip(peak=.2, sd=0):
    r = np.random.default_rng(sd + 800); t = X.tt(.14); n = X.hp(r.standard_normal(len(t)), 3500)
    env = np.exp(-t / .006) + .8 * np.exp(-np.maximum(0, t - .04) / .008) * (t > .04)
    return X.fadeio(X.norm(n * env + .25 * np.sin(2 * np.pi * 4200 * t) * np.exp(-t / .02), peak), .0003, .02)

def keyclick(peak=.09, sd=0):
    r = np.random.default_rng(sd + 900); t = X.tt(.05); n = X.bp(r.standard_normal(len(t)), 1200, 5000) * np.exp(-t / .006)
    return X.fadeio(X.norm(n + .5 * np.sin(2 * np.pi * (180 + 60 * r.random()) * t) * np.exp(-t / .012), peak), .0003, .01)

def boing(f=240, d=.5, peak=.12):
    t = X.tt(d); fr = f * (1 + .25 * np.sin(2 * np.pi * 11 * t) * np.exp(-t / .18))
    return X.fadeio(X.norm(np.sin(2 * np.pi * np.cumsum(fr) / X.SR) * np.exp(-t / (d * .35)), peak), .002, .05)

def rain(d=2., peak=.04, sd=0):
    r = np.random.default_rng(sd + 1000); t = X.tt(d); n = X.hp(r.standard_normal(len(t)), 5000)
    drops = X.bp((r.random(len(t)) > .9985) * r.standard_normal(len(t)) * 8, 1500, 8000)
    env = np.minimum(1, t / .15) * np.clip((d - t) / .4, 0, 1)
    return X.fadeio(X.norm((n * .35 + drops) * env, peak), .01, .1)

def gust(d=.9, peak=.1, sd=0):
    r = np.random.default_rng(sd + 1100); t = X.tt(d); n = r.standard_normal(len(t))
    s = X.bp(n, 200, 900) * (1 - t / d) + X.bp(n, 500, 2200) * (t / d)
    return X.fadeio(X.norm(s * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5, peak), .02, .1)

def wood(f=190, peak=.2, sd=0):
    t = X.tt(.18); s = np.sin(2 * np.pi * f * t) * np.exp(-t / .03) + .6 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t / .015)
    r = np.random.default_rng(sd + 1200); c = X.bp(r.standard_normal(len(t)), 800, 3000) * np.exp(-t / .004) * .5
    return X.fadeio(X.norm(s + c, peak), .0004, .03)

def ting(f=3100, peak=.1):
    t = X.tt(.9); s = np.sin(2 * np.pi * f * t) * np.exp(-t / .25) + .4 * np.sin(2 * np.pi * f * 2.03 * t) * np.exp(-t / .12)
    return X.fadeio(X.norm(s, peak), .001, .1)

def mk(b, name, frac):
    """in-beat time of a spoken word (from the voice timings stored in the storyboard), or a fraction of the speech"""
    m = b.get('marks') or {}
    return (b.get('_say0', .12) + m[name]) if name in m else at(b, frac)
