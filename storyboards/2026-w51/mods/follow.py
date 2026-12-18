"""Sign-off shared by every reel: one clear ask (follow), the handle and seven ingots (one per day; the caption says "for one gold read, every day").
Same picture and same sound on every reel, so it reads as the page's own signature."""
from build import *

def _sp(b):
    s = b.get('_segs') or []
    return (s[0][0], s[-1][1]) if s else (.3, 3.5)

# word timing inside the spoken line "Follow / The Gold Hedge / for one gold read, / every day."
F_HANDLE, F_INGOTS, F_DAY = .17, .44, .78

def sc_follow(pg, u, D, b, sd):
    a, e = _sp(b); L = e - a
    s = fit('FOLLOW', 'serif', 700, 640, 210)
    slam(pg, u, a, lambda p: slab_word(p, 540, 650, 'FOLLOW', s, 1, 1, sd, -4), 540, 650, .17, 1.22)
    t1 = a + F_HANDLE * L; hs = hfit('@thegoldhedge', 'serif', 92, 700, 700)
    pg.hand('k', 540, 890, '@thegoldhedge', 'serif', hs, 700, rot=-1.4, seed=sd + 1, jit=.6, a=pn(u, t1, t1 + .3))
    t2 = a + F_INGOTS * L
    for k in range(7):
        tk = t2 + .11 * k
        if u > tk:
            kk = pn(u, tk, tk + .14, eout); pg.ingot(540 + (k - 3) * 108, 1130 - 26 * (1 - kk), 96 * (1.12 - .12 * kk))

def cue_follow(D, b, sd):
    a, e = _sp(b); L = e - a
    o = [(a, X.hlswipe(.2, .1, sd)), (a, X.stamp(.85, 56)), (a, X.thud(62, .5, .5)),
         (a + F_HANDLE * L, X.scratch(.45, 1800, 6300, .07, 0, sd))]
    o += [(a + F_INGOTS * L + .11 * k, X.tap(900 + 90 * k, .08, sd + k)) for k in range(7)]
    o += [(a + F_DAY * L + .1, X.chime(1046, 1.2, .09))]
    return o
