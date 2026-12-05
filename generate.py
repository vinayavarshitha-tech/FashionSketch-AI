
"""Fashion-specific prompt builder and local Stable Diffusion generation."""

import os
import uuid
from pathlib import Path

_PIPE = None
_PIPE_KEY = None


class ModelUnavailableError(RuntimeError):
    pass


def build_prompt(description, options):
    options = options or {}

    category = options.get("category", "dress")
    fabric = options.get("fabric", "silk")
    sleeves = options.get("sleeves", "puff sleeves")
    neckline = options.get("neckline", "sweetheart neckline")
    color = options.get("color", "pastel pink")
    pattern = options.get("pattern", "floral")

    description = (description or "").strip()[:140]

    return (
        "Professional hand-drawn fashion designer pencil illustration, "
        "full-length faceless fashion croquis wearing a "
        f"{color} {pattern} {category}, {fabric} fabric, {sleeves}, "
        f"{neckline}. Featureless blank face, no eyes, no nose, no mouth. "
        "Beautiful detailed clothing as the main focus, elegant pose, "
        "refined graphite pencil outlines, subtle colored-pencil shading, "
        "intricate garment construction, detailed fabric folds, "
        "clean white sketchbook paper, professional fashion portfolio. "
        f"Design details: {description}"
    )


def generate_fashion_sketch(description, options, output_dir):
    global _PIPE, _PIPE_KEY

    # try:
    #     import torch
    #     from diffusers import StableDiffusionPipeline, EulerDiscreteScheduler
    # except ImportError as exc:
    #     raise ModelUnavailableError(
    #         "Required PyTorch or Diffusers packages are missing."
    #     ) from exc

    import torch
    from diffusers import StableDiffusionPipeline, EulerDiscreteScheduler

    model_id = os.getenv(
        "HF_MODEL_ID",
        "stable-diffusion-v1-5/stable-diffusion-v1-5"
    )

    token = os.getenv("HF_TOKEN") or None
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32

    try:
        if _PIPE is None or _PIPE_KEY != (model_id, device):

            pipe = StableDiffusionPipeline.from_pretrained(
                model_id,
                torch_dtype=dtype,
                token=token,
                low_cpu_mem_usage=False,
                device_map=None
            )

            pipe.scheduler = EulerDiscreteScheduler.from_config(
                pipe.scheduler.config
            )

            pipe = pipe.to(device)
            pipe.enable_attention_slicing()

            _PIPE = pipe
            _PIPE_KEY = (model_id, device)

    except Exception as exc:
        _PIPE = None
        _PIPE_KEY = None

        raise ModelUnavailableError(
            f"Could not load model '{model_id}'. Details: {exc}"
        ) from exc

    prompt = build_prompt(description, options)

    negative_prompt = (
        "visible facial features, eyes, nose, mouth, photograph, "
        "photorealistic, 3d render, watercolor, distorted anatomy, "
        "extra limbs, extra fingers, bad hands, messy scribbles, "
        "blurry, low quality, text, watermark"
    )

    try:
        with torch.inference_mode():
            result = _PIPE(
                prompt=prompt,
                negative_prompt=negative_prompt,
                num_inference_steps=12,
                guidance_scale=6.5,
                height=512,
                width=384
            )

        image = result.images[0]

    except Exception as exc:
        raise ModelUnavailableError(
            f"Image generation failed on {device}. Details: {exc}"
        ) from exc

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    filename = f"fashion_sketch_{uuid.uuid4().hex[:10]}.png"
    image.save(output_path / filename)

    return {
        "image_url": f"/generated/{filename}",
        "prompt": prompt,
        "model": model_id,
        "device": device,
        "message": "Your fashion sketch has been generated."
    }
