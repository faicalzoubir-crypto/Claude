#!/usr/bin/env bash
# Build assets/music/bed.m4a: synthesize (tools/music.py), measure, gain to about -14.5 LUFS, limit at -4 dBFS.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/music.py
I=$(ffmpeg -nostats -i assets/music/bed.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-13.7-($I),2))")
ffmpeg -v error -y -i assets/music/bed.wav -af "volume=${G}dB,alimiter=limit=0.63:attack=1:release=60:level=0" -ar 44100 -c:a aac -b:a 192k assets/music/bed.m4a
rm -f assets/music/bed.wav
ffmpeg -nostats -i assets/music/bed.m4a -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
