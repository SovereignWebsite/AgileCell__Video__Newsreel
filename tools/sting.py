"""PrompTugal.news ident stings, made by code (original, ours to publish). c.newsreel, 30 Nov 2026.
python3 tools/sting.py <a|b|c> <hit seconds> <out.wav>   -> 3.0 s, 44.1 kHz mono; ffmpeg makes the MP3.
A: "the map"  - a rising arpeggio (D major add9) that resolves on the hit, warm pad under it.
B: "the signal" - a pulse (like a news clock) speeding up into a bright chord on the hit.
C: "the tiles" - plucked notes in a wave (pentatonic), then a shimmering chord on the hit.
No samples, no third-party audio: sine/saw voices, envelopes and a simple echo, all computed here."""
import sys, numpy as np, wave
SR = 44100; DUR = 3.0; N = int(SR * DUR); t = np.arange(N) / SR
def note(f): return 440.0 * 2 ** ((f - 69) / 12)
def env(start, a, d, s, r, length):
    e = np.zeros(N); i0 = int(start * SR); L = int(length * SR)
    seg = np.concatenate([np.linspace(0, 1, max(1, int(a * SR))), np.linspace(1, s, max(1, int(d * SR))), np.full(max(1, L - int((a + d) * SR)), s), np.linspace(s, 0, max(1, int(r * SR)))])
    seg = seg[: N - i0]; e[i0:i0 + len(seg)] = seg; return e
def voice(f, start, length, kind='sine', a=0.01, d=0.15, s=0.5, r=0.4, amp=0.2):
    ph = 2 * np.pi * f * t
    w = np.sin(ph) if kind == 'sine' else (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) / 1.6 if kind == 'warm' else np.sign(np.sin(ph)) * 0.3 + np.sin(ph) * 0.7
    return amp * w * env(start, a, d, s, r, length)
def echo(x, delay=0.18, fb=0.35):
    y = x.copy(); k = int(delay * SR)
    for n in range(1, 5): y[k * n:] += x[: N - k * n] * (fb ** n)
    return y
def sting(kind, hit):
    x = np.zeros(N)
    if kind == 'a':
        seq = [62, 66, 69, 74, 76]; step = hit / (len(seq) + 0.5)
        for i, m in enumerate(seq): x += voice(note(m), i * step, 0.35, 'sine', amp=0.16)
        for m in [50, 57, 62]: x += voice(note(m), 0.0, hit, 'warm', a=0.8, s=0.6, r=0.3, amp=0.06)
        for m in [62, 66, 69, 74, 78]: x += voice(note(m), hit, DUR - hit - 0.3, 'warm', a=0.005, d=0.3, s=0.35, r=0.5, amp=0.11)
        x += voice(note(38), hit, 0.9, 'sine', a=0.003, d=0.4, s=0.2, r=0.3, amp=0.35)
    elif kind == 'b':
        beats = np.cumsum(np.geomspace(0.36, 0.11, 10)); beats = beats[beats < hit - 0.05]
        for b in beats: x += voice(note(81), b, 0.05, 'sine', a=0.001, d=0.04, s=0.0, r=0.03, amp=0.18)
        x += voice(note(45), 0.0, hit, 'warm', a=1.2, s=0.8, r=0.1, amp=0.05)
        for m in [57, 64, 69, 73, 76]: x += voice(note(m), hit, DUR - hit - 0.3, 'saw', a=0.004, d=0.25, s=0.3, r=0.5, amp=0.08)
        x += voice(note(33), hit, 1.0, 'sine', a=0.003, d=0.5, s=0.2, r=0.3, amp=0.4)
    else:
        pent = [64, 67, 69, 71, 74, 76, 79, 81]; step = hit / (len(pent) + 1)
        for i, m in enumerate(pent): x += voice(note(m), i * step, 0.25, 'sine', a=0.002, d=0.12, s=0.15, r=0.2, amp=0.15)
        for m in [52, 59, 64, 67, 71, 76]: x += voice(note(m) * 1.003, hit, DUR - hit - 0.3, 'sine', a=0.01, d=0.3, s=0.4, r=0.6, amp=0.07)
        x += voice(note(40), hit, 0.9, 'sine', a=0.003, d=0.4, s=0.2, r=0.3, amp=0.35)
    x = echo(x); x[-int(0.15 * SR):] *= np.linspace(1, 0, int(0.15 * SR))
    return x / (np.max(np.abs(x)) + 1e-9) * 0.8
kind, hit, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
y = (sting(kind, hit) * 32767).astype(np.int16)
with wave.open(out, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
print(out, len(y) / SR, 's, hit at', hit)
