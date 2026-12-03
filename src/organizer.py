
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


def get_unique_destination(destination_path: str) -> str:
    """Generate a unique path to avoid overwriting existing files."""
    if not os.path.exists(destination_path):
        return destination_path

    directory = os.path.dirname(destination_path)
    filename = os.path.basename(destination_path)
    name, extension = os.path.splitext(filename)

    counter = 1

    while True:
        new_filename = f"{name}_{counter}{extension}"
        new_path = os.path.join(directory, new_filename)

        if not os.path.exists(new_path):
            return new_path

        counter += 1



def organize_directory(directory: str, preview: bool = False) -> dict:
    """
    Organize files into Images, Docs and Videos.

    If preview=True, display planned actions without moving files.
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

    for entry in os.scandir(directory):

        if not entry.is_file():
            continue

        summary["total_files"] += 1

        category = get_file_category(entry.name)

        if category is None:
            summary["skipped_files"] += 1
            summary["skipped"].append(entry.name)
            continue

        try:
            destination_folder = os.path.join(
                directory, category
            )

            destination_path = os.path.join(
                destination_folder, entry.name
            )

            destination_path = get_unique_destination(
                destination_path
            )

            if preview:
                summary["planned_files"] += 1
                summary["planned"].append({
                    "filename": entry.name,
                    "category": category,
                    "destination": destination_path
                })

            else:
                os.makedirs(destination_folder, exist_ok=True)

                shutil.move(entry.path, destination_path)

                summary["moved_files"] += 1
                summary["moved"].append({
                    "filename": entry.name,
                    "category": category,
                    "destination": destination_path
                })

        except (OSError, shutil.Error) as error:
            summary["errors"].append({
                "filename": entry.name,
                "error": str(error)
            })

    return summary

    """
    Organize supported files into Images, Docs and Videos.

    Unsupported files and subdirectories remain untouched.
    """
    if not isinstance(directory, (str, os.PathLike)):
        raise TypeError("Directory must be a valid path.")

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
        "total_files": 0,
        "moved_files": 0,
        "skipped_files": 0,
        "errors": [],
        "moved": [],
        "skipped": []
    }

    for entry in os.scandir(directory):

        if not entry.is_file():
            continue

        summary["total_files"] += 1

        category = get_file_category(entry.name)

        if category is None:
            summary["skipped_files"] += 1
            summary["skipped"].append(entry.name)
            continue

        try:
            destination_folder = os.path.join(
                directory, category
            )

            os.makedirs(destination_folder, exist_ok=True)

            destination_path = os.path.join(
                destination_folder, entry.name
            )

            destination_path = get_unique_destination(
                destination_path
            )

            shutil.move(entry.path, destination_path)

            summary["moved_files"] += 1
            summary["moved"].append({
                "filename": entry.name,
                "category": category,
                "destination": destination_path
            })

        except (OSError, shutil.Error) as error:
            summary["errors"].append({
                "filename": entry.name,
                "error": str(error)
            })

    return summary