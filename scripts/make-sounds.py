#!/usr/bin/env python3
"""Synthesize the starter pack's placeholder sounds as WAV files.

Everything is generated here from simple waveforms, so it's ours to share.
Writes to tutorial/game/starter_pack/audio/:

    boop.wav, ding.wav, buzz.wav, whoosh.wav   short sound effects
    lunch_break.wav                            a short chiptune music loop

    python3 scripts/make-sounds.py
"""
import math
import pathlib
import random
import struct
import wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tutorial" / "game" / "starter_pack" / "audio"
RATE = 22050


def write(name, samples):
    OUT.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(
            struct.pack("<h", int(max(-1.0, min(1.0, s)) * 32000)) for s in samples))


def envelope(i, n, attack=0.01, release=0.05):
    """Fade in and out (in seconds) to avoid clicks."""
    a = int(attack * RATE)
    r = int(release * RATE)
    if i < a:
        return i / a
    if i > n - r:
        return max(0.0, (n - i) / r)
    return 1.0


def tone(freq, seconds, wave_kind="sine", volume=0.5, slide_to=None):
    n = int(seconds * RATE)
    out = []
    phase = 0.0
    for i in range(n):
        f = freq if slide_to is None else freq + (slide_to - freq) * i / n
        phase += 2 * math.pi * f / RATE
        if wave_kind == "square":
            v = 1.0 if math.sin(phase) >= 0 else -1.0
        elif wave_kind == "triangle":
            v = 2 / math.pi * math.asin(math.sin(phase))
        else:
            v = math.sin(phase)
        out.append(v * volume * envelope(i, n))
    return out


def mix(*tracks):
    n = max(len(t) for t in tracks)
    return [sum(t[i] if i < len(t) else 0.0 for t in tracks) for i in range(n)]


NOTE = {name: 440.0 * 2 ** ((i - 9) / 12) for i, name in enumerate(
    ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def note(name, octave):
    return NOTE[name] * 2 ** (octave - 4)


def music():
    """Eight bars at 150 BPM, a square-wave melody over a triangle bass."""
    beat = 60 / 150
    melody = [
        ("E", 5, 1), ("G", 5, 1), ("A", 5, 1), ("G", 5, 1),
        ("E", 5, 1), ("D", 5, 1), ("C", 5, 2),
        ("D", 5, 1), ("E", 5, 1), ("G", 5, 1), ("E", 5, 1),
        ("D", 5, 2), ("C", 5, 2),
        ("E", 5, 1), ("G", 5, 1), ("A", 5, 1), ("C", 6, 1),
        ("A", 5, 1), ("G", 5, 1), ("E", 5, 2),
        ("D", 5, 1), ("E", 5, 1), ("D", 5, 1), ("B", 4, 1),
        ("C", 5, 4),
    ]
    bass = [("C", 3), ("A", 2), ("F", 2), ("G", 2)] * 2
    lead = []
    for name, octave, beats in melody:
        lead += tone(note(name, octave), beats * beat * 0.9, "square", 0.12)
        lead += [0.0] * int(beats * beat * 0.1 * RATE)
    low = []
    for name, octave in bass:
        for _ in range(4):
            low += tone(note(name, octave), beat * 0.8, "triangle", 0.35)
            low += [0.0] * int(beat * 0.2 * RATE)
    return mix(lead, low)


def whoosh():
    rng = random.Random(1)
    n = int(0.45 * RATE)
    out = []
    smooth = 0.0
    for i in range(n):
        # Noise through a filter that opens up, then fades.
        k = 0.05 + 0.5 * (i / n)
        smooth += k * (rng.uniform(-1, 1) - smooth)
        out.append(smooth * 0.9 * math.sin(math.pi * i / n))
    return out


def main():
    write("boop.wav", tone(660, 0.12, "square", 0.25, slide_to=440))
    write("ding.wav", mix(tone(1318.5, 0.6, "sine", 0.4), tone(2637, 0.3, "sine", 0.1)))
    write("buzz.wav", tone(110, 0.45, "square", 0.3, slide_to=90))
    write("whoosh.wav", whoosh())
    write("lunch_break.wav", music())
    print("Wrote", ", ".join(sorted(p.name for p in OUT.glob("*.wav"))))


if __name__ == "__main__":
    main()
