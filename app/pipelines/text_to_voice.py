from pathlib import Path

from app.services.voice_clone_service import (
    VoiceCloneService
)

class TextToVoicePipeline:

    def __init__(self):

        self.voice_service = (
            VoiceCloneService()
        )

    def run(
        self,
        text,
        reference_voice,
        language
    ):

        output = (
            Path("outputs")
            / "generated_ttv.wav"
        )

        return self.voice_service.generate_voice(
            text=text,
            reference_voice=reference_voice,
            language=language,
            output_path=str(output)
        )