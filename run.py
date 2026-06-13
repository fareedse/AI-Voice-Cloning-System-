from app.pipelines.text_to_voice import (
    TextToVoicePipeline
)

pipeline = TextToVoicePipeline()

result = pipeline.run(
    text="Artificial Intelligence is transforming the future.",
    reference_voice="reference.wav",
    language="en"
)

print(result)