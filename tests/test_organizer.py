"""
Tests for organizer.py

Run with:
    python -m pytest tests/
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from organizer import get_category, build_extension_lookup, organize_directory


def test_get_category_image():
    lookup = build_extension_lookup()
    assert get_category(Path("photo.jpg"), lookup) == "Images"


def test_get_category_unknown_extension():
    lookup = build_extension_lookup()
    assert get_category(Path("file.xyz123"), lookup) == "Other"


def test_get_category_case_insensitive():
    lookup = build_extension_lookup()
    assert get_category(Path("PHOTO.JPG"), lookup) == "Images"


def test_organize_directory_moves_files(tmp_path):
    (tmp_path / "a.jpg").write_text("fake image")
    (tmp_path / "b.pdf").write_text("fake pdf")
    (tmp_path / "c.mp3").write_text("fake audio")

    summary = organize_directory(tmp_path)

    assert (tmp_path / "Images" / "a.jpg").exists()
    assert (tmp_path / "Documents" / "b.pdf").exists()
    assert (tmp_path / "Audio" / "c.mp3").exists()
    assert summary == {"Images": 1, "Documents": 1, "Audio": 1}


def test_organize_directory_dry_run_does_not_move(tmp_path):
    (tmp_path / "a.jpg").write_text("fake image")

    organize_directory(tmp_path, dry_run=True)

    # File should still be in the original location.
    assert (tmp_path / "a.jpg").exists()
    assert not (tmp_path / "Images").exists()


def test_organize_directory_missing_folder_raises():
    import pytest

    with pytest.raises(FileNotFoundError):
        organize_directory(Path("/nonexistent/folder/xyz"))


def test_organize_directory_handles_name_collision(tmp_path):
    (tmp_path / "a.jpg").write_text("first")
    organize_directory(tmp_path)

    # Add a new file with the same name, organize again.
    (tmp_path / "a.jpg").write_text("second")
    organize_directory(tmp_path)

    assert (tmp_path / "Images" / "a.jpg").exists()
    assert (tmp_path / "Images" / "a_1.jpg").exists()
