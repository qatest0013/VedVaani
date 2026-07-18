from core.script_generator import generate_script
from utils.file_writer import save_script
from voice.voice_engine import generate_voice
from utils.audio_writer import save_audio


DEITY = "Shiva"
TOPIC = "introduction"


def main():
    # Generate script
    print("Generating script...")
    script = generate_script(DEITY, TOPIC)

    # Save script
    script_path = save_script(DEITY, script)

    # Generate voice
    print("Generating voice...")
    audio = generate_voice(script)

    # Save voice
    audio_path = save_audio(DEITY, audio)

    print("\n===================================")
    print("Ved Vaani completed successfully!")
    print("===================================")
    print(f"Script saved: {script_path}")
    print(f"Audio saved : {audio_path}")


if __name__ == "__main__":
    main()