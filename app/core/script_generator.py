from pathlib import Path

from app.ai.ollama_client import ask_ollama
from app.utils.file_reader import read_file
from app.core.knowledge_manager import get_knowledge_file

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def generate_script(deity: str, topic: str) -> str:
    """Generate a narration script using Ollama."""

    prompt = read_file(str(PROJECT_ROOT / "prompts" / "story.txt"))

    knowledge_file = get_knowledge_file(deity, topic)
    knowledge = read_file(knowledge_file)

    final_prompt = f"""
{prompt}

Knowledge:

{knowledge}
"""

    return ask_ollama(final_prompt)


if __name__ == "__main__":

    script = generate_script("Shiva", "introduction")

    print(script)