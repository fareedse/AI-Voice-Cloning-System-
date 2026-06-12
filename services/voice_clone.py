from models.xtts_model import (
    get_xtts
)

def generate_voice(

    text,

    speaker_audio,

    language,

    output_path
):

    model = get_xtts()

    model.tts_to_file(

        text=text,

        speaker_wav=
        speaker_audio,

        language=
        language,

        file_path=
        output_path
    )