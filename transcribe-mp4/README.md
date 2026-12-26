# MP4 Transcription Script

This script contains a Python script for transcribing an `.mp4` video file locally using Whisper.

The script accepts a video file path, loads a Whisper model, transcribes the media file, and saves the transcription as a plain text `.txt` file.

## What the Script Does

The script performs the following steps:

1. Accepts an input video file path.
2. Loads a Whisper model.
3. Transcribes the input file locally.
4. Writes the transcription output as a `.txt` file.

The `.txt` output file is created in the same directory as the input video file and uses the same base filename.

Example:

```bash
/path/to/video.mp4
```

Creates:

```bash
/path/to/video.txt
```

Example with spaces in the filename:

```bash
~/Desktop/recordings/team meeting.mp4
```

Creates:

```bash
~/Desktop/recordings/team meeting.txt
```

## Python Version Compatibility

This script is pinned to:

```bash
Python 3.13.7
```

The accepted Python version range is:

```bash
Python >=3.10 and <3.15
```

Use Python 3.13.7 when possible because that is the version declared in `.python-version`.

Why this range is used:

- `openai-whisper==20250625` requires Python 3.8 or newer.
- `openai-whisper==20250625` installs `numba` as part of its dependency chain.
- The `numba` dependency can fail on Python 3.15 with an error stating that only Python versions `>=3.10,<3.15` are supported.
- This script uses Python syntax such as `str | None`, which requires Python 3.10 or newer.

Do not use Python 3.8 or Python 3.9 unless the script is changed to avoid Python 3.10+ syntax.

Do not use Python 3.15 or newer unless the dependency chain has been tested and this compatibility range has been updated.

Check your Python version before setup:

```bash
python --version
```

## Important Note About the `venv` Folder

Even if the `venv` folder is committed into this script, developers should not assume that `venv/bin/python` will work on a machine that does not already have a compatible Python installation.

A Python virtual environment is not intended to be a fully portable Python installation. Files inside `venv/bin/` may depend on:

- the Python installation that created the virtual environment;
- absolute paths from the original machine;
- operating-system-specific binaries;
- processor architecture;
- installed system libraries.

Because of this, a committed `venv` folder may work on the machine where it was created, but fail on another developer's machine.

If Python is not installed, install Python 3.13.7 first. Then create or recreate the virtual environment.

## Quick Setup

### 1. Confirm Python is installed

```bash
python --version
```

Expected project version:

```bash
Python 3.13.7
```

Accepted range:

```bash
Python >=3.10 and <3.15
```

### 2. Create the virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

```bash
source venv/bin/activate
```

After activation, `python` and `pip` should point to the virtual environment.

### 4. Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

The `requirements.txt` file should include:

```text
openai-whisper==20250625
```

### 6. Run the script

```bash
python transcribe_mp4.py /path/to/video.mp4
```

## Running Without Activating the Virtual Environment

If you do not activate the virtual environment, prefix Python and pip commands with `venv/bin/`.

Use:

```bash
venv/bin/python
```

instead of:

```bash
python
```

Use:

```bash
venv/bin/pip
```

instead of:

```bash
pip
```

Example setup without activation:

```bash
venv/bin/python --version
venv/bin/python -m pip install --upgrade pip
venv/bin/pip install -r requirements.txt
```

Example run without activation:

```bash
venv/bin/python transcribe_mp4.py /path/to/video.mp4
```

## Running the Script

Run with the default Whisper model configured in the script:

```bash
python transcribe_mp4.py /path/to/video.mp4
```

If the virtual environment is not activated, use:

```bash
venv/bin/python transcribe_mp4.py /path/to/video.mp4
```

If the file path contains spaces, wrap the path in quotes:

```bash
python transcribe_mp4.py "~/path/to/a video with spaces.mp4"
```

Use a specific Whisper model:

```bash
python transcribe_mp4.py /path/to/video.mp4 --model base
```

Use a specific language code:

```bash
python transcribe_mp4.py /path/to/video.mp4 --language en
```

Use both a specific model and language code:

```bash
python transcribe_mp4.py /path/to/video.mp4 --model base --language en
```

## Command-Line Arguments

| Argument | Required | Description |
|---|---:|---|
| `input_file` | Yes | Path to the `.mp4` file to transcribe. |
| `--model` | No | Whisper model to use. Defaults to the model configured in the script. Example: `base`. |
| `--language` | No | Optional language code. Example: `en`. If omitted, Whisper attempts language detection. |

## Output

The script creates one `.txt` file.

The transcript file is saved in the same directory as the input video file and uses the same base filename.

Example command:

```bash
python transcribe_mp4.py ./meeting-recording.mp4
```

Creates:

```bash
./meeting-recording.txt
```

Another example:

```bash
python transcribe_mp4.py /Users/example/Videos/interview.mp4
```

Creates:

```bash
/Users/example/Videos/interview.txt
```

## Troubleshooting

### `numba` fails to install on Python 3.15

If `pip install -r requirements.txt` fails with an error similar to this:

```text
RuntimeError: Cannot install on Python version 3.15.0; only versions >=3.10,<3.15 are supported.
ERROR: Failed to build 'numba' when getting requirements to build wheel
```

The environment is using Python 3.15, which is outside the accepted range for this script.

Check the Python version:

```bash
python --version
```

If a virtual environment already exists, also check:

```bash
venv/bin/python --version
```

If it shows Python 3.15 or newer, remove and recreate the virtual environment with Python 3.13.7:

```bash
rm -rf venv
python --version
python -m venv venv
source venv/bin/activate
python --version
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If your `python` command points to Python 3.15, install Python 3.13.7 first and use that Python executable to recreate the virtual environment.

### Pip cache warning

During installation, you may see this warning:

```text
WARNING: Cache entry deserialization failed, entry ignored
```

This warning means pip ignored a cached entry. It is usually not the main failure. In the known failure above, the real issue is the Python 3.15 incompatibility shown by the `numba` error.

If needed, retry installation without using pip's cache:

```bash
venv/bin/python -m pip install --no-cache-dir -r requirements.txt
```

### The virtual environment does not exist

Check whether the `venv` directory exists:

```bash
ls venv
```

If it does not exist, create it:

```bash
python -m venv venv
```

### A package cannot be imported

If the script fails because a Python package cannot be imported, reinstall the dependencies.

If the virtual environment is activated:

```bash
pip install -r requirements.txt
```

If the virtual environment is not activated:

```bash
venv/bin/pip install -r requirements.txt
```

You can also use Python's pip module directly:

```bash
venv/bin/python -m pip install -r requirements.txt
```
