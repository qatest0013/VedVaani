from ollama import chat


def generate_script(prompt: str) -> str:
    """
    Generate a video script directly from a user prompt.
    """

    system_prompt = """
You are an expert storyteller for short-form videos.

Generate a Hindi narration suitable for a
60-second YouTube Short.

Return ONLY the narration.

Do not use headings.
Do not use markdown.
Do not number anything.
"""

    response = chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    return response.message.content.strip()