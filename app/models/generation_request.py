from dataclasses import dataclass


@dataclass
class GenerationRequest:
    """
    Represents a content generation request.
    """

    mode: str

    prompt: str = ""

    deity: str = ""

    topic: str = ""

    language: str = "Hindi"

    duration: int = 60

    style: str = "Cinematic"

    platform: str = "YouTube Shorts"