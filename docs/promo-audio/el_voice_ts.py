"""Generate ElevenLabs narration (voice: Brian) with character timestamps, one clip per line of voice.py."""
import ast, base64, json, os, subprocess, sys
VOICE = "nPczCjzI2devNBz1zQrb"
ONLY = {int(x) for x in sys.argv[1:]}  # optional: regenerate only these line numbers
src = open("voice.py").read()
i0 = src.index("LINES = [")
lines = ast.literal_eval(src[i0 + 8: src.index("]\n", i0) + 1])
for i, t in enumerate(lines):
    if ONLY and i not in ONLY: continue
    body = json.dumps({"text": t, "model_id": "eleven_multilingual_v2",
        "previous_text": lines[i - 1] if i else None, "next_text": lines[i + 1] if i + 1 < len(lines) else None,
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.15, "use_speaker_boost": True}})
    raw = subprocess.run(["curl", "-s", "-X", "POST",
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
        "-H", "xi-api-key: " + os.environ["ELEVENLABS_API_KEY"], "-H", "Content-Type: application/json", "-d", body],
        capture_output=True, text=True).stdout
    d = json.loads(raw)
    if "audio_base64" not in d: sys.exit(f"line {i}: {raw[:300]}")
    open(f"el_{i:02d}.mp3", "wb").write(base64.b64decode(d["audio_base64"]))
    json.dump({"text": t, "alignment": d["alignment"]}, open(f"el_{i:02d}.json", "w"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"el_{i:02d}.mp3", "-ar", "44100", "-ac", "1", f"vo_{i:02d}.wav"], check=True)
    print(i, "ok")
