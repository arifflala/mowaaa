"""Placeholder music bed: alternates the music of the two LMU-MoWA videos with 3 s crossfades (>21 min)."""
import subprocess, sys, tempfile, os
v1, v2, out = sys.argv[1:4]
tmp = tempfile.mkdtemp()
a, b = os.path.join(tmp, "a.wav"), os.path.join(tmp, "b.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3", "-to", "60", "-i", v2, "-vn", "-ac", "2", "-ar", "44100", a], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "41", "-to", "104", "-i", v1, "-vn", "-ac", "2", "-ar", "44100", b], check=True)
seq, tot, n = [], 0, 0
while tot < 1270:
    seq.append(a if n % 2 == 0 else b); tot += (57 if n % 2 == 0 else 63) - 3; n += 1
args = ["ffmpeg", "-v", "error", "-y"]
for f in seq:
    args += ["-i", f]
fc, prev = "", "[0:a]"
for i in range(1, len(seq)):
    fc += f"{prev}[{i}:a]acrossfade=d=3:c1=tri:c2=tri[x{i}];"; prev = f"[x{i}]"
fc += f"{prev}lowpass=f=9000[o]"
subprocess.run(args + ["-filter_complex", fc, "-map", "[o]", "-c:a", "aac", "-b:a", "128k", out], check=True)
