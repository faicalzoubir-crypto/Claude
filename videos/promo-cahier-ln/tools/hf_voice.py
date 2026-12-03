"""Darija voice-over: build one 60 s track from the generated lines.

Run (from the project folder):
  python3 tools/hf_voice.py
Inputs : hf/voice/lines.json (text, start time, speed-up, pause cap), hf/voice/raw_<id>.mp3 (MiniMax TTS)
Output : hf/work/vo.wav (48 kHz stereo, each line levelled to -17 LUFS, placed at its start time)

Per line: trim leading and trailing silence, shorten every pause longer than `cap` seconds
(MiniMax leaves up to a second between words), optional `cut` (seconds, drops a stray tail),
then `tempo` (pitch-preserving speed-up, kept at 1.15 or below).
"""
import json
import pathlib
import re
import subprocess
import wave

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
VOICE = ROOT / "hf" / "voice"
WORK = ROOT / "hf" / "work"
WORK.mkdir(exist_ok=True)
SR = 48000
TOTAL = 60.43
TARGET_LUFS = -17.0
FLOOR_DB = -42.0      # below this (10 ms RMS) counts as a pause


def load(path, af=None):
    cmd = ["ffmpeg", "-loglevel", "error", "-i", str(path)]
    if af:
        cmd += ["-af", af]
    cmd += ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def tighten(a, cap):
    """Trim the ends and shorten each inner pause to `cap` seconds (8 ms fades at the joins)."""
    w = int(0.01 * SR)
    n = len(a) // w
    db = 20 * np.log10(np.sqrt((a[: n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    sp = np.where(db > FLOOR_DB)[0]
    s0, s1 = max(0, sp[0] - 3), min(n, sp[-1] + 4)          # 30 ms of air at each end
    keep, i = [], s0
    while i < s1:
        if db[i] > FLOOR_DB:
            i += 1
            continue
        j = i
        while j < s1 and db[j] <= FLOOR_DB:
            j += 1
        if (j - i) * 0.01 > cap:
            half = int(cap / 2 / 0.01)
            keep.append((i + half, j - half))                # drop the middle of the pause
        i = j
    out, pos = [], s0 * w
    f = int(0.008 * SR)
    ramp = np.linspace(0, 1, f, dtype=np.float32)
    for a_, b_ in keep:
        seg = a[pos: a_ * w].copy()
        seg[-f:] *= ramp[::-1]
        out.append(seg)
        pos = b_ * w
    seg = a[pos: s1 * w].copy()
    out.append(seg)
    for k in range(1, len(out)):
        out[k][:f] *= ramp
    return np.concatenate(out)


def lufs(x):
    p = WORK / "_line.wav"
    write(p, x, ch=1)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])


def write(path, x, ch=2):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(ch)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.stack([pcm] * ch, 1) if ch > 1 else pcm).reshape(-1).tobytes())


def main():
    lines = json.load(open(VOICE / "lines.json"))
    track = np.zeros(int(TOTAL * SR), np.float32)
    prev_end = 0.0
    for ln in lines:
        a = load(VOICE / f"raw_{ln['id']}.mp3")
        if "cut" in ln:
            a = a[: int(ln["cut"] * SR)]
        a = tighten(a, ln["cap"])
        if ln["tempo"] != 1.0:
            p = WORK / "_tempo.wav"
            write(p, a, ch=1)
            a = load(p, af=f"atempo={ln['tempo']}")
        a = a * 10 ** ((TARGET_LUFS - lufs(a)) / 20)
        i0 = int(ln["at"] * SR)
        end = ln["at"] + len(a) / SR
        flag = "  OVERLAP" if ln["at"] < prev_end else ""
        print(f"{ln['id']}  {ln['at']:6.2f} -> {end:6.2f}  ({len(a) / SR:4.2f} s, x{ln['tempo']}){flag}")
        assert end <= TOTAL, f"{ln['id']} runs past the end"
        track[i0: i0 + len(a)] += a
        prev_end = end
    write(WORK / "vo.wav", track)
    for p in ("_line.wav", "_tempo.wav"):
        (WORK / p).unlink(missing_ok=True)
    print("wrote", WORK / "vo.wav")


if __name__ == "__main__":
    main()
