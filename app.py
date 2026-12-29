import torch
import gradio as gr
from diffusers import StableDiffusionPipeline

MODEL_ID = "stable-diffusion-v1-5/stable-diffusion-v1-5"

device = "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float16 if device == "cuda" else torch.float32

print("Loading Stable Diffusion model...")

pipe = StableDiffusionPipeline.from_pretrained(
    MODEL_ID,
    torch_dtype=dtype,
    use_safetensors=True
)

pipe = pipe.to(device)
pipe.enable_attention_slicing()

print("Model loaded successfully!")


def generate_image(prompt, steps, guidance):
    if not prompt.strip():
        raise gr.Error("Please enter a prompt!")

    result = pipe(
        prompt=prompt,
        negative_prompt="blurry, distorted, low quality, watermark, text",
        num_inference_steps=int(steps),
        guidance_scale=float(guidance),
        height=512,
        width=512
    )

    return result.images[0]


demo = gr.Interface(
    fn=generate_image,
    inputs=[
        gr.Textbox(
            label="Enter your prompt",
            placeholder="A futuristic city at sunset...",
            lines=3
        ),
        gr.Slider(10, 50, value=25, step=5, label="Inference Steps"),
        gr.Slider(1, 15, value=7.5, step=0.5, label="Guidance Scale")
    ],
    outputs=gr.Image(label="Generated Image"),
    title="AI Image Generator",
    description="Generate images using Stable Diffusion 1.5."
)

if __name__ == "__main__":
    demo.launch()