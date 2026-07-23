from pathlib import Path

from ollama import chat

from config.settings import OLLAMA_MODEL


PROMPTS_DIR = Path("prompts")
PROMPT_FILE = PROMPTS_DIR / "script_system_prompt.txt"


def load_system_prompt() -> str:
    """
    Load the system prompt from the prompts directory.
    """

    if not PROMPT_FILE.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {PROMPT_FILE}"
        )

    return PROMPT_FILE.read_text(
        encoding="utf-8"
    ).strip()


def build_user_prompt(prompt: str) -> str:
    """
    Build a structured prompt from a simple user request.
    """

    return f"""
Topic:
{prompt}

Generate a compelling narration suitable for a 60-second YouTube Shorts video.

Requirements:

- Make the opening sentence highly engaging.
- Keep the narration devotional and emotional.
- Explain the topic in simple language.
- Build curiosity throughout the narration.
- End with an inspiring conclusion.
""".strip()


def generate_script(prompt: str) -> str:
    """
    Generate a video script directly from a user prompt.
    """

    response = chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "system",
                "content": load_system_prompt(),
            },
            {
                "role": "user",
                "content": build_user_prompt(prompt),
            },
        ],
    )

    return response.message.content.strip()