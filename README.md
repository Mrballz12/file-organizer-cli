# File Organizer CLI

A simple Python command-line tool that organizes messy folders (like `Downloads`)
by automatically sorting files into category subfolders based on their file type —
`Images`, `Documents`, `Videos`, `Audio`, `Archives`, `Code`, `Executables`, and `Other`.

## Why

Most people's Downloads folder is chaos. This script scans a directory and tidies
it up in seconds, with a dry-run mode so you can preview changes before anything moves.

## Features

- Sorts files into type-based folders automatically
- `--dry-run` flag to preview changes without moving anything
- `--recursive` flag to also organize files in subdirectories
- Handles filename collisions safely (never overwrites an existing file)
- Skips files that are already correctly sorted (safe to run multiple times)
- No external dependencies — pure Python standard library

## Requirements

- Python 3.8+

## Installation

```bash
git clone https://github.com/<your-username>/file-organizer-cli.git
cd file-organizer-cli
```

No `pip install` needed — it only uses the Python standard library.

## Usage

Organize a folder:

```bash
python organizer.py ~/Downloads
```

Preview what would happen first (recommended):

```bash
python organizer.py ~/Downloads --dry-run
```

Also sort files inside subfolders:

```bash
python organizer.py ~/Downloads --recursive
```

### Example output

```
Moved: vacation.jpg -> Images/vacation.jpg
Moved: invoice.pdf -> Documents/invoice.pdf
Moved: song.mp3 -> Audio/song.mp3

--- Summary ---
Audio: 1 file(s)
Documents: 1 file(s)
Images: 1 file(s)
```

## File categories

| Category    | Extensions                                                             |
|-------------|-------------------------------------------------------------------------|
| Images      | .jpg .jpeg .png .gif .bmp .svg .webp .heic                              |
| Documents   | .pdf .doc .docx .txt .md .odt .rtf .xlsx .pptx .csv                     |
| Videos      | .mp4 .mkv .mov .avi .webm .flv                                          |
| Audio       | .mp3 .wav .flac .aac .ogg .m4a                                          |
| Archives    | .zip .rar .7z .tar .gz .bz2                                             |
| Code        | .py .js .ts .java .c .cpp .html .css .json .sh                         |
| Executables | .exe .msi .apk .dmg .deb                                                |
| Other       | anything not listed above                                               |

## Running tests

```bash
pip install pytest
python -m pytest tests/ -v
```

## Project structure

```
file-organizer-cli/
├── organizer.py          # Main CLI script
├── tests/
│   └── test_organizer.py # Unit tests (pytest)
├── README.md
├── LICENSE
└── .gitignore
```

## Possible future improvements

- Config file to customize categories/extensions
- Undo command to reverse the last organize run
- GUI wrapper

## License

MIT — see [LICENSE](LICENSE).
