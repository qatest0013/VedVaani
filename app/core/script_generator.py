from pathlib import Path

from ai.ollama_client import ask_ai
from utils.file_reader import read_file
from core.knowledge_manager import get_knowledge_file

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def generate_script(deity: str, topic: str) -> str:
    prompt = read_file(str(PROJECT_ROOT / "prompts" / "story.txt"))

    knowledge_file = get_knowledge_file(deity, topic)
    knowledge = read_file(knowledge_file)

    final_prompt = f"""
{prompt}

Knowledge:

{knowledge}
"""

    return ask_ai(final_prompt)