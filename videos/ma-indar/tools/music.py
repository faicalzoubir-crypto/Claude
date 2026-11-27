#!/usr/bin/env python3
"""Music bed and the two synthesized sounds of the MA-INDAR film (deterministic, royalty-free).

Bed: soft and serious, 70 BPM, D minor, Dm(add9) – B♭maj7 – Gm7 – A(sus4→A), two bars a chord:
warm pad + felt-piano arpeggio + low bass, ducked under the narration (phrase windows from cues.js).

  s1 hook        the alert alone; the pad slips in under "هادا هو MA-INDAR"
  s2–s4          pad + piano + bass
  s5–s6 test     a soft low pulse joins (the countdown feel of a test)
  s7 problem     pad only, darker
  s8–s9 answer   piano and bass return
  s10 + end card resolves on D major, fades out by the end of the free end card

Sounds (only where the brief allows):
  alert.wav    emergency-broadcast style two-tone (853 + 960 Hz), pulsed, softened: scenes 1 and 4 only
  vibrate.wav  phone vibration buzz
Bundled HyperFrames library sounds (whoosh, pop, click-soft, chime) are converted to WAV in
assets/sfx/ by the same script.

  python3 -I tools/music.py      # after tools/assemble.py (reads cues.js), then assemble again
"""
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 44100
rng = np.random.default_rng(20261124)
mtof = lambda m: 440.0 * 2 ** ((m - 69) / 12)  # noqa: E731

raw = (ROOT / "cues.js").read_text()
C = json.loads(raw[raw.index("=") + 1: raw.rindex(";")])
TOTAL = C["duration"]
N = int(TOTAL * SR)
SC = {k: (v["start"], v["end"]) for k, v in C["scenes"].items()}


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
    for i in range(len(x)):  # short signals only
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def env_adsr(n, a, r, sustain=1.0):
    t = np.arange(n) / SR
    dur = n / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.clip((dur - t) / max(r, 1e-4), 0, 1) * sustain


# ---- instruments --------------------------------------------------------------------------------
def pad(freq, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for k in range(1, 7):
        for d in (-0.004, 0.0, 0.004):
            s += np.sin(2 * np.pi * freq * k * (1 + d) * t + 1.7 * k + d * 300) / (k ** 1.8)
    s *= 0.85 + 0.15 * np.sin(2 * np.pi * 0.13 * t)  # slow swell
    return s * env_adsr(n, 1.6, 1.8) / 3


def piano(freq, dur=3.2):
    """Felt piano: soft hammer, harmonics that fade faster the higher they are."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for k, a in ((1, 1.0), (2, 0.42), (3, 0.16), (4, 0.08), (5, 0.04)):
        s += a * np.sin(2 * np.pi * freq * k * t * (1 + 0.0004 * k)) * np.exp(-t * (0.9 + 0.7 * k))
    s *= np.minimum(1, t / 0.012)
    return s * np.clip((dur - t) / 0.3, 0, 1)


def bass(freq, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * 2 * freq * t)
    return s * env_adsr(n, 0.25, 0.8)


def pulse(dur=0.5):
    """Soft low heartbeat: a felt kick, no click."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 52 + 40 * np.exp(-t * 18)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) * np.minimum(1, t / 0.006)


L = np.zeros(N)
R = np.zeros(N)


def place(sig, t0, gain=1.0, pan=0.0):
    i0 = int(t0 * SR)
    if i0 >= N or i0 + len(sig) <= 0:
        return
    if i0 < 0:
        sig, i0 = sig[-i0:], 0
    sig = sig[: N - i0]
    L[i0: i0 + len(sig)] += sig * gain * (1 - pan) / 2 * 2 ** 0.5
    R[i0: i0 + len(sig)] += sig * gain * (1 + pan) / 2 * 2 ** 0.5


def scene_at(t):
    for k, (a, b) in SC.items():
        if a <= t < b:
            return k
    return "end"


BEAT = 60 / 70
BAR = 4 * BEAT
CH = 2 * BAR
# Dm(add9), B♭maj7, Gm7, Asus4 -> A ; the last chord of the film: D major
CHORDS = [[62, 65, 69, 76], [58, 62, 65, 69], [55, 58, 62, 65], [57, 62, 64, 69]]
ROOTS = [38, 34, 43, 45]
A_RESOLVE = [57, 61, 64, 69]
D_MAJOR = [62, 66, 69, 74]

music_start = C["phrases"]["s1p2"]["start"] - 0.4
end_fade = TOTAL - 0.2
t = music_start
k = 0
while t < TOTAL:
    sc = scene_at(t + 0.1)
    chord = CHORDS[k % 4]
    root = ROOTS[k % 4]
    last = t + CH >= SC["s10"][0] + 1.0 and sc in ("s10", "end")
    if last:
        chord, root = D_MAJOR, 38
    # pad everywhere
    for m in chord[:3]:
        place(pad(mtof(m - 12), CH + 1.8), t, 0.11, pan=(m % 5 - 2) * 0.12)
    dark = sc == "s7"
    if not dark and sc != "s1":
        # felt piano: a slow broken chord, one note a beat, high notes soft
        notes = chord + [chord[1] + 12]
        for b in range(8):
            m = notes[[0, 2, 1, 3, 4, 2, 1, 3][b]]
            if k % 4 == 3 and b == 6:
                m = A_RESOLVE[1] if not last else m  # the A chord turns from sus4 to major
            place(piano(mtof(m)), t + b * BEAT, 0.075 if b % 2 else 0.095, pan=0.25 if b % 2 else -0.15)
        place(bass(mtof(root), CH + 0.4), t, 0.16)
    if sc in ("s5", "s6"):
        for b in range(8):
            if b % 2 == 0:
                place(pulse(), t + b * BEAT, 0.22)
    if last:
        break
    t += CH
    k += 1

# fades: enter softly, leave over the free end card
tt = np.arange(N) / SR
fade = np.clip((tt - music_start) / 2.5, 0, 1) * np.clip((end_fade - tt) / 4.5, 0, 1)
# duck under the voice (-7 dB), 0.25 s ramps
duck = np.ones(N)
for ph in C["phrases"].values():
    a, b = ph["start"] - 0.15, ph["end"] + 0.1
    duck[int(max(0, a) * SR): int(min(TOTAL, b) * SR)] = 0.45
k = int(0.25 * SR)
duck = np.convolve(duck, np.ones(k) / k, mode="same")
L *= fade * duck
R *= fade * duck
peak = max(np.abs(L).max(), np.abs(R).max(), 1e-9)
L, R = L / peak * 0.7, R / peak * 0.7
write_wav(ROOT / "assets/music/bed.wav", L, R)
# the composition plays an AAC copy (the WAV is an intermediate, not committed)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ROOT / "assets/music/bed.wav"), "-c:a", "aac", "-b:a", "192k",
                str(ROOT / "assets/music/bed.m4a")], check=True)
print(f"bed {TOTAL:.1f}s, music from {music_start:.2f}s")


# ---- sounds -------------------------------------------------------------------------------------
def alert(dur=2.2):
    """Emergency-broadcast style attention tone (853 + 960 Hz), three bursts, softened top end."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = 0.5 * np.sin(2 * np.pi * 853 * t) + 0.5 * np.sin(2 * np.pi * 960 * t)
    s += 0.12 * np.sin(2 * np.pi * 426.5 * t)
    gate = np.zeros(n)
    for on in (0.0, 0.62, 1.24):
        a, b = int(on * SR), int((on + 0.5) * SR)
        g = np.ones(b - a)
        r = int(0.02 * SR)
        g[:r] = np.linspace(0, 1, r)
        g[-r:] = np.linspace(1, 0, r)
        gate[a:b] = g
    s = s * gate
    s = onepole_lp(s, 2600)
    return s / np.abs(s).max() * 0.8


def vibrate(dur=1.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    buzz = np.sin(2 * np.pi * 165 * t) * 0.6 + np.sign(np.sin(2 * np.pi * 165 * t)) * 0.15 + 0.15 * noise
    buzz = onepole_lp(buzz, 900)
    gate = ((t % 0.5) < 0.34).astype(float)
    gate = np.convolve(gate, np.ones(int(0.015 * SR)) / int(0.015 * SR), mode="same")
    s = buzz * gate * np.clip((dur - t) / 0.05, 0, 1)
    return s / np.abs(s).max() * 0.7


sfx = ROOT / "assets/sfx"
a = alert()
write_wav(sfx / "alert.wav", a, a)
v = vibrate()
write_wav(sfx / "vibrate.wav", v, v)
BUNDLED = Path(__file__).resolve().parents[3] / ".claude/skills/media-use/audio/assets/sfx"
for name in ("whoosh", "whoosh-short", "pop", "click-soft", "click", "chime"):
    src = BUNDLED / f"{name}.mp3"
    if src.exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ar", str(SR), "-ac", "2", str(sfx / f"{name}.wav")], check=True)
print("sfx:", sorted(p.name for p in sfx.glob("*.wav")))
