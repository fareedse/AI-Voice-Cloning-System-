from pathlib import Path

from app.services.speech_to_text_service import (
    SpeechToTextService
)

from app.services.voice_clone_service import (
    VoiceCloneService
)

class VoiceToVoicePipeline:

    def __init__(self):

        self.stt = SpeechToTextService()

        self.voice_service = (
            VoiceCloneService()
        )

    def run(
        self,
        content_audio,
        reference_voice,
        language
    ):

        text = self.stt.convert(
            content_audio
        )

        output = (
            Path("outputs")
            / "generated_vtv.wav"
        )

        return self.voice_service.generate_voice(
            text=text,
            reference_voice=reference_voice,
            language=language,
            output_path=str(output)
        )