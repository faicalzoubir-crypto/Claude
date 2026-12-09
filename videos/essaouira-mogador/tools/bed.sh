#!/usr/bin/env bash
# Build assets/music/bed.m4a: synthesize (tools/music.py), measure, gain to about -14.5 LUFS, limit at -4 dBFS.
# The limited mix is written to WAV first and encoded in a second pass: encoding straight out of the
# filter chain let the AAC encoder overshoot on the qraqeb clicks (true peak up to +3 dBFS).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/music.py
I=$(ffmpeg -nostats -i assets/music/bed.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-13.7-($I),2))")
ffmpeg -v error -y -i assets/music/bed.wav -af "volume=${G}dB,lowpass=f=16000,alimiter=limit=0.63:attack=1:release=60:level=0" -ar 44100 assets/music/bed-lim.wav
ffmpeg -v error -y -i assets/music/bed-lim.wav -c:a aac -b:a 256k assets/music/bed.m4a
rm -f assets/music/bed.wav assets/music/bed-lim.wav
ffmpeg -nostats -i assets/music/bed.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
