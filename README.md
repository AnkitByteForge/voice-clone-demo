# 🎙️ Voice Clone - Lightweight TTS with Pocket TTS

A lightweight, **high-performance voice cloning system** using **Pocket TTS** from Kyutai Labs for real-time speech synthesis with **minimal latency and memory footprint**.

## ✨ Features

- **⚡ Ultra-Fast**: 2.3x+ real-time speed factor (generates speech faster than real-time!)
- **🎯 Voice Cloning**: Clone any voice from reference audio samples (2-10 seconds)
- **🧠 Lightweight**: Minimal memory usage, runs on CPU or GPU
- **🔊 High Quality**: Professional-grade speech synthesis with natural prosody
- **🚀 Simple CLI**: Easy command-line interface with Python wrapper
- **⚙️ Flexible**: Batch processing, custom voices, and programmatic API
- **💻 Cross-Platform**: Works on Windows, Linux, macOS
- **📦 No Dependencies Hell**: Self-contained, minimal requirements

## 📊 Performance Metrics

| Metric | Performance |
|--------|-------------|
| Speed | 2.3x faster than real-time |
| Memory | Works on CPU with <500MB RAM |
| Latency | ~1.3 seconds per sentence |
| Model Size | Efficient, downloads on first use |

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/voice-clone-demo.git
cd voice-clone-demo

# Create and activate virtual environment
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Using the CLI (Recommended for Quick Testing)

The simplest way to use Pocket TTS voice cloning:

```bash
# Basic synthesis (uses the default voice)
pocket-tts generate --text "Hello, this is Pocket TTS!" --output-path output.wav

# Clone a specific voice from reference audio
pocket-tts generate \
    --text "Hi, I'm calling regarding your insurance policy renewal." \
    --voice sample.wav \
    --output-path greeting.wav

# Real-time server for quick testing multiple voices
pocket-tts serve
```

**Example Output:**
```
INFO: Encoding audio prompt took 2297 ms
INFO: Prompting audio took 375 ms
INFO: Prompting text took 92 ms
INFO: Average generation step time: 30 ms
INFO: Generated: 3040 ms of audio in 1312 ms so 2.32x faster than real-time ⚡
INFO: Results written in greeting.wav
```

### Using Python API

For programmatic access and batch processing:

```python
from voice_clone import VoiceCloner

# Initialize with your reference voice
cloner = VoiceCloner(reference_voice="sample.wav")

# Synthesize a single sentence
result = cloner.synthesize(
    "Hi, I'm calling regarding your insurance policy renewal.",
    output_path="greeting.wav"
)

# Check the results
print(result)
# Output: {
#   'output_path': 'greeting.wav',
#   'success': True,
#   'generation_time': '1312ms',
#   'audio_duration': '3040ms',
#   'rtf': '2.32x',
#   'step_time': '30ms',
#   'encoding_time': '2297ms'
# }
```

### Batch Processing

```python
from voice_clone import VoiceCloner

cloner = VoiceCloner(reference_voice="sample.wav")

# Synthesize multiple texts
texts = [
    "First sentence to synthesize.",
    "Second sentence with different emotion.",
    "Third sentence for demonstration."
]

output_files = cloner.batch_synthesize(
    texts,
    output_dir="batch_outputs",
    prefix="speech"
)
```

### Python Wrapper CLI

```bash
# Single synthesis with reference voice
python voice_clone.py \
    "Hi, I'm calling regarding your insurance policy renewal." \
    --voice sample.wav \
    --output greeting.wav

# Batch synthesis from text file
python voice_clone.py --batch texts.txt --voice sample.wav
```

## 📊 About Pocket TTS

**Pocket TTS** is a state-of-the-art lightweight TTS engine from [Kyutai Labs](https://x.com/kyutai_labs):

- Built specifically for **ultra-low latency and efficient inference**
- Achieves **2.3x+ real-time speed** on standard hardware
- Supports **voice cloning** from short reference audio clips
- **Model automatically downloads** from HuggingFace on first use
- Available under **Research License** from Kyutai

### Voice Cloning How It Works

1. **Load Reference Voice**: Provide any voice sample (2-10 seconds recommended)
2. **Extract Voice Characteristics**: Pocket TTS analyzes prosody, pitch, and tone
3. **Apply to New Text**: The learned characteristics are applied when synthesizing new text

**Tips for Best Results:**
- Use clear, high-quality reference audio
- Keep reference samples short (5-10 seconds)
- Avoid excessive background noise
- Use neutral tone in reference for maximum adaptability

## ⚙️ Advanced Usage

### Custom Reference Voices

```python
from voice_clone import VoiceCloner

# Initialize without a voice
cloner = VoiceCloner()

# Set reference voice later
cloner.set_reference_voice("custom_speaker.wav")

# Synthesize with that voice
cloner.synthesize("Your text here", output_path="output.wav")

# Switch to a different voice
cloner.set_reference_voice("another_speaker.wav")
cloner.synthesize("Different voice!", output_path="output2.wav")
```

### Real-time Server Mode

For testing multiple voices and prompts quickly:

```bash
# Start the Pocket TTS server (interactive)
pocket-tts serve

# Then in browser or client:
# POST to http://localhost:8000/tts
# with JSON: {"text": "Your text", "voice": "path/to/voice.wav"}
```

### Monitoring Synthesis Performance

The wrapper captures detailed timing information:

```python
result = cloner.synthesize("Your text", "output.wav")

print(f"Generation time: {result['generation_time']}")
print(f"Real-time factor: {result['rtf']}")
print(f"Encoding time: {result['encoding_time']}")
print(f"Step time: {result['step_time']}")
```

## 📁 Project Structure

```
voice-clone-demo/
├── voice_clone.py          # Python wrapper for Pocket TTS
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .gitignore             # Git ignore patterns
│
├── sample.wav             # Example reference voice (your original audio)
├── sample.safetensors     # Pre-downloaded model weights (optional)
│
├── Generated Examples:
├── greeting.wav           # "Hi, I'm calling regarding your insurance policy renewal."
├── verification.wav       # Example verification message
├── expressive.wav         # Example with expressive tone
├── long_test.wav         # Longer text example
└── tts_output.wav        # Generic output example
```

## 🔧 Advanced Usage

### Custom Reference Voices

```python
from voice_clone import VoiceCloner

# Initialize without a voice
cloner = VoiceCloner()

# Set reference voice later
cloner.set_reference_voice("custom_speaker.wav")

# Synthesize with that voice
cloner.synthesize("Your text here", output_path="output.wav")

# Switch to a different voice
cloner.set_reference_voice("another_speaker.wav")
cloner.synthesize("Different voice!", output_path="output2.wav")
```

### Real-time Server Mode

For testing multiple voices and prompts quickly:

```bash
# Start the Pocket TTS server (interactive)
pocket-tts serve

# Then in browser or client:
# POST to http://localhost:8000/tts
# with JSON: {"text": "Your text", "voice": "path/to/voice.wav"}
```

### Monitoring Synthesis Performance

The wrapper captures detailed timing information:

```python
result = cloner.synthesize("Your text", "output.wav")

print(f"Generation time: {result['generation_time']}")
print(f"Real-time factor: {result['rtf']}")
print(f"Encoding time: {result['encoding_time']}")
print(f"Step time: {result['step_time']}")
```

## 📈 Performance Benchmarks

Real-world performance from Pocket TTS:

```
Generated: 3040 ms of audio in 1312 ms = 2.32x faster than real-time ⚡

Breakdown:
├── Encoding audio prompt:    2297 ms
├── Prompting audio:          375 ms  
├── Prompting text:           92 ms
└── Average generation step:  30 ms per step
```

**What this means:**
- Generates 3 seconds of speech in just 1.3 seconds
- Encoding the reference voice is the slowest part (~2.3s first time)
- Subsequent generations are faster

## 🐛 Troubleshooting

### Pocket TTS Not Installed

```bash
# Make sure virtual environment is activated, then:
pip install pocket-tts
```

### Model Download Issues

First run downloads the model from HuggingFace (~500MB). If it fails:

```bash
# Try again - temporary network issues
pocket-tts generate --text "test" --output-path test.wav

# Or download manually via HuggingFace
# Models are cached in ~/.cache/huggingface/
```

### Voice Cloning Not Working Well

**Check your reference audio:**
- Is it actually WAV format? (Try: `pocket-tts generate --text "hi" --voice sample.wav`)
- Is it clear without background noise?
- Try a 5-10 second sample from the middle of the audio
- Ensure the voice characteristics are distinct

**Example commands to test:**
```bash
# Test with default voice
pocket-tts generate --text "Hello world" --output-path test.wav

# Test with specific reference
pocket-tts generate --text "Hello world" --voice sample.wav --output-path test.wav

# Check if reference file is readable
file sample.wav  # Should show: RIFF (little-endian) data, WAVE audio
```

## 📦 Dependencies

Core dependencies:
- **pocket-tts**: Lightweight TTS engine from Kyutai Labs
- **torch**: Deep learning framework (automatically installed by pocket-tts)
- **transformers**: HuggingFace model hub integration
- **numpy**: Numerical computing
- **scipy**: Scientific computing
- **librosa**: Audio processing (optional, for advanced analysis)

Full list available in [requirements.txt](requirements.txt) - install all with `pip install -r requirements.txt`

## 📜 License

This project is provided as-is for educational and research purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 🔗 Resources

- **[Pocket TTS on GitHub](https://github.com/kyutai-labs/pocketsphinx)**: Original project
- **[Kyutai Labs](https://x.com/kyutai_labs)**: Follow for updates and improvements
- **[HuggingFace Models](https://huggingface.co/kyutai)**: Pre-trained models

## 💬 Support

For issues, questions, or suggestions, please open an GitHub issue on this repository.

---

**Made with ❤️ for lightweight, efficient voice synthesis**
