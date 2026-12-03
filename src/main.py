
from src.organizer import organize_directory


if __name__ == "__main__":

    folder_path = input(
        "Enter your test Downloads folder path: "
    )

    choice = input(
        "Choose mode (1 = Preview, 2 = Organize): "
    ).strip()

    if choice not in ("1", "2"):
        print("Invalid choice. Please choose 1 or 2.")
        raise SystemExit(1)

    preview = choice == "1"

    result = organize_directory(
        folder_path,
        preview=preview
    )

    print("\n========== ORGANIZATION REPORT ==========")

    print(f"Mode: {'PREVIEW' if preview else 'EXECUTION'}")
    print(f"Total files: {result['total_files']}")

    if preview:
        print(f"Files to organize: {result['planned_files']}")

        print("\nPlanned actions:")
        for file in result["planned"]:
            print(
                f"  {file['filename']} -> {file['category']}"
            )

    else:
        print(f"Moved files: {result['moved_files']}")

        print("\nMoved files:")
        for file in result["moved"]:
            print(
                f"  {file['filename']} -> {file['category']}"
            )

    print(f"\nSkipped files: {result['skipped_files']}")

    for filename in result["skipped"]:
        print(f"  {filename}")

    print(f"\nErrors: {len(result['errors'])}")

    for error in result["errors"]:
        print(f"  {error['filename']}: {error['error']}")

    print("=========================================")
