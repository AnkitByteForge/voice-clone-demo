# 📝 Pocket TTS Command Reference

## CLI Commands You Can Use

### Basic Voice Cloning

```bash
# Clone voice from reference audio
pocket-tts generate \
    --text "Hi, I'm calling regarding your insurance policy renewal." \
    --voice sample.wav \
    --output-path greeting.wav
```

### Batch Processing

```bash
# Generate multiple sentences (create texts.txt first)
for text in "Hello" "How are you" "This is a test"; do
    pocket-tts generate --text "$text" --voice sample.wav --output-path output.wav
done
```

### Interactive Server Mode

```bash
# Start a local server for quick testing
pocket-tts serve

# Then POST requests to http://localhost:8000/tts
# Example: {"text": "Hello world", "voice": "sample.wav"}
```

## Python Wrapper Usage

### Single Synthesis

```bash
python voice_clone.py \
    "Hi, I'm calling regarding your insurance policy renewal." \
    --voice sample.wav \
    --output greeting.wav
```

### Batch from Text File

Create `texts.txt`:
```
First sentence to synthesize.
Second sentence with different emotion.
Third sentence for demonstration.
```

Then run:
```bash
python voice_clone.py --batch texts.txt --voice sample.wav
```

## Example Output

When you run the command, you'll see:

```
INFO: Loading sentencepiece tokenizer from hf://kyutai/pocket-tts-without-voice-cloning/tokenizer.model
INFO: Loading TTSModel weights from hf://kyutai/pocket-tts/tts_b6369a24.safetensors
INFO: Encoding audio prompt took 2297 ms
INFO: Prompting audio took 375 ms
INFO: Size of the model state for audio prompt: 6 MB
INFO: starting timer now!
INFO: Prompting text took 92 ms
INFO: Average generation step time: 30 ms
INFO: Waiting for mimi decoder to finish took 0 ms
INFO: Generated: 3040 ms of audio in 1312 ms so 2.32x faster than real-time
INFO: Results written in greeting.wav
```

**What this means:**
- ✅ Successfully loaded the tokenizer and model
- ✅ Encoded your reference voice (2297 ms - this happens once)
- ✅ Generated 3 seconds of audio in 1.3 seconds (2.32x real-time!)
- ✅ Saved to greeting.wav

## Your Test Results

Audio files you've already generated:

| File | Command | Result |
|------|---------|--------|
| greeting.wav | "Hi, I'm calling..." | ✅ 2.32x RTF |
| verification.wav | Insurance/verification test | ✅ Generated |
| expressive.wav | Expressive tone test | ✅ Generated |
| long_test.wav | Longer sentence | ✅ Generated |
| tts_output.wav | Generic output | ✅ Generated |

## Tips for Better Results

### Reference Voice Quality

✅ **Good reference voice:**
- Clear, without background noise
- 3-10 seconds long
- Neutral, consistent tone
- High audio quality

❌ **Avoid:**
- Very short clips (<2 seconds)
- Noisy environments
- Multiple speakers
- Extreme emotions

### Generating Diverse Voices

```bash
# Use different reference voices
pocket-tts generate --text "Hello" --voice voice1.wav --output-path out1.wav
pocket-tts generate --text "Hello" --voice voice2.wav --output-path out2.wav

# Or use default voice (no --voice flag)
pocket-tts generate --text "Hello" --output-path default.wav
```

### Model Download

First run downloads ~500MB model from HuggingFace. It's cached in:
- Linux/Mac: `~/.cache/huggingface/`
- Windows: `C:\Users\YourUsername\.cache\huggingface\`

Subsequent runs are faster!

## Environment Setup

```bash
# Activate virtual environment
# Windows:
.\venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Install dependencies (one time)
pip install -r requirements.txt

# Verify installation
python -c "import pocket_tts; print('✅ Pocket TTS installed')"
```

## Next Steps

1. ✅ Test with your voice (sample.wav) - Done!
2. ✅ Generate example outputs - Done!
3. 📤 Push to GitHub - See PUSH_TO_GITHUB.md
4. 🎯 Use with other voices
5. 📦 Deploy as API or application

---

**Questions?** Check the README.md for full documentation!
