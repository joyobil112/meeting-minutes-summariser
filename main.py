"""
main.py
Entry point for the Voice-to-Text Meeting Minutes Summariser.

Usage:
    python main.py --audio audio/your_meeting.mp3
    python main.py --audio audio/your_meeting.mp3 --transcribe-only
    python main.py --audio audio/your_meeting.mp3 --no-save
"""

import argparse
import sys
import os

# Allow running from the project root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from src.transcriber import transcribe
from src.summariser import summarise
from src.formatter import save_minutes, print_minutes
from src.utils import validate_audio_file


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate structured meeting minutes from an audio recording."
    )
    parser.add_argument(
        "--audio",
        required=True,
        help="Path to the audio file (e.g. audio/meeting.mp3)",
    )
    parser.add_argument(
        "--transcribe-only",
        action="store_true",
        help="Only transcribe the audio; skip summarisation.",
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Print minutes to terminal but do not save to file.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    audio_path = args.audio

    # Validate the input file
    validate_audio_file(audio_path)

    # Step 1: Transcribe
    print(f"\n--- Step 1: Transcribing '{audio_path}' ---")
    transcription = transcribe(audio_path)

    if args.transcribe_only:
        print("\n--- Transcription ---")
        print(transcription)
        return

    # Step 2: Summarise
    print("\n--- Step 2: Generating meeting minutes ---")
    minutes = summarise(transcription)

    # Step 3: Output
    print_minutes(minutes)

    if not args.no_save:
        save_minutes(minutes, audio_path)


if __name__ == "__main__":
    main()
