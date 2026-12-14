"""Generate ~30s ambient bed with MusicGen (small)."""
import sys, torch, scipy.io.wavfile
from transformers import AutoProcessor, MusicgenForConditionalGeneration

prompt = sys.argv[1] if len(sys.argv) > 1 else (
    "calm modern ambient electronic background for a tech product video, soft warm synth pads, "
    "gentle pulsing arpeggio, subtle light beat, no vocals, clean, uplifting, 100 bpm")
proc = AutoProcessor.from_pretrained("facebook/musicgen-small")
model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
inputs = proc(text=[prompt], padding=True, return_tensors="pt")
torch.manual_seed(7)
audio = model.generate(**inputs, do_sample=True, guidance_scale=3.0, max_new_tokens=1500)  # ~30s
rate = model.config.audio_encoder.sampling_rate
scipy.io.wavfile.write(sys.argv[2] if len(sys.argv) > 2 else "music.wav", rate, audio[0, 0].numpy())
print("done", rate, audio.shape)
