#!/usr/bin/env python
import sys
from pathlib import Path
from faster_whisper import WhisperModel

if len(sys.argv) < 2:
    print("Usage: fastwhisper audio.m4a")
    sys.exit(1)

audio = sys.argv[1]
audio_path = Path(audio)
output = audio_path.with_suffix(".txt")

model = WhisperModel("large-v3", device="metal", compute_type="float16")

segments, _ = model.transcribe(audio, language="my")

with open(output, "w", encoding="utf-8") as f:
    for s in segments:
        f.write(s.text.strip() + "\n")

print(f"Saved → {output}")
