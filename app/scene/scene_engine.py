import json
from pathlib import Path

from app.ai.ollama_client import ask_ollama

PROMPT_FILE = Path("prompts/scene_prompt.txt")


def generate_scenes(script: str):
    """Generate structured scenes from a narration script."""

    template = PROMPT_FILE.read_text(encoding="utf-8")

    prompt = f"{template}\n\nNarration:\n{script}"

    response = ask_ollama(prompt)

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        raise RuntimeError(
            f"Ollama returned invalid JSON:\n\n{response}"
        )


if __name__ == "__main__":

    script = """
Lord Shiva sat in deep meditation on Mount Kailash.
The gods watched in silence.
The holy river Ganga descended from heaven.
"""

    scenes = generate_scenes(script)

    print(json.dumps(scenes, indent=4))