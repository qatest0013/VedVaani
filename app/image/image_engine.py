import json
import shutil
import time
import uuid

import requests

from config.settings import (
    COMFYUI_URL,
    WORKFLOW_FILE,
    IMAGE_DIR,
    COMFYUI_OUTPUT_DIR,
    NODE_IDS,
)


def load_workflow():
    """Load the ComfyUI workflow JSON."""

    with open(WORKFLOW_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def set_prompt(workflow, prompt):
    """Inject the prompt and generate a random seed."""

    workflow[NODE_IDS["FLUX_TEXT_ENCODER"]]["inputs"]["clip_l"] = prompt
    workflow[NODE_IDS["FLUX_TEXT_ENCODER"]]["inputs"]["t5xxl"] = prompt

    workflow[NODE_IDS["KSAMPLER"]]["inputs"]["seed"] = (
        uuid.uuid4().int % (2**63)
    )

    return workflow


def submit_workflow(workflow):
    """Submit the workflow to ComfyUI."""

    response = requests.post(
        f"{COMFYUI_URL}/prompt",
        json={"prompt": workflow},
        timeout=30,
    )

    response.raise_for_status()

    return response.json()["prompt_id"]


def wait_for_completion(prompt_id, poll_interval=1):
    """Wait until ComfyUI finishes generating the image."""

    while True:

        response = requests.get(
            f"{COMFYUI_URL}/history/{prompt_id}",
            timeout=30,
        )

        response.raise_for_status()

        history = response.json()

        if prompt_id in history:
            return history[prompt_id]

        time.sleep(poll_interval)


def get_generated_image(history):
    """Extract the generated image filename."""

    outputs = history["outputs"]

    for node in outputs.values():
        if "images" in node:
            return node["images"][0]["filename"]

    raise RuntimeError("No generated image found.")


def copy_image(filename):
    """Copy the generated image into the VedVaani assets folder."""

    source = COMFYUI_OUTPUT_DIR / filename

    IMAGE_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    destination = IMAGE_DIR / filename

    shutil.copy2(source, destination)

    return destination


def generate_image(prompt):
    """
    Generate an image using ComfyUI.

    Returns:
        Path: Path to the copied image.
    """

    workflow = load_workflow()

    workflow = set_prompt(workflow, prompt)

    prompt_id = submit_workflow(workflow)

    history = wait_for_completion(prompt_id)

    filename = get_generated_image(history)

    return copy_image(filename)


if __name__ == "__main__":

    image = generate_image(
        "Lord Shiva meditating on Mount Kailash at sunrise, divine aura, ultra detailed, cinematic lighting"
    )

    print("\nGenerated Image:")
    print(image)