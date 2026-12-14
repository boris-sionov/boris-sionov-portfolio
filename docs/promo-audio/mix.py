"""Mix narration clips over a looped, ducked music bed aligned to the video's scene timeline."""
import json
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

SR = 48000
BASE = [5.0, 5.8, 3.75, 3.7, 3.3, 3.6, 3.3, 5.6, 5.4, 4.8]  # silent-video scene lengths (render.py)
vo = json.load(open("vt_durations.json"))
durs = [max(b, v + 1.2) for b, v in zip(BASE, vo)]
starts = np.concatenate([[0], np.cumsum(durs)[:-1]])
total = sum(durs)
n = int(total * SR)
print("total", round(total, 3))

voice = np.zeros(n)
for i, s in enumerate(starts):
    a, sr = sf.read(f"vt_{i:02d}.wav")
    a = resample_poly(a, SR, sr)
    a = a / np.abs(a).max() * 0.89
    o = int((s + 0.5) * SR)
    voice[o:o + len(a)] += a[: n - o]

m, msr = sf.read("music.wav")
if m.ndim > 1: m = m.mean(axis=1)
m = resample_poly(m, SR // 1000, msr // 1000)
m = m[int(0.2 * SR):]  # skip generation onset
m /= np.abs(m).max()
# loop with 2s equal-power crossfade
xf = 2 * SR
bed = m.copy()
while len(bed) < n:
    t = np.linspace(0, np.pi / 2, xf)
    bed = np.concatenate([bed[:-xf], bed[-xf:] * np.cos(t) + m[:xf] * np.sin(t), m[xf:]])
bed = bed[:n]

# ducking: music louder between lines, lower under the voice
active = np.abs(voice) > 0.01
win = int(0.25 * SR)
act = np.convolve(active.astype(float), np.ones(win) / win, mode="same") > 0.02
act = np.convolve(act.astype(float), np.ones(win) / win, mode="same")  # smooth ramps
gain = 0.32 - (0.32 - 0.11) * np.clip(act * 1.5, 0, 1)
fade = np.ones(n)
fade[: SR] = np.linspace(0, 1, SR)
fade[-int(2.5 * SR):] = np.linspace(1, 0, int(2.5 * SR))
mix = voice + bed * gain * fade
mix /= max(1.0, np.abs(mix).max() / 0.95)
sf.write("mix.wav", np.stack([mix, mix], axis=1), SR, subtype="PCM_24")
print("peak", round(np.abs(mix).max(), 3))
