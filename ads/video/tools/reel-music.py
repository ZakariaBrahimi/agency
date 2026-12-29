"""Composes the music for the nawa-core reel from its cues.json (written by tools/reveal2.py).

120 BPM, A minor, progression Am - F - C - G (one chord per bar), resolving to C on the logo.
Every scene cut plays a pluck note from the current chord, so the cuts ARE the melody;
our-work reveals get a chord stab and a bell. Drums: kick on every beat, clap on 2 and 4,
off-beat hats. The breath keeps a soft heartbeat kick (نبض) under bells for the service chips.

Usage: python3 tools/reel-music.py <out.wav> <cues.json>   (needs numpy)
"""
import json
import sys
import wave

import numpy as np

SR = 44100
cues = json.load(open(sys.argv[2]))
DUR, BPM, FINAL = cues['dur'], cues['bpm'], cues['final']
BEAT = 60 / BPM
BAR = 4 * BEAT
N = int(SR * DUR)
rng = np.random.default_rng(5)
mix = np.zeros((N, 2))


def hz(note):
    names = {'C': -9, 'D': -7, 'E': -5, 'F': -4, 'G': -2, 'A': 0, 'B': 2}
    n, octv = note[:-1], int(note[-1])
    semi = names[n[0]] + (1 if '#' in n else 0) + (octv - 4) * 12
    return 440 * 2 ** (semi / 12)


CHORDS = {'Am': ['A', 'C', 'E'], 'F': ['F', 'A', 'C'], 'C': ['C', 'E', 'G'], 'G': ['G', 'B', 'D']}
PROG = ['Am', 'F', 'C', 'G']


def chord_at(t):
    if t >= FINAL:
        return 'C'
    return PROG[int(t // BAR) % 4]


def tones(ch, octave):
    """Chord tones climbing from `octave`, wrapping upward so the line always rises."""
    out, o, prev = [], octave, -1
    for n in CHORDS[ch]:
        f = hz(f'{n}{o}')
        if f <= prev:
            f *= 2
        out.append(f)
        prev = f
    return out + [out[0] * 2]


def t_axis(d):
    return np.arange(int(d * SR)) / SR


def place(sig, at, gain=1.0, pan=0.0):
    i = int(round(at * SR))
    if i >= N:
        return
    sig = sig[: N - i] * gain
    mix[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2)
    mix[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2)


def env(d, attack=0.003, tau=0.2):
    t = t_axis(d)
    return np.clip(t / attack, 0, 1) * np.exp(-t / tau)


# ------------------------------------------------------------------ instruments
def pluck(f, d=0.7, bright=1.0):
    t = t_axis(d)
    s = sum(np.sin(2 * np.pi * f * h * t * (1 + 0.0007 * h)) / h * np.exp(-t * (4 + h * 3 / bright)) for h in range(1, 9))
    return s * np.clip(t / 0.002, 0, 1) * 0.5


def bell(f, d=1.4):
    t = t_axis(d)
    s = (np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4)
         + 0.25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 7))
    return s * np.clip(t / 0.002, 0, 1) * 0.45


def pad(freqs, d, attack=0.25, release=0.4):
    t = t_axis(d)
    s = np.zeros(len(t))
    for f in freqs:
        for det in (-0.003, 0.003):
            s += sum(np.sin(2 * np.pi * f * (1 + det) * h * t) / (h * h) for h in range(1, 5))
    e = np.clip(t / attack, 0, 1) * np.clip((d - t) / release, 0, 1)
    return s * e / (len(freqs) * 2)


def bass(f, d=0.24):
    t = t_axis(d)
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return s * np.clip(t / 0.004, 0, 1) * np.clip((d - t) / 0.03, 0, 1)


def kick(d=0.35, f0=150, f1=45):
    t = t_axis(d)
    f = f1 + (f0 - f1) * np.exp(-t / 0.03)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    return s + np.r_[rng.standard_normal(80) * np.linspace(.4, 0, 80), np.zeros(len(t) - 80)]


def hat(d=0.05):
    x = np.diff(rng.standard_normal(int(d * SR) + 1))
    return np.diff(np.r_[0, x]) * env(d, 0.001, 0.012) * 0.25


def clap(d=0.22):
    x = np.diff(rng.standard_normal(int(d * SR) + 1)) * 0.5
    t = t_axis(d)
    e = np.exp(-t / 0.06) * (1 + 0.6 * (np.sin(2 * np.pi * 90 * t) > 0) * (t < 0.03))
    return (x * e + 0.3 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04)) * 0.6


def riser(d):
    t = t_axis(d)
    x = np.diff(rng.standard_normal(len(t) + 1))
    sweep = np.sin(2 * np.pi * np.cumsum(200 * 16 ** (t / d)) / SR)
    return (x * 0.3 + sweep * 0.25) * (t / d) ** 2.5


def impact():
    t = t_axis(2.2)
    boom = np.sin(2 * np.pi * np.cumsum(30 + 70 * np.exp(-t / 0.08)) / SR) * np.exp(-t / 0.6)
    crash = np.diff(rng.standard_normal(len(t) + 1)) * np.exp(-t / 0.5) * 0.18
    return boom * 0.9 + crash + kick(2.2) * 0.4


# ------------------------------------------------------------------ arrangement
drop, (b0, b1), (dv0, dv1) = cues['drop'], cues['breath'], cues['dive']
rc0, rc1 = cues['recap']


def groove(start, end, full=True, gain=1.0):
    t = start
    while t < end - 1e-6:
        pos = round((t % BAR) / BEAT * 2)  # 8th index in the bar, 0..7
        if pos % 2 == 0 and (full or pos == 0):
            place(kick(), t, 0.85 * gain)
        if full and pos in (2, 6):
            place(clap(), t, 0.5 * gain, pan=0.1)
        if full and pos % 2 == 1:
            place(hat(), t, 0.7 * gain, pan=-0.2)
        if full:
            root = hz(CHORDS[chord_at(t)][0] + '2')
            place(bass(root * (2 if pos in (3, 7) else 1)), t, 0.32 * gain)
        t += BEAT / 2


# pads: one chord per bar for the whole film, quieter in the intro
t = 0.0
while t < FINAL - 1e-6:
    ch = chord_at(t)
    place(pad([hz(n + '3') for n in CHORDS[ch]], min(BAR, FINAL - t) + 0.3), t, 0.10 if t < drop else 0.16)
    t += BAR

# intro: the dot pulses = a rising arpeggio, riser into the drop
arp = [hz(n) for n in ['A3', 'C4', 'E4', 'A4', 'C5', 'E5', 'G5', 'A5', 'C6']]
for k, tt in enumerate(cues['intro']):
    place(pluck(arp[k % len(arp)], 0.5), tt, 0.32 + 0.03 * k, pan=-0.3 + 0.07 * k)
place(riser(1.0), drop - 1.0, 0.5)

# the drop: the ن forms
place(impact(), drop, 0.8)
place(bell(hz('E5')), drop + 0.25, 0.35)
groove(drop + BEAT * 0, b0)

# every cut is a note; work reveals are chord stabs + a bell on top
step = 0
for tt, kind in cues['hits']:
    ch = chord_at(tt)
    tn = tones(ch, 4)
    if kind == 'n':
        place(pluck(tn[step % 4] * 2, 0.6), tt, 0.42, pan=(-0.25 if step % 2 else 0.25))
        step += 1
    elif kind == 'w':
        for f in tn[:3]:
            place(pluck(f * 2, 1.2, bright=1.6), tt, 0.28)
        place(bell(tn[3] * 2), tt, 0.3)
        step = 0
    elif kind == 'r':
        place(pluck(tones(ch, 5)[step % 4], 0.35), tt, 0.38, pan=(-0.35 if step % 2 else 0.35))
        step += 1

# the breath: heartbeat kick, bells for the four chips, a chord for the line
t = b0
while t < b1 - 1e-6:
    place(kick(0.3, 110, 40), t, 0.45)
    place(kick(0.25, 100, 40), t + 0.18, 0.25)  # lub-dub
    t += BEAT * 2
for k, tt in enumerate(cues['chips']):
    place(bell(tones(chord_at(tt), 5)[k]), tt, 0.32, pan=(-0.4, 0.4, -0.4, 0.4)[k])
for f in tones(chord_at(cues['line']), 4)[:3]:
    place(bell(f * 2, 2.0), cues['line'], 0.18)

# countdown: snare roll building, a rising note on each number
roll_t = cues['count'][0]
while roll_t < rc0 - 1e-6:
    prog = (roll_t - cues['count'][0]) / (rc0 - cues['count'][0])
    place(clap(0.12), roll_t, 0.15 + 0.35 * prog)
    roll_t += BEAT / (2 if prog < .5 else 4)
for k, tt in enumerate(cues['count']):
    place(pluck(hz(['C5', 'D5', 'E5', 'G5'][k]), 0.4), tt, 0.45)
    place(kick(), tt, 0.6)

# recap: full groove again
groove(rc0, rc1)

# sonar: half-time, then the dive: riser and an accelerating roll, a breath of silence, impact
for tt in np.arange(rc1, dv0, BEAT * 2):
    place(kick(0.5, 120, 38), tt, 0.8)
place(bell(hz('G4')), rc1, 0.3)
place(riser(dv1 - dv0 - 0.125), dv0, 0.7)
roll_t, k = dv0, 0
while roll_t < dv1 - 0.125 - 1e-6:
    prog = (roll_t - dv0) / (dv1 - dv0)
    place(clap(0.08), roll_t, 0.12 + 0.4 * prog)
    roll_t += BEAT / (2 if prog < .35 else 4 if prog < .7 else 8)

# the logo: impact, C major, the "nawa" motif, a soft outro groove
place(impact(), FINAL, 0.9)
place(pad([hz(n) for n in ['C3', 'E3', 'G3', 'C4']], DUR - FINAL, 0.05, 2.5), FINAL, 0.22)
for k, (n, dt) in enumerate([('E5', 0.5), ('G5', 0.75), ('C6', 1.0), ('G5', 2.0), ('C6', 2.25)]):
    place(bell(hz(n), 1.8), FINAL + dt, 0.3, pan=-0.2 + 0.1 * k)
t = FINAL + BAR
while t < DUR - BAR - 1e-6:
    pos = round((t % BAR) / BEAT * 2)
    if pos % 2 == 0:
        place(kick(), t, 0.4)
    if pos % 2 == 1:
        place(hat(), t, 0.45, pan=-0.2)
    place(bass(hz('C2') * (2 if pos in (3, 7) else 1)), t, 0.18)
    t += BEAT / 2

# master: fade out the last 1.5s, gentle saturation, normalize
fade = np.ones(N)
fs = int(1.5 * SR)
fade[-fs:] = np.linspace(1, 0, fs) ** 1.5
mix *= fade[:, None]
mix = np.tanh(mix * 1.4)
mix *= 0.89 / np.abs(mix).max()
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('wrote', sys.argv[1], f'{DUR}s')
