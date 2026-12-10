#!/usr/bin/env python3
"""Sound effects for the film. No music: the user adds the music and the voice in their own edit.

A sober documentary set, written to assets/sfx/ as 48 kHz stereo 16-bit WAV, peaks well under 0 dBFS
so a voice and a music bed fit on top:

  whoosh1..3  air swish for scene changes (swept band-pass noise, slow pan, short room tail)
  tick        short dry click for the amber pills and the vote chips
  hit         low impact (sub drop + soft knock + long dark tail): the Essaouira reveal, «ونتا؟»
  riser       filtered-noise swell that ends exactly where the reveal hit starts
  thud        soft low thump: the map pin landing
  flap        mechanical double clack: the city-name sign flipping

Deterministic (fixed seeds).   python3 tools/sfx.py
"""
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/sfx"
SR = 48000


def svf(x, fc, q=0.707, mode="bp"):
    """Zero-delay-feedback state-variable filter with a per-sample cutoff (array or scalar)."""
    fc = np.broadcast_to(np.asarray(fc, dtype=float), x.shape)
    g = np.tan(np.pi * np.clip(fc, 20, SR * 0.45) / SR)
    k = 1.0 / q
    a1 = 1.0 / (1.0 + g * (g + k))
    a2 = g * a1
    a3 = g * a2
    out = np.empty_like(x)
    ic1 = ic2 = 0.0
    for n in range(len(x)):
        v3 = x[n] - ic2
        v1 = a1[n] * ic1 + a2[n] * v3
        v2 = ic2 + a2[n] * ic1 + a3[n] * v3
        ic1 = 2 * v1 - ic1
        ic2 = 2 * v2 - ic2
        out[n] = v1 if mode == "bp" else v2 if mode == "lp" else x[n] - k * v1 - v2
    return out


def conv(x, h):
    n = len(x) + len(h) - 1
    m = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(h, m), m)[:n]


def room(x, rt=1.0, wet=0.2, tone=3500, seed=1):
    """Small synthetic room: decaying decorrelated noise per channel, darkened. Returns (L, R)."""
    rng = np.random.default_rng(seed)
    n = int(rt * SR)
    t = np.arange(n) / SR
    env = np.exp(-6.9 * t / rt) * np.minimum(1, t / 0.008)
    out = []
    for _ in range(2):
        ir = svf(rng.standard_normal(n), tone, 0.6, "lp") * env
        ir /= np.sqrt((ir ** 2).sum())
        y = conv(x, ir)
        dry = np.concatenate([x, np.zeros(len(y) - len(x))])
        out.append(dry * (1 - wet) + y * wet)
    return out[0], out[1]


def fade(x, ms_in=1.0, ms_out=8.0):
    a, b = int(ms_in * SR / 1000), int(ms_out * SR / 1000)
    x = x.copy()
    if a:
        x[:a] *= np.linspace(0, 1, a)
    if b:
        x[-b:] *= np.linspace(1, 0, b)
    return x


def write(name, L, R=None, peak_db=-12.0, tail_db=-70.0):
    R = L if R is None else R
    n = max(len(L), len(R))
    x = np.zeros((n, 2))
    x[: len(L), 0] = L
    x[: len(R), 1] = R
    # trim the inaudible tail, then fade the last 30 ms
    lvl = np.abs(x).max(1)
    last = np.nonzero(lvl > lvl.max() * 10 ** (tail_db / 20))[0][-1] + 1
    x = x[:last]
    k = min(len(x), int(0.03 * SR))
    x[-k:] *= np.linspace(1, 0, k)[:, None]
    x *= 10 ** (peak_db / 20) / np.abs(x).max()
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"  {name:8} {len(x) / SR:5.2f} s  peak {peak_db:+.0f} dBFS")


def tt(dur):
    return np.arange(int(dur * SR)) / SR


def whoosh(name, seed, dur, f_lo, f_hi, pan0, pan1):
    rng = np.random.default_rng(seed)
    t = tt(dur)
    u = t / dur
    bell = np.sin(np.pi * u ** 0.8)  # peaks a little before the middle
    fc = f_lo * (f_hi / f_lo) ** bell
    w = rng.standard_normal(len(t))
    sig = svf(w, fc, 1.1, "bp") + 0.45 * svf(w, fc * 0.45, 0.7, "lp")
    sig = svf(sig, 140, 0.7, "hp") * bell ** 2.2
    p = (pan0 + (pan1 - pan0) * u) * np.pi / 2
    L, R = sig * np.cos(p), sig * np.sin(p)
    L, _ = room(L, 0.9, 0.18, 3000, seed + 10)
    _, R = room(R, 0.9, 0.18, 3000, seed + 20)
    write(name, L, R, peak_db=-15)


def tick():
    rng = np.random.default_rng(31)
    t = tt(0.25)
    click = svf(rng.standard_normal(len(t)), 3500, 0.7, "hp") * np.exp(-t / 0.0012)
    tone = np.sin(2 * np.pi * 1350 * t) * np.exp(-t / 0.005)
    body = np.sin(2 * np.pi * 165 * t) * np.exp(-t / 0.022) * 0.55
    sig = fade(0.7 * click + 0.6 * tone + body, 0.3, 20)
    L, R = room(sig, 0.45, 0.08, 4000, 32)
    write("tick", L, R, peak_db=-17)


def hit():
    rng = np.random.default_rng(41)
    t = tt(2.6)
    f = 38 + (74 - 38) * np.exp(-t / 0.09)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.6) * np.minimum(1, t / 0.004)
    knock = svf(rng.standard_normal(len(t)), 900, 0.8, "lp") * np.exp(-t / 0.022) * 1.4
    mid = np.sin(2 * np.pi * 132 * t) * np.exp(-t / 0.09) * 0.35
    sig = fade(np.tanh(1.3 * (sub + knock + mid)), 0.3, 600)
    L, R = room(sig, 2.2, 0.28, 2200, 42)
    write("hit", L, R, peak_db=-7)


def riser():
    rng = np.random.default_rng(51)
    dur = 1.7
    t = tt(dur)
    u = t / dur
    fc = 260 * (6500 / 260) ** (u ** 1.5)
    env = u ** 2.4
    chans = []
    for s in (52, 53):
        w = np.random.default_rng(s).standard_normal(len(t))
        chans.append((svf(w, fc, 1.8, "bp") + 0.3 * svf(w, fc * 0.5, 0.7, "lp")) * env)
    tone = np.sin(2 * np.pi * np.cumsum(150 * (4.0 ** u)) / SR) * env * 0.12
    L = fade(chans[0] + tone, 5, 6)
    R = fade(chans[1] + tone, 5, 6)
    write("riser", L, R, peak_db=-14, tail_db=-200)  # keep the hard end: the hit follows at once


def thud():
    rng = np.random.default_rng(61)
    t = tt(0.6)
    f = 50 + (120 - 50) * np.exp(-t / 0.03)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13) * np.minimum(1, t / 0.002)
    s += svf(rng.standard_normal(len(t)), 650, 0.8, "lp") * np.exp(-t / 0.014) * 0.9
    L, R = room(fade(np.tanh(1.2 * s), 0.3, 200), 0.6, 0.12, 2500, 62)
    write("thud", L, R, peak_db=-12)


def flap():
    rng = np.random.default_rng(71)
    t = tt(0.7)
    sig = np.zeros(len(t))
    for t0, amp in ((0.0, 1.0), (0.013, 0.35), (0.19, 0.8), (0.206, 0.3)):
        i = int(t0 * SR)
        tl = t[: len(t) - i]
        c = svf(rng.standard_normal(len(tl)), 2300, 2.5, "bp") * np.exp(-tl / 0.006)
        c += np.sin(2 * np.pi * 820 * tl) * np.exp(-tl / 0.011) * 0.45
        c += np.sin(2 * np.pi * 2650 * tl) * np.exp(-tl / 0.004) * 0.25
        sig[i:] += amp * c
    L, R = room(fade(sig, 0.2, 20), 0.5, 0.1, 4500, 72)
    write("flap", L, R, peak_db=-14)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    whoosh("whoosh1", 11, 0.8, 320, 2600, 0.3, 0.7)
    whoosh("whoosh2", 12, 0.75, 280, 2200, 0.7, 0.3)
    whoosh("whoosh3", 13, 0.85, 360, 3000, 0.35, 0.65)
    tick()
    hit()
    riser()
    thud()
    flap()
