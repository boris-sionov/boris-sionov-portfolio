"""Generate one narration clip per scene with Kokoro and print their durations as JSON."""
import json, sys
import numpy as np, soundfile as sf
from kokoro import KPipeline

VOICE = sys.argv[1] if len(sys.argv) > 1 else "am_michael"
LINES = [
    "This is the Smart TV QA Management Tool, a native desktop app I built for testing on LG, Android TV, and Samsung.",
    "Every TV platform comes with its own tools, packages, and signing rules. Testers lost time jumping between them, so I brought everything into one workspace.",
    "Pick a build, and it's installed on the TV with live progress.",
    "Environment artwork is applied automatically, so you always know which build you're testing.",
    "Every app on the TV is listed, with versions and package IDs.",
    "Launch, kill, stress-test, or inspect any app from one row of controls.",
    "And remove a build safely, with a confirmation.",
    "For Samsung, the tool rebuilds the package, reads the TV's device ID, picks a certificate that covers it, then signs and installs the build.",
    "Under the hood: Angular for the interface, Tauri as the bridge, and Rust routing every command to the right platform tools.",
    "One workspace, three platforms, fewer setup and signing mistakes.",
]
pipe = KPipeline(lang_code="a")
durs = []
for i, line in enumerate(LINES):
    audio = np.concatenate([np.asarray(a) for _, _, a in pipe(line, voice=VOICE, speed=float(sys.argv[2]) if len(sys.argv) > 2 else 1.0)])
    sf.write(f"vo_{i:02d}.wav", audio, 24000)
    durs.append(round(len(audio) / 24000, 3))
json.dump(durs, open("vo_durations.json", "w"))
print(durs, sum(durs))
