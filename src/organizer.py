
import os
import shutil


FILE_CATEGORIES = {
    "Images": {
        ".jpg", ".jpeg", ".png", ".gif",
        ".bmp", ".webp", ".svg", ".tiff"
    },
    "Docs": {
        ".pdf", ".doc", ".docx", ".txt",
        ".ppt", ".pptx", ".xls", ".xlsx",
        ".csv", ".odt", ".rtf"
    },
    "Videos": {
        ".mp4", ".avi", ".mkv", ".mov",
        ".wmv", ".flv", ".webm", ".mpeg"
    },
    "Audio": {
        ".mp3", ".wav", ".aac", ".flac",
        ".ogg", ".m4a", ".wma"
    },
    "Archives": {
        ".zip", ".rar", ".7z", ".tar",
        ".gz", ".bz2"
    },
    "Code": {
        ".py", ".js", ".html", ".css",
        ".java", ".cpp", ".c", ".cs",
        ".php", ".ts", ".jsx", ".tsx",
        ".json", ".xml", ".sql", ".sh"
    }
}


def get_file_category(filename: str):
    """Return the category based on the file extension."""
    extension = os.path.splitext(filename)[1].lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return None


def get_unique_destination(
    destination_path: str,
    reserved_paths: set = None
) -> str:
    """Generate a unique path without overwriting existing files."""

    if reserved_paths is None:
        reserved_paths = set()

    if (
        not os.path.exists(destination_path)
        and os.path.normcase(destination_path) not in reserved_paths
    ):
        return destination_path

    directory = os.path.dirname(destination_path)
    filename = os.path.basename(destination_path)
    name, extension = os.path.splitext(filename)

    counter = 1

    while True:
        new_filename = f"{name}_{counter}{extension}"
        new_path = os.path.join(directory, new_filename)

        if (
            not os.path.exists(new_path)
            and os.path.normcase(new_path) not in reserved_paths
        ):
            return new_path

        counter += 1


def organize_directory(directory: str, preview: bool = False) -> dict:
    """
    Recursively organize supported files into category folders.

    Preview mode displays planned actions without moving files
    or creating destination folders.
    """

    if not isinstance(directory, (str, os.PathLike)):
        raise TypeError("Directory must be a valid path.")

    if not isinstance(preview, bool):
        raise TypeError("Preview must be a boolean.")

    directory = os.path.abspath(directory)

    if not os.path.exists(directory):
        raise FileNotFoundError(
            f"Directory does not exist: {directory}"
        )

    if not os.path.isdir(directory):
        raise NotADirectoryError(
            f"Path is not a directory: {directory}"
        )

    summary = {
        "preview": preview,
        "total_files": 0,
        "moved_files": 0,
        "planned_files": 0,
        "skipped_files": 0,
        "errors": [],
        "moved": [],
        "planned": [],
        "skipped": []
    }

    reserved_paths = set()

    # Walk through the directory and its subdirectories.
    for current_root, dirs, files in os.walk(directory):

        # Do not scan category folders created by this organizer.
        if os.path.normcase(current_root) == os.path.normcase(directory):
            dirs[:] = [
                folder for folder in dirs
                if folder not in FILE_CATEGORIES
            ]

        for filename in files:

            source_path = os.path.join(current_root, filename)
            summary["total_files"] += 1

            category = get_file_category(filename)

            if category is None:
                summary["skipped_files"] += 1
                summary["skipped"].append(filename)
                continue

            try:
                destination_folder = os.path.join(
                    directory, category
                )

                destination_path = os.path.join(
                    destination_folder, filename
                )

                destination_path = get_unique_destination(
                    destination_path,
                    reserved_paths
                )

                reserved_paths.add(
                    os.path.normcase(destination_path)
                )

                if preview:
                    summary["planned_files"] += 1
                    summary["planned"].append({
                        "filename": filename,
                        "category": category,
                        "destination": destination_path
                    })

                else:
                    os.makedirs(destination_folder, exist_ok=True)

                    shutil.move(source_path, destination_path)

                    summary["moved_files"] += 1
                    summary["moved"].append({
                        "filename": filename,
                        "category": category,
                        "destination": destination_path
                    })

            except (OSError, shutil.Error) as error:
                summary["errors"].append({
                    "filename": filename,
                    "error": str(error)
                })

    return summary
