from app.core.script_generator import generate_script


def get_script():
    """
    Generate script using the existing Knowledge Mode.
    """

    deity = "Shiva"
    topic = "introduction"

    return generate_script(
        deity=deity,
        topic=topic
    )