#!/usr/bin/env python3
"""Shorten long pauses in a voice line without touching the words.

Usage: tighten_pauses.py in.mp3 out.wav [max_pause_seconds]
Every silence longer than max_pause (default 0.25s) is cut down to max_pause.
Leading/trailing silence is trimmed to 0.05s.
"""
import re, subprocess, sys

src, dst = sys.argv[1], sys.argv[2]
max_pause = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25

def duration(path):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())

log = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=noise=-40dB:d=0.2", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
total = duration(src)
if len(ends) < len(starts):
    ends.append(total)

# keep-segments: speech plus a shortened pause
keep, cursor = [], 0.0
for s, e in zip(starts, ends):
    is_edge = s <= 0.01 or e >= total - 0.01
    pause = 0.05 if is_edge else max_pause
    if e - s > pause:
        keep.append((cursor, s + pause / 2))
        cursor = e - pause / 2
keep.append((cursor, total))
keep = [(a, b) for a, b in keep if b - a > 0.01]

parts = "".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[p{i}];" for i, (a, b) in enumerate(keep))
concat = "".join(f"[p{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[out]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", parts + concat,
                "-map", "[out]", "-ar", "48000", "-ac", "2", dst], check=True)
print(f"{src}: {total:.2f}s -> {duration(dst):.2f}s")
