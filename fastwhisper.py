#!/usr/bin/env python
"""Simple CLI for faster-whisper with basic progress/error reporting."""

import sys
from pathlib import Path
import unicodedata

from faster_whisper import WhisperModel
from huggingface_hub import snapshot_download


# MODEL_ID = "Systran/faster-whisper-large-v3"
MODEL_ID = "Systran/faster-whisper-small"
PREFERRED_DEVICE = (
    "auto"  # ctranslate2 chooses best (CPU on Apple Silicon); falls back to CPU below
)
PRIMARY_COMPUTE = (
    "int8_float16"  # good balance for Apple Silicon; falls back to int8 if needed
)


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python fastwhisper.py <audio-file>")
        return 1

    audio_path = Path(sys.argv[1])
    if not audio_path.exists():
        print(f"[error] File not found: {audio_path}")
        return 1

    output = audio_path.with_suffix(".txt")

    try:
        print(
            "[1/4] Checking/Downloading model (first run only)...",
            flush=True,
        )
        model_path = snapshot_download(
            repo_id=MODEL_ID,
            local_files_only=False,
            resume_download=True,
        )

        print(
            f"[2/4] Loading model ({PREFERRED_DEVICE}, {PRIMARY_COMPUTE})...",
            flush=True,
        )
        try:
            model = WhisperModel(
                model_path,
                device=PREFERRED_DEVICE,
                compute_type=PRIMARY_COMPUTE,
            )
        except Exception as device_exc:  # noqa: BLE001
            print(
                f"[warn] Device '{PREFERRED_DEVICE}' with {PRIMARY_COMPUTE} failed: {device_exc}",
                flush=True,
            )
            print("[warn] Falling back to CPU int8...", flush=True)
            model = WhisperModel(model_path, device="cpu", compute_type="int8")

        print("[3/4] Transcribing (forcing Burmese)...", flush=True)
        segments, info = model.transcribe(
            str(audio_path),
            language="my",  # force Burmese to avoid mis-detection/romanization
            task="transcribe",
        )

        print("[4/4] Writing transcript...", flush=True)
        with open(output, "w", encoding="utf-8") as f:
            for idx, segment in enumerate(segments, start=1):
                normalized = unicodedata.normalize("NFC", segment.text.strip())
                f.write(normalized + "\n")
                if idx % 5 == 0:
                    print(f"  processed {idx} segments...", flush=True)

        print(f"[ok] Saved transcript to {output}")
        return 0

    except Exception as exc:  # noqa: BLE001
        print(f"[error] Failed: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
