# Voice-to-Text Meeting Minutes Summariser

Transcribes an audio recording of a meeting and generates structured minutes in markdown — including a summary, discussion points, takeaways, and action items.

Supports two pipelines:
- **OpenAI** — `gpt-4o-mini-transcribe` + `gpt-4o-mini` (fast, no GPU needed)
- **Open-source** — `openai/whisper-medium.en` + `LLaMA 3.2 3B Instruct` (4-bit quantised, requires a CUDA GPU)

---

## Project structure

```
meeting-minutes-summariser/
├── audio/              # Drop your .mp3 / .wav files here
├── outputs/            # Generated markdown minutes appear here
├── models/             # HuggingFace model cache (auto-populated)
├── src/
│   ├── transcriber.py  # Audio → text (Whisper or OpenAI)
│   ├── summariser.py   # Transcript → minutes (LLaMA or OpenAI)
│   ├── formatter.py    # Saves minutes to outputs/
│   ├── utils.py        # Config loading, validation helpers
│   └── __init__.py
├── main.py             # CLI entry point
├── config.yaml         # Model and path settings
├── .env.example        # Copy to .env and add your keys
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone and enter the project

```bash
git clone <your-repo-url>
cd meeting-minutes-summariser
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API keys

```bash
cp .env.example .env
```

Open `.env` and fill in:

```
OPENAI_API_KEY=sk-...
HF_TOKEN=hf_...          # Only needed for the open-source pipeline
```

### 5. Configure your pipeline

Open `config.yaml` and set:

```yaml
transcription_method: openai    # 'openai' or 'whisper'
summarisation_method: openai    # 'openai' or 'llama'
```

---

## Usage

Place your audio file in the `audio/` folder, then run:

```bash
# Full pipeline: transcribe + summarise + save
python main.py --audio audio/your_meeting.mp3

# Transcription only (no summarisation)
python main.py --audio audio/your_meeting.mp3 --transcribe-only

# Print minutes to terminal, don't save to file
python main.py --audio audio/your_meeting.mp3 --no-save
```

Minutes are saved to `outputs/` as `<filename>_minutes_<timestamp>.md`.

---

## Sample audio

You can use the Denver City Council extract from the original notebook:  
https://drive.google.com/file/d/1N_kpSojRR5RYzupz6nqM8hMSoEF_R7pU/view?usp=sharing

Download it, rename it to `denver_extract.mp3`, and place it in `audio/`.

---# meeting-minutes-summariser
