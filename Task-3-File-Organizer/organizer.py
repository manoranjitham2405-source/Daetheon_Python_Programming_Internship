
import os
import shutil

# File Organizer - Datheon Internship Task 3

EXTENSIONS = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".java", ".c", ".cpp", ".html", ".css", ".js"],
    "Audio": [".mp3", ".wav", ".aac"],
}

def organize_files(folder_path):

    if not os.path.isdir(folder_path):
        print("Error: Folder does not exist!")
        return

    moved = 0
    skipped = 0

    print("\nStarting file organization...\n")

    try:
        for filename in os.listdir(folder_path):

            source = os.path.join(folder_path, filename)

            # Skip folders
            if not os.path.isfile(source):
                continue

            extension = os.path.splitext(filename)[1].lower()

            category = "Others"

            for folder, extensions in EXTENSIONS.items():
                if extension in extensions:
                    category = folder
                    break

            destination_folder = os.path.join(folder_path, category)

            try:
                os.makedirs(destination_folder, exist_ok=True)

                destination = os.path.join(
                    destination_folder, filename
                )

                # Prevent overwriting existing files
                if os.path.exists(destination):
                    name, ext = os.path.splitext(filename)
                    counter = 1

                    while os.path.exists(destination):
                        new_name = f"{name}_{counter}{ext}"
                        destination = os.path.join(
                            destination_folder, new_name
                        )
                        counter += 1

                shutil.move(source, destination)
                print(f"Moved: {filename} -> {category}")
                moved += 1

            except PermissionError:
                print(f"Permission denied: {filename}")
                skipped += 1

            except Exception as error:
                print(f"Could not move {filename}: {error}")
                skipped += 1

    except PermissionError:
        print("Permission denied: Cannot access this folder.")
        return

    print("\n===== ORGANIZATION SUMMARY =====")
    print("Files moved:", moved)
    print("Files skipped:", skipped)
    print("Organization completed!")


# Main program
print("================================")
print("       FILE ORGANIZER")
print("================================")

folder_path = input("Enter folder path: ").strip()

organize_files(folder_path)
