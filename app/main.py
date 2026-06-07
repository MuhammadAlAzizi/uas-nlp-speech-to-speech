from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse

from app.stt import transcribe_audio
from app.processing import normalize_text, language_tagging
from app.llm import generate_response
from app.tts import synthesize_speech
from app.logger import save_log

import shutil
import os

app = FastAPI()

TEMP_DIR = "temp"
OUTPUT_DIR = "outputs"

os.makedirs(TEMP_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


@app.get("/")
def root():

    return {
        "message": "UAS NLP Speech-to-Speech System Running"
    }


@app.post("/voice-chat")
async def voice_chat(
    audio: UploadFile = File(...),
    mode: str = Form("preserve"),
    audio_id: str = Form(...)
):

    try:

        # ======================
        # SAVE AUDIO
        # ======================

        temp_audio = os.path.join(
            TEMP_DIR,
            audio.filename
        )

        with open(temp_audio, "wb") as buffer:
            shutil.copyfileobj(audio.file, buffer)

        # ======================
        # STT
        # ======================

        transcript = transcribe_audio(audio_id)

        # ======================
        # NLP PROCESSING
        # ======================

        normalized = normalize_text(transcript)

        tagged = language_tagging(transcript)

        # ======================
        # LLM RESPONSE
        # ======================

        llm_response = generate_response(audio_id)

        # ======================
        # TTS
        # ======================

        output_audio = synthesize_speech(
            llm_response
        )

        # ======================
        # SAVE LOG
        # ======================

        save_log(
            transcript,
            normalized,
            tagged,
            llm_response
        )

        # ======================
        # RETURN JSON
        # ======================

        return JSONResponse({

            "transcript": transcript,

            "normalized": normalized,

            "tagged": tagged,

            "response": llm_response,

            "audio_path": output_audio
        })

    except Exception as e:

        return JSONResponse({

            "error": str(e)

        })