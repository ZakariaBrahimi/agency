"""Synthesizes the sound for nawa-reveal: a rising whoosh, a tick + sub hit on every cut
(fast at first, slowing down), typing clicks on the script scenes, swishes on the big
transitions, a reverse swell into the lockup and a final boom with a bright chord tail.

Usage: python3 tools/reveal-sound.py <out.wav>   (needs numpy)
"""
import sys
import wave

import numpy as np

SR = 44100
DUR = 9.6
N = int(SR * DUR)
rng = np.random.default_rng(11)
mix = np.zeros((N, 2))

# Keep in step with CUTS / SPIN in tools/reveal.py
CUTS = [0.95, 1.26, 1.61, 2.03, 2.27, 2.53, 2.82, 3.14, 3.49, 3.88, 4.31, 4.78, 5.30, 5.88]
SPIN = [0.10, 0.24, 0.38, 0.52, 0.66, 0.80]
FINAL = 6.55


def t_axis(d):
    return np.arange(int(d * SR)) / SR


def place(sig, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    sig = sig[: N - i] * gain
    mix[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2)
    mix[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2)


def decay(d, tau, attack=0.002):
    t = t_axis(d)
    return np.clip(t / attack, 0, 1) * np.exp(-t / tau)


def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def highpass(x, fc):
    return x - lowpass(x, fc)


def bandsweep(x, f0, f1, q=3.0):
    n = len(x)
    fc = f0 * (f1 / f0) ** (np.arange(n) / n)
    out = np.zeros(n)
    low = band = 0.0
    for i in range(n):
        f = 2 * np.sin(np.pi * min(fc[i], SR / 6) / SR)
        high = x[i] - low - band / q
        band += f * high
        low += f * band
        out[i] = band
    return out


def tick(freq=3200, d=0.05):
    t = t_axis(d)
    click = np.sin(2 * np.pi * freq * t) * decay(d, 0.008)
    noise = highpass(rng.standard_normal(len(t)), 3000) * decay(d, 0.004)
    return click * 0.6 + noise * 0.25


def sub(f0=110, f1=45, d=0.35):
    t = t_axis(d)
    f = f0 * (f1 / f0) ** (t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * decay(d, 0.09, 0.003)


def whoosh(d, f0, f1, gain=1.0):
    t = t_axis(d)
    shape = np.sin(np.pi * t / d) ** 2
    return bandsweep(rng.standard_normal(len(t)), f0, f1, q=2.0) * shape * gain


# opening riser + spinning ticks that climb in pitch
place(whoosh(1.0, 300, 4000), 0.0, 0.35)
for k, t in enumerate(SPIN):
    place(tick(1800 + k * 260, 0.04), t, 0.5, pan=(-0.4 if k % 2 else 0.4))

# every cut: tick + soft sub thump, alternating sides, getting a little heavier as it slows
for k, t in enumerate(CUTS):
    place(tick(2600 + (k % 3) * 500), t, 0.75, pan=(-0.25 if k % 2 else 0.25))
    place(sub(120, 48, 0.3), t, 0.35 + 0.025 * k)

# swishes on the big moves (light cone, folds, strip)
for t, f0, f1 in [(1.50, 500, 5000), (3.78, 400, 4200), (5.76, 600, 6000)]:
    place(whoosh(0.34, f0, f1), t, 0.55)

# typing on the script scenes
for start, end in [(0.97, 1.24), (3.16, 3.47)]:
    t = start
    while t < end:
        place(tick(rng.uniform(1400, 2200), 0.025), t, 0.22, pan=rng.uniform(-0.5, 0.5))
        t += rng.uniform(0.035, 0.06)

# reverse swell into the lockup
d = FINAL - 5.95
t = t_axis(d)
swell = bandsweep(rng.standard_normal(len(t)), 800, 9000, q=1.5) * (t / d) ** 3
place(swell, 5.95, 0.6)

# final impact: boom + noise burst + bright chord tail
place(sub(90, 34, 1.6) * 1.0, FINAL, 0.9)
burst = lowpass(rng.standard_normal(int(0.5 * SR)), 2500) * decay(0.5, 0.08)
place(burst, FINAL, 0.35)
td = 2.0
tt = t_axis(td)
chord = sum(np.sin(2 * np.pi * f * tt) * a for f, a in [(523.25, .5), (659.25, .35), (783.99, .35), (1046.5, .25), (1568.0, .12)])
place(chord * decay(td, 0.55, 0.01), FINAL, 0.18)
place(tick(4200, 0.06), FINAL, 0.6)
# small sparkle when the name lands
for k, t in enumerate([7.05, 7.13, 7.21]):
    tt = t_axis(0.5)
    place(np.sin(2 * np.pi * (1568 + 392 * k) * tt) * decay(0.5, 0.12), t, 0.08, pan=-0.3 + 0.3 * k)

# soft low drone underneath until the lockup
td = FINAL
tt = t_axis(td)
drone = (np.sin(2 * np.pi * 55 * tt) + 0.4 * np.sin(2 * np.pi * 82.4 * tt)) * np.clip(tt / 0.8, 0, 1) * np.clip((td - tt) / 0.2, 0, 1)
place(drone, 0.0, 0.06)

# fade the tail and normalize
fade = np.ones(N)
fs = int(0.4 * SR)
fade[-fs:] = np.linspace(1, 0, fs)
mix *= fade[:, None]
mix = np.tanh(mix * 1.2)
mix *= 0.89 / np.abs(mix).max()

with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('wrote', sys.argv[1])
