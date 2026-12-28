# AI Image Generation Using Stable Diffusion

## Project Overview
This project uses Stable Diffusion 1.5, a text-to-image generative AI model, to create images from natural language prompts.

It provides an interactive Gradio interface where users can enter prompts, adjust generation settings, and generate images.

## Features
- Text-to-image generation
- Stable Diffusion 1.5 model
- Interactive Gradio web interface
- Adjustable inference steps
- Adjustable guidance scale
- Negative prompts to reduce unwanted image artifacts

## Technologies Used
- Python
- PyTorch
- Hugging Face Diffusers
- Stable Diffusion 1.5
- Gradio
- Google Colab

## Project Structure
```text
Image-Generation-Internship-Task-02/
├── app.py
├── requirements.txt
├── notebooks/
│   └── Image_Generation_Internship_Task_02.ipynb
└── outputs/
    └── generated images
```

## How to Run
1. Clone this repository.
2. Install the required dependencies:
   `pip install -r requirements.txt`
3. Run the application:
   `python app.py`
4. Enter a text prompt and generate an image.

**Note:** Running locally requires suitable hardware, especially a GPU with sufficient memory. CPU generation may be very slow.

## Model
[Stable Diffusion 1.5](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5)

## Internship
**Organization:** Prodigy Infotech  
**Task:** Task 02 – Image Generation with Pre-trained Models

## Limitations
- Generated image quality depends on the input prompt and settings.
- Generation can be computationally expensive.
- The model may produce inaccurate details or visual artifacts.

## Author
Jenas Jose