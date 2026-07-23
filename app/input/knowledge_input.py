from app.core.script_generator import generate_script
from app.models.generation_request import GenerationRequest


def get_script(request: GenerationRequest):
    """
    Generate a script using Knowledge Mode.
    """

    return generate_script(
        deity=request.deity,
        topic=request.topic
    )