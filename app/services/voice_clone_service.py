from app.models.model_manager import xtts_model

class VoiceCloneService:

    def generate_voice(
        self,
        text,
        reference_voice,
        language,
        output_path
    ):

        return xtts_model.generate(
            text=text,
            speaker_wav=reference_voice,
            language=language,
            output_path=output_path
        )