#!/usr/bin/env python3
"""The Gold Hedge reel engine: a storyboard (JSON) + the ElevenLabs voiceover -> a finished 1080x1920 reel and cover.

    python3 build.py <storyboard.json> <voice.mp3> <out_dir>            full render: out_dir/<id>.mp4 + <id>_cover.png
    python3 build.py <storyboard.json> <voice.mp3> <out_dir> --check    contact sheet of key frames only (fast)

Storyboard: {"id": "...", "beats": [{"say": "Spoken sentence with *highlight* words.", "scene": "<type>", ...scene fields}]}
The spoken script is the beats' "say" joined with spaces (asterisks removed). Each beat is one scene, cut on the voice.
Scene types and their fields (all text in English, keep it short):
  hook       kicker, words [1-2 words; the last sits on the gold slab]
  number     kicker, value (e.g. "+0.25%", "$3,822"), sub (optional, small line under it)
  chart      kicker, shape (up|down|rise_fall|fall_rise|flat_up|up_flat), label_small (optional), label (optional slab, e.g. "-2%")
  versus     title (slab word), a_label, b_label, a (0-1 bar length, solid black), b (0-1, dashed gold); the difference is highlighted
  steps      kicker, label (slab), direction (up|down)
  verdict    kicker, word (slab), mark (check|cross), sub (optional)
  statement  lines [1-3 short lines], key (index of the line that sits on the slab)
  stack      kicker, items [2-3 short items], key (optional index highlighted)
  cta        word (slab, e.g. "WATCH"), bubble (text inside the speech bubble)
Charts are schematic: they show a direction, never real data. Real numbers only go in text fields, and only when sourced.
"""
import os, sys, json, math, re, subprocess, random, tempfile, bisect
import numpy as np, cv2
from PIL import Image
from scipy.io import wavfile
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ink import *
import sfx as X

TR_DUR = .42; LOGO_Y = 190; CAP_Y = 1400; GAP_PAUSE = .28; TAIL = 1.0; LOOP_X = .45; CUT_LEAD = .12
CAP_FONT = Fn('semi', 56)

# ------------------------------------------------------------------ helpers
def pn(t, a, b, f=ease): return P(t, a, max(.001, b - a), f)
def fit(txt, kind, wght, width, maxsize=400):
    s = 200.
    for _ in range(12): s *= width / (Fn(kind, int(s), wght).getlength(txt) / S)
    return int(min(s, maxsize))
def hw(txt, kind, size, wght=None): return hand_img(txt, kind, size, wght, 1, 1.).size[0] / S
def hfit(txt, kind, size, wght, width):
    while size > 30 and hw(txt, kind, size, wght) > width: size -= 3
    return size
def tw(txt, font): return font.getlength(txt) / S
def slab_word(pg, cx, cy, txt, size, p_slab, a_txt, seed, tilt=-4, pad=44, hmul=.86):
    f = Fn('serif', size, 700); w = tw(txt, f)
    if p_slab > 0: pg.hl(cx - w / 2 - pad, cx + w / 2 + pad, cy, int(size * hmul), p_slab, seed=seed, tilt=tilt)
    if a_txt > 0: pg.text('k', cx, cy + size * .31, txt, f, 'ms', a=a_txt)
def slam(pg, u, t0, draw, cx, cy, dur=.16, s0=1.2):
    """stamped onto the page: fully inked from its first frame, slightly large, pressed down to size"""
    if u < t0: return
    k = pn(u, t0, t0 + dur, eout)
    if k >= 1.: draw(pg); return
    tp = Page(pg.bs); draw(tp); M = cv2.getRotationMatrix2D((cx * S, cy * S), 0., lerp(s0, 1., k))
    for ink in ('k', 'g'):
        a = np.asarray(tp.m[ink])
        if a.any(): pg.m[ink].paste(255, (0, 0), Image.fromarray(cv2.warpAffine(a, M, (W * S, H * S), flags=cv2.INTER_LINEAR)))
def roll(pg, u, t0, t1, a, b, fmt, cx, cy, size, seed, slab=True, tilt=-4, pad=40):
    """a number that counts from a to b on its slab (the slab is sized for the final text)"""
    if u < t0: return
    k = pn(u, t0, t1, eout); v = lerp(a, b, k); txt = fmt(v); f = Fn('serif', size, 700); wf = tw(fmt(b), f)
    if slab: pg.hl(cx - wf / 2 - pad, cx + wf / 2 + pad, cy, int(size * .86), pn(u, t0, t0 + .3, eout), seed=seed, tilt=tilt)
    pg.text('k', cx, cy + size * .31, txt, f, 'ms', a=pn(u, t0, t0 + .15))
def cue_roll(t0, t1, sd, n=7):
    return [(t0 + (t1 - t0) * (1 - (1 - j / n) ** 2), X.tap(1500 + 90 * j, .045, sd + j)) for j in range(n)]

def dot(pg, x, y, r, p):
    r = r * p
    if r > 0: pg.d['g'].ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
def kicker(pg, u, txt, y, t0, seed, size=84, width=780):
    if not txt: return
    sz = hfit(txt, 'serif-i', size, 600, width)
    pg.hand('k', 540, y, txt, 'serif-i', sz, 600, rot=-1.5, seed=seed, jit=.8, a=pn(u, t0, t0 + .3))

# ------------------------------------------------------------------ scenes: draw(pg, u, D, b, seed) and cues(u0, D, b, seed) -> [(t, sound)]
def sc_hook(pg, u, D, b, sd):
    words = [w.upper() for w in b['words']][:2]; kk = b.get('kicker', '')
    if len(words) == 2:
        s1 = fit(words[0], 'serif', 700, 600, 240); s2 = fit(words[1], 'serif', 700, 600, 240); y1, y2, yk = 499, 702, 336
        if kk: slam(pg, u, 0., lambda p: p.hand('k', 540, yk, kk, 'serif-i', hfit(kk, 'serif-i', 78, 600, 800), 600, rot=-1.6, seed=sd, jit=.8), 540, yk, .14, 1.16)
        slam(pg, u, .15, lambda p: p.text('k', 540, y1 + s1 * .31, words[0], Fn('serif', s1, 700), 'ms'), 540, y1, .16, 1.24)
        slam(pg, u, .32, lambda p: slab_word(p, 540, y2, words[1], s2, 1, 1, sd + 1, -6, pad=999 if False else 44), 540, y2, .17, 1.2)
    else:
        s1 = fit(words[0], 'serif', 700, 640, 300); y1, yk = 640, 420
        if kk: slam(pg, u, 0., lambda p: p.hand('k', 540, yk, kk, 'serif-i', hfit(kk, 'serif-i', 84, 600, 800), 600, rot=-1.6, seed=sd, jit=.8), 540, yk, .14, 1.16)
        slam(pg, u, .2, lambda p: slab_word(p, 540, y1, words[0], s1, 1, 1, sd + 1, -6), 540, y1, .18, 1.22)
def cue_hook(D, b, sd):
    n = len(b['words'][:2]); o = [(0., X.stamp(.55, 60)), (0., X.tap(1350, .14, sd))]
    if n == 2: o += [(.15, X.stamp(.8, 54)), (.15, X.thud(72, .32, .4)), (.31, X.hlswipe(.14, .1, sd)), (.32, X.stamp(.95, 58)), (.32, X.thud(58, .5, .5))]
    else: o += [(.19, X.hlswipe(.16, .1, sd)), (.2, X.stamp(.95, 56)), (.2, X.thud(58, .5, .5))]
    return o

def sc_number(pg, u, D, b, sd):
    kicker(pg, u, b.get('kicker'), 420, .05, sd)
    v = b['value']; s = fit(v, 'serif', 700, 640, 300); t1 = min(.5, D * .2)
    if u > t1: slab_word(pg, 540, 700, v, s, pn(u, t1, t1 + .35, eout), pn(u, t1 + .1, t1 + .35), sd + 1, -5)
    if b.get('sub'):
        t2 = min(t1 + .9, D * .55); sz = hfit(b['sub'], 'serif', 80, 700, 780)
        pg.hand('k', 540, 700 + s * .62 + 140, b['sub'], 'serif', sz, 700, rot=-1.2, seed=sd + 2, jit=.6, a=pn(u, t2, t2 + .3))
def cue_number(D, b, sd):
    t1 = min(.5, D * .2); o = [(.05, X.tap(1300, .09, sd)), (t1, X.hlswipe(.38, .08, sd)), (t1 + .18, X.thud(76, .5, .5)), (t1 + .2, X.tap(1050, .08, sd + 1))]
    if b.get('sub'): o.append((min(t1 + .9, D * .55), X.scratch(.35, 1800, 6300, .07, 0, sd)))
    return o

SHAPES = {'up': [(0, 0), (.2, .15), (.42, .3), (.6, .55), (.8, .72), (1, 1)], 'down': [(0, 1), (.2, .85), (.42, .7), (.6, .45), (.8, .28), (1, 0)],
          'rise_fall': [(0, 0), (.22, .25), (.4, .62), (.52, .82), (.6, .86), (.75, .55), (.88, .22), (1, .05)],
          'fall_rise': [(0, 1), (.22, .75), (.4, .38), (.52, .18), (.6, .14), (.75, .45), (.88, .78), (1, .95)],
          'flat_up': [(0, .1), (.25, .12), (.5, .1), (.65, .2), (.8, .55), (1, .95)], 'up_flat': [(0, .05), (.2, .4), (.38, .75), (.55, .88), (.75, .9), (1, .89)]}
def chart_pts(shape, sd):
    x0, x1, yb, yt = 170, 910, 1110, 700
    wp = [(lerp(x0, x1, a), lerp(yb, yt, c)) for a, c in SHAPES.get(shape, SHAPES['up'])]
    return bridge(wp, seed=sd, vol=2.8, per=13), wp
def sc_chart(pg, u, D, b, sd):
    kicker(pg, u, b.get('kicker'), 400, 0., sd)
    pts, wp = chart_pts(b.get('shape', 'up'), sd); t0 = .2; t1 = t0 + max(.8, min(1.6, D * .45))
    pg.stroke(pts, 11, 'k', pn(u, t0, t1, ease), sd + 3)
    if u > t1:
        dot(pg, *wp[-1], 19, pn(u, t1, t1 + .15, eout)); pg.circle(*wp[-1], 30, 30, pn(u, t1 + .03, t1 + .35), 6, 'k', sd + 4)
    if b.get('label'):
        t2 = min(t1 + .25, D * .8); f = Fn('serif', 150, 700); lw = tw(b['label'], f) + 84
        small = b.get('label_small', ''); sw = hw(small, 'serif-i', 70, 600) + 30 if small else 0
        x0 = 540 - (sw + lw) / 2
        if small: pg.hand('k', x0 + sw / 2 - 15, 1245, small, 'serif-i', 70, 600, rot=-2, seed=sd + 5, jit=.7, a=pn(u, t2 - .3, t2))
        if u > t2:
            pg.hl(x0 + sw, x0 + sw + lw, 1245, 150, pn(u, t2, t2 + .3, eout), seed=sd + 6, tilt=-3)
            pg.text('k', x0 + sw + lw / 2, 1245 + 150 * .33, b['label'], f, 'ms', a=pn(u, t2 + .08, t2 + .3))
def cue_chart(D, b, sd):
    t1 = .2 + max(.8, min(1.6, D * .45)); o = [(0., X.tap(1400, .08, sd)), (.2, X.scratch(t1 - .2, 1700, 6200, .08, 0, sd)), (t1, X.tap(1600, .1, sd + 1)), (t1 + .03, X.thud(96, .25, .25))]
    if b.get('shape') in ('down', 'rise_fall'): o.append((t1 - .5, X.thud(58, .45, .3)))
    if b.get('label'): t2 = min(t1 + .25, D * .8); o += [(t2, X.hlswipe(.3, .08, sd)), (t2 + .02, X.stamp(.6, 58))]
    return o

def sc_versus(pg, u, D, b, sd):
    s = fit(b['title'], 'serif', 700, 520, 260); slab_word(pg, 540, 470, b['title'], s, pn(u, .05, .4, eout), pn(u, .12, .4), sd, -4)
    a, bb = clamp(b.get('a', 1.)), clamp(b.get('b', .55)); L = 740; xa, xb = 170 + L * a, 170 + L * bb; k = D / 4.
    pg.hand('k', 170, 745, b['a_label'], 'serif-i', hfit(b['a_label'], 'serif-i', 66, 600, 740), 600, rot=-1, seed=sd + 1, anchor='lm', jit=.8, a=pn(u, .5, .8))
    pg.stroke([(170, 840), (xa, 840)], 34, 'k', pn(u, .7, .7 + .6, ease), sd + 2, wa=1.)
    t2 = max(1.5, k * 2)
    pg.hand('k', 170, 1015, b['b_label'], 'serif-i', hfit(b['b_label'], 'serif-i', 60, 600, 740), 600, rot=-1, seed=sd + 3, anchor='lm', jit=.8, a=pn(u, t2, t2 + .3))
    pg.dashed([(170, 1110), (xb, 1110)], 14, 'g', pn(u, t2 + .3, t2 + .9), sd + 4, dash=(30, 14))
    t3 = t2 + 1.0
    if u > t3 and abs(xa - xb) > 30:
        lo, hi = sorted((xa, xb)); pg.hl(lo, hi, 1110 if xa > xb else 840, 70, pn(u, t3, t3 + .3, eout), seed=sd + 5, tilt=-1)
        pg.stroke([(hi, 880), (hi, 1076)], 7, 'k', pn(u, t3, t3 + .3), sd + 6, wa=.6)
def cue_versus(D, b, sd):
    t2 = max(1.5, D / 2.); t3 = t2 + 1.
    return [(.05, X.hlswipe(.36, .08, sd)), (.3, X.thud(72, .55, .55)), (.5, X.tap(1450, .08, sd)), (.7, X.scratch(.6, 1500, 5800, .09, 0, sd)),
            (t2, X.tap(1250, .08, sd + 1)), (t2 + .3, X.scratch(.6, 1900, 6500, .06, 16., sd + 1)), (t3, X.hlswipe(.3, .08, sd + 2)), (t3 + .3, X.chime(988, 1.2, .09))]

def sc_steps(pg, u, D, b, sd):
    up = b.get('direction', 'up') != 'down'
    st = [(170, 1200), (420, 1198), (424, 1030), (680, 1028), (684, 860), (910, 858)]
    if not up: st = [(x, 2058 - y) for x, y in st]; st = [(x, y) for x, y in st]
    if not up: st = [(170, 860), (420, 862), (424, 1030), (680, 1032), (684, 1198), (910, 1200)]
    pg.stroke(st, 12, 'k', pn(u, .2, .2 + min(1.0, D * .4), ease), sd, wa=1.2, tin=.02, tout=.03)
    te = .2 + min(1.0, D * .4); ex, ey = st[-1]
    if u > te: dot(pg, ex, ey, 19, pn(u, te, te + .2, eout)); pg.circle(ex, ey, 30, 30, pn(u, te + .03, te + .35), 6, 'k', sd + 1)
    s = fit(b['label'], 'serif', 700, 620, 240); tl = te + .2
    if u > tl: slab_word(pg, 540, 560, b['label'], s, pn(u, tl, tl + .35, eout), pn(u, tl + .1, tl + .35), sd + 2, -4)
    kicker(pg, u, b.get('kicker'), 370, .05, sd + 3)
def cue_steps(D, b, sd):
    te = .2 + min(1.0, D * .4)
    return [(.05, X.tap(1500, .07, sd)), (.2, X.scratch(te - .2, 1700, 6200, .08, 0, sd)), (.2 + (te - .2) * .4, X.thud(104, .16, .3)), (.2 + (te - .2) * .75, X.thud(96, .16, .32)),
            (te, X.pop(780, .2)), (te + .2, X.hlswipe(.38, .08, sd)), (te + .4, X.thud(76, .55, .55))]

def sc_verdict(pg, u, D, b, sd):
    kicker(pg, u, b.get('kicker'), 470, .0, sd, 92)
    s = fit(b['word'], 'serif', 700, 700, 240); t1 = .3
    if u > t1: slab_word(pg, 540, 650, b['word'], s, pn(u, t1, t1 + .34, eout), pn(u, t1 + .09, t1 + .36), sd + 1, -4)
    t2 = t1 + .5
    if b.get('mark', 'check') == 'check':
        if u > t2:
            dot(pg, 540, 965, 150, pn(u, t2, t2 + .18, eout))
            pg.stroke([(462, 976), (518, 1048), (634, 887)], 22, 'k', pn(u, t2 + .08, t2 + .36), sd + 2, wa=1., tin=.02, tout=.05)
    else:
        pg.arrow((540, 1100), (540, 835), 0., pn(u, t2, t2 + .4), 10, 'g', sd + 2, head=34)
        if u > t2 + .4: pg.cross(540, 965, 110, pn(u, t2 + .4, t2 + .75), 16, 'k', sd + 3)
    if b.get('sub'):
        t3 = min(t2 + 1.0, D * .7)
        pg.hand('k', 540, 1215, b['sub'], 'serif-i', hfit(b['sub'], 'serif-i', 80, 600, 760), 600, rot=-1.4, seed=sd + 4, jit=.8, a=pn(u, t3, t3 + .35))
def cue_verdict(D, b, sd):
    t1, t2 = .3, .8; o = [(0., X.tap(1400, .08, sd)), (t1, X.hlswipe(.36, .08, sd)), (t1 + .14, X.thud(80, .4, .4))]
    if b.get('mark', 'check') == 'check': o += [(t2, X.pop(640, .22)), (t2 + .08, X.scratch(.28, 2000, 6500, .06, 0, sd)), (t2 + .36, X.chime(1175, 1.3, .11))]
    else: o += [(t2, X.scratch(.4, 1800, 6200, .07, 0, sd)), (t2 + .4, X.scratch(.16, 1500, 6500, .16, 0, sd + 1)), (t2 + .4, X.thud(60, .4, .35)), (t2 + .42, X.buzzer(.3, .12))]
    return o

def sc_statement(pg, u, D, b, sd):
    lines = b['lines'][:3]; key = b.get('key', len(lines) - 1); n = len(lines)
    sizes = [min(fit(l, 'serif', 700, 760, 130 if i != key else 160), 160) for i, l in enumerate(lines)]
    hs = [s * 1.25 + (40 if i == key else 0) for i, s in enumerate(sizes)]; y = 760 - sum(hs) / 2
    for i, (l, s) in enumerate(zip(lines, sizes)):
        cy = y + hs[i] / 2; y += hs[i]; t0 = .1 + i * min(.6, D * .18)
        if i == key: slab_word(pg, 540, cy, l, s, pn(u, t0, t0 + .32, eout), pn(u, t0 + .08, t0 + .32), sd + i, -4, pad=36)
        else: pg.text('k', 540, cy + s * .31, l, Fn('serif', s, 700), 'ms', a=pn(u, t0, t0 + .28))
def cue_statement(D, b, sd):
    o = []; key = b.get('key', len(b['lines'][:3]) - 1)
    for i in range(len(b['lines'][:3])):
        t0 = .1 + i * min(.6, D * .18)
        o += [(t0, X.hlswipe(.34, .08, sd + i)), (t0 + .2, X.thud(74, .45, .45))] if i == key else [(t0, X.tap(1300 - 120 * i, .08, sd + i))]
    return o

def sc_stack(pg, u, D, b, sd):
    kicker(pg, u, b.get('kicker'), 400, 0., sd)
    items = b['items'][:3]; n = len(items); key = b.get('key'); ys = {2: [700, 940], 3: [640, 840, 1040]}.get(n, [800])
    step = min(.9, (D - .6) / max(1, n)); szs = [hfit(it, 'serif', 76, 700, 640) for it in items]
    bw = max(hw(it, 'serif', sz, 700) for it, sz in zip(items, szs)) + 35; xd = 540 - bw / 2; xt = xd + 35
    for i, (it, y) in enumerate(zip(items, ys)):
        t0 = .4 + i * step; sz = szs[i]
        if key == i and u > t0 + .3: pg.hl(xt - 10, xt + 10 + hw(it, 'serif', sz, 700), y, int(sz * 1.05), pn(u, t0 + .3, t0 + .6, eout), seed=sd + 10 + i, tilt=-2)
        if u > t0: dot(pg, xd, y, 14, pn(u, t0, t0 + .15, eout))
        pg.hand('k', xt, y, it, 'serif', sz, 700, rot=-1, seed=sd + i, anchor='lm', jit=.6, a=pn(u, t0 + .05, t0 + .3))
def cue_stack(D, b, sd):
    n = len(b['items'][:3]); step = min(.9, (D - .6) / max(1, n)); o = [(0., X.tap(1400, .08, sd))]
    for i in range(n): o += [(.4 + i * step, X.pop(700 + 90 * i, .16)), (.45 + i * step, X.scratch(.3, 1800, 6300, .06, 0, sd + i))]
    if b.get('key') is not None: o.append((.7 + b['key'] * step, X.hlswipe(.3, .08, sd)))
    return o

_B0 = bezier((200, 560), (170, 520), (250, 520), 6) + [(250, 520), (830, 518)] + bezier((830, 518), (910, 520), (912, 600), 8) + [(912, 940)] + \
      bezier((912, 940), (910, 1020), (830, 1020), 8) + [(520, 1022), (400, 1130), (404, 1024), (250, 1024)] + bezier((250, 1024), (170, 1022), (170, 950), 8) + [(168, 600)]
BUB = [(540 + (x - 540) * 1.048, 570 + (y - 518) * .83) for x, y in _B0]
def sc_cta(pg, u, D, b, sd):
    w = b.get('word', 'WATCH').upper(); f = Fn('xbold', 118); ww = tw(w, f) + 120
    if u > .1:
        pg.hl(540 - ww / 2, 540 + ww / 2, 410, 150, pn(u, .1, .42, eout), seed=sd, tilt=-3)
        pg.hand('k', 540, 406, w, 'xbold', 118, None, rot=-1.2, seed=sd + 1, jit=.3, a=pn(u, .2, .45))
    pg.stroke(BUB, 12, 'k', pn(u, .5, 1.1, ease), sd + 2, wa=1.2, tin=.02, tout=.03)
    t = b.get('bubble', ''); s = fit(t, 'serif', 700, 560, 130)
    if u > 1.1 and t: slab_word(pg, 540, 780, t, s, pn(u, 1.12, 1.45, eout), pn(u, 1.2, 1.45), sd + 3, -3, pad=30)
def cue_cta(D, b, sd):
    return [(.1, X.hlswipe(.34, .08, sd)), (.28, X.thud(80, .45, .45)), (.5, X.scratch(.6, 1700, 6200, .08, 0, sd)), (1.12, X.hlswipe(.38, .08, sd + 1)), (1.4, X.stamp(.62, 64))]

SCENES = {k: (globals()['sc_' + k], globals()['cue_' + k]) for k in ('hook', 'number', 'chart', 'versus', 'steps', 'verdict', 'statement', 'stack', 'cta')}

# ------------------------------------------------------------------ voice: speech segments, beat alignment, breathing pauses
def speech_segments(wav):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', wav, '-af', 'silencedetect=noise=-40dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout)
    sil = list(zip(st, en + [dur] * (len(st) - len(en)))); segs = []; t = 0.
    for a, b in sil:
        if a > t + .05: segs.append((t, a))
        t = b
    if dur > t + .05: segs.append((t, dur))
    return segs, dur

def n_sentences(say): return max(1, len(re.findall(r'[.!?](?=\s|$)', clean(say))))

def align(beats, segs):
    """beat boundaries on sentence ends: the S-1 longest pauses are the sentence ends (S = sentences in the script).
    Falls back to the text-proportion method when the voice has too few pauses."""
    S_ = sum(n_sentences(b['say']) for b in beats); gaps = [(segs[i][1], segs[i + 1][0]) for i in range(len(segs) - 1)]
    if S_ > 1 and len(gaps) >= S_ - 1:
        ends = sorted(sorted(gaps, key=lambda g: g[0] - g[1])[:S_ - 1])
        out = []; cum = 0
        for b in beats[:-1]:
            cum += n_sentences(b['say']); out.append(('g', ends[cum - 1]))
        if all(out[i][1][0] < out[i + 1][1][0] for i in range(len(out) - 1)): return out
    return align_prop(beats, segs)

def align_prop(beats, segs):
    """choose, for each beat boundary, the silent gap closest to where the text proportion says it should be"""
    chars = [len(clean(b['say'])) for b in beats]; tot = sum(chars); sp = sum(e - s for s, e in segs)
    def t_at(frac):                                       # time at which this fraction of the speech has been spoken
        need = frac * sp
        for s, e in segs:
            if need <= e - s: return s + need
            need -= e - s
        return segs[-1][1]
    gaps = [(segs[i][1], segs[i + 1][0]) for i in range(len(segs) - 1)]; used = -1; bnd = []
    for k in range(1, len(beats)):
        tgt = t_at(sum(chars[:k]) / tot); best = None
        for gi in range(used + 1, len(gaps)):
            d = abs((gaps[gi][0] + gaps[gi][1]) / 2 - tgt)
            if best is None or d < best[0]: best = (d, gi)
        if best is None or best[0] > 1.2: bnd.append(('t', tgt)); continue
        used = best[1]; bnd.append(('g', gaps[used]))
    return bnd

def clean(s): return re.sub(r'\s+', ' ', s.replace('*', '').replace('|', '')).strip()

# ------------------------------------------------------------------ captions
def caption_chunks(say):
    """split a sentence into balanced caption chunks of about 18-30 characters; never a one-word stub"""
    if '|' in say: return [c.strip() for c in say.split('|') if c.strip()]       # explicit caption breaks: "first part | second part"
    words = say.split(); L = len(clean(say)); n = max(1, round(L / 26))
    if n == 1: return [' '.join(words)]
    target = L / n; out = []; cur = []
    for i, w in enumerate(words):
        cur.append(w); cl = len(clean(' '.join(cur))); left = len(words) - i - 1
        if len(out) < n - 1 and left >= 2 and (cl >= target or (w[-1] in ',;:' and cl >= target * .7)): out.append(' '.join(cur)); cur = []
    if cur:
        if out and len(clean(' '.join(cur))) < 10: out[-1] += ' ' + ' '.join(cur)
        else: out.append(' '.join(cur))
    return out

def parse_stars(txt):
    out, inside = [], False
    for raw in txt.split(' '):
        st = raw.startswith('*'); en = raw.rstrip('.,;:?!').endswith('*'); gold = inside or st
        if st: inside = True
        if en: inside = False
        out.append((raw.replace('*', ''), gold))
    return out

def cap_layout(t0, t1, txt):
    words = parse_stars(txt); sp = CAP_FONT.getlength(' ') / S; maxw = 820
    ws = [(w, g, CAP_FONT.getlength(w) / S) for w, g in words]; tot_w = sum(w[2] for w in ws) + sp * (len(ws) - 1)
    if tot_w <= maxw: lines = [(ws, tot_w)]
    else:
        best = None
        for k in range(1, len(ws)):
            a_, b_ = ws[:k], ws[k:]; wa = sum(x[2] for x in a_) + sp * (len(a_) - 1); wb = sum(x[2] for x in b_) + sp * (len(b_) - 1)
            if best is None or max(wa, wb) < best[0]: best = (max(wa, wb), [(a_, wa), (b_, wb)])
        lines = best[1]
    tot = sum(len(w) + 1 for w, _ in words); acc = 0; res = []; ny = len(lines)
    for li, (ln, lw) in enumerate(lines):
        x = 540 - lw / 2; y = CAP_Y - (ny - 1) * 38 + li * 76; runs = []; run = None
        for w, g, ww in ln:
            tw_ = t0 + (t1 - t0) * .9 * acc / tot; acc += len(w) + 1
            if g:
                if run is None: run = [x, x + ww, tw_]
                else: run[1] = x + ww
            elif run is not None: runs.append(run); run = None
            res.append((x, y, w)); x += ww + sp
        if run is not None: runs.append(run)
        for r_ in runs: res.append(('run', y, r_))
    return res

# ------------------------------------------------------------------ the reel
def load_scenes(sb, sbp=None):
    """library scenes + this reel's hand-made scenes (storyboard "module": path relative to the storyboard)"""
    sc = dict(SCENES)
    mods = sb.get('module') or []
    if isinstance(mods, str): mods = [mods]
    for mod in mods:
        import importlib.util
        path = mod if os.path.isabs(mod) else os.path.join(os.path.dirname(os.path.abspath(sbp or '.')), mod)
        spec = importlib.util.spec_from_file_location('reelmod_' + re.sub(r'\W', '_', sb['id'] + mod), path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for k in dir(m):
            if k.startswith('sc_') and hasattr(m, 'cue_' + k[3:]): sc[k[3:]] = (getattr(m, k), getattr(m, 'cue_' + k[3:]))
    return sc

class Reel:
    def __init__(self, sb, voice_mp3, work, sbp=None):
        self.sb = sb; self.beats = [dict(b) for b in sb['beats']]; self.work = work; os.makedirs(work, exist_ok=True)
        self.SC = load_scenes(sb, sbp)
        for b in self.beats:
            if b['scene'] not in self.SC: raise SystemExit(f"unknown scene {b['scene']}")
        self.raw = os.path.join(work, 'voice_raw.wav')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', voice_mp3, '-ar', '48000', '-ac', '1', self.raw], check=True)
        segs, dur = speech_segments(self.raw); bnd = align(self.beats, segs)
        # insert a breathing pause in every boundary gap; build the final timeline
        sr, v = wavfile.read(self.raw); v = v.astype(np.float64) / 32768; OFF = .15
        ins = [((g[0] + g[1]) / 2, GAP_PAUSE) if kind == 'g' else (g, 0.) for kind, g in bnd]
        def fwd(t): return OFF + t + sum(d for p, d in ins if p < t)
        for p, d in sorted(ins, reverse=True):
            if d: k = int(round(p * sr)); v = np.concatenate([v[:k], np.zeros(int(round(d * sr))), v[k:]])
        self.voice = np.concatenate([np.zeros(int(OFF * sr)), v]); self.sr = sr
        starts = [segs[0][0]]
        for kind, g in bnd: starts.append(g[1] if kind == 'g' else g)
        ends = [g[0] if kind == 'g' else g for kind, g in bnd] + [segs[-1][1]]
        self.b0 = [fwd(s) for s in starts]; self.b1 = [fwd(e) for e in ends]
        self.cut = [0.] + [max(self.b1[i - 1] + .02, self.b0[i] - CUT_LEAD) for i in range(1, len(self.beats))]
        fsegs = [(fwd(a), fwd(b)) for a, b in segs]
        for i, b in enumerate(self.beats):
            b['_segs'] = [(a - self.cut[i], e - self.cut[i]) for a, e in fsegs if a >= self.b0[i] - .05 and e <= self.b1[i] + .05]
            b['_say0'] = self.b0[i] - self.cut[i]
        self.total = self.b1[-1] + TAIL; self.t_loop = self.total - LOOP_X; self.nf = int(round(self.total * FPS))
        # captions (no caption while the hook is on screen: the hook IS the text)
        self.caps = []
        for i, b in enumerate(self.beats):
            if i == 0 or b['scene'] == 'hook': continue
            ch = caption_chunks(b['say']); n = sum(len(c) for c in ch); t = self.b0[i]; span = self.b1[i] - self.b0[i]
            for c in ch:
                d = span * len(c) / n; self.caps.append((t, t + d, cap_layout(t, t + d, c))); t += d
        self.cap_t0 = [c[0] for c in self.caps]
        r = random.Random(sum(map(ord, sb['id']))); self.cams = []
        for b in self.beats:
            z0, z1 = (1.0, 1.0) if b['scene'] == 'hook' else sorted([r.uniform(1.0, 1.05), r.uniform(1.0, 1.05)], reverse=r.random() < .5)
            self.cams.append((z0, z1, r.uniform(-6, 6), r.uniform(-6, 6), r.uniform(-6, 6), r.uniform(-6, 6), r.uniform(-.25, .25), r.uniform(-.25, .25)) if b['scene'] != 'hook' else (1, 1, 0, 0, 0, 0, 0, 0))
        if sb.get('camera') == 'none': self.cams = [(1, 1, 0, 0, 0, 0, 0, 0)] * len(self.beats)    # RUNBOOK 3c: no camera, the elements do the moving
        self.seeds = [100 + 37 * i + r.randint(0, 30) for i in range(len(self.beats))]

    def scene_at(self, t): return max(0, bisect.bisect_right(self.cut, t) - 1)
    def page(self, i, t, bs):
        pg = Page(bs); b = self.beats[i]; u = t - self.cut[i] if i else t; D = (self.cut[i + 1] if i + 1 < len(self.cut) else self.t_loop) - self.cut[i]
        self.SC[b['scene']][0](pg, u, D, b, self.seeds[i]); return pg
    def cam(self, i, t):
        z0, z1, x0, x1, y0, y1, r0, r1 = self.cams[i]; t0 = self.cut[i]; t1 = self.cut[i + 1] if i + 1 < len(self.cut) else self.t_loop
        q = ease(clamp((t - t0) / max(.1, t1 - t0))); return (lerp(z0, z1, q), lerp(x0, x1, q), lerp(y0, y1, q), lerp(r0, r1, q))
    def caption(self, ov, t, alpha=1.):
        k = bisect.bisect_right(self.cap_t0, t) - 1
        if k < 0 or alpha <= 0: return
        t0, t1, lay = self.caps[k]
        if t > t1 + .6 and (k + 1 >= len(self.caps) or self.caps[k + 1][0] > t1 + .6): return
        for item in lay:
            if item[0] == 'run':
                _, y, (x0, x1, tw_) = item; ov.hl(x0 - 9, x1 + 9, y + 9, 56, pn(t, tw_ - .05, tw_ + .13, eout), seed=int(x0) % 97 + 5, a=alpha, tilt=-3)
        for item in lay:
            if item[0] != 'run': x, y, w = item; ov.text('k', x, y, w, CAP_FONT, 'lm', alpha)
    def compose(self, pg, ov, cam):
        return compose(pg, ov, cam)
    def overlay(self, img, ov):
        """the screen-space layer (logo, captions) on top of an already composed page: it never moves"""
        import ink as K
        _, grain = K.assets()
        for ink, off in (('g', K.REG), ('k', (0, 0))):
            m = cv2.resize(np.asarray(ov.m[ink]), (W, H), interpolation=cv2.INTER_AREA)
            if off != (0, 0): m = cv2.warpAffine(m, np.float32([[1, 0, off[0]], [0, 1, off[1]]]), (W, H))
            m = cv2.multiply(m, grain, scale=1 / 255.)
            tint = cv2.merge([cv2.LUT(m, K._LUT[ink][c]) for c in range(3)]); img = cv2.multiply(img, tint, scale=1 / 255.)
        return img
    def transition(self, i, t, bs, ov):
        """scene i enters with b['enter']: 'wipe' (a gold highlighter sweeps the old page away) or 'push' (the page slides up)"""
        kind = self.beats[i].get('enter'); q = ease(clamp((t - self.cut[i]) / TR_DUR))
        ta = self.cut[i] - .01; pa = self.page(i - 1, ta, bs); pb = self.page(i, t, bs)
        if kind == 'push':
            ca = list(self.cam(i - 1, ta)); cb = list(self.cam(i, t)); ca[2] -= q * H; cb[2] += (1 - q) * H
            A = self.compose(pa, None, tuple(ca)); B = self.compose(pb, None, tuple(cb)); yb = int(round((1 - q) * H))
            img = A.copy(); img[yb:] = B[yb:]
            band = int((LOGO_Y + 70) * 1)                                     # logo band: the sliding pages never cross it (paper colour only)
            if 0 < q < 1:
                blank = self.compose(Page(0), None, (1., 0., 0., 0.)); c0, c1 = int(CAP_Y - 90), int(CAP_Y + 110)   # caption band too
                img[:band] = blank[:band]; img[c0:c1] = blank[c0:c1]
        else:
            A = self.compose(pa, None, self.cam(i - 1, ta)); B = self.compose(pb, None, self.cam(i, t))
            X0 = q * (W + 260) - 130; img = A.copy(); xi = int(max(0, min(W, X0)))
            img[:, :xi] = B[:, :xi]
            r = random.Random(i * 31); pts_l = [((X0 - 110 + r.uniform(-6, 6)) * S, y * S) for y in range(240, H + 40, 40)]
            pts_r = [((X0 + 10 + r.uniform(-6, 6)) * S, y * S) for y in range(H + 40, 200, -40)]
            if 0 < q < 1: ov.d['g'].polygon(pts_l + pts_r, fill=235)
        return self.overlay(img, ov)
    def frame(self, n):
        t = n / FPS; bs = 0 if n == 0 else (n // 3) % 9 + 1
        if t >= self.t_loop:
            q = ease(clamp((t - self.t_loop) / .3)); ovA = Page(0); ovA.lockup(540, LOGO_Y, 24)
            imA = self.compose(self.page(0, 0., 0), ovA, self.cam(0, 0.))
            if q >= 1.: return imA
            tg = self.t_loop - .02; i = self.scene_at(tg); ov = Page(0); ov.lockup(540, LOGO_Y, 24); self.caption(ov, tg, 1 - q)
            imG = self.compose(self.page(i, tg, 3), ov, self.cam(i, tg))
            return cv2.addWeighted(imG, 1 - q, imA, q, 0)
        i = self.scene_at(t); ov = Page(bs); ov.lockup(540, LOGO_Y, 24); self.caption(ov, t)
        if i > 0 and self.beats[i].get('enter') in ('wipe', 'push') and t < self.cut[i] + TR_DUR: return self.transition(i, t, bs, ov)
        return self.compose(self.page(i, t, bs), ov, self.cam(i, t))

    def audio(self, out):
        n = int((self.total + .3) * X.SR); fx = np.zeros(n); o = []
        for i, b in enumerate(self.beats):
            D = (self.cut[i + 1] if i + 1 < len(self.cut) else self.t_loop) - self.cut[i]
            o += [(self.cut[i] + t, s) for t, s in self.SC[b['scene']][1](D, b, self.seeds[i])]
            ent = b.get('enter')
            if i and ent == 'wipe': o += [(self.cut[i] - .02, X.hlswipe(.42, .1, i + 40))]
            elif i and ent == 'push': o += [(self.cut[i] - .02, X.scratch(.38, 500, 3000, .09, 0, i + 60)), (self.cut[i] + .36, X.thud(90, .25, .25))]
            elif i: o.append((self.cut[i] - .01, X.flick(.09 + .01 * (i % 5), .14, 600 + 70 * (i * 7 % 9), 3200 + 250 * (i * 5 % 8), i + 20)))
        o += [(self.t_loop + .02, X.flick(.16, .12, 600, 4200, 9)), (self.t_loop + .26, X.thud(60, .5, .3))]
        for at, s in o: X.place(fx, at, s)
        t = X.tt(.8); ir = X.lp(X.rng.standard_normal(len(t)), 4500) * np.exp(-t / .16); ir /= np.sum(np.abs(ir)) / 5
        fx = fx + .12 * fftconvolve(fx, ir)[:n] / 5
        vo = np.zeros(n); X.place(vo, 0., self.voice); vo = X.norm(vo, .9)
        env = np.convolve(np.abs(vo), np.ones(2400) / 2400, 'same'); duck = 1 - .35 * np.clip(env / .06, 0, 1); duck[:int(.6 * X.SR)] = 1.
        m = X.norm(vo + fx * duck * .9, .95); raw = out.replace('.wav', '_raw.wav'); wavfile.write(raw, X.SR, (m * 32767).astype(np.int16))
        m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
        js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
        af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
              f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', af, '-ar', '48000', out], check=True)

def _render_part(args):
    sbp, voice, work, a, b, out = args; R = Reel(json.load(open(sbp)), voice, work + f'/w{a}', sbp)
    tmp = out.replace('.mp4', '.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(R.frame(f).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)
    return out

def main():
    sbp, voice, od = sys.argv[1:4]; check = '--check' in sys.argv; sb = json.load(open(sbp)); os.makedirs(od, exist_ok=True)
    work = os.path.join(od, 'work_' + sb['id']); R = Reel(sb, voice, work, sbp)
    print(f"{sb['id']}: {R.total:.2f}s, {R.nf} frames, beats at", [round(c, 2) for c in R.cut])
    # key frames: the busiest moment of every scene, plus the hook build-up
    keys = [0, 4, 9, 15]
    for i in range(len(R.beats)):
        t1 = (R.cut[i + 1] if i + 1 < len(R.cut) else R.t_loop) - .05; keys.append(int(t1 * FPS))
    sheet = Image.new('RGB', (360 * 6, 640 * ((len(keys) + 5) // 6)), (40, 40, 40))
    for k, n in enumerate(keys): sheet.paste(Image.fromarray(R.frame(n)).resize((360, 640)), ((k % 6) * 360, (k // 6) * 640))
    sheet.save(os.path.join(od, sb['id'] + '_sheet.png'))
    Image.fromarray(R.frame(int((R.cut[1] - .1) * FPS))).save(os.path.join(od, sb['id'] + '_cover.png'))
    if check: return
    from multiprocessing import Pool
    k = 4; step = math.ceil(R.nf / k); parts = [f'{work}/part{i}.mp4' for i in range(k)]
    with Pool(2) as pool: pool.map(_render_part, [(sbp, voice, work, i * step, min(R.nf, (i + 1) * step), parts[i]) for i in range(k)])
    lst = f'{work}/list.txt'; open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'{work}/video.mp4'], check=True)
    R.audio(f'{work}/mix.wav')
    out = os.path.join(od, sb['id'] + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{work}/video.mp4', '-i', f'{work}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    print('done', out)

if __name__ == '__main__': main()
