# FastWhisper on macOS (Apple Silicon)

Local speech-to-text transcription using `faster-whisper` with Metal acceleration, tuned for Burmese (Myanmar) audio.

---

## Features

- Faster-Whisper `large-v3` with Metal on M1/M2/M3
- Offline transcription; saves UTF-8 `.txt`
- Simple CLI: `python fastwhisper.py audio.m4a`

---

## Requirements

- macOS on Apple Silicon
- Python 3.11 (required for the pinned deps)
- Homebrew
- FFmpeg

---

## Install system packages

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python@3.11 ffmpeg pkg-config
python3.11 --version
ffmpeg -version
```

---

## Project setup

```bash
git clone https://github.com/your-username/fastwhisper.git
cd fastwhisper

# Create and activate venv (Python 3.11 is required)
python3.11 -m venv venv
source venv/bin/activate

# Install Python deps
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

# (Optional) faster downloads from HF Hub
pip install hf_transfer
export HF_HUB_ENABLE_HF_TRANSFER=1

# (Recommended) set a Hugging Face token for higher rate limits
# Create one at https://huggingface.co/settings/tokens (read role is enough)
export HF_TOKEN=YOUR_TOKEN

# Verify
python -c "from faster_whisper import WhisperModel; print('READY')"
```

---

## Usage

```bash
python fastwhisper.py path/to/audio.m4a
```

- Output is written next to the audio as `audio.txt`.
- First run downloads the model (~3GB); later runs are faster.

Supported formats (via FFmpeg): m4a, mp3, wav, mp4, aac (and most FFmpeg-supported inputs).

Model download notes

- First run downloads the model (~3GB for `large-v3`). Progress comes from the HF Hub output.
- To avoid the big download, set `MODEL_ID = "Systran/faster-whisper-small"` in fastwhisper.py.

---

## Optional: global command

```bash
chmod +x fastwhisper.py
ln -s "$(pwd)/fastwhisper.py" /usr/local/bin/fastwhisper
fastwhisper path/to/audio.m4a
```

---

## Troubleshooting

- `ModuleNotFoundError`: ensure `source venv/bin/activate` and Python 3.11.
- PyAV / build errors: install `pkg-config` and recreate the venv with Python 3.11.
- Slow/CPU-only: confirm running on Apple Silicon with Metal (`device="metal"`).
- Download stalls at low %: set `HF_TOKEN`, use `hf_transfer`, or clear the partial cache at `~/.cache/huggingface/hub/models--Systran--faster-whisper-large-v3` and rerun.

---

## Git ignore

Add a `.gitignore` if needed:

```
venv/
__pycache__/
*.pyc
.DS_Store
```

---

## License

MIT

# fast-whispher
