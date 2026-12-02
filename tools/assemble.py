#!/usr/bin/env python3
"""Assemble a Short from N clips + N voice lines.

Usage (run inside the working folder):
  assemble.py OUTPUT.mp4 --blocks b1.mp4:vo1.wav b2.mp4@2.0:vo2.wav ... [--loop]
  clip@SECONDS starts that clip at SECONDS (use when the action is late in the clip).

Rules:
- Each block lasts as long as its voice line needs: voice + 0.35s
  (first block: voice starts at 0.1s; middle blocks: 0.15s lead-in),
  but never longer than its clip.
- With --loop, the LAST block ends 0.05s after its voice so the replay
  runs straight into the hook (the lead-in loop).
- Smooth scaling (lanczos) to 1080x1920, 24 fps, -14 LUFS. MiniMax clips are 1440x2560.
"""
import subprocess, sys

def dur(p):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())

args = sys.argv[1:]
out = args[0]
loop = "--loop" in args
pairs = [a.split(":") for a in args[args.index("--blocks") + 1:] if ":" in a]
segs = []
for i, (clip, voice) in enumerate(pairs):
    start = 0.0
    if "@" in clip:
        clip, st = clip.split("@"); start = float(st)
    first, last = i == 0, i == len(pairs) - 1
    lead = 0.1 if first else 0.15
    vd = dur(voice)
    tail = 0.05 if (last and loop) else 0.2
    avail = dur(clip) - start
    length = min(avail, lead + vd + tail)
    if lead + vd > avail:
        print(f"WARNING block {i+1}: voice {vd:.2f}s + lead is longer than clip {avail:.2f}s")
    ms = int(lead * 1000)
    seg = f"seg{i+1}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-i", voice, "-filter_complex",
        f"[0:v]trim={start:.3f}:{start + length:.3f},setpts=PTS-STARTPTS,fps=24,scale=1080:1920:flags=lanczos[v];"
        f"[1:a]adelay={ms}|{ms},apad,atrim=0:{length:.3f}[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", seg], check=True)
    segs.append(seg)
    print(f"block {i+1}: {length:.2f}s (voice {vd:.2f}s)")

with open("segs.txt", "w") as f:
    f.writelines(f"file '{s}'\n" for s in segs)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "segs.txt",
    "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k",
    "-movflags", "+faststart", out], check=True)
print(f"{out}: {dur(out):.2f}s")
