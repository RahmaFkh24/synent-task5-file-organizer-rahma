
import os

import pytest

from src.organizer import (
    get_file_category,
    get_unique_destination,
    organize_directory
)


def test_image_category():
    assert get_file_category("photo.jpg") == "Images"


def test_document_category():
    assert get_file_category("report.pdf") == "Docs"


def test_video_category():
    assert get_file_category("movie.mp4") == "Videos"


def test_extension_is_case_insensitive():
    assert get_file_category("PHOTO.PNG") == "Images"


def test_unsupported_file():
    assert get_file_category("unknown.xyz") is None


def test_unique_destination(tmp_path):
    existing_file = tmp_path / "report.pdf"
    existing_file.write_text("Existing file")

    result = get_unique_destination(str(existing_file))

    assert os.path.basename(result) == "report_1.pdf"


def test_organize_files(tmp_path):
    # Create sample files
    (tmp_path / "photo.jpg").write_text("image")
    (tmp_path / "report.pdf").write_text("document")
    (tmp_path / "movie.mp4").write_text("video")

    result = organize_directory(str(tmp_path))

    assert result["total_files"] == 3
    assert result["moved_files"] == 3
    assert result["skipped_files"] == 0

    assert (tmp_path / "Images" / "photo.jpg").exists()
    assert (tmp_path / "Docs" / "report.pdf").exists()
    assert (tmp_path / "Videos" / "movie.mp4").exists()


def test_unsupported_files_are_not_moved(tmp_path):
    (tmp_path / "unknown.xyz").write_text("unknown")

    result = organize_directory(str(tmp_path))

    assert result["skipped_files"] == 1
    assert (tmp_path / "unknown.xyz").exists()

def test_existing_file_is_not_overwritten(tmp_path):
    # Existing destination file
    images_folder = tmp_path / "Images"
    images_folder.mkdir()
    (images_folder / "photo.jpg").write_text("old image")

    # New file with the same name
    (tmp_path / "photo.jpg").write_text("new image")

    result = organize_directory(str(tmp_path))

    assert result["moved_files"] == 1
    assert (images_folder / "photo.jpg").read_text() == "old image"
    assert (images_folder / "photo_1.jpg").read_text() == "new image"


def test_invalid_directory(tmp_path):
    invalid_path = tmp_path / "does_not_exist"

    with pytest.raises(FileNotFoundError):
        organize_directory(str(invalid_path))


def test_path_is_not_a_directory(tmp_path):
    file_path = tmp_path / "file.txt"
    file_path.write_text("test")

    with pytest.raises(NotADirectoryError):
        organize_directory(str(file_path))


def test_invalid_path_type():
    with pytest.raises(TypeError):
        organize_directory(123)

def test_preview_mode_does_not_move_files(tmp_path):
    # Arrange
    (tmp_path / "photo.jpg").write_text("image")
    (tmp_path / "report.pdf").write_text("document")
    (tmp_path / "movie.mp4").write_text("video")

    # Act
    result = organize_directory(str(tmp_path), preview=True)

    # Assert
    assert result["preview"] is True
    assert result["total_files"] == 3
    assert result["planned_files"] == 3
    assert result["moved_files"] == 0

    assert (tmp_path / "photo.jpg").exists()
    assert (tmp_path / "report.pdf").exists()
    assert (tmp_path / "movie.mp4").exists()

    assert not (tmp_path / "Images").exists()
    assert not (tmp_path / "Docs").exists()
    assert not (tmp_path / "Videos").exists()


def test_preview_mode_skips_unsupported_files(tmp_path):
    # Arrange
    (tmp_path / "unknown.xyz").write_text("unknown")

    # Act
    result = organize_directory(str(tmp_path), preview=True)

    # Assert
    assert result["skipped_files"] == 1
    assert result["skipped"] == ["unknown.xyz"]
    assert result["planned_files"] == 0

def test_preview_mode_does_not_overwrite_existing_files(tmp_path):
    # Arrange
    images_folder = tmp_path / "Images"
    images_folder.mkdir()

    (images_folder / "photo.jpg").write_text("old image")
    (tmp_path / "photo.jpg").write_text("new image")

    # Act
    result = organize_directory(str(tmp_path), preview=True)

    # Assert
    assert result["planned_files"] == 1
    assert result["moved_files"] == 0

    assert (images_folder / "photo.jpg").read_text() == "old image"
    assert (tmp_path / "photo.jpg").exists()

@pytest.mark.parametrize(
    "filename, expected_category",
    [
        ("song.mp3", "Audio"),
        ("recording.wav", "Audio"),
        ("backup.zip", "Archives"),
        ("compressed.7z", "Archives"),
        ("script.py", "Code"),
        ("website.html", "Code"),
        ("data.json", "Code"),
    ]
)
def test_new_file_categories(filename, expected_category):
    assert get_file_category(filename) == expected_category

def test_organize_files_in_subdirectories(tmp_path):
    # Arrange
    work_folder = tmp_path / "Work"
    personal_folder = tmp_path / "Personal"

    work_folder.mkdir()
    personal_folder.mkdir()

    (work_folder / "report.pdf").write_text("document")
    (work_folder / "script.py").write_text("code")
    (personal_folder / "photo.jpg").write_text("image")

    # Act
    result = organize_directory(str(tmp_path))

    # Assert
    assert result["total_files"] == 3
    assert result["moved_files"] == 3

    assert (tmp_path / "Docs" / "report.pdf").exists()
    assert (tmp_path / "Code" / "script.py").exists()
    assert (tmp_path / "Images" / "photo.jpg").exists()


def test_recursive_preview_mode(tmp_path):
    # Arrange
    nested_folder = tmp_path / "Work"
    nested_folder.mkdir()

    (nested_folder / "report.pdf").write_text("document")

    # Act
    result = organize_directory(str(tmp_path), preview=True)

    # Assert
    assert result["total_files"] == 1
    assert result["planned_files"] == 1
    assert result["moved_files"] == 0

    assert (nested_folder / "report.pdf").exists()
    assert not (tmp_path / "Docs").exists()


def test_recursive_organization_does_not_overwrite(tmp_path):
    # Arrange
    nested_folder = tmp_path / "Work"
    nested_folder.mkdir()

    images_folder = tmp_path / "Images"
    images_folder.mkdir()

    (images_folder / "photo.jpg").write_text("old image")
    (nested_folder / "photo.jpg").write_text("new image")

    # Act
    result = organize_directory(str(tmp_path))

    # Assert
    assert result["moved_files"] == 1
    assert (images_folder / "photo.jpg").read_text() == "old image"
    assert (images_folder / "photo_1.jpg").read_text() == "new image"
