import json

from ai.ollama_client import ask_ai


def generate_scenes(script: str):
    prompt = f"""
Convert the following script into scenes.

Rules:
- Return ONLY valid JSON.
- Each scene should have:
  - scene
  - narration
  - image_prompt

Script:

{script}
"""

    response = ask_ai(prompt)

    return json.loads(response)