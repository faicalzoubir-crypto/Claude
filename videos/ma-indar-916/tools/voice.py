#!/usr/bin/env python3
"""Moroccan Darija narration with HADRA (F5-TTS fine-tuned on DODa), male speaker M2.

Run with the TTS venv:  HF_HUB_DISABLE_XET=1 ~/.venvs/tts/bin/python tools/voice.py [--plan] [--takes N] [--only s3p2,...] [--resume]

For every phrase of script.json:
  * the speaking speed is set per scene so the scene's speech fits its planned window (brief),
    never slower than SPEED_MIN (dynamic pace);
  * N takes (seeds) are generated, each is transcribed with a Darija ASR
    (boumehdi/wav2vec2-large-xlsr-moroccan-darija) and the take with the lowest character error
    rate against the text is kept;
  * silence is trimmed to 40 ms each side; word times come from the ASR's CTC frames.

Writes assets/voice/<phrase>.wav and assets/voice/timing.json
  {phrase: {dur, cer, seed, speed, asr, words:[{text,start,end}]}}

The model (~670 MB) and the reference clip live in ~/.cache/hyperframes/tts/hadra (not committed):
  model_ema.safetensors, vocab.txt  <- huggingface.co/Jip7e/habibi-tts-doda-darija
  ref-M2.wav                        <- DODa (Jip7e/doda-darija-cosyvoice2, dev split) utt doda_012111
"""
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path.home() / ".cache/hyperframes/tts/hadra"
REF_WAV = CACHE / "ref-M2.wav"
REF_TEXT = "كيبنيو واحد الدار على شكل شجرة للدراري الصغار"
SPEED_MIN = 1.05  # "rythme dynamique"
SPEED_MAX = 1.45
NFE = 32
TAKES = int(sys.argv[sys.argv.index("--takes") + 1]) if "--takes" in sys.argv else 2
ONLY = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
LEAD = 0.35  # silence before the first phrase of a scene (scene start -> voice)
TAIL = 0.30  # room left at the end of a scene window

script = json.loads((ROOT / "script.json").read_text())
REF_DUR = 5.29
CAL = 0.677  # measured: F5's length rule overestimates this reference (4.34 s spoken vs 6.41 s rule)


def nbytes(t):
    return len(t.encode("utf-8"))


def est(text, speed):
    """F5-TTS's own length rule: ref seconds per utf-8 byte of text, divided by speed."""
    return CAL * REF_DUR / nbytes(REF_TEXT + ". ") * nbytes(text) / speed


# ---- plan: one speed for the whole narration (a steady voice), set so the voiced part of the
# film (lead + phrases + gaps per scene) lasts the brief's length minus the free end card.
TARGET = script["scenes"][-1]["window"][1] - script["end_card"]
overhead = sum(LEAD + sum(p["gap"] for p in sc["phrases"][:-1]) for sc in script["scenes"]) + TAIL
need = sum(est(p["tts"], 1.0) for sc in script["scenes"] for p in sc["phrases"])
SPEED = min(SPEED_MAX, max(SPEED_MIN, need / (TARGET - overhead)))
plan = {}
t = 0.0
for sc in script["scenes"]:
    a, b = sc["window"]
    d = LEAD + sum(p["gap"] for p in sc["phrases"][:-1]) + sum(est(p["tts"], SPEED) for p in sc["phrases"])
    plan[sc["id"]] = SPEED
    print(f"{sc['id']}: brief {a:5.1f}-{b:5.1f}  estimated {t:5.1f}-{t + d:5.1f}")
    t += d
print(f"speed {SPEED:.3f}, voiced part {t + TAIL:.1f}s (target {TARGET}s)")
if "--plan" in sys.argv:
    sys.exit()

import librosa  # noqa: E402
import soundfile as sf  # noqa: E402
import torch  # noqa: E402
from f5_tts.infer.utils_infer import infer_process, load_model, load_vocoder, preprocess_ref_audio_text  # noqa: E402
from f5_tts.model import DiT  # noqa: E402
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor  # noqa: E402

torch.set_num_threads(4)
model = load_model(
    DiT, dict(dim=1024, depth=22, heads=16, ff_mult=2, text_dim=512, conv_layers=4),
    str(CACHE / "model_ema.safetensors"), vocab_file=str(CACHE / "vocab.txt"), device="cpu",
)
vocoder = load_vocoder("vocos", device="cpu")
ref_audio, ref_text = preprocess_ref_audio_text(str(REF_WAV), REF_TEXT)

ASR = "boumehdi/wav2vec2-large-xlsr-moroccan-darija"
asr_proc = Wav2Vec2Processor.from_pretrained(ASR)
asr_model = Wav2Vec2ForCTC.from_pretrained(ASR).eval()

STRIP = re.compile(r"[^ء-ي ]")  # letters only (no harakat, no punctuation)
FOLD = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ة": "ه", "ى": "ي", "ؤ": "و", "ئ": "ي"})


def norm(t):
    return re.sub(r"\s+", " ", STRIP.sub(" ", t.translate(FOLD))).strip()


def cer(a, b):
    a, b = norm(a).replace(" ", ""), norm(b).replace(" ", "")
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, d[0] = d[0], i
        for j, cb in enumerate(b, 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (ca != cb))
    return d[len(b)] / max(1, len(a))


def transcribe(x, sr):
    """ASR text + word spans (seconds) from CTC frames (20 ms each)."""
    y = librosa.resample(x.astype(np.float32), orig_sr=sr, target_sr=16000)
    with torch.no_grad():
        logits = asr_model(asr_proc(y, sampling_rate=16000, return_tensors="pt").input_values).logits[0]
    ids = logits.argmax(-1).tolist()
    tok = asr_proc.tokenizer
    blank = tok.pad_token_id
    space = tok.convert_tokens_to_ids("|") if "|" in tok.get_vocab() else None
    words, cur, t0, last = [], "", None, None
    prev = None
    for f, i in enumerate(ids):
        if i == prev:
            continue
        prev = i
        if i == blank:
            continue
        if i == space:
            if cur:
                words.append({"text": cur, "start": t0 * 0.02, "end": (last + 1) * 0.02})
            cur, t0 = "", None
            continue
        if t0 is None:
            t0 = f
        cur += tok.convert_ids_to_tokens(i)
        last = f
    # extend the last frame of each char run
    if cur:
        words.append({"text": cur, "start": t0 * 0.02, "end": (last + 1) * 0.02})
    return " ".join(w["text"] for w in words), words


def trim(x, sr, pad=0.04, thr_db=-42):
    frame = int(sr * 0.01)
    n = len(x) // frame
    rms = np.sqrt((x[: n * frame].reshape(n, frame) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms / (rms.max() + 1e-12))
    on = np.where(db > thr_db)[0]
    a = max(0, on[0] * frame - int(pad * sr))
    b = min(len(x), (on[-1] + 1) * frame + int(pad * sr))
    y = x[a:b].copy()
    fade = int(0.01 * sr)
    y[:fade] *= np.linspace(0, 1, fade)
    y[-fade:] *= np.linspace(1, 0, fade)
    return y, a / sr


out_dir = ROOT / "assets/voice"
out_dir.mkdir(parents=True, exist_ok=True)
tpath = out_dir / "timing.json"
timing = json.loads(tpath.read_text()) if tpath.exists() else {}

for sc in script["scenes"]:
    for ph in sc["phrases"]:
        pid = ph["id"]
        if ONLY and pid not in ONLY:
            continue
        if "--resume" in sys.argv and pid in timing:
            continue
        speed = ph.get("speed", plan[sc["id"]])  # a short line may need a calmer pace to stay clear
        best = None
        for k in range(TAKES):
            seed = 1000 + 17 * k
            torch.manual_seed(seed)
            t = time.time()
            wav, sr, _ = infer_process(
                ref_audio, ref_text, ph["tts"], model, vocoder, nfe_step=NFE, cfg_strength=2.0,
                sway_sampling_coef=-1.0, speed=speed, cross_fade_duration=0.15, device="cpu",
            )
            wav = np.asarray(wav, dtype=np.float32)
            y, off = trim(wav, sr)
            text, words = transcribe(y, sr)
            c = cer(ph["tts"], text)
            print(f"{pid} take {k} seed {seed} speed {speed:.2f}: {len(y) / sr:.2f}s cer {c:.3f} ({time.time() - t:.0f}s) | {text}", flush=True)
            if best is None or c < best[0]:
                best = (c, seed, y, sr, text, words)
            if c <= 0.10:  # ASR spelling variants alone cost ~0.05-0.09; a skipped word costs far more
                break
        c, seed, y, sr, text, words = best
        sf.write(out_dir / f"{pid}.wav", y, sr, subtype="PCM_16")
        timing[pid] = {
            "dur": round(len(y) / sr, 3), "cer": round(c, 3), "seed": seed, "speed": round(speed, 3),
            "asr": text, "words": [{k2: (round(v, 3) if k2 != "text" else v) for k2, v in w.items()} for w in words],
        }
        tpath.write_text(json.dumps(timing, ensure_ascii=False, indent=1))
print("done")
