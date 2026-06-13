from TTS.api import TTS

class XTTSModel:

    def __init__(self):

        self.model = TTS(
            "tts_models/multilingual/multi-dataset/xtts_v2"
        )

    def generate(
        self,
        text,
        speaker_wav,
        language,
        output_path
    ):

        self.model.tts_to_file(
            text=text,
            speaker_wav=speaker_wav,
            language=language,
            file_path=output_path
        )

        return output_path