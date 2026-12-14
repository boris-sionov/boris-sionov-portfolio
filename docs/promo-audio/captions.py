"""Build SRT/VTT captions from ElevenLabs character timestamps, placed on the video timeline used by mix.py.

Caption breaks are chosen by hand (CHUNKS) so lists and phrases never split awkwardly;
timings come from the word timestamps of each narration line.
"""
import json

BASE = [5.0, 5.8, 3.75, 3.7, 3.3, 3.6, 3.3, 5.6, 5.4, 4.8]  # silent-video scene lengths (render.py)
CHUNKS = [
    ["This is the Smart TV QA Management Tool", "a native desktop app I built", "for testing on LG, Android TV, and Samsung"],
    ["Every TV platform comes with its own", "tools, packages, and signing rules", "Testers lost time jumping between them", "so I brought everything into one workspace"],
    ["Pick a build, and it's installed on the TV", "with live progress"],
    ["Environment artwork is applied automatically", "so you always know which build you're testing"],
    ["Every app on the TV is listed", "with versions and package IDs"],
    ["Launch, kill, stress-test, or inspect any app", "from one row of controls"],
    ["And remove a build safely", "with a confirmation"],
    ["For Samsung, the tool rebuilds the package", "reads the TV's device ID", "picks a certificate that covers it", "then signs and installs the build"],
    ["Under the hood: Angular for the interface", "Tauri as the bridge", "and Rust routing every command", "to the right platform tools"],
    ["One workspace, three platforms", "fewer setup and signing mistakes"],
]
LEAD, HOLD, MIN_DUR, BRIDGE = 0.08, 0.35, 1.0, 0.35

vo = json.load(open("vt_durations.json"))
offs = json.load(open("vt_offsets.json"))
durs = [max(b, v + 1.2) for b, v in zip(BASE, vo)]
starts = [sum(durs[:i]) for i in range(len(durs))]

def words_of(al):
    words, cur, ws, we = [], "", None, None
    for ch, s, e in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch == " ":
            if cur: words.append((cur, ws, we)); cur = ""
            continue
        if not cur: ws = s
        cur += ch; we = e
    if cur: words.append((cur, ws, we))
    return words

cues = []
for i, chunks in enumerate(CHUNKS):
    words = words_of(json.load(open(f"el_{i:02d}.json"))["alignment"])
    shift = starts[i] + 0.5 - offs[i]
    n = 0
    for text in chunks:
        k = len(text.split())
        ws = words[n:n + k]
        spoken = " ".join(w[0] for w in ws).rstrip(".,;:")
        assert spoken == text, f"line {i}: caption '{text}' != spoken '{spoken}'"
        cues.append((ws[0][1] + shift - LEAD, ws[-1][2] + shift, text))
        n += k
    assert n == len(words), f"line {i}: {len(words) - n} spoken words not captioned"

out = []
for k, (s, e, t) in enumerate(cues):
    e = max(e + HOLD, s + MIN_DUR)
    if k + 1 < len(cues):
        nxt = cues[k + 1][0]
        if nxt - e < BRIDGE: e = nxt - 0.04  # close tiny gaps so captions don't flicker
        e = min(e, nxt - 0.04)               # never overlap the next caption
    out.append((s, e, t))

def ts(x, sep):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"

with open("captions.srt", "w") as f:
    for n, (s, e, t) in enumerate(out, 1):
        f.write(f"{n}\n{ts(s, ',')} --> {ts(e, ',')}\n{t}\n\n")
with open("captions.vtt", "w") as f:
    f.write("WEBVTT\n\n")
    for s, e, t in out:
        f.write(f"{ts(s, '.')} --> {ts(e, '.')}\n{t}\n\n")
print(len(out), "cues")
for s, e, t in out:
    print(f"{s:6.2f}-{e:6.2f}  {len(t) / (e - s):4.1f} cps  {t}")
