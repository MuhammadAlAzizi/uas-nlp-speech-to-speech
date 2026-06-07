from gtts import gTTS
import os
import uuid

OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def synthesize_speech(text):

    filename = os.path.join(
        OUTPUT_DIR,
        f"{uuid.uuid4()}.mp3"
    )

    tts = gTTS(
        text=text,
        lang="id"
    )

    tts.save(filename)

    return filename