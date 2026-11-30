"""Generate one Kokoro TTS file per beat, then word timings via faster-whisper.

Usage: python3 tools/make_voice.py <kokoro_dir> [--only s1,s2] [--speed 0.95]
Writes assets/voice/<beat>.mp3 and tools/out/beats.json
"""
import json, os, re, subprocess, sys, difflib, wave
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from narration import SCENES, VOICES  # noqa: E402

kdir = sys.argv[1]
speed = float(sys.argv[sys.argv.index("--speed") + 1]) if "--speed" in sys.argv else 0.95
only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
beats_only = sys.argv[sys.argv.index("--beats") + 1].split(",") if "--beats" in sys.argv else None

from kokoro_onnx import Kokoro  # noqa: E402
kok = Kokoro(os.path.join(kdir, "kokoro-v1.0.onnx"), os.path.join(kdir, "voices-v1.0.bin"))

from faster_whisper import WhisperModel  # noqa: E402
asr = WhisperModel("small.en", device="cpu", compute_type="int8")

os.makedirs(os.path.join(ROOT, "assets/voice"), exist_ok=True)
os.makedirs(os.path.join(HERE, "out/wav"), exist_ok=True)
out_path = os.path.join(HERE, "out/beats.json")
data = json.load(open(out_path)) if os.path.exists(out_path) else {}

norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def align(text, wwords, dur):
    """Map script words onto whisper word timings (difflib), interpolate the rest."""
    mine = text.split()
    a = [norm(w) for w in mine]
    b = [norm(w["w"]) for w in wwords]
    times = [None] * len(mine)
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = (wwords[blk.b + k]["s"], wwords[blk.b + k]["e"])
    # interpolate gaps
    known = [i for i, t in enumerate(times) if t]
    for i in range(len(mine)):
        if times[i]:
            continue
        prev = max([k for k in known if k < i], default=None)
        nxt = min([k for k in known if k > i], default=None)
        t0 = times[prev][1] if prev is not None else 0.05
        t1 = times[nxt][0] if nxt is not None else dur - 0.05
        gap = [k for k in range(prev + 1 if prev is not None else 0, nxt if nxt is not None else len(mine))]
        j = gap.index(i)
        step = (t1 - t0) / max(1, len(gap))
        times[i] = (t0 + j * step, t0 + (j + 1) * step)
    return [{"text": w, "start": round(s, 3), "end": round(e, 3)} for w, (s, e) in zip(mine, times)]


for sid, pres, beats in SCENES:
    if only and sid not in only:
        continue
    for bid, text in beats:
        if beats_only and bid not in beats_only:
            continue
        samples, sr = kok.create(text, voice=VOICES[pres], speed=speed, lang="en-gb" if VOICES[pres].startswith("b") else "en-us")
        # trim leading/trailing silence to 60 ms
        amp = np.abs(samples)
        idx = np.where(amp > 0.01)[0]
        pad = int(0.06 * sr)
        samples = samples[max(0, idx[0] - pad): min(len(samples), idx[-1] + pad)]
        # peak-normalise to -1.5 dBFS
        samples = samples / (np.max(np.abs(samples)) + 1e-9) * 0.84
        wav = os.path.join(HERE, "out/wav", f"{bid}.wav")
        sf.write(wav, samples, sr)
        dur = len(samples) / sr
        mp3 = os.path.join(ROOT, "assets/voice", f"{bid}.mp3")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-ar", "44100", "-ac", "1", "-b:a", "96k", mp3], check=True)
        segs, _ = asr.transcribe(samples.astype(np.float32) if sr == 16000 else
                                 np.interp(np.arange(0, len(samples), sr / 16000), np.arange(len(samples)), samples).astype(np.float32),
                                 word_timestamps=True, beam_size=1, language="en")
        ww = [{"w": w.word.strip(), "s": w.start, "e": w.end} for s in segs for w in s.words]
        data[bid] = {"scene": sid, "presenter": pres, "text": text, "duration": round(dur, 3),
                     "words": align(text, ww, dur)}
        print(f"{bid:5s} {pres} {dur:6.2f}s  {len(text.split())}w", flush=True)
    json.dump(data, open(out_path, "w"), indent=1)

tot = sum(v["duration"] for v in data.values())
print(f"TOTAL voice {tot:.1f}s = {tot/60:.2f} min over {len(data)} beats")
