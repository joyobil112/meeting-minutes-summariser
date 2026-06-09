"""
utils.py
Shared utility functions: config loading, environment setup, path helpers.
"""

import os
import yaml
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root automatically
load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")


def load_config(config_path: str = None) -> dict:
    """Load settings from config.yaml."""
    if config_path is None:
        config_path = Path(__file__).resolve().parent.parent / "config.yaml"
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def validate_audio_file(audio_path: str) -> None:
    """Raise an error if the audio file doesn't exist or has an unsupported format."""
    path = Path(audio_path)
    if not path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")
    supported = {".mp3", ".wav", ".m4a", ".ogg", ".flac", ".webm"}
    if path.suffix.lower() not in supported:
        raise ValueError(f"Unsupported audio format '{path.suffix}'. Supported: {supported}")
