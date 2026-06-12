import os

from services.speech_to_text import (
    transcribe_audio
)

def get_content(

    content_audio=None,

    content_text=None
):

    if (
        content_audio and
        os.path.exists(content_audio)
    ):

        print(
            "Using Audio Content"
        )

        return transcribe_audio(
            content_audio
        )

    if (
        content_text and
        content_text.strip()
    ):

        print(
            "Using Text Content"
        )

        return content_text

    raise ValueError(
        "Please enter content to speak."
    )