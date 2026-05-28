import os
import re

import torch
from transformers import AutoModelForCausalLM, AutoModelForSeq2SeqLM, AutoTokenizer


# Balanced default for quality and local performance.
MODEL_NAME = os.getenv("TEXT_MODEL_NAME", "Qwen/Qwen2.5-1.5B-Instruct")
MODEL_KIND = os.getenv("TEXT_MODEL_KIND", "causal").lower()


tokenizer = None
model = None


MODE_CONFIG = {
    "Story": {
        "fallback_length": 260,
        "temperature": 0.82,
        "top_p": 0.9,
        "system": (
            "You are a skilled fiction writer. Write polished, coherent prose with "
            "a clear beginning, middle, and ending. Use vivid details, emotional "
            "stakes, and natural pacing. Avoid repetition and filler."
        ),
        "user": (
            "Write a meaningful short story based on this idea:\n"
            "{prompt}\n\n"
            "Make it structured, imaginative, and easy to read."
        ),
    },
    "Poem": {
        "fallback_length": 180,
        "temperature": 0.88,
        "top_p": 0.92,
        "system": (
            "You are a poet. Write expressive, structured poems with strong imagery, "
            "rhythm, and emotional clarity. Avoid random lines and generic cliches."
        ),
        "user": (
            "Write a polished poem based on this idea:\n"
            "{prompt}\n\n"
            "Use intentional line breaks and a complete emotional arc."
        ),
    },
    "Rizz": {
        "fallback_length": 45,
        "temperature": 0.92,
        "top_p": 0.9,
        "system": (
            "You write charming, playful, respectful pickup lines. Keep them smooth, "
            "memorable, concise, and never explicit or insulting."
        ),
        "user": (
            "Write one pickup line based on this idea:\n"
            "{prompt}\n\n"
            "Return only the pickup line."
        ),
    },
}


def _load_model():
    global tokenizer, model
    if tokenizer is not None and model is not None:
        return tokenizer, model

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    if MODEL_KIND == "seq2seq":
        model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
    else:
        model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

    if tokenizer.pad_token_id is None and tokenizer.eos_token_id is not None:
        tokenizer.pad_token = tokenizer.eos_token

    model.eval()
    return tokenizer, model


def _requested_tokens(mode: str, length: int):
    configured = MODE_CONFIG.get(mode, MODE_CONFIG["Story"])
    requested = int(length or 0)
    if requested <= 0:
        requested = configured["fallback_length"]
    if mode == "Rizz":
        return min(requested, 70)
    return min(requested, 1000)


def _build_prompt(active_tokenizer, mode: str, prompt: str):
    configured = MODE_CONFIG.get(mode, MODE_CONFIG["Story"])
    user_prompt = configured["user"].format(prompt=prompt)

    if MODEL_KIND == "causal" and hasattr(active_tokenizer, "apply_chat_template"):
        messages = [
            {"role": "system", "content": configured["system"]},
            {"role": "user", "content": user_prompt},
        ]
        try:
            return active_tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
            )
        except Exception:
            pass

    return f"{configured['system']}\n\n{user_prompt}\n\nAnswer:"


def _normalize_spacing(text: str):
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _strip_model_artifacts(text: str):
    cleaned = text.strip()
    markers = (
        "Answer:",
        "Story:",
        "Poem:",
        "Pickup line:",
        "Rizz:",
        "<|assistant|>",
        "assistant\n",
    )
    for marker in markers:
        if marker in cleaned:
            cleaned = cleaned.split(marker, 1)[1].strip()
    return cleaned


def _clean_generated_text(mode: str, text: str):
    cleaned = _normalize_spacing(_strip_model_artifacts(text))

    if mode == "Rizz":
        for line in cleaned.splitlines():
            line = line.strip(' -"')
            if line:
                if not line.endswith((".", "!", "?")):
                    line += "."
                return line
        return ""

    if mode == "Poem":
        lines = [line.strip(" -") for line in cleaned.splitlines()]
        lines = [line for line in lines if line]
        return "\n".join(lines).strip()

    return cleaned.strip()


def _generate_text(prompt: str, mode: str, tokens: int):
    active_tokenizer, active_model = _load_model()
    full_prompt = _build_prompt(active_tokenizer, mode, prompt)
    inputs = active_tokenizer(full_prompt, return_tensors="pt", truncation=True)

    with torch.no_grad():
        output_ids = active_model.generate(
            **inputs,
            max_new_tokens=tokens,
            do_sample=True,
            temperature=MODE_CONFIG[mode]["temperature"],
            top_p=MODE_CONFIG[mode]["top_p"],
            repetition_penalty=1.12,
            no_repeat_ngram_size=3,
            pad_token_id=active_tokenizer.pad_token_id,
            eos_token_id=active_tokenizer.eos_token_id,
        )

    if MODEL_KIND == "causal":
        prompt_tokens = inputs["input_ids"].shape[-1]
        output_ids = output_ids[:, prompt_tokens:]

    return active_tokenizer.decode(output_ids[0], skip_special_tokens=True)


def generate_content(mode: str, prompt: str, length: int = 250):
    """Generate a story, poem, or pickup line from the selected mode."""
    mode = mode if mode in MODE_CONFIG else "Story"
    prompt = (prompt or "").strip()

    if not prompt:
        return f"Please enter a {mode.lower()} prompt."

    try:
        generated_text = _generate_text(prompt, mode, _requested_tokens(mode, length))
        final_text = _clean_generated_text(mode, generated_text)
        return final_text if final_text else f"{mode} generation failed. Please try a different prompt."
    except Exception as e:
        return f"Error generating {mode.lower()}: {str(e)}"


def generate_story(prompt: str, length: int = 250):
    """Backward-compatible story generator."""
    return generate_content("Story", prompt, length)
