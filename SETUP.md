# FashionSketch AI — Setup Guide

## Important: what is included
This ZIP contains the complete Flask website and the Stable Diffusion generation integration.
The trained image model weights are **not** included: they are several gigabytes and are downloaded from Hugging Face the first time the model is loaded. This project uses a pretrained image-generation model and fashion-specific prompt engineering. It is not yet a custom-trained fashion LoRA model.

## 1. Install Python
Install Python 3.10 or 3.11 from https://www.python.org/downloads/
During installation, tick **Add Python to PATH**.

## 2. Open the project folder
Extract the ZIP. Open Command Prompt in the extracted `FashionSketch-AI` folder.

## 3. Create and activate a virtual environment (Windows)
```bat
py -3.10 -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
```

## 4. Install PyTorch
For a CPU-only computer:
```bat
pip install torch torchvision
```
For an NVIDIA GPU, use the official selector at https://pytorch.org/get-started/locally/ and copy its Windows/Pip command. Do not guess the CUDA version.

## 5. Install the project packages
```bat
pip install -r requirements.txt
```

## 6. Hugging Face model access
The default model is `stable-diffusion-v1-5/stable-diffusion-v1-5`.
Check its current model-page access and license at:
https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5

If the model page requires accepting terms or authentication:
1. Create/sign in to a Hugging Face account.
2. Visit the model page and follow its access instructions.
3. Create a read token at https://huggingface.co/settings/tokens.
4. In Command Prompt, set it for the current terminal:
```bat
set HF_TOKEN=your_read_token_here
```
Keep your token private. Do not paste it into source files or upload it to GitHub.

If the model ID changes or you want another compatible Diffusers model:
```bat
set HF_MODEL_ID=organization/model-name
```

## 7. Run the website
```bat
python app.py
```
Open http://127.0.0.1:5000 in your browser.

The first generation downloads model weights and may take time. CPU image generation can be very slow and may require substantial RAM. A GPU is recommended. If you get an out-of-memory error, use a smaller compatible model or a GPU runtime.

## Troubleshooting
- `ModuleNotFoundError`: activate `venv`, then run `pip install -r requirements.txt`.
- PyTorch installation problems: use the official PyTorch install selector.
- Model access error: check the model page, accept its terms if required, and set `HF_TOKEN`.
- Out of memory: close other applications; CPU generation may be slow; use a GPU runtime.
- Port already in use: close the earlier server window or change the port in `app.py`.

## Project limitations
- Generated fashion illustrations are concept images, not manufacturing-ready technical flats or sewing patterns.
- Human anatomy, garment construction, and text in generated images can be inaccurate.
- The app currently generates one image per request. Front/back views, saving a user gallery, and LoRA fine-tuning can be added as later project stages.
