
from src.organizer import organize_directory

if __name__ == "__main__":
    folder_path = input("Enter your test Downloads folder path: ")

    result = organize_directory(folder_path)

    print("\n========== ORGANIZATION REPORT ==========")
    print(f"Total files: {result['total_files']}")
    print(f"Moved files: {result['moved_files']}")
    print(f"Skipped files: {result['skipped_files']}")

    print("\nMoved files:")
    for file in result["moved"]:
        print(f"  {file['filename']} -> {file['category']}")

    print("\nSkipped files:")
    for filename in result["skipped"]:
        print(f"  {filename}")

    print("\nErrors:")
    for error in result["errors"]:
        print(f"  {error['filename']}: {error['error']}")

    print("=========================================")
