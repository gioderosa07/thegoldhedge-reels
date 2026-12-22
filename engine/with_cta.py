#!/usr/bin/env python3
"""Append the fixed follow sign-off clip to a reel voiceover (RUNBOOK 3b).

    python3 engine/with_cta.py audio/<id>.mp3 <out>.wav [--words words.json]

<out>.wav = voiceover + 0.55 s of silence + audio/cta-follow.mp3, with the clip's comma pause squeezed to ~0.16 s and the clip at -1.2 dB.
--words (the ElevenLabs word timings of that take): where a sentence ends with almost no pause before the next one, a short silence is
inserted at the quietest point between the two words, so the beat aligner cuts on sentence ends (it takes the longest pauses as sentence ends).
Prints the voiceover length, so the last beat cut can be checked against it."""
import os, re, subprocess, sys
import numpy as np
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
CTA = os.path.join(HERE, '..', 'audio', 'cta-follow.mp3')

def load(path):
    tmp = path + '.tmp.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-ar', str(SR), '-ac', '1', tmp], check=True)
    sr, v = wavfile.read(tmp); os.remove(tmp); return v.astype(np.float64) / 32768

def silences(path, d=.08):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', f'silencedetect=noise=-40dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    return list(zip(st, en))

def main():
    vo_p, out = sys.argv[1:3]
    vo = load(vo_p); cta = load(CTA)
    if '--words' in sys.argv:
        import json
        words = json.load(open(sys.argv[sys.argv.index('--words') + 1])); ins = []
        for a, b in zip(words, words[1:]):
            t = a['text']
            if t[-1] in '.?!' and not re.search(r'(^|\.)[a-z]\.$', t.lower()) and b['start'] - a['end'] < .3:      # sentence end, not "p.m."
                lo, hi = int((a['end'] - .06) * SR), int((b['start'] + .06) * SR); win = int(.02 * SR)
                e = np.convolve(vo[lo:hi] ** 2, np.ones(win), 'same'); k = lo + int(np.argmin(e)); ins.append(k)
        for k in sorted(ins, reverse=True): vo = np.concatenate([vo[:k], np.zeros(int(.26 * SR)), vo[k:]])
        print(f'padded {len(ins)} sentence ends')
    # the comma pause = the first inner silence longer than 0.2 s that ends before the clip's last 0.5 s
    dur = len(cta) / SR; pause = next(((a, b) for a, b in silences(CTA) if b - a > .2 and a > .3 and b < dur - .3), None)
    if pause:
        a, b = pause; keep = .16; mid = (a + b) / 2
        cta = np.concatenate([cta[:int((mid - keep / 2) * SR)], cta[int((mid + keep / 2) * SR):]])
    cta *= 10 ** (-1.2 / 20)
    mix = np.concatenate([vo, np.zeros(int(.55 * SR)), cta])
    wavfile.write(out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    print(f'voiceover {len(vo) / SR:.2f}s, comma pause {pause}, total {len(mix) / SR:.2f}s')

if __name__ == '__main__': main()
