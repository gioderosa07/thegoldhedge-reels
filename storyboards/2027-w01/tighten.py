#!/usr/bin/env python3
"""Even out the pauses of a voiceover before the sign-off is added (week 1, 2027).

    python3 tighten.py <voice.mp3> <words.json> <out.wav> <out_words.json>

Sentence ends get exactly 0.42 s of silence, every other pause is capped at 0.2 s, the lead-in is trimmed. So the beat aligner always cuts on
sentence ends and no reel drags. ElevenLabs word starts sometimes swallow the pause before the word: each word's start is moved to where the
speech really begins, then mapped to the new timeline."""
import json, re, subprocess, sys
import numpy as np
from scipy.io import wavfile
SR = 48000

def load(path):
    tmp = '/tmp/_tighten.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-ar', str(SR), '-ac', '1', tmp], check=True)
    sr, v = wavfile.read(tmp); return v.astype(np.float64) / 32768

def silences(path, d=.06):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', f'silencedetect=noise=-40dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    return [(max(0., a), b) for a, b in zip(st, en)]

def main():
    mp3, wj, out, outw = sys.argv[1:5]
    vo = load(mp3); words = json.load(open(wj)); sil = silences(mp3)
    target = {}; extra = []
    for i, w in enumerate(words[:-1]):
        if w['text'][-1] not in '.?!': continue
        nx = words[i + 1]
        c = [k for k, (a, b) in enumerate(sil) if b > w['start'] + .15 and a < nx['end'] - .02]
        if c: target[max(c, key=lambda k: sil[k][1] - sil[k][0])] = .42
        else:
            lo, hi = int((w['end'] - .06) * SR), int((nx['start'] + .06) * SR); win = int(.02 * SR)
            e = np.convolve(vo[lo:hi] ** 2, np.ones(win), 'same'); extra.append((lo + int(np.argmin(e))) / SR)
    for k, (a, b) in enumerate(sil):
        if k in target: continue
        if a < .02: target[k] = .06
        elif b - a > .24: target[k] = .2
    edits = []                                                   # (start, end, new length) on the raw timeline
    for k, L in target.items():
        a, b = sil[k]; keep = .025
        if b - a <= 2 * keep: edits.append(((a + b) / 2, (a + b) / 2, L - (b - a))); continue
        edits.append((a + keep, b - keep, max(.01, L - 2 * keep)))
    edits += [(t, t, .36) for t in extra]
    edits.sort()
    parts = []; pos = 0
    for a, b, L in edits:
        ia, ib = int(round(a * SR)), int(round(b * SR))
        parts += [vo[pos:ia], np.zeros(int(round(max(0., L) * SR)))]; pos = ib
    parts.append(vo[pos:])
    new = np.concatenate(parts)
    def fwd(t):
        d = 0.
        for a, b, L in edits:
            if t >= b: d += L - (b - a)
            elif t > a: return a + d + min(t - a, L)
        return t + d
    res = []
    for w in words:
        on = w['start']
        for a, b in sil:                                        # only a silence that covers the word's start moves it
            if a <= on + .06 and on < b < w['end']: on = b
        res.append(dict(text=w['text'], start=round(fwd(on), 3), end=round(fwd(w['end']), 3)))
    wavfile.write(out, SR, (np.clip(new, -1, 1) * 32767).astype(np.int16))
    json.dump(res, open(outw, 'w'))
    print(f'{len(vo) / SR:.2f}s -> {len(new) / SR:.2f}s, {len(extra)} pauses inserted')

if __name__ == '__main__': main()
