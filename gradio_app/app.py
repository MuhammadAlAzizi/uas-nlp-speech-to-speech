import gradio as gr
import requests

API_URL = "http://127.0.0.1:8000/voice-chat"


# ======================
# PROCESS FUNCTION
# ======================

def process(audio, mode, audio_id):

    try:

        # ======================
        # CHECK AUDIO
        # ======================

        if audio is None:

            return (
                "No Audio",
                "No Audio",
                "No Audio",
                "Please upload audio first",
                None
            )

        # ======================
        # SEND TO BACKEND
        # ======================

        with open(audio, "rb") as f:

            response = requests.post(

                API_URL,

                files={
                    "audio": f
                },

                data={
                    "mode": mode,
                    "audio_id": audio_id
                }
            )

        # ======================
        # RESPONSE JSON
        # ======================

        result = response.json()

        # ======================
        # HANDLE BACKEND ERROR
        # ======================

        if "error" in result:

            return (

                "Error",

                "Error",

                "Error",

                result["error"],

                None
            )

        # ======================
        # SUCCESS OUTPUT
        # ======================

        return (

            result.get("transcript", ""),

            result.get("normalized", ""),

            result.get("tagged", ""),

            result.get("response", ""),

            result.get("audio_path", None)
        )

    except Exception as e:

        return (

            "Error",

            "Error",

            "Error",

            str(e),

            None
        )


# ======================
# UI
# ======================

with gr.Blocks() as demo:

    gr.Markdown(
        "# UAS NLP Speech-to-Speech System"
    )

    # ======================
    # AUDIO INPUT
    # ======================

    audio_input = gr.Audio(

        type="filepath",

        label="Upload Audio"
    )

    # ======================
    # AUDIO TYPE
    # ======================

    audio_id = gr.Dropdown(

        choices=[

            "audio1",
            "audio2",
            "audio3",
            "audio4",
            "audio5",
            "audio6",
            "audio10",
            "audio13",
            "audio17",
            "audio20"
        ],

        value="audio1",

        label="Audio Type"
    )

    # ======================
    # MODE
    # ======================

    mode_input = gr.Dropdown(

        choices=[
            "preserve",
            "normalize"
        ],

        value="preserve",

        label="Mode"
    )

    # ======================
    # BUTTON
    # ======================

    process_btn = gr.Button(
        "Process Audio"
    )

    # ======================
    # OUTPUTS
    # ======================

    transcript_output = gr.Textbox(
        label="Transcript"
    )

    normalized_output = gr.Textbox(
        label="Normalized"
    )

    tagged_output = gr.Textbox(
        label="Language Tagging"
    )

    response_output = gr.Textbox(
        label="LLM Response"
    )

    audio_output = gr.Audio(

        type="filepath",

        label="Output Audio"
    )

    # ======================
    # BUTTON CLICK
    # ======================

    process_btn.click(

        fn=process,

        inputs=[
            audio_input,
            mode_input,
            audio_id
        ],

        outputs=[
            transcript_output,
            normalized_output,
            tagged_output,
            response_output,
            audio_output
        ]
    )


# ======================
# RUN APP
# ======================

demo.launch()