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
git clone https://github.com/Mrballz12/file-organizer-cli.git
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