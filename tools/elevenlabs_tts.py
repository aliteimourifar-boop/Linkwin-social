#!/usr/bin/env python3
"""Reusable ElevenLabs Text-to-Speech helper for LinkWin Trading (@linkwinco_fa / @linkwinco_en).

Loads ELEVENLABS_API_KEY from /workspace/Linkwin-social/.env via python-dotenv before
instantiating the official ElevenLabs Python SDK client. Never prints or embeds keys.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ENV_PATH = REPO_ROOT / ".env"

# Load project .env into process environment before creating the ElevenLabs client.
load_dotenv(dotenv_path=DEFAULT_ENV_PATH, override=False)

from elevenlabs import ElevenLabs, VoiceSettings  # noqa: E402

DEFAULT_VOICE_ID = "VRh7JKjRinXloWyY9m6H"  # Behdad (Persian)
DEFAULT_MODEL_ID = "eleven_v3"
DEFAULT_OUTPUT_FORMAT = "mp3_44100_128"


def synthesize(
    text: str,
    output_path: str | Path,
    *,
    voice_id: str = DEFAULT_VOICE_ID,
    model_id: str = DEFAULT_MODEL_ID,
    output_format: str = DEFAULT_OUTPUT_FORMAT,
    language_code: Optional[str] = None,
    stability: Optional[float] = None,
    similarity_boost: Optional[float] = None,
    style: Optional[float] = None,
    speed: Optional[float] = None,
    env_path: Optional[str | Path] = None,
) -> Path:
    """Synthesize speech with ElevenLabs and write the audio bytes to output_path."""
    if env_path is not None:
        load_dotenv(dotenv_path=Path(env_path), override=False)

    client = ElevenLabs()

    voice_settings_kwargs = {}
    if stability is not None:
        voice_settings_kwargs["stability"] = stability
    if similarity_boost is not None:
        voice_settings_kwargs["similarity_boost"] = similarity_boost
    if style is not None:
        voice_settings_kwargs["style"] = style
    if speed is not None:
        voice_settings_kwargs["speed"] = speed

    kwargs = {
        "text": text,
        "voice_id": voice_id,
        "model_id": model_id,
        "output_format": output_format,
    }
    if language_code:
        kwargs["language_code"] = language_code
    if voice_settings_kwargs:
        kwargs["voice_settings"] = VoiceSettings(**voice_settings_kwargs)

    audio_stream = client.text_to_speech.convert(**kwargs)

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("wb") as f:
        for chunk in audio_stream:
            if chunk:
                f.write(chunk)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthesize speech via ElevenLabs SDK.")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--text", help="Text to synthesize.")
    src.add_argument("--text-file", help="Path to UTF-8 text file to synthesize.")
    parser.add_argument("--output", "-o", required=True, help="Output audio file path (.mp3 / .wav).")
    parser.add_argument("--voice-id", default=DEFAULT_VOICE_ID, help=f"Voice ID (default: {DEFAULT_VOICE_ID}).")
    parser.add_argument("--model-id", default=DEFAULT_MODEL_ID, help=f"Model ID (default: {DEFAULT_MODEL_ID}).")
    parser.add_argument("--output-format", default=DEFAULT_OUTPUT_FORMAT, help=f"Output format (default: {DEFAULT_OUTPUT_FORMAT}).")
    parser.add_argument("--language-code", default=None, help="Optional ISO 639-1 language code.")
    parser.add_argument("--stability", type=float, default=None)
    parser.add_argument("--similarity-boost", type=float, default=None)
    parser.add_argument("--style", type=float, default=None)
    parser.add_argument("--speed", type=float, default=None)
    args = parser.parse_args()

    text = args.text if args.text is not None else Path(args.text_file).read_text(encoding="utf-8").strip()
    out = synthesize(
        text=text,
        output_path=args.output,
        voice_id=args.voice_id,
        model_id=args.model_id,
        output_format=args.output_format,
        language_code=args.language_code,
        stability=args.stability,
        similarity_boost=args.similarity_boost,
        style=args.style,
        speed=args.speed,
    )
    print(f"Wrote {out} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
