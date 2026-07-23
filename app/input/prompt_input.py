from app.core.prompt_script_generator import generate_script
from app.models.generation_request import GenerationRequest


def get_script(request: GenerationRequest):
    """
    Generate a script using Prompt Mode.
    """

    return generate_script(
        prompt=request.prompt
    )