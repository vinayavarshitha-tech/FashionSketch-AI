# FashionSketch AI

A fashion-focused image-generation website built with Flask, HTML, CSS, JavaScript and Hugging Face Diffusers.

## Features
- Text-based fashion design briefs
- Garment, illustration style, fabric, sleeve, neckline, color and pattern controls
- Fashion-oriented prompt construction
- Stable Diffusion image generation
- Generated image preview and download

## Run
See [SETUP.md](SETUP.md) for the complete beginner-friendly Windows installation guide.

## Architecture
Browser → Flask `/generate` endpoint → fashion prompt builder → Stable Diffusion pipeline → generated PNG → browser preview.

## ML clarification
The ZIP includes integration with a pretrained Stable Diffusion model. It does not include model weights or a custom-trained LoRA checkpoint. The model weights download separately when first used. A fashion LoRA fine-tuning stage can be developed using a properly licensed fashion-illustration dataset.

## Responsible use
Use images and datasets only when their licenses permit your intended research and project use. Generated images are creative concepts and should be checked by a human designer.
