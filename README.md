# Custom Story Generator

Custom Story Generator is a cinematic local AI writing app built with Gradio, Hugging Face Transformers, and PyTorch. It turns a short prompt into one of three output styles:

- Story
- Poem
- Rizz

The app runs locally, does not require an API key, and lets you swap models through environment variables.

## Screenshots

### Home
![Home screen](SCREENSHOTS/HOME.png)

### Compose
![Compose screen](SCREENSHOTS/COMPOSE.png)

### Read
![Read screen](SCREENSHOTS/READ.png)

### How It Works
![How it works section](SCREENSHOTS/HOW%20IT%20WORKS.png)

## Features

- Cinematic landing page with a custom editorial-style Gradio interface
- Three generation modes: Story, Poem, and Rizz
- Adjustable output length from the UI
- Local text generation with Hugging Face Transformers and PyTorch
- Lazy model loading on first request
- Output cleanup to remove common model artifacts such as `Answer:` and assistant role prefixes
- Simple code structure for UI and generation customization

## Tech Stack

- Python
- Gradio
- Hugging Face Transformers
- PyTorch

## Project Structure

```text
StoryGenerator-main/
|-- app/
|   |-- Story_Generator.py   # Model loading, prompting, generation, cleanup
|   |-- ui.py                # Gradio layout and custom CSS
|   |-- hero_bg.png          # Hero background image
|   `-- __init__.py
|-- SCREENSHOTS/
|   |-- HOME.png
|   |-- COMPOSE.png
|   |-- READ.png
|   `-- HOW IT WORKS.png
|-- requirements.txt
|-- run_app.py               # Entry point
`-- README.md
```

## How It Works

1. `run_app.py` calls `create_ui()` from `app/ui.py`.
2. The Gradio interface renders the hero section, compose controls, and read output area.
3. When the user clicks `Create`, Gradio calls `generate_content()` in `app/Story_Generator.py`.
4. The app loads the configured Hugging Face model if it is not already in memory.
5. A mode-specific prompt is built for Story, Poem, or Rizz.
6. The model generates text locally and the result is cleaned before display.

## Default Generation Setup

The current default model configuration is:

- `TEXT_MODEL_NAME=Qwen/Qwen2.5-1.5B-Instruct`
- `TEXT_MODEL_KIND=causal`

Mode behavior is defined in `MODE_CONFIG` inside `app/Story_Generator.py`:

- `Story`
  - Fallback length: 260
  - Temperature: 0.82
  - Top-p: 0.90
- `Poem`
  - Fallback length: 180
  - Temperature: 0.88
  - Top-p: 0.92
- `Rizz`
  - Fallback length: 45
  - Temperature: 0.92
  - Top-p: 0.90
  - Output is capped to short one-liners

## Requirements

- Python 3.10 or newer
- `pip`
- Enough RAM or VRAM for the selected model
- Internet access on first run to download model weights from Hugging Face

Dependencies are listed in `requirements.txt`:

- `transformers`
- `torch`
- `gradio`

## Installation

### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run_app.py
```

### macOS / Linux

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run_app.py
```

After launch, Gradio will print a local URL in the terminal. In most cases it will be:

```text
http://127.0.0.1:7860
```

## Usage

1. Open the local Gradio URL in your browser.
2. Choose a mode: `Story`, `Poem`, or `Rizz`.
3. Enter a prompt in the input field.
4. Adjust the length slider.
5. Click `Create`.
6. Read the generated result in the output panel.

## Example Prompts

- `A wanderer discovers a forgotten library beneath the city.`
- `Write a poem about rain falling on an empty train platform at midnight.`
- `Give me a confident but respectful pickup line for someone who loves books.`
- `A queen hides among commoners while a war brews outside the capital.`

## Configuration

You can change the loaded model without editing the source code.

### Windows PowerShell

```powershell
$env:TEXT_MODEL_NAME="Qwen/Qwen2.5-1.5B-Instruct"
$env:TEXT_MODEL_KIND="causal"
python run_app.py
```

### macOS / Linux

```bash
export TEXT_MODEL_NAME="Qwen/Qwen2.5-1.5B-Instruct"
export TEXT_MODEL_KIND="causal"
python run_app.py
```

### Supported model kinds

- `causal` for decoder-only models such as Qwen and GPT-style checkpoints
- `seq2seq` for encoder-decoder models such as FLAN-T5

If you switch to an encoder-decoder model, set:

```text
TEXT_MODEL_KIND=seq2seq
```

## Where to Customize

### UI and styling

Edit `app/ui.py` to change:

- Layout
- Hero section content
- Colors and typography
- Form styling
- Output presentation

### Generation behavior

Edit `app/Story_Generator.py` to change:

- Default model name
- Mode-specific prompt templates
- Temperature
- Top-p sampling
- Token limits
- Output cleaning rules

## Troubleshooting

### The first generation is slow

This is expected. The model is downloaded and initialized on first use.

### Generation is too slow on CPU

Try a smaller model by setting `TEXT_MODEL_NAME` to a lighter checkpoint.

### Output is repetitive or low quality

- Shorten the requested length
- Use a clearer prompt
- Adjust temperature in `MODE_CONFIG`
- Try a different model

### The browser does not open automatically

Copy the Gradio URL from the terminal and open it manually.

### PyTorch installation issues on Windows

If standard installation fails, install CPU wheels from the official PyTorch index:

```powershell
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

## Limitations

- First-run model downloads can be large
- Larger models may be slow on systems without GPU acceleration
- Generation quality depends on the selected checkpoint
- The app does not currently save prompt history or export results

## Acknowledgements

- [Gradio](https://www.gradio.app/)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [PyTorch](https://pytorch.org/)

## License

This repository does not currently include a license file. Add one before public redistribution if needed.
