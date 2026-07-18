from kokoro import KPipeline

pipeline = KPipeline(
    lang_code="a",
    repo_id="hexgrad/Kokoro-82M"
)


def generate_voice(text: str):
    generator = pipeline(
        text,
        voice="af_heart"
    )

    for _, _, audio in generator:
        return audio.cpu().numpy()