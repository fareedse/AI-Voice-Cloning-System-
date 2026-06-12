from TTS.api import TTS

_xtts = None

def get_xtts():

    global _xtts

    if _xtts is None:

        print(
            "Loading XTTS..."
        )

        _xtts = TTS(
            model_name=
            "tts_models/multilingual/multi-dataset/xtts_v2"
        )

    return _xtts