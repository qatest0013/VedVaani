from dataclasses import dataclass


@dataclass
class VideoRequest:
    """
    Represents a video generation request.
    """

    mode: str
    prompt: str = ""
    deity: str = ""
    topic: str = ""
    language: str = "Hindi"
    duration: int = 60