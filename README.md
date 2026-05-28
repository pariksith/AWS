# Custom Story Generator

Custom Story Generator is a cinematic local AI writing app built with Gradio, Hugging Face Transformers, and PyTorch.

It turns a short prompt into one of three creative output styles.

- Story
- Poem
- Rizz

The app runs locally, does not require an API key, and can swap Hugging Face text models through environment variables.

## GitHub Definition

Repository name:

```text
Custom-Story-Generator
```

Short GitHub description:

```text
A cinematic local AI writing app that generates stories, poems, and playful rizz lines with Gradio, Hugging Face Transformers, and PyTorch.
```

Long GitHub about text:

```text
Custom Story Generator is a browser-based local writing assistant for creative text generation. It provides a cinematic Gradio interface, supports Story, Poem, and Rizz modes, uses Hugging Face Transformers for model inference, and runs without an external API key.
```

Suggested repository website:

```text
Add a GitHub Pages, Hugging Face Space, or demo URL after deployment.
```

Suggested GitHub topics:

```text
ai-writing
story-generator
poem-generator
rizz-generator
text-generation
generative-ai
local-ai
offline-ai
llm
nlp
prompt-engineering
python
gradio
huggingface
transformers
pytorch
qwen
creative-writing
machine-learning
open-source
```

## Table of Contents

- [GitHub Definition](#github-definition)
- [Overview](#overview)
- [Screenshots](#screenshots)
- [Highlights](#highlights)
- [Feature Summary](#feature-summary)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [How The App Works](#how-the-app-works)
- [Default Model Setup](#default-model-setup)
- [Requirements](#requirements)
- [Installation](#installation)
- [Run The App](#run-the-app)
- [Usage](#usage)
- [Generation Modes](#generation-modes)
- [Configuration](#configuration)
- [Model Switching](#model-switching)
- [Prompting Guide](#prompting-guide)
- [Customization Guide](#customization-guide)
- [Troubleshooting](#troubleshooting)
- [Performance Notes](#performance-notes)
- [Quality Notes](#quality-notes)
- [Security And Privacy](#security-and-privacy)
- [Deployment Ideas](#deployment-ideas)
- [Development Notes](#development-notes)
- [Repository Hygiene](#repository-hygiene)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [FAQ](#faq)
- [Acknowledgements](#acknowledgements)
- [License](#license)
- [Appendix A: Command Reference](#appendix-a-command-reference)
- [Appendix B: Environment Reference](#appendix-b-environment-reference)
- [Appendix C: File Reference](#appendix-c-file-reference)
- [Appendix D: Mode Reference](#appendix-d-mode-reference)
- [Appendix E: Prompt Library](#appendix-e-prompt-library)
- [Appendix F: Troubleshooting Checklist](#appendix-f-troubleshooting-checklist)
- [Appendix G: GitHub Setup Checklist](#appendix-g-github-setup-checklist)
- [Appendix H: Release Checklist](#appendix-h-release-checklist)
- [Appendix I: Future Enhancement Ideas](#appendix-i-future-enhancement-ideas)
- [Appendix J: Maintainer Notes](#appendix-j-maintainer-notes)

## Overview

Custom Story Generator is designed for quick creative drafting.

The interface opens in a browser through Gradio.

The model runs through Hugging Face Transformers.

The inference backend uses PyTorch.

The app currently supports three modes.

Story mode creates short fiction from a user idea.

Poem mode creates structured poetic text from a theme or image.

Rizz mode creates a short playful pickup line.

The default model is `Qwen/Qwen2.5-1.5B-Instruct`.

The default model kind is `causal`.

The model is loaded lazily.

Lazy loading means the app starts before the model is fully loaded.

The first generation can take longer because the model must initialize.

The first run can also download model files from Hugging Face.

After the model is loaded, later generations are usually faster.

The app is meant to be easy to customize.

The UI lives in `app/ui.py`.

The generation logic lives in `app/Story_Generator.py`.

The launch file is `run_app.py`.

Dependencies are listed in `requirements.txt`.

Screenshots are stored in `SCREENSHOTS/`.

The hero background image is stored in `app/hero_bg.png`.

The project is suitable for local demos.

The project is suitable for portfolio screenshots.

The project is suitable for experimenting with small language models.

The project is not currently a hosted production service.

The project does not currently include user accounts.

The project does not currently include saved history.

The project does not currently include database storage.

The project does not currently include a public API.

The project does not currently include a license file.

Add a license before public redistribution.

## Screenshots

### Home

![Home screen](SCREENSHOTS/HOME.png)

### Compose

![Compose screen](SCREENSHOTS/COMPOSE.png)

### Read

![Read screen](SCREENSHOTS/READ.png)

### How It Works

![How it works section](SCREENSHOTS/HOW%20IT%20WORKS.png)

## Highlights

- Runs locally in a browser.
- Uses Gradio for the interface.
- Uses Transformers for model loading and generation.
- Uses PyTorch for inference.
- Supports Story, Poem, and Rizz modes.
- Offers a length slider in the UI.
- Loads the model only when needed.
- Cleans common assistant artifacts from generated text.
- Supports causal language models.
- Supports seq2seq language models.
- Can be customized through environment variables.
- Keeps the codebase small and readable.
- Separates interface code from generation code.
- Includes screenshot assets for GitHub presentation.
- Requires no paid API key.
- Works well as a local creative writing demo.
- Works well as a beginner-friendly AI project.
- Works well as a base for model experimentation.
- Uses a cinematic dark interface.
- Uses a hero background image.

## Feature Summary

The project provides a complete local flow from prompt input to generated output.

The user chooses a mode.

The user writes a prompt.

The user adjusts output length.

The user clicks `Create`.

The Gradio app sends values to the generation function.

The generation function validates the prompt.

The generation function chooses mode settings.

The generation function loads the tokenizer and model if needed.

The generation function builds a mode-specific prompt.

The model generates new tokens.

The app decodes the generated tokens.

The app removes common model artifacts.

The app formats the final output.

The app displays the result in the output box.

Story mode uses a fiction-writer system instruction.

Poem mode uses a poet system instruction.

Rizz mode uses a respectful pickup-line system instruction.

Story mode uses moderate temperature.

Poem mode uses slightly higher temperature.

Rizz mode uses the highest temperature among the default modes.

Rizz mode caps output tokens to keep lines short.

The UI hides the default Gradio footer.

The UI includes custom CSS.

The UI includes responsive layout rules.

The UI includes a cinematic hero section.

The UI includes a compose section.

The UI includes a read section.

The UI includes a how-it-works footer.

The UI imports external web fonts through CSS.

The app can run without external API calls after model files are cached.

## Tech Stack

- Python
- Gradio
- Hugging Face Transformers
- PyTorch
- HTML through Gradio components
- CSS through a module-level string

The app does not use JavaScript directly.

The app does not use React directly.

The app does not use a backend database.

The app does not use OpenAI, Anthropic, Gemini, or other hosted model APIs.

The app is intentionally simple.

## Project Structure

```text
StoryGenerator-main/
|-- app/
|   |-- Story_Generator.py
|   |-- ui.py
|   |-- hero_bg.png
|   `-- __init__.py
|-- SCREENSHOTS/
|   |-- HOME.png
|   |-- COMPOSE.png
|   |-- READ.png
|   `-- HOW IT WORKS.png
|-- requirements.txt
|-- run_app.py
`-- README.md
```

`app/Story_Generator.py` contains model loading.

`app/Story_Generator.py` contains prompt building.

`app/Story_Generator.py` contains generation settings.

`app/Story_Generator.py` contains output cleanup.

`app/ui.py` contains the Gradio layout.

`app/ui.py` contains the custom CSS.

`app/ui.py` embeds the hero image as a base64 data URI.

`app/hero_bg.png` is used by the hero section.

`SCREENSHOTS/HOME.png` shows the top screen.

`SCREENSHOTS/COMPOSE.png` shows the prompt section.

`SCREENSHOTS/READ.png` shows the output section.

`SCREENSHOTS/HOW IT WORKS.png` shows the footer explanation.

`requirements.txt` contains Python dependencies.

`run_app.py` launches the Gradio app.

`README.md` documents the project.

## How The App Works

The app starts from `run_app.py`.

`run_app.py` imports `create_ui` from `app.ui`.

`create_ui` builds a Gradio Blocks app.

`create_ui` returns the Gradio app object and the CSS string.

`run_app.py` calls `ui.launch`.

The app launches with `ssr_mode=False`.

The app opens a local Gradio server.

The terminal prints a local URL.

The browser loads the Gradio page.

The page displays the hero section first.

The compose section contains a mode selector.

The compose section contains a prompt field.

The compose section contains a length slider.

The compose section contains a create button.

The read section contains the generated output field.

When the user clicks `Create`, Gradio calls `generate_content`.

`generate_content` receives `mode`.

`generate_content` receives `prompt`.

`generate_content` receives `length`.

`generate_content` checks that the mode is valid.

`generate_content` trims the prompt.

`generate_content` returns a friendly message if the prompt is empty.

`generate_content` asks `_requested_tokens` for the token count.

`_requested_tokens` uses the fallback length if the slider value is zero.

`_requested_tokens` caps Rizz mode at 70 tokens.

`_requested_tokens` caps other modes at 1000 tokens.

`generate_content` calls `_generate_text`.

`_generate_text` calls `_load_model`.

`_load_model` loads the tokenizer.

`_load_model` loads the configured model.

`_load_model` supports causal models.

`_load_model` supports seq2seq models.

`_load_model` sets the pad token when possible.

`_load_model` switches the model to evaluation mode.

`_generate_text` builds a full prompt.

`_generate_text` tokenizes the full prompt.

`_generate_text` runs generation with `torch.no_grad`.

`_generate_text` uses sampling.

`_generate_text` applies temperature.

`_generate_text` applies top-p.

`_generate_text` applies repetition penalty.

`_generate_text` applies no-repeat n-gram control.

`_generate_text` decodes generated tokens.

For causal models, prompt tokens are removed from the decoded output.

`generate_content` cleans the generated text.

`generate_content` returns the final text to Gradio.

Gradio displays the result in the output box.

## Default Model Setup

The default model name is:

```text
Qwen/Qwen2.5-1.5B-Instruct
```

The default model kind is:

```text
causal
```

The default model name is configured by `TEXT_MODEL_NAME`.

The default model kind is configured by `TEXT_MODEL_KIND`.

If no environment variables are set, the defaults are used.

The default model is a decoder-only instruction model.

Decoder-only models should use `TEXT_MODEL_KIND=causal`.

Encoder-decoder models should use `TEXT_MODEL_KIND=seq2seq`.

Examples of causal models include Qwen, GPT-style, Mistral-style, and Llama-style checkpoints.

Examples of seq2seq models include FLAN-T5 and T5-style checkpoints.

Use models that fit your hardware.

Larger models need more RAM.

Larger models need more VRAM if running on GPU.

Small models are faster.

Small models may produce simpler output.

Instruction-tuned models usually follow the modes better.

Base models may ignore instructions more often.

## Requirements

- Python 3.10 or newer
- `pip`
- Internet access for the first model download
- Enough disk space for model files
- Enough RAM for the selected model

The dependency file includes:

```text
transformers
torch
gradio
```

The first model download can be large.

The model cache is handled by Hugging Face tooling.

The app can run on CPU.

CPU generation can be slow.

GPU generation is faster when configured correctly.

Windows, macOS, and Linux can run the app if dependencies install correctly.

## Installation

### Windows PowerShell

Create a virtual environment:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the app:

```powershell
python run_app.py
```

### macOS And Linux

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
python run_app.py
```

## Run The App

Start the app with:

```bash
python run_app.py
```

After launch, Gradio prints a local URL.

The default URL is usually:

```text
http://127.0.0.1:7860
```

Open the printed URL in your browser.

Keep the terminal running while using the app.

Stop the app with `Ctrl+C`.

If port `7860` is already busy, Gradio may select another port.

Use the exact URL printed in the terminal.

## Usage

Open the local Gradio URL.

Scroll to the compose section.

Choose `Story`, `Poem`, or `Rizz`.

Type a prompt.

Adjust the length slider.

Click `Create`.

Wait for generation.

Read the generated output.

Revise the prompt if the result is not specific enough.

Use shorter prompts for broad creative direction.

Use longer prompts for detailed scene control.

Use concrete nouns for better imagery.

Use emotional stakes for stronger stories.

Use sensory details for richer poems.

Use a clear context for better Rizz lines.

## Generation Modes

### Story

Story mode writes short fiction.

Story mode is best for characters.

Story mode is best for scenes.

Story mode is best for conflicts.

Story mode is best for emotional arcs.

Story mode uses a fallback length of 260 tokens.

Story mode uses temperature `0.82`.

Story mode uses top-p `0.90`.

Story mode asks for a beginning, middle, and ending.

Story mode asks for vivid details.

Story mode asks for natural pacing.

Story mode asks the model to avoid repetition.

### Poem

Poem mode writes structured poetic text.

Poem mode is best for themes.

Poem mode is best for moods.

Poem mode is best for images.

Poem mode is best for symbolic prompts.

Poem mode uses a fallback length of 180 tokens.

Poem mode uses temperature `0.88`.

Poem mode uses top-p `0.92`.

Poem mode asks for strong imagery.

Poem mode asks for rhythm.

Poem mode asks for emotional clarity.

Poem mode asks for intentional line breaks.

### Rizz

Rizz mode writes one playful line.

Rizz mode is best for short charm.

Rizz mode is best for respectful humor.

Rizz mode is best for one-liners.

Rizz mode is not designed for long paragraphs.

Rizz mode uses a fallback length of 45 tokens.

Rizz mode uses temperature `0.92`.

Rizz mode uses top-p `0.90`.

Rizz mode caps requested tokens at 70.

Rizz mode asks for a concise pickup line.

Rizz mode asks the model to avoid explicit or insulting output.

Rizz mode returns the first non-empty cleaned line.

## Configuration

The app reads environment variables before model loading.

Set `TEXT_MODEL_NAME` to choose a model.

Set `TEXT_MODEL_KIND` to choose the model architecture type.

The supported model kinds are:

```text
causal
seq2seq
```

Use `causal` for decoder-only models.

Use `seq2seq` for encoder-decoder models.

### Windows PowerShell

```powershell
$env:TEXT_MODEL_NAME="Qwen/Qwen2.5-1.5B-Instruct"
$env:TEXT_MODEL_KIND="causal"
python run_app.py
```

### macOS And Linux

```bash
export TEXT_MODEL_NAME="Qwen/Qwen2.5-1.5B-Instruct"
export TEXT_MODEL_KIND="causal"
python run_app.py
```

### Example Seq2Seq Setup

```bash
export TEXT_MODEL_NAME="google/flan-t5-base"
export TEXT_MODEL_KIND="seq2seq"
python run_app.py
```

## Model Switching

Model switching is useful when generation is too slow.

Model switching is useful when quality is not high enough.

Model switching is useful when testing different writing styles.

Pick an instruction-tuned model for better behavior.

Pick a smaller model for faster CPU performance.

Pick a larger model for richer output if hardware allows it.

Confirm the model license before redistribution.

Confirm the model architecture before setting `TEXT_MODEL_KIND`.

Clear the environment variable if you want to return to defaults.

Restart the app after changing model variables.

The model is loaded once per process.

Changing environment variables after startup does not reload the model.

## Prompting Guide

A good prompt gives the model a clear creative seed.

The prompt does not need to be long.

The prompt should include the central subject.

The prompt should include the mood if mood matters.

The prompt should include a setting if place matters.

The prompt should include stakes if conflict matters.

The prompt should include tone if style matters.

The prompt should avoid contradictory instructions.

The prompt should avoid asking for too many unrelated things.

Story prompts work well with character plus conflict.

Poem prompts work well with image plus emotion.

Rizz prompts work well with context plus personality.

Use direct instructions when you need a specific format.

Use constraints when you need a shorter output.

Use references carefully if the model may not know them.

Avoid private personal data in prompts.

Avoid secrets in prompts.

Avoid copyrighted text pasted at length.

## Prompt Examples

Story prompt:

```text
A lighthouse keeper discovers that the fog has been whispering names of ships that have not sunk yet.
```

Poem prompt:

```text
Rain falling on an empty train platform at midnight.
```

Rizz prompt:

```text
Someone who loves books, coffee, and quiet museums.
```

Detailed story prompt:

```text
Write about a young mapmaker who realizes the blank spaces on every map are moving closer to her city.
```

Detailed poem prompt:

```text
Write a poem about ambition as a candle burning inside a glass house.
```

Detailed Rizz prompt:

```text
Give me one respectful line for someone who likes astronomy and dry humor.
```

## Customization Guide

Edit `app/ui.py` to customize the interface.

Edit `app/Story_Generator.py` to customize generation.

Change the hero title in `app/ui.py`.

Change the hero description in `app/ui.py`.

Change the CSS variables in `app/ui.py`.

Change the Gradio components in `app/ui.py`.

Change mode choices in `app/ui.py`.

Change the output component in `app/ui.py`.

Change prompt templates in `MODE_CONFIG`.

Change fallback lengths in `MODE_CONFIG`.

Change temperature in `MODE_CONFIG`.

Change top-p in `MODE_CONFIG`.

Change cleanup behavior in `_clean_generated_text`.

Change token caps in `_requested_tokens`.

Change the default model in `MODEL_NAME`.

Change the default architecture in `MODEL_KIND`.

Add a new mode by adding it to `MODE_CONFIG`.

Add the new mode name to the Gradio radio choices.

Add cleanup logic if the new mode needs special formatting.

Restart the app after code changes.

## Troubleshooting

### The first generation is slow

This is expected on first use.

The model may be downloading.

The tokenizer may be downloading.

The model may be initializing.

Later generations are usually faster.

### The app cannot download the model

Check internet access.

Check the Hugging Face model name.

Check that the model repository is public or accessible.

Try a smaller public model.

Try running `pip install -U transformers`.

### PyTorch installation fails

Install PyTorch using the command recommended for your platform.

For CPU-only Windows installs, this can help:

```powershell
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### Gradio does not open the browser

Copy the URL from the terminal.

Open the URL manually in a browser.

Use the exact port printed by Gradio.

### The output repeats itself

Lower temperature.

Lower max length.

Add more specific prompt details.

Try a different model.

Increase repetition penalty in the code.

### The output is too short

Increase the length slider.

Use Story mode instead of Rizz mode.

Remember that Rizz mode is intentionally capped.

### The output ignores the mode

Use an instruction-tuned model.

Make the user prompt more explicit.

Reduce conflicting prompt language.

Try a model with better instruction following.

### The app runs out of memory

Use a smaller model.

Close other applications.

Run on a machine with more RAM.

Use a quantized model if you extend the code to support it.

### The UI looks different from screenshots

Check browser zoom.

Check whether external fonts loaded.

Check that `app/hero_bg.png` exists.

Check that custom CSS is being passed to `ui.launch`.

## Performance Notes

CPU generation can be slow.

Small models are best for CPU-only machines.

GPU generation requires the correct PyTorch build.

The current code does not explicitly move the model to CUDA.

The current code relies on the default PyTorch device behavior.

Advanced GPU support can be added later.

Quantization can reduce memory usage.

Streaming output can improve perceived speed.

Caching helps after the first download.

Shorter outputs generate faster.

Longer prompts increase tokenization work.

Longer outputs increase generation time.

The model is kept in memory after first load.

Restarting the app reloads the model.

## Quality Notes

Generation quality depends on the model.

Instruction-tuned models usually follow mode rules better.

Small models may produce simpler language.

High temperature can increase creativity.

High temperature can also increase randomness.

Low temperature can increase consistency.

Low temperature can also make output less surprising.

Top-p controls nucleus sampling.

Repetition penalty reduces repeated phrases.

No-repeat n-gram settings reduce repeated n-grams.

Cleaner prompts usually improve results.

Specific prompts usually beat vague prompts.

Mode-specific prompts help shape output.

Output cleanup cannot fix all model issues.

Try another model if quality remains poor.

## Security And Privacy

The app runs locally.

Prompts are processed by the local model process.

No API key is required by the app.

The first model download contacts Hugging Face.

The CSS imports Google Fonts in the browser.

Do not enter secrets into prompts.

Do not enter passwords into prompts.

Do not enter private keys into prompts.

Do not enter sensitive personal data into prompts.

Generated output may be inaccurate.

Generated output should be reviewed before use.

Generated output may reflect model biases.

Generated output may need editing.

## Deployment Ideas

Run locally for personal use.

Run on a private LAN for demos.

Deploy as a Hugging Face Space.

Deploy on a GPU-enabled VM.

Deploy behind authentication for private teams.

Add a queue for multiple users.

Add logging only with user consent.

Add a terms page if deployed publicly.

Add content moderation if deployed publicly.

Review model licenses before public hosting.

Keep model size aligned with hosting hardware.

## Development Notes

Keep UI changes in `app/ui.py`.

Keep model changes in `app/Story_Generator.py`.

Keep launch behavior in `run_app.py`.

Keep dependencies in `requirements.txt`.

Use a virtual environment.

Avoid committing `venv`.

Avoid committing large model files.

Avoid committing caches.

Use `.gitignore` for generated folders.

Test changes locally after editing.

Run the app after changing UI code.

Try all three modes after changing generation code.

Check empty-prompt behavior after validation changes.

Check long-prompt behavior after tokenization changes.

Check Rizz output after cleanup changes.

## Repository Hygiene

Recommended `.gitignore` entries:

```gitignore
venv/
__pycache__/
*.pyc
.gradio/
.DS_Store
.env
.env.local
.cache/
```

Recommended repository files:

```text
README.md
requirements.txt
run_app.py
app/
SCREENSHOTS/
.gitignore
LICENSE
```

Recommended cleanup before publishing:

- Remove local virtual environment folders.
- Remove Python cache folders.
- Remove operating system metadata files.
- Add a license.
- Add a `.gitignore`.
- Confirm screenshots load correctly.
- Confirm README links work.
- Confirm setup commands are accurate.

## Roadmap

- Add `.gitignore`.
- Add license file.
- Add export button.
- Add copy button.
- Add prompt history.
- Add saved favorites.
- Add model selector in the UI.
- Add dark and light theme toggle.
- Add streaming generation.
- Add GPU device selection.
- Add quantized model support.
- Add safer public deployment settings.
- Add tests for text cleanup.
- Add tests for token request calculation.
- Add examples gallery.
- Add Hugging Face Space deployment instructions.
- Add Dockerfile.
- Add optional authentication for deployments.
- Add better error messages for model download failures.
- Add configurable Gradio launch options.

## Contributing

Contributions should keep the project simple.

Contributions should preserve local-first behavior.

Contributions should avoid hardcoded personal paths.

Contributions should avoid committing virtual environments.

Contributions should document new configuration options.

Contributions should test Story mode.

Contributions should test Poem mode.

Contributions should test Rizz mode.

Contributions should keep prompt templates readable.

Contributions should keep UI changes responsive.

Open an issue before large rewrites.

Keep pull requests focused.

Describe the user-visible change.

Describe how the change was tested.

Mention any model compatibility changes.

## FAQ

### Does this require an API key?

No.

The app uses local Hugging Face model inference.

### Does this work offline?

It can work offline after model files are downloaded and cached.

The browser may still request external fonts unless CSS is changed.

### Why is the first run slow?

The model and tokenizer may be downloading or loading.

### Can I use another model?

Yes.

Set `TEXT_MODEL_NAME`.

Set `TEXT_MODEL_KIND`.

Restart the app.

### Can I use FLAN-T5?

Yes.

Set `TEXT_MODEL_KIND=seq2seq`.

Use a compatible FLAN-T5 model name.

### Can I use a GPU?

The dependency stack supports PyTorch GPU installs.

The current code does not include explicit GPU placement.

Additional code can be added for device management.

### Can I add more modes?

Yes.

Add a mode to `MODE_CONFIG`.

Add the mode name to the radio choices in `app/ui.py`.

### Can I save outputs?

Not yet.

The current app displays generated text but does not store it.

### Can I deploy this publicly?

Yes, with extra care.

Review model licenses.

Add content safety controls.

Add authentication if needed.

Add a license for this repository.

### Why does Rizz mode return one line?

The mode is designed for short respectful pickup lines.

The cleanup function returns the first non-empty line.

### Why are screenshots not loading?

Check file names.

Check capitalization.

Check spaces in `HOW IT WORKS.png`.

Check that the files are committed.

### Why does the README say no license?

The repository does not currently include a license file.

Add one before public redistribution.

## Acknowledgements

- [Gradio](https://www.gradio.app/)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [PyTorch](https://pytorch.org/)
- [Qwen](https://huggingface.co/Qwen)

## License

This repository does not currently include a license file.

Add a license before public redistribution.

Common options include MIT, Apache-2.0, BSD-3-Clause, and GPL-3.0.

Choose a license that matches how you want others to use the project.

## Appendix A: Command Reference

Create a virtual environment on Windows:

```powershell
python -m venv venv
```

Activate a virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Create a virtual environment on macOS or Linux:

```bash
python3 -m venv venv
```

Activate a virtual environment on macOS or Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
python run_app.py
```

Set the default model on Windows:

```powershell
$env:TEXT_MODEL_NAME="Qwen/Qwen2.5-1.5B-Instruct"
```

Set model kind on Windows:

```powershell
$env:TEXT_MODEL_KIND="causal"
```

Set the default model on macOS or Linux:

```bash
export TEXT_MODEL_NAME="Qwen/Qwen2.5-1.5B-Instruct"
```

Set model kind on macOS or Linux:

```bash
export TEXT_MODEL_KIND="causal"
```

Install CPU PyTorch on Windows if needed:

```powershell
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

Freeze installed package versions:

```bash
pip freeze
```

Deactivate the virtual environment:

```bash
deactivate
```

## Appendix B: Environment Reference

`TEXT_MODEL_NAME` controls the Hugging Face model name.

`TEXT_MODEL_KIND` controls the architecture loader.

`TEXT_MODEL_KIND=causal` uses `AutoModelForCausalLM`.

`TEXT_MODEL_KIND=seq2seq` uses `AutoModelForSeq2SeqLM`.

If `TEXT_MODEL_NAME` is unset, the app uses `Qwen/Qwen2.5-1.5B-Instruct`.

If `TEXT_MODEL_KIND` is unset, the app uses `causal`.

Environment variables must be set before running `python run_app.py`.

Restart the app after changing environment variables.

Keep model names exact.

Use public model IDs unless you have configured Hugging Face authentication.

Large models may fail on low-memory machines.

Small models may be faster but less capable.

Instruction models are recommended.

Base completion models are not recommended for this app.

## Appendix C: File Reference

`run_app.py` is the process entry point.

`run_app.py` imports `create_ui`.

`run_app.py` launches the Gradio UI.

`app/__init__.py` marks `app` as a Python package.

`app/ui.py` defines `get_hero_image_base64`.

`app/ui.py` defines `APP_CSS`.

`app/ui.py` defines `create_ui`.

`app/ui.py` imports Gradio.

`app/ui.py` imports `generate_content`.

`app/ui.py` creates the hero section.

`app/ui.py` creates the compose controls.

`app/ui.py` creates the output text box.

`app/ui.py` connects the button click to generation.

`app/Story_Generator.py` defines `MODEL_NAME`.

`app/Story_Generator.py` defines `MODEL_KIND`.

`app/Story_Generator.py` defines global tokenizer and model variables.

`app/Story_Generator.py` defines `MODE_CONFIG`.

`app/Story_Generator.py` defines `_load_model`.

`app/Story_Generator.py` defines `_requested_tokens`.

`app/Story_Generator.py` defines `_build_prompt`.

`app/Story_Generator.py` defines `_normalize_spacing`.

`app/Story_Generator.py` defines `_strip_model_artifacts`.

`app/Story_Generator.py` defines `_clean_generated_text`.

`app/Story_Generator.py` defines `_generate_text`.

`app/Story_Generator.py` defines `generate_content`.

`app/Story_Generator.py` defines `generate_story`.

`requirements.txt` lists dependencies.

`SCREENSHOTS/` stores README images.

`app/hero_bg.png` stores the hero image.

## Appendix D: Mode Reference

Story mode key: `Story`.

Story fallback length: `260`.

Story temperature: `0.82`.

Story top-p: `0.90`.

Story use case: short fiction.

Story output shape: prose.

Story best prompt type: character plus conflict.

Poem mode key: `Poem`.

Poem fallback length: `180`.

Poem temperature: `0.88`.

Poem top-p: `0.92`.

Poem use case: poetic writing.

Poem output shape: line-broken verse.

Poem best prompt type: image plus emotion.

Rizz mode key: `Rizz`.

Rizz fallback length: `45`.

Rizz temperature: `0.92`.

Rizz top-p: `0.90`.

Rizz use case: playful one-liner.

Rizz output shape: one sentence.

Rizz best prompt type: context plus personality.

## Appendix E: Prompt Library

Story prompt 001: A clockmaker repairs a watch that counts down to impossible events.

Story prompt 002: A lost city appears only during thunderstorms.

Story prompt 003: A student finds a notebook that edits yesterday.

Story prompt 004: A retired hero is asked to save the villain who once ruined them.

Story prompt 005: A quiet village wakes up with no shadows.

Story prompt 006: A musician hears a song from a future they want to prevent.

Story prompt 007: A painter discovers that every portrait traps a memory.

Story prompt 008: A courier carries a letter that refuses to be delivered.

Story prompt 009: A child befriends the moon during a week when it falls closer.

Story prompt 010: A detective investigates a crime committed by a person who has not been born.

Story prompt 011: A gardener grows flowers that bloom into forgotten conversations.

Story prompt 012: A captain must cross a sea that erases names.

Story prompt 013: A chef cooks meals that let people revisit one emotion.

Story prompt 014: A librarian guards books that rewrite their readers.

Story prompt 015: A tailor sews coats that change the weather around the wearer.

Story prompt 016: A train arrives each night with passengers from different endings.

Story prompt 017: A young inventor builds a doorbell for ghosts.

Story prompt 018: A queen hides in her own city to learn why people fear her.

Story prompt 019: A farmer finds stars buried under a field.

Story prompt 020: A soldier returns home with a map tattooed by lightning.

Story prompt 021: A scientist creates an artificial sunset that refuses to fade.

Story prompt 022: A baker sells bread that makes people tell the truth.

Story prompt 023: A sailor discovers an island that follows ships.

Story prompt 024: A sculptor carves statues that age instead of people.

Story prompt 025: A village bell rings for memories that are about to disappear.

Story prompt 026: A thief steals a crown and learns it belongs to the future.

Story prompt 027: A photographer captures a stranger standing behind every happy moment.

Story prompt 028: A city bans dreams, and one child keeps dreaming anyway.

Story prompt 029: A mechanic repairs a machine that translates silence.

Story prompt 030: A river begins flowing upward toward an old promise.

Story prompt 031: A mapmaker notices the blank spaces are moving.

Story prompt 032: A museum guard protects an exhibit that wakes at midnight.

Story prompt 033: A messenger bird returns with letters from extinct kingdoms.

Story prompt 034: A lonely astronaut receives radio calls from the ocean.

Story prompt 035: A fortune teller loses the ability to lie.

Story prompt 036: A village holds a festival for a monster that has never appeared.

Story prompt 037: A child trades their echo for a secret.

Story prompt 038: A doctor treats patients whose dreams are leaking into daylight.

Story prompt 039: A lighthouse shines on places instead of ships.

Story prompt 040: A writer meets the character who escaped the final chapter.

Story prompt 041: A royal messenger delivers peace to the wrong war.

Story prompt 042: A cave records every word spoken inside it.

Story prompt 043: A dancer can stop time only while moving.

Story prompt 044: A candle burns brighter when someone lies nearby.

Story prompt 045: A forgotten god applies for an ordinary job.

Story prompt 046: A city is built on the back of a sleeping giant.

Story prompt 047: A storm leaves behind a door in the sky.

Story prompt 048: A family inherits a house that remembers every owner.

Story prompt 049: A prisoner escapes through a painting of their childhood.

Story prompt 050: A teacher discovers one student is a message from tomorrow.

Story prompt 051: A clock tower starts ticking backward during a wedding.

Story prompt 052: A baker and a blacksmith compete to save a winter festival.

Story prompt 053: A young witch loses every spell except kindness.

Story prompt 054: A city wakes to find its statues pointing toward the sea.

Story prompt 055: A soldier must deliver a flower across enemy lines.

Story prompt 056: A machine predicts the weather inside people's hearts.

Story prompt 057: A village chooses a new guardian from the least brave person.

Story prompt 058: A singer's voice unlocks doors that should stay closed.

Story prompt 059: A scholar translates a language spoken only by fire.

Story prompt 060: A child saves a dragon by teaching it to whisper.

Story prompt 061: A pilot lands on a cloud city with no maps.

Story prompt 062: A king asks a street artist to paint his final memory.

Story prompt 063: A mirror shows the version of you who made a different choice.

Story prompt 064: A city disappears whenever someone speaks its true name.

Story prompt 065: A village keeps winter asleep under the town square.

Story prompt 066: A robot learns poetry from a broken radio.

Story prompt 067: A river carries messages from people who never met.

Story prompt 068: A child finds a library beneath their bed.

Story prompt 069: A seamstress repairs the night sky.

Story prompt 070: A knight is hired to protect a dragon from humans.

Story prompt 071: A painter can only paint places they will later visit.

Story prompt 072: A storm hunter collects thunder in glass jars.

Story prompt 073: A city has one street that appears only for the honest.

Story prompt 074: A musician plays a violin that summons lost roads.

Story prompt 075: A farmer grows a tree that bears keys instead of fruit.

Story prompt 076: A detective questions a house about its missing owner.

Story prompt 077: A child discovers their imaginary friend has a passport.

Story prompt 078: A pirate captain searches for a treasure that forgives debts.

Story prompt 079: A queen receives letters from every person she has disappointed.

Story prompt 080: A village sends wishes down a well and gets invoices back.

Story prompt 081: A chef serves meals that reveal people's bravest memories.

Story prompt 082: A train conductor remembers every passenger's future.

Story prompt 083: A city trades one hour of daylight for peace each year.

Story prompt 084: A librarian finds a book with the reader's name as the title.

Story prompt 085: A lighthouse keeper rescues a ship made of paper.

Story prompt 086: A tailor makes a suit for a man with no reflection.

Story prompt 087: A young ruler must negotiate with the weather.

Story prompt 088: A musician loses a note and the world loses a color.

Story prompt 089: A clock shop opens only during moments of regret.

Story prompt 090: A traveler buys a map that slowly draws their fears.

Story prompt 091: A city builds bridges to islands that do not exist yet.

Story prompt 092: A scientist receives a message from their failed experiment.

Story prompt 093: A child plants a button and grows a door.

Story prompt 094: A royal guard protects a secret no one remembers.

Story prompt 095: A village where every lie becomes a bird.

Story prompt 096: A poet is hired to write the ending of a war.

Story prompt 097: A mirror maker creates a mirror that refuses to flatter.

Story prompt 098: A storm erases every road except one.

Story prompt 099: A dancer performs for an audience of shadows.

Story prompt 100: A map leads to the place where all lost things wait.

Poem prompt 101: Rain on a station platform at midnight.

Poem prompt 102: A candle burning inside a glass house.

Poem prompt 103: The ocean remembering every ship.

Poem prompt 104: A city seen through a taxi window at dawn.

Poem prompt 105: The last leaf refusing to fall.

Poem prompt 106: A letter never sent.

Poem prompt 107: A moonlit garden after an argument.

Poem prompt 108: Snow falling on an abandoned theater.

Poem prompt 109: The sound of home from far away.

Poem prompt 110: A lighthouse speaking to fog.

Poem prompt 111: Ambition as a match in the wind.

Poem prompt 112: Grief as a locked room with sunlight under the door.

Poem prompt 113: Hope as a small boat in a black sea.

Poem prompt 114: Jealousy as a mirror covered in fingerprints.

Poem prompt 115: Memory as dust on a piano.

Poem prompt 116: Forgiveness as rain after wildfire.

Poem prompt 117: Silence as a crowded room.

Poem prompt 118: Love as a map with no legend.

Poem prompt 119: Courage as a lantern in a tunnel.

Poem prompt 120: Time as a river that knows your name.

Poem prompt 121: The first morning after heartbreak.

Poem prompt 122: A city holding its breath.

Poem prompt 123: The smell of old books and summer rain.

Poem prompt 124: A window glowing across the street.

Poem prompt 125: The quiet after applause.

Poem prompt 126: A train leaving before sunrise.

Poem prompt 127: A cup of tea cooling beside a letter.

Poem prompt 128: Footsteps in a museum after closing.

Poem prompt 129: The last song at a wedding.

Poem prompt 130: A field of flowers under storm clouds.

Poem prompt 131: A childhood bedroom after moving away.

Poem prompt 132: A river under a frozen bridge.

Poem prompt 133: A rooftop conversation before goodbye.

Poem prompt 134: The first star over a noisy city.

Poem prompt 135: A library during a power outage.

Poem prompt 136: The color of homesickness.

Poem prompt 137: The weight of an unread message.

Poem prompt 138: A streetlight flickering in fog.

Poem prompt 139: A garden gate left open.

Poem prompt 140: The moon reflected in a broken cup.

Poem prompt 141: A violin heard through an apartment wall.

Poem prompt 142: A suitcase packed too carefully.

Poem prompt 143: A winter coat in early spring.

Poem prompt 144: A photograph fading at the edges.

Poem prompt 145: The sea after everyone leaves the beach.

Poem prompt 146: A name written in dust.

Poem prompt 147: Morning light on a hospital floor.

Poem prompt 148: A bird crossing a storm.

Poem prompt 149: The sound of rain in a childhood memory.

Poem prompt 150: A city park at blue hour.

Poem prompt 151: A broken umbrella on a bright day.

Poem prompt 152: A piano missing one key.

Poem prompt 153: A doorway painted over.

Poem prompt 154: The first breath after fear.

Poem prompt 155: An old radio searching for a song.

Poem prompt 156: A bridge between two seasons.

Poem prompt 157: A candlelit dinner for one.

Poem prompt 158: A shadow stretching at sunset.

Poem prompt 159: A garden after the guests leave.

Poem prompt 160: The taste of a promise.

Poem prompt 161: A crowded airport at 3 a.m.

Poem prompt 162: A book left open in the rain.

Poem prompt 163: A lake with no reflection.

Poem prompt 164: A road disappearing into fog.

Poem prompt 165: A voice remembered incorrectly.

Poem prompt 166: A letter sealed with no address.

Poem prompt 167: A city waking under orange clouds.

Poem prompt 168: A flower growing through concrete.

Poem prompt 169: The quiet bravery of staying.

Poem prompt 170: The clean pain of beginning again.

Poem prompt 171: A train window full of passing lives.

Poem prompt 172: A clock that refuses noon.

Poem prompt 173: A name spoken softly in a crowd.

Poem prompt 174: The last page of a diary.

Poem prompt 175: A storm seen from a safe room.

Poem prompt 176: The dignity of a small goodbye.

Poem prompt 177: A room after music stops.

Poem prompt 178: The first snow on a burned field.

Poem prompt 179: A lantern on a mountain path.

Poem prompt 180: The courage to be ordinary.

Poem prompt 181: A window opening after winter.

Poem prompt 182: The ache of almost.

Poem prompt 183: A dream folded into a coat pocket.

Poem prompt 184: The moon above a supermarket parking lot.

Poem prompt 185: A prayer without a name.

Poem prompt 186: A fountain full of coins and secrets.

Poem prompt 187: The weather inside an apology.

Poem prompt 188: A quiet kitchen before dawn.

Poem prompt 189: A city map marked with memories.

Poem prompt 190: A photograph of people no one remembers.

Poem prompt 191: A hallway light left on.

Poem prompt 192: The river under a sleeping town.

Poem prompt 193: A hand letting go of a railing.

Poem prompt 194: A festival seen from far away.

Poem prompt 195: The silence after a door closes.

Poem prompt 196: A field listening to thunder.

Poem prompt 197: The first page of a new life.

Poem prompt 198: A city reflected in wet pavement.

Poem prompt 199: A cup of coffee gone cold during a confession.

Poem prompt 200: The sky before an answer.

Rizz prompt 201: Someone who loves astronomy.

Rizz prompt 202: Someone who loves books.

Rizz prompt 203: Someone who loves coffee.

Rizz prompt 204: Someone who loves museums.

Rizz prompt 205: Someone who loves rainy weather.

Rizz prompt 206: Someone who loves chess.

Rizz prompt 207: Someone who loves coding.

Rizz prompt 208: Someone who loves poetry.

Rizz prompt 209: Someone who loves old movies.

Rizz prompt 210: Someone who loves cooking.

Rizz prompt 211: Someone who loves hiking.

Rizz prompt 212: Someone who loves painting.

Rizz prompt 213: Someone who loves jazz.

Rizz prompt 214: Someone who loves mathematics.

Rizz prompt 215: Someone who loves video games.

Rizz prompt 216: Someone who loves photography.

Rizz prompt 217: Someone who loves sunsets.

Rizz prompt 218: Someone who loves fashion.

Rizz prompt 219: Someone who loves architecture.

Rizz prompt 220: Someone who loves quiet libraries.

Rizz prompt 221: Someone who loves science fiction.

Rizz prompt 222: Someone who loves fantasy novels.

Rizz prompt 223: Someone who loves street food.

Rizz prompt 224: Someone who loves piano music.

Rizz prompt 225: Someone who loves flowers.

Rizz prompt 226: Someone who loves the ocean.

Rizz prompt 227: Someone who loves mountains.

Rizz prompt 228: Someone who loves city lights.

Rizz prompt 229: Someone who loves tea.

Rizz prompt 230: Someone who loves handwritten notes.

Rizz prompt 231: Someone who loves science.

Rizz prompt 232: Someone who loves dancing.

Rizz prompt 233: Someone who loves comedy.

Rizz prompt 234: Someone who loves dogs.

Rizz prompt 235: Someone who loves cats.

Rizz prompt 236: Someone who loves beaches.

Rizz prompt 237: Someone who loves plants.

Rizz prompt 238: Someone who loves motorcycles.

Rizz prompt 239: Someone who loves classic cars.

Rizz prompt 240: Someone who loves baking.

Rizz prompt 241: Someone who loves history.

Rizz prompt 242: Someone who loves language learning.

Rizz prompt 243: Someone who loves documentaries.

Rizz prompt 244: Someone who loves gym workouts.

Rizz prompt 245: Someone who loves running.

Rizz prompt 246: Someone who loves anime.

Rizz prompt 247: Someone who loves calligraphy.

Rizz prompt 248: Someone who loves interior design.

Rizz prompt 249: Someone who loves puzzles.

Rizz prompt 250: Someone who loves stargazing.

Story prompt 251: A city where everyone receives one prophecy at age eighteen.

Story prompt 252: A person inherits a key to a room no building contains.

Story prompt 253: A village survives by forgetting one person each year.

Story prompt 254: A young artist paints tomorrow's weather by accident.

Story prompt 255: A kingdom's borders move whenever the king sleeps.

Story prompt 256: A child finds a staircase under the ocean.

Story prompt 257: A messenger must deliver a warning to their younger self.

Story prompt 258: A town celebrates the return of a sun that never rose.

Story prompt 259: A city library lends out memories instead of books.

Story prompt 260: A musician sells their voice and learns who bought it.

Story prompt 261: A detective follows footprints that appear before the crime.

Story prompt 262: A lighthouse keeper discovers the light is attracting stars.

Story prompt 263: A student joins a school for people who failed destiny.

Story prompt 264: A family portrait changes every time someone lies.

Story prompt 265: A village clock stops whenever someone falls in love.

Story prompt 266: A queen hires a poet to insult her honestly.

Story prompt 267: A baker finds a recipe for a forgotten holiday.

Story prompt 268: A storm leaves behind a child made of rain.

Story prompt 269: A retired villain opens a flower shop.

Story prompt 270: A city has one elevator that goes to impossible floors.

Story prompt 271: A young sailor finds a compass that points to guilt.

Story prompt 272: A doctor learns that one patient is the city itself.

Story prompt 273: A museum stores the futures people gave up.

Story prompt 274: A tailor must make clothes for the changing seasons as people.

Story prompt 275: A child discovers bedtime stories are border crossings.

Story prompt 276: A map burns wherever danger is approaching.

Story prompt 277: A gardener grows a maze that grants one answer at its center.

Story prompt 278: A train route connects every place someone misses.

Story prompt 279: A clockmaker is accused of stealing years.

Story prompt 280: A village sends ambassadors to negotiate with winter.

Story prompt 281: A singer performs for ghosts who forgot their names.

Story prompt 282: A young prince trades his crown for one ordinary day.

Story prompt 283: A city council debates whether to forgive the moon.

Story prompt 284: A scientist finds a planet inside a raindrop.

Story prompt 285: A child receives postcards from a house they have never visited.

Story prompt 286: A librarian discovers a book that reads the reader aloud.

Story prompt 287: A desert blooms only when people tell the truth.

Story prompt 288: A soldier protects a bridge between life and memory.

Story prompt 289: A river demands a story before letting anyone cross.

Story prompt 290: A painter is hired to repaint the sky after a war.

Story prompt 291: A city forgets how to sleep.

Story prompt 292: A clock tower rings once for every broken promise.

Story prompt 293: A ship sails through streets after the sea disappears.

Story prompt 294: A young witch opens a repair shop for broken wishes.

Story prompt 295: A child finds an envelope addressed to everyone.

Story prompt 296: A king wakes as the poorest person in the kingdom.

Story prompt 297: A photographer captures the moment before someone changes.

Story prompt 298: A forest grows around people who avoid decisions.

Story prompt 299: A city has a museum for mistakes.

Story prompt 300: A final letter arrives before the first meeting.

Poem prompt 301: A bridge made of apologies.

Poem prompt 302: Moonlight on an unfinished painting.

Poem prompt 303: A winter morning without footprints.

Poem prompt 304: The taste of goodbye.

Poem prompt 305: A city that dreams in neon.

Poem prompt 306: The patience of stones.

Poem prompt 307: A train whistle across a sleeping town.

Poem prompt 308: The bravery of a single match.

Poem prompt 309: A garden learning to forgive.

Poem prompt 310: The shape of an unanswered prayer.

Poem prompt 311: A small room full of thunder.

Poem prompt 312: A river carrying old names.

Poem prompt 313: The quiet math of missing someone.

Poem prompt 314: A street washed clean by rain.

Poem prompt 315: A blue door at the end of summer.

Poem prompt 316: The first laugh after grief.

Poem prompt 317: A city skyline at 5 a.m.

Poem prompt 318: A letter folded into a paper boat.

Poem prompt 319: The echo of a promise.

Poem prompt 320: A candle beside an open window.

Poem prompt 321: A sky full of almosts.

Poem prompt 322: The mercy of ordinary mornings.

Poem prompt 323: A mirror covered before dawn.

Poem prompt 324: A lonely road under telephone wires.

Poem prompt 325: The grammar of rain.

Poem prompt 326: A music box missing its dancer.

Poem prompt 327: A quiet apology in a crowded cafe.

Poem prompt 328: A sunset delayed by clouds.

Poem prompt 329: The museum of small regrets.

Poem prompt 330: A name stitched into a coat.

Poem prompt 331: A river reflecting no stars.

Poem prompt 332: The distance between two chairs.

Poem prompt 333: A room where spring begins.

Poem prompt 334: A lighthouse without a coast.

Poem prompt 335: The first page after an ending.

Poem prompt 336: A handprint on a fogged window.

Poem prompt 337: A clock asleep on the wall.

Poem prompt 338: The dignity of a repaired cup.

Poem prompt 339: A song heard through rain.

Poem prompt 340: A city bus full of private worlds.

Poem prompt 341: The shadow of a departing train.

Poem prompt 342: A photograph found in a library book.

Poem prompt 343: The room where courage waits.

Poem prompt 344: A road sign pointing home.

Poem prompt 345: A field after harvest.

Poem prompt 346: A night market closing.

Poem prompt 347: The color of a secret.

Poem prompt 348: A bowl of oranges in winter.

Poem prompt 349: A soft light in an old hallway.

Poem prompt 350: The last cloud before clear sky.

Rizz prompt 351: Someone who loves road trips.

Rizz prompt 352: Someone who loves vinyl records.

Rizz prompt 353: Someone who loves poetry slams.

Rizz prompt 354: Someone who loves late-night drives.

Rizz prompt 355: Someone who loves bookstores.

Rizz prompt 356: Someone who loves rainy playlists.

Rizz prompt 357: Someone who loves handmade gifts.

Rizz prompt 358: Someone who loves spicy food.

Rizz prompt 359: Someone who loves board games.

Rizz prompt 360: Someone who loves sunsets and silence.

Rizz prompt 361: Someone who loves space documentaries.

Rizz prompt 362: Someone who loves mystery novels.

Rizz prompt 363: Someone who loves clean design.

Rizz prompt 364: Someone who loves indie films.

Rizz prompt 365: Someone who loves deep conversations.

Rizz prompt 366: Someone who loves simple mornings.

Rizz prompt 367: Someone who loves guitar music.

Rizz prompt 368: Someone who loves cloud watching.

Rizz prompt 369: Someone who loves handmade pottery.

Rizz prompt 370: Someone who loves architecture walks.

Rizz prompt 371: Someone who loves mythology.

Rizz prompt 372: Someone who loves sustainable fashion.

Rizz prompt 373: Someone who loves long walks.

Rizz prompt 374: Someone who loves rooftop views.

Rizz prompt 375: Someone who loves puzzles and tea.

Rizz prompt 376: Someone who loves smart jokes.

Rizz prompt 377: Someone who loves morning coffee.

Rizz prompt 378: Someone who loves old libraries.

Rizz prompt 379: Someone who loves black-and-white films.

Rizz prompt 380: Someone who loves handwritten letters.

Rizz prompt 381: Someone who loves botanical gardens.

Rizz prompt 382: Someone who loves mountain cabins.

Rizz prompt 383: Someone who loves night markets.

Rizz prompt 384: Someone who loves poetry and espresso.

Rizz prompt 385: Someone who loves science museums.

Rizz prompt 386: Someone who loves watercolor painting.

Rizz prompt 387: Someone who loves solving riddles.

Rizz prompt 388: Someone who loves quiet confidence.

Rizz prompt 389: Someone who loves music festivals.

Rizz prompt 390: Someone who loves clouded skies.

Rizz prompt 391: Someone who loves old cameras.

Rizz prompt 392: Someone who loves travel journals.

Rizz prompt 393: Someone who loves early mornings.

Rizz prompt 394: Someone who loves historical fiction.

Rizz prompt 395: Someone who loves chess openings.

Rizz prompt 396: Someone who loves astronomy jokes.

Rizz prompt 397: Someone who loves cozy cafes.

Rizz prompt 398: Someone who loves street photography.

Rizz prompt 399: Someone who loves midnight snacks.

Rizz prompt 400: Someone who loves thoughtful compliments.

Story prompt 401: A world where every promise becomes a visible thread.

Story prompt 402: A child discovers that their town is printed inside a book.

Story prompt 403: A detective investigates missing colors.

Story prompt 404: A monarch must pass a test designed by ordinary citizens.

Story prompt 405: A pilot follows a runway of stars.

Story prompt 406: A musician joins an orchestra that plays the weather.

Story prompt 407: A city stores secrets in public statues.

Story prompt 408: A traveler meets the person they could have become.

Story prompt 409: A baker feeds a neighborhood during a week without sunrise.

Story prompt 410: A sailor receives letters from the bottom of the sea.

Story prompt 411: A librarian must return an overdue book to a dragon.

Story prompt 412: A child hears the future inside seashells.

Story prompt 413: A village elects a ghost as mayor.

Story prompt 414: A painter paints a door and someone knocks from the other side.

Story prompt 415: A clockmaker's apprentice breaks midnight.

Story prompt 416: A queen must win back the trust of her own shadow.

Story prompt 417: A scientist builds a machine that apologizes for people.

Story prompt 418: A messenger crosses a desert where maps become birds.

Story prompt 419: A gardener grows a forest inside a courtroom.

Story prompt 420: A student finds a test with questions about their future.

Poem prompt 421: The mercy of rain on a hot road.

Poem prompt 422: A theater after the final curtain.

Poem prompt 423: A lantern carried through fog.

Poem prompt 424: The distance between sorry and forgiven.

Poem prompt 425: A house listening to winter.

Poem prompt 426: A river learning the shape of a city.

Poem prompt 427: The quiet pride of repaired things.

Poem prompt 428: A notebook full of unsent letters.

Poem prompt 429: A field of stars above a gas station.

Poem prompt 430: A small victory no one saw.

Rizz prompt 431: Someone who loves vintage watches.

Rizz prompt 432: Someone who loves farmer markets.

Rizz prompt 433: Someone who loves old poetry.

Rizz prompt 434: Someone who loves mountain sunrises.

Rizz prompt 435: Someone who loves city rain.

Rizz prompt 436: Someone who loves strategy games.

Rizz prompt 437: Someone who loves creative coding.

Rizz prompt 438: Someone who loves film photography.

Rizz prompt 439: Someone who loves slow jazz.

Rizz prompt 440: Someone who loves good grammar.

## Appendix F: Troubleshooting Checklist

Check 001: Confirm Python is installed.

Check 002: Confirm Python is available in the terminal.

Check 003: Confirm `pip` is installed.

Check 004: Confirm the virtual environment exists.

Check 005: Confirm the virtual environment is activated.

Check 006: Confirm dependencies installed successfully.

Check 007: Confirm `requirements.txt` is in the current directory.

Check 008: Confirm `run_app.py` is in the current directory.

Check 009: Confirm the `app` folder exists.

Check 010: Confirm `app/ui.py` exists.

Check 011: Confirm `app/Story_Generator.py` exists.

Check 012: Confirm `app/hero_bg.png` exists.

Check 013: Confirm Gradio starts without import errors.

Check 014: Confirm Transformers imports without errors.

Check 015: Confirm PyTorch imports without errors.

Check 016: Confirm the terminal prints a local URL.

Check 017: Confirm the browser can open the local URL.

Check 018: Confirm port `7860` is not blocked.

Check 019: Confirm the model name is spelled correctly.

Check 020: Confirm the model kind matches the model architecture.

Check 021: Confirm internet access works for the first model download.

Check 022: Confirm enough disk space is available.

Check 023: Confirm enough RAM is available.

Check 024: Confirm the prompt field is not empty.

Check 025: Confirm a mode is selected.

Check 026: Confirm the length slider has a valid value.

Check 027: Confirm the terminal does not show a model access error.

Check 028: Confirm the terminal does not show a tokenizer access error.

Check 029: Confirm the terminal does not show an out-of-memory error.

Check 030: Confirm the terminal does not show a missing package error.

Check 031: Try a shorter prompt.

Check 032: Try a shorter length.

Check 033: Try Story mode.

Check 034: Try Poem mode.

Check 035: Try Rizz mode.

Check 036: Try restarting the app.

Check 037: Try reinstalling dependencies.

Check 038: Try upgrading `pip`.

Check 039: Try a smaller model.

Check 040: Try the default model.

Check 041: Check browser zoom.

Check 042: Check browser console for blocked font requests.

Check 043: Check screenshot paths if images fail in README.

Check 044: Check file capitalization on case-sensitive systems.

Check 045: Check if spaces in file names are encoded in Markdown links.

Check 046: Check whether `.gradio` cache files are causing confusion.

Check 047: Check if antivirus software blocks Python execution.

Check 048: Check if a corporate proxy blocks Hugging Face downloads.

Check 049: Check whether the model requires authentication.

Check 050: Check whether the selected model is too large.

Check 051: Check whether `TEXT_MODEL_KIND` is set to `causal`.

Check 052: Check whether `TEXT_MODEL_KIND` is set to `seq2seq`.

Check 053: Check whether old environment variables remain in the shell.

Check 054: Open a new terminal and try again.

Check 055: Delete only temporary caches if you understand the impact.

Check 056: Avoid deleting source files while troubleshooting.

Check 057: Avoid committing `venv`.

Check 058: Avoid committing model cache folders.

Check 059: Keep the terminal open while using the app.

Check 060: Stop the app with `Ctrl+C` before restarting.

Check 061: Confirm `generate_content` is connected to the button.

Check 062: Confirm `MODE_CONFIG` contains the selected mode.

Check 063: Confirm Rizz mode is expected to be short.

Check 064: Confirm token length is not the same as word count.

Check 065: Confirm CPU generation may take time.

Check 066: Confirm the app is not frozen during first model load.

Check 067: Watch terminal logs during generation.

Check 068: Copy any exception message before asking for help.

Check 069: Include your Python version when reporting issues.

Check 070: Include your operating system when reporting issues.

Check 071: Include your model name when reporting issues.

Check 072: Include your model kind when reporting issues.

Check 073: Include your install command when reporting issues.

Check 074: Include the exact error message when reporting issues.

Check 075: Include whether the default model works.

Check 076: Include whether the issue happens in all modes.

Check 077: Include whether screenshots load locally.

Check 078: Include whether the UI loads before generation.

Check 079: Include whether the failure happens before or after clicking `Create`.

Check 080: Include whether the first model download completed.

## Appendix G: GitHub Setup Checklist

GitHub 001: Set the repository name.

GitHub 002: Add the short description from this README.

GitHub 003: Add the suggested topics.

GitHub 004: Add a demo URL when one exists.

GitHub 005: Add a license file.

GitHub 006: Add a `.gitignore`.

GitHub 007: Remove committed virtual environments.

GitHub 008: Remove Python cache files.

GitHub 009: Remove operating system metadata files.

GitHub 010: Confirm screenshots are committed.

GitHub 011: Confirm screenshot links render.

GitHub 012: Confirm setup commands are correct.

GitHub 013: Confirm README headings render correctly.

GitHub 014: Confirm the table of contents links work.

GitHub 015: Confirm the repo is public only if intended.

GitHub 016: Confirm the selected model license allows your use case.

GitHub 017: Confirm no secrets are committed.

GitHub 018: Confirm no local model cache is committed.

GitHub 019: Confirm no personal absolute paths are committed.

GitHub 020: Confirm the default branch is named correctly.

GitHub 021: Add release notes if publishing a version.

GitHub 022: Add issue templates if the project grows.

GitHub 023: Add pull request template if accepting contributions.

GitHub 024: Add contributing guidelines if accepting contributions.

GitHub 025: Add security policy if deploying publicly.

GitHub 026: Pin dependency versions if reproducibility matters.

GitHub 027: Add badges only if they are accurate.

GitHub 028: Add demo GIF only if file size is reasonable.

GitHub 029: Add alt text for images.

GitHub 030: Keep the README updated after code changes.

## Appendix H: Release Checklist

Release 001: Run the app locally.

Release 002: Test Story mode.

Release 003: Test Poem mode.

Release 004: Test Rizz mode.

Release 005: Test empty prompt behavior.

Release 006: Test a short output length.

Release 007: Test a long output length.

Release 008: Test the default model.

Release 009: Test any documented alternate model.

Release 010: Check startup logs.

Release 011: Check generation logs.

Release 012: Check README screenshots.

Release 013: Check setup instructions.

Release 014: Check environment variable instructions.

Release 015: Check troubleshooting instructions.

Release 016: Check license status.

Release 017: Check `.gitignore`.

Release 018: Check no virtual environment files are committed.

Release 019: Check no cache files are committed.

Release 020: Tag the release if using versions.

Release 021: Write a short release summary.

Release 022: Mention model changes.

Release 023: Mention UI changes.

Release 024: Mention breaking changes.

Release 025: Publish only after smoke testing.

## Appendix I: Future Enhancement Ideas

Idea 001: Add a model dropdown.

Idea 002: Add a prompt template dropdown.

Idea 003: Add output streaming.

Idea 004: Add copy-to-clipboard.

Idea 005: Add export to Markdown.

Idea 006: Add export to TXT.

Idea 007: Add prompt history.

Idea 008: Add favorite outputs.

Idea 009: Add local SQLite storage.

Idea 010: Add user-selectable temperature.

Idea 011: Add user-selectable top-p.

Idea 012: Add repetition penalty control.

Idea 013: Add seed control.

Idea 014: Add deterministic generation mode.

Idea 015: Add random inspiration button.

Idea 016: Add mode-specific examples in the UI.

Idea 017: Add a reset button.

Idea 018: Add a clear output button.

Idea 019: Add a download button.

Idea 020: Add a model warm-up button.

Idea 021: Add a GPU detection message.

Idea 022: Add device selection.

Idea 023: Add quantization support.

Idea 024: Add Docker support.

Idea 025: Add Hugging Face Space configuration.

Idea 026: Add tests for cleanup functions.

Idea 027: Add tests for mode defaults.

Idea 028: Add tests for empty prompts.

Idea 029: Add type hints.

Idea 030: Add linting.

Idea 031: Add formatting.

Idea 032: Add CI checks.

Idea 033: Add screenshot regeneration instructions.

Idea 034: Add accessibility improvements.

Idea 035: Add keyboard shortcuts.

Idea 036: Add mobile layout tuning.

Idea 037: Add offline font fallback.

Idea 038: Add model download progress notes.

Idea 039: Add public deployment warning banner.

Idea 040: Add content filtering controls.

Idea 041: Add a custom system prompt field.

Idea 042: Add a prompt strength slider.

Idea 043: Add genre selector.

Idea 044: Add tone selector.

Idea 045: Add point-of-view selector.

Idea 046: Add poem form selector.

Idea 047: Add story length presets.

Idea 048: Add one-click prompt improvement.

Idea 049: Add rewrite output feature.

Idea 050: Add continue output feature.

## Appendix J: Maintainer Notes

Maintainer note 001: Keep README commands tested.

Maintainer note 002: Keep screenshots current.

Maintainer note 003: Keep the default model documented.

Maintainer note 004: Keep environment variables documented.

Maintainer note 005: Keep mode settings documented.

Maintainer note 006: Keep known limitations visible.

Maintainer note 007: Keep public deployment notes conservative.

Maintainer note 008: Keep troubleshooting practical.

Maintainer note 009: Keep prompt examples safe.

Maintainer note 010: Keep the app local-first unless the scope changes.

Maintainer note 011: Update the GitHub description if the project scope changes.

Maintainer note 012: Update topics if major technologies change.

Maintainer note 013: Add license information before wider sharing.

Maintainer note 014: Remove local generated files before publishing.

Maintainer note 015: Review model licenses before demos.

Maintainer note 016: Avoid adding heavyweight dependencies without a reason.

Maintainer note 017: Keep mode names consistent between UI and backend.

Maintainer note 018: Keep Rizz mode respectful.

Maintainer note 019: Keep Story mode structured.

Maintainer note 020: Keep Poem mode line-break aware.

Maintainer note 021: Keep errors visible to the user.

Maintainer note 022: Keep startup simple.

Maintainer note 023: Keep configuration environment-based unless a UI model picker is added.

Maintainer note 024: Keep README examples aligned with current behavior.

Maintainer note 025: Keep future ideas separate from current features.

