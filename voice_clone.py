"""
Lightweight Voice Cloning with Pocket TTS
Fast, low-latency speech synthesis powered by Pocket TTS from Kyutai Labs.
Real-time factor: 2.3x+ (generates speech faster than real-time)
"""

import os
import subprocess
import json
from pathlib import Path
from typing import Optional, List
import re


class VoiceCloner:
    """
    Lightweight voice cloning system using Pocket TTS CLI.
    
    Features:
    - Ultra-fast inference with 2.3x+ real-time speed
    - Voice cloning from short reference audio samples
    - Minimal memory footprint on any device
    - High-quality speech synthesis
    - CLI-based interface for maximum compatibility
    """

    def __init__(self, reference_voice: Optional[str] = None):
        """
        Initialize the voice cloner.

        Args:
            reference_voice: Path to reference voice audio file (WAV format)
        """
        self.reference_voice = reference_voice
        self._validate_reference_voice()

    def _validate_reference_voice(self) -> None:
        """Validate that reference voice file exists."""
        if self.reference_voice and not os.path.exists(self.reference_voice):
            raise FileNotFoundError(f"Reference voice not found: {self.reference_voice}")

    def set_reference_voice(self, audio_path: str) -> None:
        """
        Set a new reference voice for cloning.

        Args:
            audio_path: Path to reference audio file (WAV recommended)
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        self.reference_voice = audio_path
        print(f"✓ Reference voice set: {audio_path}")

    def synthesize(
        self,
        text: str,
        output_path: str = "output.wav",
    ) -> dict:
        """
        Synthesize speech from text using Pocket TTS CLI.

        Args:
            text: Text to synthesize
            output_path: Path to save output audio

        Returns:
            Dictionary with synthesis results and timing
        """
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        print(f"🎤 Synthesizing: \"{text[:60]}{'...' if len(text) > 60 else ''}\"")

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
            
            # Parse timing information from output
            output_text = result.stderr + result.stdout
            stats = self._parse_timings(output_text)
            
            print(f"✓ Saved: {output_path}")
            print(f"  ⏱️ Generation: {stats.get('generation_time', 'N/A')} | "
                  f"RTF: {stats.get('rtf', 'N/A')}")
            
            return {
                "output_path": output_path,
                "success": True,
                **stats
            }
        
        except subprocess.CalledProcessError as e:
            print(f"✗ Error: {e.stderr}")
            raise RuntimeError(f"Pocket TTS synthesis failed: {e.stderr}")
        except FileNotFoundError:
            raise RuntimeError(
                "Pocket TTS not found. Install with: pip install pocket-tts"
            )

    def batch_synthesize(
        self,
        texts: List[str],
        output_dir: str = "outputs",
        prefix: str = "tts",
    ) -> list:
        """
        Synthesize multiple texts efficiently.

        Args:
            texts: List of texts to synthesize
            output_dir: Directory to save outputs
            prefix: Prefix for output filenames

        Returns:
            List of output file paths
        """
        os.makedirs(output_dir, exist_ok=True)
        output_paths = []

        print(f"🎤 Batch synthesizing {len(texts)} utterances...")
        print("=" * 60)

        for i, text in enumerate(texts, 1):
            output_path = os.path.join(output_dir, f"{prefix}_{i:03d}.wav")
            try:
                self.synthesize(text, output_path)
                output_paths.append(output_path)
            except Exception as e:
                print(f"⚠️  Skipping item {i}: {e}")

        print("=" * 60)
        print(f"✓ Batch complete: {len(output_paths)}/{len(texts)} files generated")
        return output_paths

    @staticmethod
    def _parse_timings(output_text: str) -> dict:
        """Parse timing information from Pocket TTS output."""
        stats = {}
        
        # Extract generation time
        gen_match = re.search(r"Generated: ([\d.]+) ms of audio in ([\d.]+) ms", output_text)
        if gen_match:
            audio_ms, real_ms = float(gen_match.group(1)), float(gen_match.group(2))
            stats["generation_time"] = f"{real_ms:.0f}ms"
            stats["audio_duration"] = f"{audio_ms:.0f}ms"
            stats["rtf"] = f"{audio_ms/real_ms:.2f}x"
        
        # Extract step time
        step_match = re.search(r"Average generation step time: ([\d.]+) ms", output_text)
        if step_match:
            stats["step_time"] = f"{float(step_match.group(1)):.0f}ms"
        
        # Extract encoding time
        encode_match = re.search(r"Encoding audio prompt took ([\d.]+) ms", output_text)
        if encode_match:
            stats["encoding_time"] = f"{float(encode_match.group(1)):.0f}ms"
        
        return stats


def main():
    """Example usage of VoiceCloner."""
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

    args = parser.parse_args()

    # Initialize cloner
    cloner = VoiceCloner(reference_voice=args.voice)

    if args.text:
        # Single synthesis
        cloner.synthesize(args.text, output_path=args.output)

    elif args.batch:
        # Batch synthesis
        if not os.path.exists(args.batch):
            print(f"Error: Batch file not found: {args.batch}")
            return
        
        with open(args.batch, "r") as f:
            texts = [line.strip() for line in f if line.strip()]
        
        cloner.batch_synthesize(texts, output_dir="batch_outputs")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
