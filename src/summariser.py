"""
summariser.py
Takes a raw transcript and produces structured meeting minutes using an LLM.
Supports two options:
  1. Open-source: LLaMA 3.2 via HuggingFace (4-bit quantised, requires GPU)
  2. OpenAI: GPT-4o or GPT-4o-mini
"""

import torch
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    TextStreamer,
    BitsAndBytesConfig,
)
from openai import OpenAI
from utils import load_config
import os

config = load_config()

SYSTEM_MESSAGE = """
You produce minutes of meetings from transcripts, with summary, key discussion points,
takeaways and action items with owners, in markdown format without code blocks.
"""

def build_user_prompt(transcription: str) -> str:
    return f"""
Below is a transcript of a meeting.
Please write minutes in markdown without code blocks, including:
- a summary with attendees, location and date (if mentioned)
- discussion points
- takeaways
- action items with owners

Transcription:
{transcription}
"""


def summarise_with_llama(transcription: str) -> str:
    """Generate meeting minutes using LLaMA 3.2 (4-bit quantised)."""
    messages = [
        {"role": "system", "content": SYSTEM_MESSAGE},
        {"role": "user", "content": build_user_prompt(transcription)},
    ]

    quant_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.bfloat16,
        bnb_4bit_quant_type="nf4",
    )

    model_name = config["llama_model"]
    print(f"[LLaMA] Loading model: {model_name}")

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    tokenizer.pad_token = tokenizer.eos_token

    inputs = tokenizer.apply_chat_template(messages, return_tensors="pt").to("cuda")
    streamer = TextStreamer(tokenizer)

    model = AutoModelForCausalLM.from_pretrained(
        model_name, device_map="auto", quantization_config=quant_config
    )

    outputs = model.generate(inputs, max_new_tokens=2000, streamer=streamer)
    response = tokenizer.decode(outputs[0])
    print("[LLaMA] Summarisation complete.")
    return response


def summarise_with_openai(transcription: str) -> str:
    """Generate meeting minutes using OpenAI GPT."""
    api_key = os.getenv("OPENAI_API_KEY")
    client = OpenAI(api_key=api_key)

    model_name = config.get("openai_chat_model", "gpt-4o-mini")
    print(f"[OpenAI] Summarising with model: {model_name}")

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": SYSTEM_MESSAGE},
            {"role": "user", "content": build_user_prompt(transcription)},
        ],
    )
    result = response.choices[0].message.content
    print("[OpenAI] Summarisation complete.")
    return result


def summarise(transcription: str) -> str:
    """
    Summarise a transcript using the method set in config.yaml.
    Options: 'llama' or 'openai'
    """
    method = config.get("summarisation_method", "openai")
    if method == "llama":
        return summarise_with_llama(transcription)
    elif method == "openai":
        return summarise_with_openai(transcription)
    else:
        raise ValueError(f"Unknown summarisation method: '{method}'. Use 'llama' or 'openai'.")
