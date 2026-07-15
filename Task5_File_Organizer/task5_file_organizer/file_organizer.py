"""
Task 5: File Organizer
------------------------
Automatically organizes files in a target directory into sub-folders
based on their file type (Images, Docs, Videos, Music, Archives, Others).

Modules used: os, shutil
"""

import os
import shutil

# Map file extensions to category folder names
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff"],
    "Docs": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".xls", ".ppt", ".pptx", ".csv", ".md"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Music": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".json"],
}


def get_category(extension: str) -> str:
    """Return the category folder name for a given file extension."""
    extension = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def organize_directory(target_dir: str, dry_run: bool = False) -> dict:
    """
    Organize all files in target_dir into category sub-folders.

    Args:
        target_dir: Path to the directory to organize.
        dry_run: If True, only prints what WOULD happen without moving files.

    Returns:
        A summary dict of {category: count_of_files_moved}
    """
    if not os.path.isdir(target_dir):
        raise NotADirectoryError(f"'{target_dir}' is not a valid directory.")

    summary = {}

    # os.listdir gives us everything in the folder (files + sub-folders)
    for item_name in os.listdir(target_dir):
        item_path = os.path.join(target_dir, item_name)

        # Skip sub-directories - we only organize files
        if os.path.isdir(item_path):
            continue

        # Skip this script itself if run from inside the target folder
        if item_name == os.path.basename(__file__):
            continue

        _, extension = os.path.splitext(item_name)
        category = get_category(extension)

        category_folder = os.path.join(target_dir, category)

        if not dry_run:
            os.makedirs(category_folder, exist_ok=True)
            destination = os.path.join(category_folder, item_name)

            # Avoid overwriting existing files with the same name
            destination = _get_unique_path(destination)

            shutil.move(item_path, destination)

        summary[category] = summary.get(category, 0) + 1
        action = "Would move" if dry_run else "Moved"
        print(f"{action}: {item_name}  -->  {category}/")

    return summary


def _get_unique_path(path: str) -> str:
    """If a file already exists at `path`, append a number to make it unique."""
    if not os.path.exists(path):
        return path

    base, ext = os.path.splitext(path)
    counter = 1
    new_path = f"{base}_{counter}{ext}"
    while os.path.exists(new_path):
        counter += 1
        new_path = f"{base}_{counter}{ext}"
    return new_path


def print_summary(summary: dict) -> None:
    print("\n--- Organization Summary ---")
    if not summary:
        print("No files found to organize.")
        return
    total = 0
    for category, count in summary.items():
        print(f"{category:10s}: {count} file(s)")
        total += count
    print(f"{'Total':10s}: {total} file(s)")


def main():
    print("=== File Organizer ===")
    target_dir = input("Enter the folder path to organize (leave blank for current folder): ").strip()

    if target_dir == "":
        target_dir = os.getcwd()

    dry_run_input = input("Run in preview mode first? (y/n): ").strip().lower()
    dry_run = dry_run_input == "y"

    try:
        summary = organize_directory(target_dir, dry_run=dry_run)
        print_summary(summary)

        if dry_run:
            confirm = input("\nProceed with actually moving these files now? (y/n): ").strip().lower()
            if confirm == "y":
                summary = organize_directory(target_dir, dry_run=False)
                print_summary(summary)
            else:
                print("No files were moved.")
    except NotADirectoryError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
