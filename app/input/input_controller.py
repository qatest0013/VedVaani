from app.input.knowledge_input import get_script as knowledge_script
from app.input.prompt_input import get_script as prompt_script
from app.models.generation_request import GenerationRequest


def get_script(request: GenerationRequest):
    """
    Return a script based on the selected input mode.
    """

    if request.mode == "knowledge":
        return knowledge_script(request)

    if request.mode == "prompt":
        return prompt_script(request)

    raise ValueError(
        f"Unknown input mode: {request.mode}"
    )