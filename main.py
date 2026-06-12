from services.content_handler import (
    get_content
)

from services.voice_clone import (
    generate_voice
)

request = {

    "content_audio":
    "samples/content.wav",

    "content_text":
    None,

    "speaker_audio":
    "samples/speaker.wav",

    "language":
    "ur",

    "output_path":
    "outputs/generated.wav"
}

content = get_content(

    content_audio=
    request["content_audio"],

    content_text=
    request["content_text"]
)

generate_voice(

    text=content,

    speaker_audio=
    request["speaker_audio"],

    language=
    request["language"],

    output_path=
    request["output_path"]
)

print(
    "Voice Generated Successfully"
)