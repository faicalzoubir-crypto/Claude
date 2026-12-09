#!/usr/bin/env python3
"""Gnaoua-flavoured music bed + two sound effects for the Essaouira film (deterministic, royalty-free,
synthesized here: no samples).

  100 BPM, 12/8 feel (each beat in triplets), A minor pentatonic
  guembri   plucked bass (Karplus-Strong) with a soft metal buzz, two-bar riff
  qraqeb    metal castanets, swung "DUM-ka" on every beat
  claps     on beats 2 and 4 in the busier chapters
  drone     soft A/E pad under everything

Arrangement follows the scene windows in cues.js. Output: assets/music/bed.wav (then encoded to
bed.m4a at -14 LUFS by the shell step in the README), assets/sfx/whoosh.wav, assets/sfx/pop.wav.

  python3 tools/music.py
"""
import json
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 44100
rng = np.random.default_rng(20261209)
raw = (ROOT / "cues.js").read_text()
C = json.loads(raw[raw.index("=") + 1:].strip().rstrip(";"))
TOTAL = C["duration"]
N = int((TOTAL + 0.5) * SR)
BEAT = 60 / 100
TRIP = BEAT / 3
BAR = BEAT * 4
SC = {sid: (C["scenes"][sid]["start"], C["scenes"][sid]["start"] + C["scenes"][sid]["dur"]) for sid in C["order"]}
mtof = lambda m: 440.0 * 2 ** ((m - 69) / 12)


def write_wav(path, left, right=None):
    right = left if right is None else right
    st = np.clip(np.stack([left, right], axis=1), -1, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())


def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def bandpass_noise(n, lo, hi):
    spec = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    spec[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(spec, n)


def ks_pluck(freq, dur, bright=0.5):
    """Karplus-Strong string with a little extra fundamental and saturation (guembri body)."""
    n = int(dur * SR)
    p = max(2, int(SR / freq))
    buf = rng.uniform(-1, 1, p) * 0.9
    buf = bright * buf + (1 - bright) * np.convolve(buf, np.ones(4) / 4, mode="same")
    out = np.empty(n)
    idx = 0
    for i in range(n):
        out[i] = buf[idx]
        nxt = (idx + 1) % p
        buf[idx] = 0.497 * (buf[idx] + buf[nxt])
        idx = nxt
    t = np.arange(n) / SR
    env = np.exp(-t / 0.32)
    out = (out * 0.8 + 0.5 * np.sin(2 * np.pi * freq * t)) * env
    out = np.tanh(out * 1.8) / 1.4
    # nsasel buzz: high noise riding the string's envelope
    buzz = bandpass_noise(n, 2500, 7000) * np.abs(out) * 0.35
    att = np.minimum(1, t / 0.004)
    return (out + buzz) * att


def qraqeb(strength):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for f, a, d in ((2860, 1.0, 0.030), (4130, 0.7, 0.022), (5620, 0.5, 0.016), (7300, 0.3, 0.012)):
        s += a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / d)
    s += bandpass_noise(n, 3000, 9000) * np.exp(-t / 0.012) * 1.2
    # two plates: a flam 7 ms later
    k = int(0.007 * SR)
    s2 = np.zeros(n)
    s2[k:] = s[:-k] * 0.6
    return (s + s2) * strength * 0.22


def clap():
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for off in (0.0, 0.009, 0.018):
        k = int(off * SR)
        nb = bandpass_noise(n - k, 900, 2600) * np.exp(-np.arange(n - k) / SR / (0.012 if off < 0.018 else 0.05))
        s[k:] += nb
    return s * 0.3


def add(buf, sig, t0, gain=1.0):
    i = int(t0 * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i] * gain


def level(t, part):
    """Arrangement: per-scene gains for each part (0..1)."""
    sid = None
    for k, (a, b) in SC.items():
        if a <= t < b:
            sid = k
    table = {
        #        guembri qraqeb claps drone
        "s0":  (0.0, 0.5, 0.0, 1.0),
        "s1":  (0.8, 0.8, 0.0, 0.8),
        "s2":  (1.0, 0.8, 0.0, 0.8),
        "s3":  (1.0, 0.9, 0.0, 0.6),
        "s4":  (0.8, 0.6, 0.0, 0.8),
        "s5":  (1.0, 1.0, 0.8, 0.6),
        "s6":  (1.0, 1.0, 0.8, 0.6),
        "s7":  (0.9, 0.8, 0.0, 0.8),
        "s8":  (1.0, 1.0, 1.0, 0.6),
        "s9":  (1.0, 1.0, 1.0, 0.6),
        "s10": (0.6, 0.6, 0.0, 0.9),
        "s11": (1.0, 0.8, 0.0, 0.8),
    }
    return table.get(sid, (1, 1, 0, 1))[part]


L = np.zeros(N)
Rr = np.zeros(N)

# guembri riff: (triplet slot in the 2-bar loop of 24, midi note)
A2, C3, D3, E3, G2 = 45, 48, 50, 52, 43
RIFF = [(0, A2), (3, A2), (5, C3), (6, D3), (9, C3), (11, A2),
        (12, G2), (15, G2), (17, A2), (18, C3), (21, A2), (23, E3 - 12)]
cache = {}
t = 0.0
bar = 0
while t < TOTAL:
    for slot, note in RIFF:
        tt = t + slot * TRIP
        g = level(tt, 0)
        if g <= 0 or tt >= TOTAL:
            continue
        if note not in cache:
            cache[note] = ks_pluck(mtof(note), 1.0, bright=0.55)
        accent = 1.0 if slot % 3 == 0 else 0.75
        add(L, cache[note], tt, 0.55 * g * accent)
        add(Rr, cache[note], tt + 0.004, 0.5 * g * accent)
    t += 2 * BAR
    bar += 2

# qraqeb: every beat "DUM . ka", ghost on slot 1 every other beat
beat_i = 0
t = 0.0
while t < TOTAL:
    g = level(t, 1)
    if g > 0:
        add(L, qraqeb(1.0), t, g * 0.9)
        add(Rr, qraqeb(1.0), t + 0.003, g)
        add(L, qraqeb(0.6), t + 2 * TRIP, g)
        add(Rr, qraqeb(0.6), t + 2 * TRIP + 0.003, g * 0.9)
        if beat_i % 2:
            add(Rr, qraqeb(0.3), t + TRIP, g)
    g = level(t, 2)
    if g > 0 and beat_i % 2 == 1:
        c = clap()
        add(L, c, t, g * 0.8)
        add(Rr, c, t + 0.006, g * 0.8)
    t += BEAT
    beat_i += 1

# drone pad: A2 + E3, slow breathing, low-passed saw
tt = np.arange(N) / SR
saw = lambda f: 2 * ((tt * f) % 1) - 1
pad = (saw(mtof(45)) + saw(mtof(45) * 1.004) + 0.7 * saw(mtof(52)) + 0.5 * saw(mtof(57) * 0.997)) * 0.05
pad = onepole_lp(onepole_lp(pad, 700), 900)
lv = np.array([level(x, 3) for x in np.arange(0, N, 2205) / SR])
lv = np.interp(np.arange(N), np.arange(0, N, 2205), lv)
pad *= lv * (0.8 + 0.2 * np.sin(2 * np.pi * tt / 6.0))
L += pad
Rr += pad * 0.95

# fades
fin = np.minimum(1, tt / 1.2)
fout = np.clip((TOTAL - tt) / 2.4, 0, 1)
L *= fin * fout
Rr *= fin * fout
peak = max(np.abs(L).max(), np.abs(Rr).max())
L, Rr = L / peak * 0.89, Rr / peak * 0.89
write_wav(ROOT / "assets/music/bed.wav", L, Rr)

# ---------------------------------------------------------------- sfx
n = int(0.7 * SR)
t = np.arange(n) / SR
wn = rng.standard_normal(n)
sweep = np.zeros(n)
acc = 0.0
for i in range(n):  # rising then falling low-pass on noise
    fc = 300 + 3200 * np.sin(np.pi * t[i] / 0.7) ** 2
    a = np.exp(-2 * np.pi * fc / SR)
    acc = (1 - a) * wn[i] + a * acc
    sweep[i] = acc
sweep *= np.sin(np.pi * t / 0.7) ** 1.5
sweep /= np.abs(sweep).max()
write_wav(ROOT / "assets/sfx/whoosh.wav", sweep * 0.7, np.roll(sweep, 220) * 0.7)

n = int(0.22 * SR)
t = np.arange(n) / SR
f = 980 * np.exp(-t / 0.05) + 420
pop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.045) * np.minimum(1, t / 0.002)
pop += 0.25 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * np.exp(-t / 0.02)
pop /= np.abs(pop).max()
write_wav(ROOT / "assets/sfx/pop.wav", pop * 0.8)
print(f"bed {TOTAL:.2f} s, sfx written")
