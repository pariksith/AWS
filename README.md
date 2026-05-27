# AI Story Generator

A simple Gradio web app that generates short creative stories using a Hugging Face Transformers text-generation pipeline with GPT-2.

## Features
- **Gradio UI** with a single textbox input and live output
- **Examples** to try instantly
- **Configurable generation** parameters in code (max length, temperature, top_p, repetition_penalty)

## Tech Stack
- **Python**
- **Transformers** (Hugging Face) with `gpt2`
- **PyTorch** backend
- **Gradio** for the UI

## Project Structure
```
PoemGenerator/
├─ run_app.py                 # Entry point to launch the app
└─ app/
   ├─ ui.py                   # Gradio interface creation (`create_ui()`)
   ├─ Story_Generator.py      # `generate_story()` using transformers pipeline
   └─ __init__.py
```

## Requirements
- Python 3.10+ recommended
- Packages listed in `requirements.txt`:
  - transformers
  - torch
  - gradio

Note: Installing `torch` on Windows may require the official PyTorch wheels (CPU or CUDA). See troubleshooting below.


Gradio will launch a local server (typically http://127.0.0.1:7860). If the browser does not open automatically, copy the URL from the terminal and open it manually.

## Usage
- Enter a prompt with characters, genre, setting, or a general theme (e.g., "A robot exploring Mars", "A village mystery").
- Click submit and read the generated story (5-10 sentences).
- Example inputs are available directly in the UI.

## Configuration
- The generation logic lives in `app/Story_Generator.py`:
  - Model: `gpt2` via `pipeline("text-generation", model="gpt2")`
  - Default `max_length=200` in `generate_story(theme, max_length=200)`
  - `temperature=0.85`, `top_p=0.9`, `repetition_penalty=1.1`, `num_return_sequences=1`
- You can adjust these parameters for longer/shorter or more/less creative output.

## First Run Notes
- The GPT-2 model will be downloaded on first use; this can take time.
- Subsequent runs will reuse cached weights.

## Troubleshooting (Windows / PyTorch)
- If `pip install torch` fails or is slow, install from the official PyTorch index:
  - CPU-only:
    ```bash
    pip install torch --index-url https://download.pytorch.org/whl/cpu
    ```
  - For CUDA, follow the selector at https://pytorch.org/get-started/locally/ and use the suggested command.
- If you see an out-of-memory or very slow generation, reduce `max_length` in `generate_story()`.

## Acknowledgements
- Hugging Face Transformers: https://huggingface.co/docs/transformers
- Gradio: https://www.gradio.app/