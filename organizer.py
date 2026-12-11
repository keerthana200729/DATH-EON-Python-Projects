import os
import shutil
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

# Source directory
SOURCE = Path.home() / "FileOrganizerTest"

# File extension mapping
FILE_TYPES = {
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".java", ".c", ".cpp"]
}

def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category
    return "Others"


def organize_files():
    moved = 0
    failed = 0

    if not SOURCE.is_dir():
        logging.error("Source folder not found!")
        return

    for entry in os.scandir(SOURCE):

        if not entry.is_file(follow_symlinks=False):
            continue

        file = Path(entry.path)
        category = get_category(file.suffix.lower())

        try:
            destination = SOURCE / category
            destination.mkdir(exist_ok=True)

            target = destination / file.name
            count = 1

            # Handle duplicate filenames
            while target.exists():
                target = destination / (
                    f"{file.stem}_{count}{file.suffix}"
                )
                count += 1

            shutil.move(str(file), str(target))

            logging.info(f"Moved {file.name} to {category}")
            moved += 1

        except (PermissionError, OSError) as error:
            logging.error(f"Failed: {file.name} - {error}")
            failed += 1

    print("\n===== EXECUTION SUMMARY =====")
    print("Files moved:", moved)
    print("Files failed:", failed)
    print("Total processed:", moved + failed)


if __name__ == "__main__":
    organize_files()