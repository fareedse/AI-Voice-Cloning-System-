import os

def validate_audio(path: str):
    return os.path.exists(path) and path.endswith(".wav")