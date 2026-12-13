#!/usr/bin/env python3
"""
File Organizer CLI
-------------------
Scans a target directory and sorts files into subfolders based on their
file extension (e.g. Images, Documents, Videos, Audio, Archives, Code).

Usage:
    python organizer.py /path/to/folder
    python organizer.py /path/to/folder --dry-run
    python organizer.py /path/to/folder --recursive
"""

import argparse
import shutil
import sys
from pathlib import Path

# Extension -> category mapping. Anything not listed goes into "Other".
CATEGORY_MAP = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".heic"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf", ".xlsx", ".pptx", ".csv"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm", ".flv"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "Code": {".py", ".js", ".ts", ".java", ".c", ".cpp", ".html", ".css", ".json", ".sh"},
    "Executables": {".exe", ".msi", ".apk", ".dmg", ".deb"},
}


def build_extension_lookup() -> dict:
    """Flatten CATEGORY_MAP into a single {extension: category} dict."""
    lookup = {}
    for category, extensions in CATEGORY_MAP.items():
        for ext in extensions:
            lookup[ext] = category
    return lookup


def get_category(file_path: Path, lookup: dict) -> str:
    return lookup.get(file_path.suffix.lower(), "Other")


def organize_directory(target_dir: Path, dry_run: bool = False, recursive: bool = False) -> dict:
    """
    Organize files in target_dir into category subfolders.
    Returns a summary dict of {category: count}.
    """
    if not target_dir.exists():
        raise FileNotFoundError(f"Directory not found: {target_dir}")
    if not target_dir.is_dir():
        raise NotADirectoryError(f"Not a directory: {target_dir}")

    lookup = build_extension_lookup()
    summary = {}

    pattern = "**/*" if recursive else "*"
    files = [f for f in target_dir.glob(pattern) if f.is_file()]

    for file_path in files:
        # Skip files that are already inside a category folder we created,
        # to avoid re-sorting on repeated runs.
        if file_path.parent.name in CATEGORY_MAP or file_path.parent.name == "Other":
            if file_path.parent.parent == target_dir or file_path.parent == target_dir:
                pass  # still fine to check below

        category = get_category(file_path, lookup)
        dest_folder = target_dir / category
        dest_path = dest_folder / file_path.name

        # Avoid moving a file that's already in the right place.
        if file_path.parent == dest_folder:
            continue

        summary[category] = summary.get(category, 0) + 1

        if dry_run:
            print(f"[DRY RUN] Would move: {file_path.relative_to(target_dir)} -> {category}/")
            continue

        dest_folder.mkdir(exist_ok=True)

        # Handle name collisions by appending a counter.
        final_dest = dest_path
        counter = 1
        while final_dest.exists():
            final_dest = dest_folder / f"{file_path.stem}_{counter}{file_path.suffix}"
            counter += 1

        shutil.move(str(file_path), str(final_dest))
        print(f"Moved: {file_path.name} -> {category}/{final_dest.name}")

    return summary


def main():
    parser = argparse.ArgumentParser(
        description="Organize files in a directory into category-based subfolders."
    )
    parser.add_argument("directory", help="Path to the directory you want to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would happen without moving any files",
    )
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Also organize files inside subdirectories",
    )
    args = parser.parse_args()

    target_dir = Path(args.directory).expanduser().resolve()

    try:
        summary = organize_directory(target_dir, dry_run=args.dry_run, recursive=args.recursive)
    except (FileNotFoundError, NotADirectoryError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print("\n--- Summary ---")
    if not summary:
        print("No files needed organizing.")
    else:
        for category, count in sorted(summary.items()):
            print(f"{category}: {count} file(s)")


if __name__ == "__main__":
    main()
