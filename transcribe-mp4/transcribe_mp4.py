"""
Transcribe an .mp4 file locally with Whisper on local machine.

This script:
    1. Accepts an input video file path.
    2. Loads a Whisper model.
    3. Transcribes the file.
    4. Writes the transcription output as a plain text .txt file.

How to run:
    venv/bin/python transcribe_mp4.py /path/to/video.mp4
    or
    venv/bin/python transcribe_mp4.py "~/path/to/a video with spaces.mp4"

Use a specific Whisper model:
    venv/bin/python transcribe_mp4.py /path/to/video.mp4 --model base

Use a specific language code:
    venv/bin/python transcribe_mp4.py /path/to/video.mp4 --language en

Use both model and language:
    venv/bin/python transcribe_mp4.py /path/to/video.mp4 --model base --language en
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import whisper


def parse_cli_args() -> argparse.Namespace:
    """Parse command-line arguments for the transcription script.

    The function defines and parses the command-line interface. It does not
    validate whether the input file exists, load Whisper, transcribe audio, or
    write the transcript file.

    Returns:
        argparse.Namespace: Parsed command-line arguments containing:
            input_file: Path to the input media file as a string.
            model: Whisper model name to load.
            language: Optional language code to pass to Whisper.
    """
    parser = argparse.ArgumentParser(
        description="Transcribe an MP4 file with Whisper."
    )

    parser.add_argument(
        "input_file",
        help="Path to the .mp4 file.",
    )

    parser.add_argument(
        "--model",
        default="turbo",
        help="Whisper model to use, such as tiny, base, small, medium, large, or turbo.",
    )

    parser.add_argument(
        "--language",
        default=None,
        help="Optional language code, such as en, ja, or fr. Omit for auto-detect.",
    )

    return parser.parse_args()


def resolve_file_path(file_path: str) -> Path:
    """Resolve a user-provided file path to an absolute path.

    The function expands a leading tilde, resolves relative path components,
    and returns an absolute Path object. It does not check whether the file
    exists or validate the file extension.

    Args:
        file_path: File path provided by the user.

    Returns:
        Path: Absolute resolved path.
    """
    return Path(file_path).expanduser().resolve()


def path_exists(path: Path) -> bool:
    """Check whether a path exists.

    This function performs only an existence check. It does not print errors,
    inspect the file type, or validate whether the file can be processed by
    Whisper.

    Args:
        path: Path to check.

    Returns:
        bool: True if the path exists, otherwise False.
    """
    return path.exists()


def has_mp4_extension(path: Path) -> bool:
    """Check whether a path has an .mp4 extension.

    The function checks only the file suffix. It does not inspect the file's
    actual media container format or verify whether the file is playable.

    Args:
        path: Path to inspect.

    Returns:
        bool: True if the file extension is .mp4, otherwise False.
    """
    return path.suffix.lower() == ".mp4"


def validate_input_file(input_path: Path) -> bool:
    """Validate the input file before transcription.

    This function checks whether the input path exists and warns when the file
    extension is not .mp4. A non-.mp4 file does not cause validation failure.

    Args:
        input_path: Resolved input file path.

    Returns:
        bool: True if the input file exists, otherwise False.
    """
    if not path_exists(input_path):
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        return False

    if not has_mp4_extension(input_path):
        print(
            f"Warning: expected an .mp4 file, got: {input_path.suffix}",
            file=sys.stderr,
        )

    return True


def load_model(model_name: str) -> Any:
    """Load a Whisper model by name.

    This function loads and returns the Whisper model. It does not transcribe
    files or write the transcript file.

    Args:
        model_name: Name of the Whisper model to load.

    Returns:
        Any: Loaded Whisper model object returned by whisper.load_model().
    """
    print(f"Loading Whisper model: {model_name}")
    return whisper.load_model(model_name)


def transcribe_media_file(
    model: Any,
    input_path: Path,
    language: str | None,
) -> dict[str, Any]:
    """Transcribe a media file using a loaded Whisper model.

    This function performs only the transcription step. It does not load the
    model, validate the input path, or write the transcript file.

    Args:
        model: Loaded Whisper model object.
        input_path: Path to the media file to transcribe.
        language: Optional language code to pass to Whisper. Use None to allow
            Whisper to auto-detect the language.

    Returns:
        dict[str, Any]: Transcription result returned by the Whisper model.
    """
    print(f"Transcribing: {input_path}")

    return model.transcribe(
        str(input_path),
        language=language,
        verbose=False,
    )


def extract_transcript_text(result: dict[str, Any]) -> str:
    """Extract plain transcript text from a Whisper result.

    This function retrieves only the text field from the transcription result.
    If the text field is missing, it returns an empty string.

    Args:
        result: Transcription result returned by Whisper.

    Returns:
        str: Plain transcription text.
    """
    return str(result.get("text", ""))


def create_transcript_path(input_path: Path) -> Path:
    """Create the output path for the transcript text file.

    This function replaces the input file's final suffix with .txt. For example,
    /videos/demo.mp4 becomes /videos/demo.txt.

    Args:
        input_path: Path to the input media file.

    Returns:
        Path: Output path for the transcript text file.
    """
    return input_path.with_suffix(".txt")


def write_transcript_file(path: Path, text: str) -> None:
    """Write plain transcript text to a UTF-8 file.

    This function writes only transcript text. It trims leading and trailing
    whitespace and appends one final newline.

    Args:
        path: Output file path.
        text: Transcript text to write.
    """
    path.write_text(text.strip() + "\n", encoding="utf-8")


def transcribe_and_save_transcript(
    input_path: Path,
    model_name: str,
    language: str | None,
) -> Path:
    """Transcribe a media file and save the plain text transcript.

    This function coordinates model loading, transcription, transcript text
    extraction, output path creation, and transcript file writing. It assumes
    the input path has already been validated.

    Args:
        input_path: Resolved path to the input media file.
        model_name: Name of the Whisper model to load.
        language: Optional language code to use during transcription.

    Returns:
        Path: Path to the saved transcript text file.
    """
    model = load_model(model_name)
    result = transcribe_media_file(model, input_path, language)

    transcript_text = extract_transcript_text(result)
    transcript_path = create_transcript_path(input_path)

    write_transcript_file(transcript_path, transcript_text)

    return transcript_path


def main() -> int:
    """Run the command-line transcription program.

    This function coordinates argument parsing, input validation, transcription,
    and user-facing completion output. It returns an integer process status code
    instead of calling sys.exit() directly.

    Returns:
        int: Zero when transcription completes successfully, or one when the
        input file does not exist.
    """
    args = parse_cli_args()

    input_path = resolve_file_path(args.input_file)

    if not validate_input_file(input_path):
        return 1

    transcript_path = transcribe_and_save_transcript(
        input_path=input_path,
        model_name=args.model,
        language=args.language,
    )

    print("Done.")
    print(f"Text: {transcript_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())