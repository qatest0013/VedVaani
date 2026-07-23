from moviepy import (
    ImageClip,
    AudioFileClip,
    CompositeVideoClip,
    ColorClip,
)
from PIL import Image

from config.settings import (
    VIDEO_WIDTH,
    VIDEO_HEIGHT,
    FPS,
)


def generate_video(image_path, audio_path, output_path):
    """
    Generate a YouTube Shorts video
    from one image and one narration.
    """

    # Load audio
    audio = AudioFileClip(audio_path)

    # Read image size
    with Image.open(image_path) as img:
        width, height = img.size

    # Calculate scale while preserving aspect ratio
    scale = min(
        VIDEO_WIDTH / width,
        VIDEO_HEIGHT / height,
    )

    new_width = int(width * scale)
    new_height = int(height * scale)

    # Create foreground image
    image = (
        ImageClip(image_path)
        .resized((new_width, new_height))
        .with_duration(audio.duration)
        .with_position("center")
    )

    # Create black background
    background = (
        ColorClip(
            size=(VIDEO_WIDTH, VIDEO_HEIGHT),
            color=(0, 0, 0),
        )
        .with_duration(audio.duration)
    )

    # Combine layers
    video = (
        CompositeVideoClip(
            [background, image],
            size=(VIDEO_WIDTH, VIDEO_HEIGHT),
        )
        .with_audio(audio)
    )

    # Export MP4
    video.write_videofile(
        output_path,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
    )

    # Cleanup
    audio.close()
    video.close()

    return output_path