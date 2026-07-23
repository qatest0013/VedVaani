from app.input.knowledge_input import get_script as knowledge_script
from app.input.prompt_input import get_script as prompt_script


def get_script(mode="knowledge"):
    """
    Return a script based on the selected input mode.
    """

    if mode == "knowledge":
        return knowledge_script()

    if mode == "prompt":
        return prompt_script()

    raise ValueError(
        f"Unknown input mode: {mode}"
    )