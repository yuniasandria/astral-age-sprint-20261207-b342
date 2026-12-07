#!/usr/bin/env python3
"""Astral Age Sprint — build video.mp4 from 8 generated stills + synthesized audio.

Original work: the 8 stills are AI-generated illustrations made for this entry,
the audio is synthesized from scratch (layered detuned sine pads, no samples),
and the motion is ffmpeg zoom/pan + crossfades. Run: python3 make_video.py
Produces video.mp4 (1080x1920, H.264 + AAC, ~57 s) in this directory.
"""
import math
import os
import struct
import subprocess
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS_DIR = os.path.join(HERE, "shots")
FPS = 30
SEG = 8.0            # seconds per shot
XFADE = 1.0          # crossfade seconds
N = 8
OUT_W, OUT_H = 1080, 1920
TOTAL = N * SEG - (N - 1) * XFADE   # 57 s

SHOTS = [
    "media-generation-astral-shot1-traveller-appears-0-c3e75033-4b33-4ce4-8ede-d5926210a27e.webp",
    "media-generation-astral-shot2-sigil-gate-0-478c818b-3abd-4b72-be81-0d2a710e8844.webp",
    "media-generation-astral-shot3-chrome-pyramids-0-f5707f91-d9fb-4a0e-a1f0-a52175b3f510.webp",
    "media-generation-astral-shot4-star-cavern-0-32c57882-029a-4e14-9289-9ee23ea83ea9.webp",
    "media-generation-astral-shot5-nebula-bridge-0-551879c5-fa08-4f3b-9f45-b0c1cd013341.webp",
    "media-generation-astral-shot6-sigil-choir-0-b4748ea4-8413-4012-8055-23a453ff6a00.webp",
    "media-generation-astral-shot7-star-sea-0-0163cefd-f972-4483-b62c-87677292713c.webp",
    "media-generation-astral-shot8-traveller-remembe-0-96f16c39-e149-45fa-8fb5-6bd1df24f0bc.webp",
]

# Dreamy pad chords, one per shot (note names -> Hz via equal temperament).
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def freq(name, octave):
    semis = NOTE[name[0]] + (1 if len(name) > 1 and name[1] == "#" else 0)
    midi = 12 * (octave + 1) + semis
    return 440.0 * 2 ** ((midi - 69) / 12)


CHORDS = [
    [("A", 2), ("E", 3), ("B", 3), ("C", 4)],   # Am9
    [("F", 2), ("C", 3), ("A", 3), ("E", 4)],   # Fmaj7
    [("C", 3), ("G", 3), ("B", 3), ("E", 4)],   # Cmaj7
    [("G", 2), ("D", 3), ("E", 3), ("B", 3)],   # G6
    [("E", 2), ("B", 2), ("D", 3), ("G", 3)],   # Em7
    [("D", 2), ("A", 2), ("C", 3), ("F", 3)],   # Dm7
    [("F", 2), ("C", 3), ("A", 3), ("E", 4)],   # Fmaj7
    [("A", 2), ("E", 3), ("B", 3), ("C", 4)],   # Am9 (return home)
]


def synth_audio(path, duration=TOTAL, sr=44100):
    """Layered detuned sine pads with slow attack/release + simple echo."""
    n = int(duration * sr)
    delay = int(0.31 * sr)          # ~310 ms echo for a spacious feel
    buf = [0.0] * (n + delay)
    seg_len = duration / N
    for ci, chord in enumerate(CHORDS):
        start = int(ci * seg_len * sr)
        end = int(min((ci + 1) * seg_len, duration) * sr)
        freqs = [freq(nm, oc) for nm, oc in chord]
        for i in range(start, end):
            t = (i - start) / sr
            pos = (i - start) / max(1, end - start)
            # slow attack (2 s), gentle release in the last 2 s
            env = min(1.0, t / 2.0) * min(1.0, max(0.0, (end - i) / sr) / 2.0 + 0.15)
            s = 0.0
            for f in freqs:
                s += math.sin(2 * math.pi * f * t)
                s += 0.6 * math.sin(2 * math.pi * f * 1.005 * t + 0.7)  # detune shimmer
                s += 0.25 * math.sin(2 * math.pi * f * 2.0 * t)         # soft octave
            # slow breathing tremolo
            s *= 0.85 + 0.15 * math.sin(2 * math.pi * 0.07 * t)
            buf[i] += 0.11 * env * s
    # echo: feed a quiet delayed copy back once
    for i in range(n):
        if i >= delay:
            buf[i] += 0.35 * buf[i - delay]
    peak = max(max(buf), -min(buf), 1e-9)
    scale = 0.85 / peak
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        frames = b"".join(
            struct.pack("<h", max(-32767, min(32767, int(buf[i] * scale * 32767))))
            for i in range(n)
        )
        w.writeframes(frames)
    print("audio written:", path, "dur %.1fs" % duration)


def build_video():
    frames = int(SEG * FPS)
    inputs = []
    for s in SHOTS:
        inputs += ["-loop", "1", "-t", str(SEG), "-i",
                   os.path.join(SHOTS_DIR, s)]
    inputs += ["-i", os.path.join(HERE, "audio.wav")]
    filt = []
    for i in range(N):
        zoom = "1+0.12*on/%d" % (frames - 1) if i % 2 == 0 else "1.12-0.12*on/%d" % (frames - 1)
        filt.append(
            "[%d:v]scale=1296:2304,zoompan=z='%s':x='iw/2-(iw/zoom/2)':"
            "y='ih/2-(ih/zoom/2)':d=%d:s=%dx%d:fps=%d,format=yuv420p,settb=AVTB[v%d]"
            % (i, zoom, frames, OUT_W, OUT_H, FPS, i)
        )
    prev = "v0"
    off = SEG - XFADE
    for i in range(1, N):
        filt.append("[%s][v%d]xfade=transition=fade:duration=%.1f:offset=%.1f[x%d]"
                    % (prev, i, XFADE, off, i))
        prev = "x%d" % i
        off += SEG - XFADE
    filt.append("[%s]fade=t=in:st=0:d=1,fade=t=out:st=%.1f:d=1,format=yuv420p[vout]"
                % (prev, TOTAL - 1))
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + [
        "-filter_complex", ";".join(filt),
        "-map", "[vout]", "-map", "8:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", "-t", str(TOTAL),
        os.path.join(HERE, "video.mp4"),
    ]
    print("running ffmpeg...")
    subprocess.run(cmd, check=True)
    print("video written:", os.path.join(HERE, "video.mp4"))


if __name__ == "__main__":
    synth_audio(os.path.join(HERE, "audio.wav"))
    build_video()
