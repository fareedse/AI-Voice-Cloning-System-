from models.whisper_model import (
    get_whisper
)

def transcribe_audio(
    audio_path
):

    model = get_whisper()

    result = model.transcribe(
        audio_path
    )

    return result["text"]