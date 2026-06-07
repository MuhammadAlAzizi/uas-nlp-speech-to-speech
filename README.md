# Multilingual Speech-to-Speech System

## Features
- Speech to Text (Whisper)
- Multilingual Processing
- Code Switching Preserve Mode
- Normalize Mode
- Gemini LLM Integration
- Coqui TTS
- FastAPI Backend
- Gradio Frontend
- WER/CER Evaluation
- Logging
- Dataset Support

## Install

```bash
pip install -r requirements.txt
```

## Run Backend

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Run Frontend

```bash
python gradio_app/app.py
```

## Folder Structure

- app/ : backend logic
- data/ : corpus and transcript
- evaluation/ : evaluation scripts
- logs/ : logs