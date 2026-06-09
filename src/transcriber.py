"""
transcriber.py
Handles audio-to-text transcription.
Supports two options:
  1. Open-source: Whisper via HuggingFace Transformers (requires GPU)
  2. OpenAI: gpt-4o-mini-transcribe (requires OPENAI_API_KEY)
"""

import torch
from transformers import pipeline
from openai import OpenAI
from utils import load_config

config = load_config()


def transcribe_with_whisper(audio_path: str) -> str:
    """Transcribe audio using openai/whisper-medium.en via HuggingFace."""
    print(f"[Whisper] Loading model: {config['whisper_model']}")
    pipe = pipeline(
        "automatic-speech-recognition",
        model=config["whisper_model"],
        dtype=torch.float16,
        device="cuda",
        return_timestamps=True,
    )
    result = pipe(audio_path)
    transcription = result["text"]
    print("[Whisper] Transcription complete.")
    return transcription


def transcribe_with_openai(audio_path: str) -> str:
    """Transcribe audio using OpenAI's audio transcription API."""
    import os
    api_key = os.getenv("OPENAI_API_KEY")
    client = OpenAI(api_key=api_key)

    print(f"[OpenAI] Transcribing with model: {config['audio_model']}")
    with open(audio_path, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model=config["audio_model"],
            file=audio_file,
            response_format="text",
        )
    print("[OpenAI] Transcription complete.")
    return transcription


def transcribe(audio_path: str) -> str:
    """
    Transcribe audio using the method set in config.yaml.
    Options: 'whisper' or 'openai'
    """
    method = config.get("transcription_method", "openai")
    if method == "whisper":
        return transcribe_with_whisper(audio_path)
    elif method == "openai":
        return transcribe_with_openai(audio_path)
    else:
        raise ValueError(f"Unknown transcription method: '{method}'. Use 'whisper' or 'openai'.")
