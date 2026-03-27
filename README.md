# Voice Clone Demo (Pocket TTS)

This project is a simple voice cloning demo using Pocket TTS.

- Original reference voice: sample.wav
- Generated examples: greeting.wav, verification.wav, expressive.wav, long_test.wav

## What this project does

It takes text input, uses sample.wav as the reference voice, and generates a new audio file in the same voice style.

It also reports timing details such as:
- core generation latency
- full end-to-end latency (actual wait time)
- audio duration
- real-time factor (speed compared to real-time)
- voice encoding time

Note: voice encoding is setup time for the reference sample and can be larger than generation time.

## Setup

1. Create and activate virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\\venv\\Scripts\\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

## Fastest way (Pocket TTS CLI)

```powershell
pocket-tts generate --text "Hi, I am calling regarding your insurance policy renewal." --voice sample.wav --output-path greeting.wav
```

You will see logs like generation time and real-time factor in terminal.

## Interactive mode (recommended)

Run:

```powershell
python voice_clone.py
```

It will ask:
- reference voice path (default: sample.wav)
- input text
- output filename

If you type only a name like `hi`, the script now saves it as `hi.wav` automatically.

Then it generates audio and prints latency and speed stats.

## One-line mode

```powershell
python voice_clone.py "This is a verification call" --voice sample.wav --output verification.wav
```

## Batch mode

Create a text file (for example texts.txt) with one line per sentence.

Run:

```powershell
python voice_clone.py --batch texts.txt --voice sample.wav
```

Outputs are written to batch_outputs/.

## Notes

- Keep reference audio clean for better output quality.
- sample.wav should be your original voice.
- If pocket-tts command is not found, activate venv and reinstall dependencies.
