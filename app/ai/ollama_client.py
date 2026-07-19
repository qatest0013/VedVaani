from ollama import chat


def ask_ollama(prompt: str) -> str:
    response = chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


# Backward compatibility
ask_ai = ask_ollama