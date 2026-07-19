from pathlib import Path

from config.settings import (
    DEVELOPMENT_MODE,
    MAX_SCENES,
)

from app.core.script_generator import generate_script
from app.scene.scene_engine import generate_scenes
from app.image.image_engine import generate_image
from app.engines.chatterbox_engine import generate_voice
from app.engines.video_engine import generate_video
from app.engines.final_video_engine import merge_videos


def main():

    deity = "Shiva"
    topic = "introduction"

    print("\n========== SCRIPT GENERATION ==========\n")

    script = generate_script(
        deity=deity,
        topic=topic
    )

    print(script)

    print("\n========== SCENE GENERATION ==========\n")

    scenes = generate_scenes(script)
    total_scenes = len(scenes)

    if DEVELOPMENT_MODE:
        scenes = scenes[:MAX_SCENES]
        print(
            f"Development Mode: Processing {len(scenes)} of {total_scenes} scenes.\n"
        )
    else:
        print(f"Processing all {total_scenes} scenes.\n")

    print("\n========== IMAGE + AUDIO + VIDEO GENERATION ==========\n")

    video_dir = Path("assets/videos")
    video_dir.mkdir(parents=True, exist_ok=True)

    scene_videos = []

    for scene in scenes:

        print(f"Processing Scene {scene['scene']}...")

        # Generate Image
        image = generate_image(
            scene["image_prompt"]
        )

        # Generate Audio
        audio = generate_voice(
            text=scene["narration"],
            filename=f"scene_{scene['scene']:03d}"
        )

        # Generate Video
        output_video = video_dir / f"scene_{scene['scene']:03d}.mp4"

        video = generate_video(
            image_path=image,
            audio_path=audio,
            output_path=str(output_video)
        )

        scene_videos.append(str(output_video))

        print(f"✓ Image : {image}")
        print(f"✓ Audio : {audio}")
        print(f"✓ Video : {video}")
        print()

    print("\n========== MERGING VIDEOS ==========\n")

    final_video = video_dir / "vedvaani_final.mp4"

    merge_videos(
        scene_videos,
        str(final_video)
    )

    print(f"✓ Final Video : {final_video}")


if __name__ == "__main__":
    main()