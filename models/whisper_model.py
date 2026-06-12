import whisper

_whisper = None

def get_whisper():

    global _whisper

    if _whisper is None:

        print(
            "Loading Whisper..."
        )

        _whisper = whisper.load_model(
            "base"
        )

    return _whisper