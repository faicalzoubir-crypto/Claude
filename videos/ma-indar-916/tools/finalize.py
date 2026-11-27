#!/usr/bin/env python3
"""Bring a rendered MP4's mix to -14 LUFS integrated, -1 dBTP (two-pass loudnorm), video copied.

  python3 -I tools/finalize.py renders/ma-indar.mp4 livrables/ma-indar.mp4
"""
import json
import subprocess
import sys

src, dst = sys.argv[1], sys.argv[2]
TARGET = "I=-14:TP=-1.5:LRA=11"
out = subprocess.run(
    ["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-af", f"loudnorm={TARGET}:print_format=json", "-f", "null", "-"],
    capture_output=True, text=True,
).stderr
m = json.loads(out[out.rindex("{"): out.rindex("}") + 1])
print("measured:", m["input_i"], "LUFS,", m["input_tp"], "dBTP")
af = (
    f"loudnorm={TARGET}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
    f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
)
subprocess.run(
    ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-c:v", "copy", "-af", af, "-ar", "48000",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst],
    check=True,
)
chk = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", dst, "-af", "ebur128=peak=true", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
print("\n".join(line for line in chk.splitlines()[-12:] if "I:" in line or "Peak:" in line))
