# Transcription

Turns audio and video files into text with OpenAI Whisper, from a web page or a script.

## Features

- Upload a file in the browser and get the text back.
- `POST /api/transcribe` for use from other programs.
- `transcript.py` transcribes every media file in a `media/` folder.

## Files

| Path | What it holds |
|---|---|
| `app.py` | Flask app (Whisper `small` model) |
| `transcript.py` | Batch script (Whisper `medium` model) |
| `templates/` | Upload page |

## Run it

```bash
git clone https://github.com/Harshit-Kandoi/projects.git
cd "projects/ai-apps/transcription"
pip install -r requirements.txt
python app.py
```

Whisper also needs [ffmpeg](https://ffmpeg.org/) installed. The model downloads on first run.

---
[← All projects](../../README.md)
