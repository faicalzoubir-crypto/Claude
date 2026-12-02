"""Room tone and pencil-on-paper track for the 22 s intro (filtered noise, no tones).

Run: python3 tools/sound.py   -> assets/sfx/room.wav, assets/sfx/pencil.wav
Times are global seconds and follow the scene schedule in tools/build.py / tools/notebook.py.
"""
import pathlib
import wave

import numpy as np

SR = 48000
DUR = 22.0
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "sfx"
rng = np.random.default_rng(5)


def band(x, lo, hi):
    f = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    g = ((fr >= lo) & (fr <= hi)).astype(float)
    # soft skirts
    g = np.convolve(g, np.hanning(64) / np.hanning(64).sum(), mode="same")
    return np.fft.irfft(f * g, len(x))


def write(name, x):
    x = np.clip(x, -1, 1)
    pcm = (x * 32767).astype(np.int16)
    st = np.stack([pcm, pcm], axis=1).reshape(-1)
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(st.tobytes())


n = int(SR * DUR)
t = np.arange(n) / SR

# ---------------------------------------------------------------- room tone
brown = np.cumsum(rng.standard_normal(n))
brown -= np.convolve(brown, np.ones(4800) / 4800, mode="same")
room = band(brown, 30, 350)
room = room / np.sqrt(np.mean(room ** 2)) * 10 ** (-46 / 20)
hiss = band(rng.standard_normal(n), 2000, 9000)
room += hiss / np.sqrt(np.mean(hiss ** 2)) * 10 ** (-62 / 20)
fade = np.ones(n)
fi, fo = int(0.3 * SR), int(0.6 * SR)
fade[:fi] = np.linspace(0, 1, fi)
fade[-fo:] = np.linspace(1, 0, fo)
write("room.wav", room * fade)

# ---------------------------------------------------------------- pencil
grain = band(rng.standard_normal(n), 1400, 8500)
body = band(rng.standard_normal(n), 300, 1400)
tex = grain / np.abs(grain).max() + 0.35 * body / np.abs(body).max()


def stroke_env(a, b, amp, rate=10.0):
    e = np.zeros(n)
    i0, i1 = int(a * SR), int(b * SR)
    tt = t[i0:i1] - a
    ph = rng.uniform(0, 6.28)
    mod = 0.45 + 0.55 * np.abs(np.sin(np.pi * rate * tt + ph)) ** 1.5
    # slow random variation between letters
    k = np.interp(tt, np.linspace(0, tt[-1] if len(tt) else 1, 8), rng.uniform(0.6, 1.0, 8))
    g = np.ones(i1 - i0)
    r = min(int(0.012 * SR), (i1 - i0) // 3)
    if r > 0:
        g[:r] = np.linspace(0, 1, r)
        g[-r:] = np.linspace(1, 0, r)
    e[i0:i1] = amp * mod * k * g
    return e


env = np.zeros(n)
env += stroke_env(0.05, 3.95, 0.16, rate=8)            # s1, at a distance
for a, b in [(4.60, 5.02), (5.10, 5.34), (5.36, 5.82), (5.90, 6.08), (6.16, 6.32)]:   # s2
    env += stroke_env(a, b, 0.55)
env += stroke_env(10.52, 10.82, 0.45)                  # s4 "?"
env += stroke_env(18.34, 18.54, 0.8, rate=4)           # s7 strike
for a, b in [(18.72, 19.12), (19.14, 19.26), (19.28, 19.38), (19.42, 19.76), (19.80, 19.94)]:
    env += stroke_env(a, b, 0.55)
pencil = tex * env

# s1 is further away: duller
far = np.zeros(n)
far[: int(4.0 * SR)] = 1
pencil = pencil * (1 - far) + band(pencil * far, 200, 3500) * 1.2

# pencil taps on the page (s4)
for tap in (9.89, 10.23):
    i0 = int(tap * SR)
    L = int(0.09 * SR)
    burst = rng.standard_normal(L) * np.exp(-np.arange(L) / (0.012 * SR))
    click = np.zeros(L)
    click[:60] = np.hanning(120)[60:] * 1.0
    tapsnd = band(np.pad(burst, (0, n - L)), 150, 3000)[:L] * 0.9 + click * 0.5
    pencil[i0:i0 + L] += tapsnd / np.abs(tapsnd).max() * 0.6

pencil = pencil / np.abs(pencil).max() * 10 ** (-9 / 20)
write("pencil.wav", pencil)
print("wrote room.wav, pencil.wav")
