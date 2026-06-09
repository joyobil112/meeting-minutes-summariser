"""
formatter.py
Saves the generated meeting minutes to a markdown file in the outputs/ folder.
"""

import os
from datetime import datetime
from pathlib import Path


def save_minutes(minutes: str, audio_filename: str, output_dir: str = "outputs") -> str:
    """
    Save meeting minutes to a .md file.

    Args:
        minutes:        The markdown-formatted minutes string.
        audio_filename: The source audio file path (used to derive the output filename).
        output_dir:     Directory to save the output file.

    Returns:
        The path to the saved file.
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    base_name = Path(audio_filename).stem
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_filename = f"{base_name}_minutes_{timestamp}.md"
    output_path = os.path.join(output_dir, output_filename)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(minutes)

    print(f"[Formatter] Minutes saved to: {output_path}")
    return output_path


def print_minutes(minutes: str) -> None:
    """Print the minutes to the terminal."""
    print("\n" + "=" * 60)
    print("MEETING MINUTES")
    print("=" * 60)
    print(minutes)
    print("=" * 60 + "\n")
