from app.core.script_generator import generate_script
from app.scene.scene_engine import generate_scenes
from app.image.image_engine import generate_image


def main():

    script = generate_script(
        deity="Shiva",
        topic="introduction"
    )

    print("\n===== SCRIPT =====\n")
    print(script)

    scenes = generate_scenes(script)

    print(f"\nGenerating {len(scenes)} images...\n")

    for scene in scenes:

        image = generate_image(scene["image_prompt"])

        print(f"✓ Scene {scene['scene']} -> {image}")


if __name__ == "__main__":
    main()