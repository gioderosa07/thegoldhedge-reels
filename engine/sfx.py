"""Synthesised SFX for The Gold Hedge reels: paper, marker, stamps, ticks. Small and dry on purpose."""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
rng = np.random.default_rng(3)
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def fadeio(x, a=0.004, b=0.02):
    n1, n2 = int(a * SR), int(b * SR); x = x.copy()
    if n1: x[:n1] *= np.linspace(0, 1, n1)
    if n2: x[-n2:] *= np.linspace(1, 0, n2)
    return x
def norm(x, peak): m = np.max(np.abs(x)) or 1; return x / m * peak

def whoosh(d=0.5, lo=300, hi=5000, peak=.35, rise=.6):
    t = tt(d); n = rng.standard_normal(len(t))
    a, b = lp(n, lo), bp(n, 800, hi)
    k = np.clip(t / (d * rise), 0, 1)  # sweep position
    env = np.where(t < d * rise, (t / (d * rise)) ** 1.6, np.exp(-(t - d * rise) / (d * .18)))
    return fadeio(norm((a * (1 - k) + b * k) * env, peak))

def swipe(d=0.28, peak=.18):
    t = tt(d); n = bp(rng.standard_normal(len(t)), 1500, 9000)
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return fadeio(norm(n * env, peak))

def tick(f=2600, peak=.22):
    t = tt(.06); s = np.sin(2 * np.pi * f * t) * np.exp(-t / .012)
    c = hp(rng.standard_normal(len(t)), 3000) * np.exp(-t / .002) * .5
    return fadeio(norm(s + c, peak), .0005, .01)

def pop(f=900, peak=.3):
    t = tt(.16); fr = f * (1 + .6 * np.exp(-t / .012))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / .045)
    return fadeio(norm(s, peak), .0008, .02)

def thud(f0=70, d=.6, peak=.6):
    t = tt(d); fr = f0 * (1 + 1.4 * np.exp(-t / .035))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / (d * .28))
    c = lp(rng.standard_normal(len(t)), 2500) * np.exp(-t / .006) * .25
    return fadeio(norm(s + c, peak), .0008, .05)

def boom(peak=.75):
    t = tt(2.2); fr = 42 * (1 + 1.2 * np.exp(-t / .06))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / .55)
    n = lp(rng.standard_normal(len(t)), 180) * np.exp(-t / .35) * .6
    return fadeio(norm(s + n, peak), .002, .3)

def chime(f=1046.5, d=1.8, peak=.2):
    t = tt(d); s = np.zeros_like(t)
    for m, a, dec in [(1, 1, .9), (1.5, .35, .6), (2, .25, .5), (3.01, .08, .25)]:
        s += a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / dec)
    return fadeio(norm(s, peak), .003, .2)

def clink(f=2300, peak=.16):
    t = tt(.35); s = np.zeros_like(t)
    for m, a in [(1, 1), (1.58, .6), (2.31, .4), (3.7, .2)]:
        s += a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / .06)
    return fadeio(norm(s, peak), .0005, .05)

def swell(d=1.3, peak=.18):  # soft rising pad (sun rising)
    t = tt(d); s = np.zeros_like(t)
    for f, a in [(220, 1), (330, .6), (440, .4), (554.4, .25)]:
        s += a * np.sin(2 * np.pi * f * t + 3 * np.sin(2 * np.pi * .5 * t))
    s = lp(s, 1800) + .2 * lp(rng.standard_normal(len(t)), 1200)
    env = np.sin(np.pi * np.clip(t / d, 0, 1) * .5) ** 2 * np.minimum(1, (d - t) / .3)
    return fadeio(norm(s * env, peak), .01, .1)

def drawtex(d, peak=.05):  # faint pen-on-paper texture while a chart draws
    t = tt(d); n = bp(rng.standard_normal(len(t)), 2000, 7000)
    env = np.minimum(1, t / .2) * np.minimum(1, (d - t) / .3) * (0.7 + .3 * np.sin(2 * np.pi * 7 * t))
    return fadeio(norm(n * env, peak))

def place(buf, at, snd, gain=1.0):
    i = int(at * SR); j = min(len(buf), i + len(snd))
    if i < len(buf): buf[i:j] += snd[:j - i] * gain

def scratch(d, lo=1800, hi=6500, peak=.08, stutter=0., sd=0):
    """marker on paper: band noise shaped by a wandering hand speed; stutter>0 gates it into dashes"""
    r = np.random.default_rng(sd); t = tt(d); n = bp(r.standard_normal(len(t)), lo, hi)
    sp = lp(r.standard_normal(len(t)), 9, 1); sp = (sp - sp.min()) / (sp.max() - sp.min() + 1e-9); sp = .3 + .7 * sp
    env = np.minimum(1, t / .04) * np.minimum(1, (d - t) / .07) * sp
    if stutter:
        g = (np.sin(2 * np.pi * stutter * t + r.uniform(0, 6)) > -.25).astype(float); env = env * lp(g, 140, 1)
    return fadeio(norm(n * env, peak), .002, .03)
def hlswipe(d=.22, peak=.07, sd=0):
    r = np.random.default_rng(sd + 50); t = tt(d); n = bp(r.standard_normal(len(t)), 450, 3000) + .4 * bp(r.standard_normal(len(t)), 3000, 7000)
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.2
    return fadeio(norm(n * env, peak), .004, .03)
def flick(d=.12, peak=.14, f0=900, f1=4500, sd=0):
    r = np.random.default_rng(sd + 90); t = tt(d); n = bp(r.standard_normal(len(t)), f0, f1)
    env = np.exp(-t / (d * .3)) * (1 - np.exp(-t / .0025)); return fadeio(norm(n * env, peak), .0005, .02)
def tap(f=1500, peak=.08, sd=0):
    r = np.random.default_rng(sd + 130); t = tt(.07); s = np.sin(2 * np.pi * f * t) * np.exp(-t / .009)
    c = hp(r.standard_normal(len(t)), 1800) * np.exp(-t / .0025) * .6; return fadeio(norm(s + c, peak), .0004, .02)
def stamp(peak=.55, f0=62):
    a = thud(f0, .7, peak); b = .35 * flick(.07, peak * .35, 300, 2500, 3); a[:len(b)] += b; return a

def riser(d=2.6, peak=.3):
    """filtered noise sweeping upward: tension while the gold piles up"""
    r = np.random.default_rng(77); n = r.standard_normal(int(d * SR)); t = tt(d); K = 10; y = np.zeros_like(n)
    for k in range(K):
        f = 300 * (9000 / 300) ** (k / (K - 1)); tk = d * k / (K - 1)
        y += bp(n, f / 1.35, min(f * 1.35, 20000)) * np.exp(-((t - tk) / (d / K * 1.3)) ** 2)
    return fadeio(norm(y * (t / d) ** 1.6, peak), .05, .03)
def buzzer(d=.5, peak=.5):
    """the wrong-answer buzzer"""
    t = tt(d); saw = lambda f: 2 * ((f * t) % 1) - 1
    s = .5 * (saw(118) + saw(124)) + .3 * saw(236); s *= 1 - .3 * (.5 + .5 * np.sin(2 * np.pi * 26 * t))
    env = np.minimum(1, t / .005) * np.where(t < d * .72, 1., np.exp(-(t - d * .72) / .05))
    return fadeio(norm(lp(s, 2400) * env, peak), .002, .04)

