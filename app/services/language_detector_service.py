from models.whisper_model import WhisperModel

class SpeechToText:

    def __init__(self):
        self.model = WhisperModel()

    def convert(self, audio_path: str):
        return self.model.transcribe(audio_path)