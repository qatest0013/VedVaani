from pathlib import Path

from moviepy import (
    AudioFileClip,
    CompositeAudioClip,
    VideoFileClip,
    afx,
    concatenate_videoclips,
)


def merge_videos(video_paths, output_path):
    """
    Merge multiple scene videos into one final video with background music.
    """

    clips = [VideoFileClip(path) for path in video_paths]

    final_video = concatenate_videoclips(
        clips,
        method="compose"
    )

    # ------------------------------------------------------------------
    # Background Music
    # ------------------------------------------------------------------

    music_dir = Path("assets/music")

    music_files = list(music_dir.glob("*.mp3"))

    if music_files:

        bgm = AudioFileClip(str(music_files[0]))

        # Loop music if it is shorter than the final video
        if bgm.duration < final_video.duration:
            bgm = bgm.with_effects([
                afx.AudioLoop(duration=final_video.duration)
            ])

        bgm = bgm.subclipped(0, final_video.duration)

        # Keep BGM quiet
        bgm = bgm.with_volume_scaled(0.12)

        # Mix narration + music
        if final_video.audio is not None:
            final_video = final_video.with_audio(
                CompositeAudioClip(
                    [
                        final_video.audio,
                        bgm,
                    ]
                )
            )
        else:
            final_video = final_video.with_audio(bgm)

    final_video.write_videofile(
        output_path,
        codec="libx264",
        audio_codec="aac",
        fps=24
    )

    for clip in clips:
        clip.close()

    final_video.close()

    return output_path