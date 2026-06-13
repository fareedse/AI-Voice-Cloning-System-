import os

class ContentHandler:

    def resolve_content(self, text: str, audio_path: str):
        """
        Priority:
        1. content.wav
        2. provided text
        3. fallback error
        """

        if audio_path and os.path.exists(audio_path):
            return {"type": "audio", "value": audio_path}

        if text and text.strip() != "":
            return {"type": "text", "value": text}

        return {
            "type": "error",
            "value": "Please enter the content to speak"
        }