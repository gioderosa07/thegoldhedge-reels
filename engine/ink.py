#!/usr/bin/env python3
"""ink.py - 'two-ink print on paper' toolkit for The Gold Hedge reels.
Everything is drawn into two ink masks (black, gold) at 2x; they multiply onto a paper texture (so gold over black stays black,
like real overprint). Strokes are variable-width marker lines with a slow wobble plus a 10 fps 'boil'. No cards, pills, glows."""
import math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageChops

W, H, S, FPS = 1080, 1920, 2, 30
BG = (246, 245, 242); GOLD = (201, 162, 39); LGOLD = (226, 208, 150); INK = (17, 17, 17); GREY = (128, 124, 116)
import os as _os
GF = IF = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'fonts') + '/'
REG = (5, -4)                                   # the gold plate sits a hair off the black one (print misregistration), px at 1x

# ------------------------------------------------------------------ small maths
def clamp(x, a=0., b=1.): return a if x < a else b if x > b else x
def ease(x): x = clamp(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def eout2(x): x = clamp(x); return 1 - (1 - x) ** 2
def ein(x): x = clamp(x); return x * x
def P(t, st, d=.5, f=eout): return f((t - st) / d)
def lerp(a, b, k): return a + (b - a) * k

_ph = {}
def _phases(seed):
    if seed not in _ph:
        r = random.Random(seed * 7919 + 13); _ph[seed] = [r.uniform(0, 6.2832) for _ in range(4)]
    return _ph[seed]
def wob(seed, u):
    """smooth noise in about [-1, 1]; u may be a numpy array"""
    p = _phases(seed)
    return .5 * np.sin(u + p[0]) + .3 * np.sin(u * 2.31 + p[1]) + .2 * np.sin(u * 5.17 + p[2])

# ------------------------------------------------------------------ fonts
_fc = {}
def Fn(kind, size, wght=None):
    k = (kind, size, wght)
    if k not in _fc:
        if kind in ('serif', 'serif-i'):
            f = ImageFont.truetype(GF + ('Lora-Variable.ttf' if kind == 'serif' else 'Lora-Italic-Variable.ttf'), int(size * S))
            f.set_variation_by_axes([wght or 400])
        else:
            f = ImageFont.truetype(IF + {'reg': 'InterDisplay-Regular.otf', 'med': 'InterDisplay-Medium.otf', 'semi': 'InterDisplay-SemiBold.otf',
                                         'bold': 'InterDisplay-Bold.otf', 'xbold': 'InterDisplay-ExtraBold.otf'}[kind], int(size * S))
        _fc[k] = f
    return _fc[k]

# ------------------------------------------------------------------ paper + ink grain (static, built once)
def make_paper(seed=11):
    rng = np.random.default_rng(seed)
    base = np.empty((H, W, 3), np.float32); base[:] = BG
    fine = rng.normal(0, 1.7, (H, W)).astype(np.float32)
    mot = cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (H // 24, W // 24)).astype(np.float32), (0, 0), 1.6), (W, H), interpolation=cv2.INTER_CUBIC) * 2.2
    fib = np.zeros((H, W), np.float32)
    for _ in range(520):                                   # a few paper fibres
        x, y = int(rng.uniform(0, W)), int(rng.uniform(0, H)); L = rng.uniform(8, 26); a = rng.uniform(0, 6.28)
        cv2.line(fib, (x, y), (int(x + L * math.cos(a)), int(y + L * math.sin(a))), -rng.uniform(1.5, 4.5), 1, cv2.LINE_AA)
    dust = np.zeros((H, W), np.float32)
    for _ in range(70):
        cv2.circle(dust, (int(rng.uniform(0, W)), int(rng.uniform(0, H))), int(rng.choice([1, 1, 1, 2])), -rng.uniform(4, 10), -1, cv2.LINE_AA)
    n = fine + mot + fib + dust
    base[..., 0] += n * 1.0; base[..., 1] += n * 1.0; base[..., 2] += n * 1.08
    return np.clip(base, 0, 255).astype(np.uint8)

def make_grain(seed=5):
    rng = np.random.default_rng(seed)
    g = np.abs(rng.normal(0, 1, (H, W))).astype(np.float32) * 11
    g = cv2.GaussianBlur(g, (0, 0), .55) * 1.6
    holes = (rng.random((H, W)) > .9992).astype(np.float32) * 60; holes = cv2.GaussianBlur(holes, (0, 0), 1.2) * 5
    return np.clip(255 - g - holes, 190, 255).astype(np.uint8)

_PAPER = _GRAIN = None
def assets():
    global _PAPER, _GRAIN
    if _PAPER is None: _PAPER, _GRAIN = make_paper(), make_grain()
    return _PAPER, _GRAIN

def _tint_lut(ink_rgb):
    """paper * tint(mask) == ink colour on bare paper; mask 255 -> full ink"""
    out = []
    for c in range(3):
        r = ink_rgb[c] / BG[c]
        out.append(np.array([clamp(255 - v / 255. * (255 - 255 * r), 0, 255) for v in range(256)], np.uint8))
    return out
_LUT = {'k': _tint_lut(INK), 'g': _tint_lut(GOLD)}

# ------------------------------------------------------------------ geometry helpers
def resample(pts, step):
    Pp = np.asarray(pts, float)
    seg = np.hypot(*np.diff(Pp, axis=0).T); cum = np.r_[0, np.cumsum(seg)]; L = float(cum[-1])
    if L < 1e-6: return Pp[:1], np.zeros(1), 0.
    n = max(2, int(L / step) + 1); sv = np.linspace(0, L, n)
    return np.c_[np.interp(sv, cum, Pp[:, 0]), np.interp(sv, cum, Pp[:, 1])], sv, L

def bezier(p0, p1, p2, n=40):
    t = np.linspace(0, 1, n)[:, None]; a, b, c = map(np.asarray, (p0, p1, p2))
    return ((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t ** 2 * c).tolist()

def bridge(waypts, seed=1, vol=1., per=14):
    """a believable price series through waypoints: linear + brownian-bridge noise (smaller near the waypoints)"""
    r = random.Random(seed); out = []
    for (x0, y0), (x1, y1) in zip(waypts[:-1], waypts[1:]):
        n = max(2, int(abs(x1 - x0) / per)); dev = 0.; ys = []
        for i in range(n):
            k = i / n; dev = dev * .72 + r.gauss(0, 1) * vol
            ys.append(dev * math.sin(math.pi * k) ** .8)
        for i in range(n): out.append((lerp(x0, x1, i / n), lerp(y0, y1, i / n) + ys[i]))
    out.append(waypts[-1]); return out

# ------------------------------------------------------------------ hand lettering (per-glyph jitter, cached)
_hc = {}
def hand_img(txt, kind, size, wght, seed, jit):
    key = (txt, kind, size, wght, seed, jit)
    if key in _hc: return _hc[key]
    font = Fn(kind, size, wght); r = random.Random(seed); fs = font.size
    pad = int(14 * S); tw = sum(font.getlength(ch) for ch in txt)
    im = Image.new('L', (int(tw + 2 * pad), int(fs * 1.9 + 2 * pad)), 0); x = float(pad)
    for ch in txt:
        a_ = font.getlength(ch)
        if ch != ' ':
            g = Image.new('L', (int(a_ + 2 * pad), int(fs * 1.9)), 0)
            ImageDraw.Draw(g).text((pad, fs * .35), ch, font=font, fill=255, anchor='la')
            g = g.rotate(r.uniform(-2.6, 2.6) * jit, resample=Image.BICUBIC, center=(pad + a_ / 2, fs * .95))
            dy = int(r.uniform(-2.4, 2.4) * jit * S)
            im.paste(255, (int(x - pad), pad + dy), g)
        x += a_ * (1 + r.uniform(-.015, .02) * jit)
    bb = im.getbbox(); im = im.crop((bb[0] - 4, bb[1] - 4, bb[2] + 4, bb[3] + 4)) if bb else im
    _hc[key] = im; return im

_hr = {}
def hand_rot(img_key, im, rot):
    k = (img_key, round(rot, 2))
    if k not in _hr: _hr[k] = im.rotate(rot, resample=Image.BICUBIC, expand=True) if abs(rot) > .01 else im
    return _hr[k]

# ------------------------------------------------------------------ the page: two ink masks
class Page:
    def __init__(self, bs=0):
        self.m = {'k': Image.new('L', (W * S, H * S), 0), 'g': Image.new('L', (W * S, H * S), 0)}
        self.d = {k: ImageDraw.Draw(v) for k, v in self.m.items()}
        self.bs = bs                                   # boil seed: changes every 3 frames

    # ---- text
    def text(self, ink, x, y, txt, font, anchor='ls', a=1.):
        if a <= 0 or not txt: return
        self.d[ink].text((x * S, y * S), txt, font=font, fill=int(255 * clamp(a)), anchor=anchor)
    def spaced(self, ink, x, y, txt, font, track, anchor='lm', a=1.):
        if a <= 0: return
        ws = [font.getlength(ch) for ch in txt]; tot = sum(ws) + track * S * (len(txt) - 1)
        cx = x * S - (tot / 2 if anchor[0] == 'm' else tot if anchor[0] == 'r' else 0)
        for ch, w_ in zip(txt, ws):
            self.d[ink].text((cx, y * S), ch, font=font, fill=int(255 * clamp(a)), anchor='l' + anchor[1]); cx += w_ + track * S
    def hand(self, ink, x, y, txt, kind='serif-i', size=44, wght=None, rot=0., anchor='mm', seed=1, jit=1., a=1.):
        if a <= 0: return
        key = (txt, kind, size, wght, seed, jit); im = hand_rot(key, hand_img(txt, kind, size, wght, seed, jit), rot)
        w_, h_ = im.size; px, py = x * S, y * S
        ox = px - (w_ / 2 if anchor[0] == 'm' else w_ if anchor[0] == 'r' else 0); oy = py - (h_ / 2 if anchor[1] == 'm' else h_ if anchor[1] == 'b' else 0)
        if a < 1: im = im.point(lambda v: int(v * a))
        self.m[ink].paste(255, (int(ox), int(oy)), im)

    # ---- marker line
    def stroke(self, pts, w=9., ink='k', p=1., seed=1, wa=1.5, boil=.6, a=1., tin=.05, tout=.09, p0=0., press=.1):
        if p <= 0 or len(pts) < 2: return
        xy, sv, L = resample(pts, 1.5)
        if L < 1: return
        end = L * min(p, 1.); start = L * p0
        t = np.gradient(xy, axis=0); nr = np.c_[-t[:, 1], t[:, 0]]; nr /= (np.hypot(*nr.T) + 1e-9)[:, None]
        off = wa * wob(seed, sv / 52.) + boil * wob(self.bs * 977 + seed, sv / 19.)
        xy = xy + nr * off[:, None]
        fin = .5 + .5 * np.clip(sv / (tin * L + 1e-6), 0, 1)
        fout = (.4 + .6 * np.clip((L - sv) / (tout * L + 1e-6), 0, 1)) if p >= .999 else 1.
        rad = w / 2 * (1 + press * wob(seed + 7, sv / 37.)) * fin * fout
        dr = self.d[ink]; v = int(255 * clamp(a)); lx = ly = -1e9
        for i in range(len(sv)):
            if sv[i] < start: continue
            if sv[i] > end: break
            x, y = xy[i]; r = float(rad[i] if np.ndim(rad) else rad)
            if (x - lx) ** 2 + (y - ly) ** 2 < max(1.6, r * .55) ** 2 and i != len(sv) - 1: continue
            dr.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=v); lx, ly = x, y

    def dashed(self, pts, w=7., ink='k', p=1., seed=1, dash=(26, 16), a=1., **kw):
        """hand-dashed line: dashes and gaps vary a little"""
        xy, sv, L = resample(pts, 2.0); r = random.Random(seed); pos = 0.; segs = []
        while pos < L:
            d_ = dash[0] * r.uniform(.75, 1.25); segs.append((pos, min(L, pos + d_))); pos += d_ + dash[1] * r.uniform(.7, 1.3)
        for k, (a0, a1) in enumerate(segs):
            if a0 > L * p: break
            m = (sv >= a0) & (sv <= min(a1, L * p))
            if m.sum() >= 2: self.stroke(xy[m].tolist(), w, ink, 1., seed + k, a=a, tin=.2, tout=.2, **kw)

    def hl(self, x0, x1, yc, h, p=1., seed=3, a=1., ink='g', tilt=-5.):
        """highlighter swipe (chisel tip, ragged ends)"""
        if p <= 0: return
        r = random.Random(seed); xe = x0 + (x1 - x0) * p; n = max(3, int((xe - x0) / 9)); top, bot = [], []
        for i in range(n + 1):
            x = x0 + (xe - x0) * i / n; k = (x - x0) / max(1., x1 - x0)
            yy = yc + tilt * k + 1.6 * float(wob(seed, x / 70.)); hh = h * (1 + .05 * float(wob(seed + 1, x / 33.)))
            top.append((x, yy - hh / 2)); bot.append((x, yy + hh / 2))
        j = lambda: r.uniform(-3.5, 3.5)
        top[0] = (top[0][0] + j(), top[0][1]); bot[0] = (bot[0][0] + j() - 3, bot[0][1])
        poly = [(x * S, y * S) for x, y in top + bot[::-1]]
        self.d[ink].polygon(poly, fill=int(255 * clamp(a)))

    # ---- annotation marks
    def circle(self, cx, cy, rx, ry, p=1., w=7., ink='k', seed=2, turns=1.12, a=1., rot=0., t0=-2.2):
        n = 90; pts = []
        for i in range(n + 1):
            th = t0 + turns * 6.2832 * i / n; k = 1 + .045 * (i / n) * turns + .03 * math.sin(th * 2 + seed)
            x, y = rx * k * math.cos(th), ry * k * math.sin(th)
            cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
            pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
        self.stroke(pts, w, ink, p, seed, wa=1.2, a=a, tin=.03, tout=.12)

    def under(self, x0, x1, y, p=1., w=7., ink='k', seed=4, a=1., bow=3., slope=-4.):
        mid = ((x0 + x1) / 2, y + slope / 2 + bow)
        self.stroke(bezier((x0, y), mid, (x1, y + slope), 24), w, ink, p, seed, wa=1., a=a)

    def arrow(self, p0, p1, bend=40., p=1., w=7., ink='k', seed=5, a=1., head=30.):
        (x0, y0), (x1, y1) = p0, p1; mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1.; ctrl = (mx - dy / L * bend, my + dx / L * bend)
        pts = bezier(p0, ctrl, p1, 36); self.stroke(pts, w, ink, min(p / .88, 1.), seed, a=a, tout=.02)
        if p > .88:
            hp = clamp((p - .88) / .12)
            ang = math.atan2(p1[1] - ctrl[1], p1[0] - ctrl[0])
            for sg in (-1, 1):
                a2 = ang + math.pi + sg * .46; e = (x1 + head * math.cos(a2) * hp, y1 + head * math.sin(a2) * hp)
                self.stroke([p1, e], w * .9, ink, 1., seed + sg + 3, wa=.5, a=a, tin=.01, tout=.2)

    def cross(self, cx, cy, r, p=1., w=8., ink='k', seed=6, a=1.):
        self.stroke([(cx - r, cy - r * .9), (cx + r, cy + r * .95)], w, ink, clamp(p * 2), seed, a=a)
        if p > .5: self.stroke([(cx + r * .95, cy - r), (cx - r * 1.02, cy + r * .9)], w, ink, clamp(p * 2 - 1), seed + 1, a=a)

    def scribble(self, x0, y0, x1, y1, p=1., w=6., ink='g', seed=7, n=7, a=1.):
        pts = []
        for i in range(n * 2 + 1):
            k = i / (n * 2); pts.append((lerp(x0, x1, k), y0 if i % 2 == 0 else y1))
        self.stroke(pts, w, ink, p, seed, wa=2.5, a=a, tin=.02, tout=.05)

    # ---- brand
    def ingot(self, cx, cy, w, ink='g', a=1.):
        k = w / 76; x0, y0 = cx - 38 * k, cy - 24 * k
        self.d[ink].polygon([((x0 + x * k) * S, (y0 + y * k) * S) for x, y in [(16, 4), (60, 4), (72, 44), (4, 44)]], fill=int(255 * clamp(a)))
        self.d[ink].line([((x0 + 12 * k) * S, (y0 + 16 * k) * S), ((x0 + 64 * k) * S, (y0 + 16 * k) * S)], fill=0, width=max(1, int(3 * k * S)))

    def lockup(self, cx, cy, size=24):
        f = Fn('semi', size); word = 'THE GOLD HEDGE'; sp = size * .22
        tw = (sum(f.getlength(ch) for ch in word)) / S + sp * (len(word) - 1); iw = size * 1.9; gap = size * .7; tot = iw + gap + tw
        self.ingot(cx - tot / 2 + iw / 2, cy + 4 + size / 24, iw)      # +4: cancels the gold plate's misregistration (REG) so the ingot sits level with the lettering
        self.spaced('k', cx - tot / 2 + iw + gap, cy + 1, word, f, sp, 'lm')

# ------------------------------------------------------------------ compose
def _cam_matrix(cam, shift=(0., 0.)):
    z, tx, ty, rot = cam
    M = cv2.getRotationMatrix2D((W / 2, H / 2), rot, z); M[0, 2] += tx + shift[0]; M[1, 2] += ty + shift[1]
    return M

def compose(pg, ov, cam=(1., 0., 0., 0.), ov_shift=(0., 0.)):
    paper, grain = assets()
    M = _cam_matrix(cam); M2 = np.vstack([M, [0, 0, 1]]) @ np.diag([1 / S, 1 / S, 1.])
    Mg = _cam_matrix(cam, REG); M2g = np.vstack([Mg, [0, 0, 1]]) @ np.diag([1 / S, 1 / S, 1.])
    img = cv2.warpAffine(paper, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    for ink, mk, MM in (('g', pg.m['g'], M2g), ('k', pg.m['k'], M2)):
        m = cv2.warpAffine(np.asarray(mk), MM[:2], (W, H), flags=cv2.INTER_LINEAR)
        m = cv2.multiply(m, grain, scale=1 / 255.)
        tint = cv2.merge([cv2.LUT(m, _LUT[ink][c]) for c in range(3)]); img = cv2.multiply(img, tint, scale=1 / 255.)
    if ov is not None:                                  # screen-space layer (logo, captions): no camera
        for ink, off in (('g', REG), ('k', (0, 0))):
            m = cv2.resize(np.asarray(ov.m[ink]), (W, H), interpolation=cv2.INTER_AREA)
            if off != (0, 0): m = cv2.warpAffine(m, np.float32([[1, 0, off[0]], [0, 1, off[1]]]), (W, H))
            m = cv2.multiply(m, grain, scale=1 / 255.)
            tint = cv2.merge([cv2.LUT(m, _LUT[ink][c]) for c in range(3)]); img = cv2.multiply(img, tint, scale=1 / 255.)
    return img                                          # RGB uint8
