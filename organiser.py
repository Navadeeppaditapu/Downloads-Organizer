from pathlib import Path
import shutil
import json


TARGET_FOLDER = Path.home()/"Downloads"
MANIFEST_PATH = Path(__file__).resolve().with_name("organizer_history.json")


file_categories = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",

    ".pdf": "Documents",
    ".docx": "Documents",
    ".doc": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".csv": "Documents",
    ".pptx": "Documents",

    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",

    ".mp3": "Audio",
    ".wav": "Audio",

    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",

    ".exe": "Applications",
    ".msi": "Applications"
}

def load_history():
    if MANIFEST_PATH.exists():
        with open(MANIFEST_PATH, "r") as file:
            return json.load(file)

    return []

def save_history(history):
    with open(MANIFEST_PATH, "w") as file:
        json.dump(history, file, indent=4) 

def organize_files():
    if not TARGET_FOLDER.exists():
        print(f"Target folder '{TARGET_FOLDER}' does not exist.")
        return

    print("-------------------- Files Organizer --------------------")
    print("1.Preview Mode")
    print("2.Actual Mode")
    input_choice= input("Enter your choice: ")

    if input_choice=="1":
        PREVIEW_MODE =True
    elif input_choice=="2":
        PREVIEW_MODE =False
    else:
        print("Invalid choice.")
        exit()

    script_path= Path(__file__).resolve()

    moved_count=0
    preview_count=0
    error_count=0

    history = load_history()

    for file in list(TARGET_FOLDER.iterdir()):
        if not file.is_file():
            continue

        if file.resolve() in (script_path, MANIFEST_PATH.resolve()):
            continue

        file_extension= file.suffix.lower()
        
        folder = file_categories.get(file_extension, "Others")

        destination_folder= TARGET_FOLDER/folder

        if not PREVIEW_MODE:
            destination_folder.mkdir(parents=True,exist_ok=True)

        
        destination_file= destination_folder/file.name

        counter =1
        while destination_file.exists():
            destination_file= destination_folder/f"{file.stem}_{counter}{file_extension}"
            counter += 1

        if PREVIEW_MODE:
            print(f"{file.name} ---> {folder} folder")
            preview_count += 1

        else:
            try:
                shutil.move(file, destination_file)

                history.append({
                    "original": str(file.resolve()),
                    "destination": str(destination_file.resolve())
                })
                save_history(history)

                print(f"Moved: {file.name}--> {folder} folder")
                moved_count += 1

            except OSError as error:
                print(f"[ERROR] Could not move {file.name}: {error}")
                error_count += 1

    print("\n---------- SUMMARY ----------")

    if PREVIEW_MODE:
        print("Preview completed. No files were moved.")
        print("Files that would be organized:", preview_count)

    else:
        print("Files moved successfully:", moved_count)

    print("Errors:", error_count)

def undo_organization():
    history= load_history()
    if not history:
        print("No history found.")
        return

    remaining_history= []

    for record in reversed(history):
        original= Path(record["original"])
        destination= Path(record["destination"])

        if not destination.is_file():
            print(f"Destination file not found: {destination}")
            remaining_history.append(record)
            continue

        if original.exists():
            print(f"Original file already exists: {original}")
            remaining_history.append(record)
            continue

        try:
            shutil.move(destination, original)
            print(f"Restored: {destination.name} --> {original}")

        except OSError as error:
            print(f"[ERROR] Could not restore {destination.name}: {error}")
            remaining_history.append(record)

    save_history(list(reversed(remaining_history)))

    for folder_name in set(file_categories.values())|{"Others"}:
        folder_path= TARGET_FOLDER/folder_name
        if folder_path.is_dir():
            try:
                folder_path.rmdir()
                print(f"Removed empty folder: {folder_path}")
            except OSError:
                print(f'[ERROR] Could not remove the folder. It may not be empty')

    print("\nUndo operation completed.")
    

if __name__ == "__main__":
    print("-------------------- Files Organizer --------------------")
    print("1.Organize Files")
    print("2.Undo Organization")
    choice= input("Enter your choice: ")

    if choice=="1":
        organize_files()

    elif choice=="2":
        undo_organization()

    else:
        print("Invalid choice.")


