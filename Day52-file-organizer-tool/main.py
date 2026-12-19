# Day 52 - File Organizer Tool
# Concept: Review Project - a real automation script that sorts files into
# folders based on their file type, combining Day10's file handling,
# pathlib, and dictionary lookups into a practical, genuinely useful tool.

import os
import shutil
from pathlib import Path

# --- Mapping file extensions to folder names ---
FILE_TYPE_FOLDERS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"],
}


def get_category_for_extension(extension):
    for category, extensions in FILE_TYPE_FOLDERS.items():
        if extension.lower() in extensions:
            return category
    return "Other"   # anything not matched goes into a catch-all folder


def create_demo_files(folder_path):
    # --- Creating some sample files so this script has something to organize ---
    # (in real use, you'd point this at an actual messy folder, like Downloads)
    demo_files = [
        "photo1.jpg", "photo2.png", "report.pdf", "notes.txt",
        "song.mp3", "video.mp4", "archive.zip", "script.py",
        "mystery_file.xyz",
    ]

    for filename in demo_files:
        file_path = folder_path / filename
        file_path.write_text(f"Demo content for {filename}")

    print(f"Created {len(demo_files)} demo files in {folder_path}")


def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        print(f"Folder '{folder_path}' does not exist.")
        return

    moved_count = 0
    skipped_count = 0

    # --- Looping through every item in the folder ---
    for item in folder.iterdir():
        # --- Skip directories - we only organize FILES, not folders ---
        if item.is_dir():
            skipped_count += 1
            continue

        extension = item.suffix   # e.g. ".jpg" from "photo1.jpg"
        category = get_category_for_extension(extension)

        # --- Creating the destination folder if it doesn't exist yet ---
        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)   # exist_ok avoids an error if it's already there

        destination_path = destination_folder / item.name

        # --- Handling a naming conflict - don't silently overwrite an existing file ---
        if destination_path.exists():
            base_name = item.stem
            counter = 1
            while destination_path.exists():
                new_name = f"{base_name}_{counter}{extension}"
                destination_path = destination_folder / new_name
                counter += 1

        # --- shutil.move() actually moves the file ---
        shutil.move(str(item), str(destination_path))
        print(f"Moved: {item.name} -> {category}/{destination_path.name}")
        moved_count += 1

    print(f"\nDone. Moved {moved_count} files, skipped {skipped_count} folders.")


def show_organization_summary(folder_path):
    folder = Path(folder_path)
    print(f"\n--- Folder structure of '{folder_path}' ---")

    for category_folder in sorted(folder.iterdir()):
        if category_folder.is_dir():
            file_count = len(list(category_folder.iterdir()))
            print(f"{category_folder.name}/ ({file_count} files)")


# ============================================================
# Demo run - using a safe test folder instead of a real one
# ============================================================
demo_folder = Path("demo_messy_folder")
demo_folder.mkdir(exist_ok=True)

print("--- Setting up a demo messy folder ---")
create_demo_files(demo_folder)

print("\n--- Organizing the demo folder ---")
organize_folder(demo_folder)

show_organization_summary(demo_folder)


# ============================================================
# Interactive part: organize a real folder of your choice
# ============================================================
print("\n--- Organize your own folder ---")
print("WARNING: this will actually move files. Test on a copy/backup folder first.")
user_folder = input("Enter the full path to a folder to organize (or press Enter to skip): ")

if user_folder.strip():
    confirm = input(f"Are you sure you want to organize '{user_folder}'? (yes/no): ")
    if confirm.lower() == "yes":
        organize_folder(user_folder)
        show_organization_summary(user_folder)
    else:
        print("Cancelled.")
else:
    print("Skipped - demo folder organization above is complete.")