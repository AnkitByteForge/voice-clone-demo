"""Lightweight voice cloning with Pocket TTS CLI.

Run without arguments for interactive mode:
    python voice_clone.py
"""

import os
import re
import subprocess
from datetime import datetime
from typing import List, Optional


class VoiceCloner:
    """Simple wrapper around Pocket TTS CLI with timing parsing."""

    def __init__(self, reference_voice: Optional[str] = None):
        self.reference_voice = reference_voice
        self._validate_reference_voice()

    def _validate_reference_voice(self) -> None:
        """Validate that reference voice file exists."""
        if self.reference_voice and not os.path.exists(self.reference_voice):
            raise FileNotFoundError(f"Reference voice not found: {self.reference_voice}")

    def set_reference_voice(self, audio_path: str) -> None:
        """Set or change the reference voice file."""
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")

        self.reference_voice = audio_path
        print(f"Reference voice: {audio_path}")

    def synthesize(self, text: str, output_path: str = "output.wav") -> dict:
        """Generate speech audio and return parsed latency statistics."""
        output_path = _ensure_wav_extension(output_path)
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        print(f"Generating: \"{text[:60]}{'...' if len(text) > 60 else ''}\"")

        cmd = [
            "pocket-tts",
            "generate",
            "--text",
            text,
            "--output-path",
            output_path,
        ]

        if self.reference_voice:
            cmd.extend(["--voice", self.reference_voice])

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)

            output_text = result.stderr + result.stdout
            stats = self._parse_timings(output_text)

            print(f"Saved: {output_path}")
            print(f"Core generation latency: {stats.get('generation_time', 'N/A')}")
            print(f"Audio length: {stats.get('audio_duration', 'N/A')}")
            print(f"Speed (RTF): {stats.get('rtf', 'N/A')} faster than real-time")
            if stats.get("encoding_time"):
                print(f"Voice encoding: {stats['encoding_time']}")
            if stats.get("prompt_audio_time"):
                print(f"Audio prompt time: {stats['prompt_audio_time']}")
            if stats.get("prompt_text_time"):
                print(f"Text prompt time: {stats['prompt_text_time']}")
            if stats.get("step_time"):
                print(f"Avg generation step: {stats['step_time']}")
            if stats.get("pipeline_time"):
                print(f"Full end-to-end latency: {stats['pipeline_time']}")

            return {
                "output_path": output_path,
                "success": True,
                **stats
            }
        
        except subprocess.CalledProcessError as e:
            print(f"Error: {e.stderr}")
            raise RuntimeError(f"Pocket TTS synthesis failed: {e.stderr}")
        except FileNotFoundError:
            raise RuntimeError(
                "Pocket TTS not found. Install with: pip install pocket-tts"
            )

    def batch_synthesize(
        self, texts: List[str], output_dir: str = "outputs", prefix: str = "tts"
    ) -> list:
        """Synthesize multiple lines from a list of texts."""
        os.makedirs(output_dir, exist_ok=True)
        output_paths = []

        print(f"Batch synthesizing {len(texts)} lines...")
        print("=" * 60)

        for i, text in enumerate(texts, 1):
            output_path = os.path.join(output_dir, f"{prefix}_{i:03d}.wav")
            try:
                self.synthesize(text, output_path)
                output_paths.append(output_path)
            except Exception as e:
                print(f"Skipping item {i}: {e}")

        print("=" * 60)
        print(f"Completed: {len(output_paths)}/{len(texts)} files generated")
        return output_paths

    @staticmethod
    def _parse_timings(output_text: str) -> dict:
        """Parse latency stats from Pocket TTS logs."""
        stats = {}

        gen_match = re.search(r"Generated: ([\d.]+) ms of audio in ([\d.]+) ms", output_text)
        if gen_match:
            audio_ms, real_ms = float(gen_match.group(1)), float(gen_match.group(2))
            stats["generation_time"] = f"{real_ms:.0f}ms"
            stats["audio_duration"] = f"{audio_ms:.0f}ms"
            stats["rtf"] = f"{audio_ms/real_ms:.2f}x"

        step_match = re.search(r"Average generation step time: ([\d.]+) ms", output_text)
        if step_match:
            stats["step_time"] = f"{float(step_match.group(1)):.0f}ms"

        encode_match = re.search(r"Encoding audio prompt took ([\d.]+) ms", output_text)
        if encode_match:
            stats["encoding_time"] = f"{float(encode_match.group(1)):.0f}ms"

        prompt_audio_match = re.search(r"Prompting audio took ([\d.]+) ms", output_text)
        if prompt_audio_match:
            stats["prompt_audio_time"] = f"{float(prompt_audio_match.group(1)):.0f}ms"

        prompt_text_match = re.search(r"Prompting text took ([\d.]+) ms", output_text)
        if prompt_text_match:
            stats["prompt_text_time"] = f"{float(prompt_text_match.group(1)):.0f}ms"

        # End-to-end estimate: setup stages + generation time.
        total = 0.0
        for key in (
            "encoding_time",
            "prompt_audio_time",
            "prompt_text_time",
            "generation_time",
        ):
            value = stats.get(key)
            if value and value.endswith("ms"):
                total += float(value[:-2])
        if total > 0:
            stats["pipeline_time"] = f"{total:.0f}ms"

        return stats


def _default_output_name() -> str:
    """Generate a readable output filename based on current time."""
    return f"output_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"


def _ensure_wav_extension(path: str) -> str:
    """Ensure output filename ends with .wav when user provides a bare name."""
    root, ext = os.path.splitext(path)
    if not ext:
        return f"{path}.wav"
    return path


def _interactive_mode() -> None:
    """Prompt user for text/voice/output and synthesize one file."""
    print("Interactive mode: Pocket TTS voice cloning")
    print("Press Enter to use defaults shown in [brackets].")

    default_voice = "sample.wav"
    voice = input(f"Reference voice path [{default_voice}]: ").strip() or default_voice
    if not os.path.exists(voice):
        raise FileNotFoundError(
            f"Reference voice not found: {voice}. Put your original sample voice in this path first."
        )

    text = input("Input text to speak: ").strip()
    if not text:
        raise ValueError("Text cannot be empty.")

    default_out = _default_output_name()
    output = input(f"Output file name [{default_out}]: ").strip() or default_out
    output = _ensure_wav_extension(output)

    cloner = VoiceCloner(reference_voice=voice)
    cloner.synthesize(text, output_path=output)


def main():
    """CLI entrypoint with normal args and interactive default mode."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Lightweight Voice Cloning with Pocket TTS"
    )
    parser.add_argument("text", nargs="?", help="Text to synthesize")
    parser.add_argument(
        "--voice", "-v", help="Path to reference voice audio", required=False
    )
    parser.add_argument(
        "--output", "-o", default="output.wav", help="Output file path"
    )
    parser.add_argument(
        "--batch", "-b", help="Path to text file with one sentence per line"
    )
    parser.add_argument(
        "--interactive",
        "-i",
        action="store_true",
        help="Run interactive prompts for voice, text, and output",
    )

    args = parser.parse_args()

    if args.interactive or (not args.text and not args.batch):
        _interactive_mode()
        return

    cloner = VoiceCloner(reference_voice=args.voice or "sample.wav")

    if args.batch:
        if not os.path.exists(args.batch):
            print(f"Error: Batch file not found: {args.batch}")
            return

        with open(args.batch, "r") as f:
            texts = [line.strip() for line in f if line.strip()]

        cloner.batch_synthesize(texts, output_dir="batch_outputs")
    else:
        if not args.text:
            raise ValueError("Text is required unless using --batch or --interactive.")
        cloner.synthesize(args.text, output_path=args.output)


if __name__ == "__main__":
    main()
