"""Higgsfield version: assemble the 6 generated shots + the promo tail into one MP4.

Run (from the project folder):
  python3 tools/hf_edit.py
Inputs : hf/shots/shot1-4, shot5a, shot5b .mp4 (Hailuo, 768x1358, 24 fps), hf/keys/k4b.jpg,
         assets/sfx/*, source/Promo_erreur_ln_cahier.mp4
Output : livrables/Promo_erreur_ln_higgsfield.mp4 (1080x1920, 30 fps, -14 LUFS)

  python3 tools/hf_edit.py --mix-only --darija
adds the Darija voice-over (hf/work/vo.wav, built by tools/hf_voice.py), ducks everything else
under it, and writes livrables/Promo_erreur_ln_higgsfield_darija.mp4 instead.
"""
import json
import pathlib
import subprocess
import wave

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
HF = ROOT / "hf"
WORK = HF / "work"
WORK.mkdir(exist_ok=True)
W, H, FPS = 1080, 1920, 30
SR = 48000
INTRO = 22.0
SPLICE = 11.55          # promo cut point, just before « La bonne règle »
OUT = ROOT / "livrables" / "Promo_erreur_ln_higgsfield.mp4"
OUT_DARIJA = ROOT / "livrables" / "Promo_erreur_ln_higgsfield_darija.mp4"
VO_GAIN_DB = 8.0        # voice lines sit at -17 LUFS in vo.wav; with the duck below, 6-10 dB clear of the music

# (file, src_in, src_out, out_duration) -> placed back to back from 0 s
SHOTS = [
    ("shot1.mp4", 0.00, 4.00, 4.0),   # 0-4       push-in, she writes
    ("shot2.mp4", 0.20, 5.90, 4.0),   # 4-8       hand writes line 2 (x1.43)
    ("shot3.mp4", 0.00, 2.50, 2.5),   # 8-10.5    frown at the correction sheet
    ("shot4.mp4", 0.00, 5.90, 5.8),   # 10.5-16.3 swipe to page 137, zoom
    ("shot5a.mp4", 1.60, 2.70, 1.1),  # 16.3-17.4 it clicks: smile (right hand holds the pencil)
    ("shot5b.mp4", 1.10, 5.85, 2.6),  # 17.4-20   top-down: strike 2 ln x, write (ln x)² ≠ 2 ln x (x1.83)
]
SHOT6 = 2.0                           # 20-22  push into the screen + white flash


def run(cmd):
    subprocess.run(cmd, check=True)


def ease_in(u, p=2.2):
    return u ** p


def smooth(u):
    return u * u * (3 - 2 * u)


def shot6():
    """Push-in on the 2K tablet keyframe (its screen already reads ln(a^r) = r ln(a)), then a white flash."""
    key = Image.open(HF / "keys" / "k4b.jpg").convert("RGB")
    kw, kh = key.size
    # start: whole frame (9:16 crop); end: crop around the highlighted formula
    w0 = kw if kw / kh <= W / H else kh * W / H
    c0 = (kw / 2, kh / 2)
    w1 = 640.0
    h1 = w1 * H / W
    fx, fy = 674.0, 1324.0               # centre of ln(a^r) = r ln(a) on the screen
    c1 = (fx, fy - 0.48 * h1 + h1 / 2)
    n = int(SHOT6 * FPS)
    proc = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p",
         str(WORK / "shot6.mp4")], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        u = ease_in(min(1.0, t / 1.85))
        cw = w0 + (w1 - w0) * u
        ch = cw * H / W
        cx = c0[0] + (c1[0] - c0[0]) * u
        cy = c0[1] + (c1[1] - c0[1]) * u
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        fr = key.resize((W, H), Image.LANCZOS, box=box)
        f = smooth(min(1.0, max(0.0, (t - 1.55) / 0.42)))     # white flash
        if f > 0:
            fr = Image.blend(fr, Image.new("RGB", (W, H), "white"), f)
        proc.stdin.write(fr.tobytes())
    proc.stdin.close()
    proc.wait()


def intro_video():
    ins, chains = [], []
    for k, (f, a, b, d) in enumerate(SHOTS):
        ins += ["-i", str(HF / "shots" / f)]
        speed = (b - a) / d
        chains.append(
            f"[{k}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{speed:.5f},fps={FPS},"
            f"scale=1086:1920:flags=lanczos,crop={W}:{H},unsharp=5:5:0.45,setsar=1,"
            f"tpad=stop_mode=clone:stop_duration=0.2,trim=0:{d},setpts=PTS-STARTPTS[v{k}]")
    k6 = len(SHOTS)
    ins += ["-i", str(WORK / "shot6.mp4")]
    chains.append(f"[{k6}:v]setsar=1[v{k6}]")
    graph = ";".join(chains) + ";" + "".join(f"[v{k}]" for k in range(k6 + 1)) + f"concat=n={k6 + 1}:v=1:a=0[out]"
    run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", graph, "-map", "[out]",
         "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", "-r", str(FPS),
         str(WORK / "intro.mp4")])


# ------------------------------------------------------------------ sound
rng = np.random.default_rng(7)
N = int(SR * INTRO)
T = np.arange(N) / SR


def band(x, lo, hi):
    f = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    g = ((fr >= lo) & (fr <= hi)).astype(float)
    g = np.convolve(g, np.hanning(64) / np.hanning(64).sum(), mode="same")
    return np.fft.irfft(f * g, len(x))


def stroke_env(a, b, amp, rate=10.0):
    e = np.zeros(N)
    i0, i1 = int(a * SR), int(b * SR)
    tt = T[i0:i1] - a
    mod = 0.45 + 0.55 * np.abs(np.sin(np.pi * rate * tt + rng.uniform(0, 6.28))) ** 1.5
    k = np.interp(tt, np.linspace(0, tt[-1], 8), rng.uniform(0.6, 1.0, 8))
    g = np.ones(i1 - i0)
    r = min(int(0.012 * SR), (i1 - i0) // 3)
    g[:r] = np.linspace(0, 1, r)
    g[-r:] = np.linspace(1, 0, r)
    e[i0:i1] = amp * mod * k * g
    return e


def pencil_track():
    grain = band(rng.standard_normal(N), 1400, 8500)
    body = band(rng.standard_normal(N), 300, 1400)
    tex = grain / np.abs(grain).max() + 0.35 * body / np.abs(body).max()
    env = stroke_env(0.05, 3.95, 0.16, rate=8)                          # shot 1, at a distance
    for a, b in [(4.10, 4.55), (4.62, 5.10), (5.20, 5.70), (5.78, 6.30), (6.40, 6.95), (7.05, 7.55), (7.62, 7.92)]:
        env += stroke_env(a, b, 0.55)                                   # shot 2, line 2
    env += stroke_env(17.50, 17.86, 0.8, rate=4)                        # shot 5b, strike 2 ln x
    for a, b in [(18.44, 18.75), (18.82, 19.10), (19.18, 19.45), (19.52, 19.90)]:
        env += stroke_env(a, b, 0.55)                                   # shot 5b, (ln x)² ≠ 2 ln x
    p = tex * env
    far = np.zeros(N)
    far[: int(4.0 * SR)] = 1
    p = p * (1 - far) + band(p * far, 200, 3500) * 1.2
    return p / np.abs(p).max() * 10 ** (-9 / 20)


def write_wav(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.stack([pcm, pcm], 1).reshape(-1).tobytes())


def master(voice=False):
    write_wav(WORK / "pencil.wav", pencil_track())
    sfx = ROOT / "assets" / "sfx"
    src = ROOT / "source" / "Promo_erreur_ln_cahier.mp4"
    # inputs: 0 intro video, 1 promo, 2 room, 3 pencil, 4-7 swipes, 8 whoosh
    swipes = [("swipe-1.wav", 11.12, 0.55), ("swipe-2.mp3", 11.58, 0.5), ("swipe-1.wav", 12.02, 0.45), ("swipe-2.mp3", 12.52, 0.4)]
    ins = ["-i", str(WORK / "intro.mp4"), "-ss", str(SPLICE), "-i", str(src),
           "-i", str(sfx / "room.wav"), "-i", str(WORK / "pencil.wav")]
    for f, _, _ in swipes:
        ins += ["-i", str(sfx / f)]
    ins += ["-ss", "1.5", "-t", "1.9", "-i", str(sfx / "whoosh-flash.mp3")]
    if voice:
        ins += ["-i", str(WORK / "vo.wav")]                            # input 9
    a = []
    a.append("[2:a]volume=2.8,atrim=0:22[room]")
    a.append("[3:a]volume=1.25[pen]")
    for k, (_, st, vol) in enumerate(swipes):
        ms = int(st * 1000)
        a.append(f"[{4 + k}:a]volume={vol},aresample={SR},adelay={ms}|{ms}[sw{k}]")
    ms = int(20.97 * 1000)
    a.append(f"[8:a]volume=0.7,afade=t=out:st=1.3:d=0.6,aresample={SR},adelay={ms}|{ms}[wh]")
    ms = int(INTRO * 1000)
    a.append(f"[1:a]aresample={SR},afade=t=in:st=0:d=0.25,adelay={ms}|{ms}[pro]")
    if voice:
        a.append("[room][pen][sw0][sw1][sw2][sw3][wh][pro]amix=inputs=8:normalize=0:duration=longest[bed]")
        a.append(f"[9:a]highpass=f=80,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=150,"
                 f"volume={VO_GAIN_DB}dB,asplit=2[vo][vosc]")
        # duck music and effects about 11 dB while she or the narrator speaks
        a.append("[bed][vosc]sidechaincompress=threshold=0.03:ratio=3:attack=25:release=450:knee=4[duck]")
        a.append("[duck][vo]amix=inputs=2:normalize=0:duration=first[mix]")
    else:
        a.append("[room][pen][sw0][sw1][sw2][sw3][wh][pro]amix=inputs=8:normalize=0:duration=longest[mix]")
    v = (f"[1:v]fps={FPS},scale={W}:{H},setsar=1,fade=t=in:st=0:d=0.5:color=white[pv];"
         f"[0:v][pv]concat=n=2:v=1:a=0[vout]")
    agraph = ";".join(a)
    graph = v + ";" + agraph
    # pass 1: measure
    r = subprocess.run(["ffmpeg", "-hide_banner", "-y", *ins, "-filter_complex",
                        agraph + ";[mix]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[m]",
                        "-map", "[m]", "-f", "null", "-"], capture_output=True, text=True, check=True)
    js = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
          f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
    run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex",
         graph + f";[mix]{ln},aresample=192000,alimiter=limit=0.8:attack=1:release=80:level=false,aresample={SR}[aout]",
         "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(OUT_DARIJA if voice else OUT)])


if __name__ == "__main__":
    import sys
    if "--mix-only" not in sys.argv:
        shot6()
        intro_video()
    darija = "--darija" in sys.argv
    master(voice=darija)
    print("wrote", OUT_DARIJA if darija else OUT)
