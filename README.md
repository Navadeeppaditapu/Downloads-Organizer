# Downloads Folder Organizer

A Python-based tool that automatically organizes
files in the Downloads folder into categories.

## Features

- Automatically categorizes files by extension.
- Preview mode to see changes before moving files.
- Actual mode to organize files.
- Maintains movement history using JSON.
- Undo functionality to restore files.
- Handles filename collisions.

## Technologies Used

- Python
- pathlib
- shutil
- json

## Installation and Usage

### Prerequisites
- Python 3 installed on your system.
- No external Python packages are required.

### Getting Started

1. Clone this repository or download it as a ZIP file.
2. Open the extracted project folder in your terminal.
3. Run the following command:

```bash
python organiser.py
```

On Windows, you can also use `py organiser.py`. On macOS/Linux, use `python3 organiser.py`.

### Using the Organizer

1. Select **Organize Files** from the main menu.
2. Choose **Preview Mode** to see which files will be organized without moving them.
3. Choose **Actual Mode** to move files into their respective categories.
4. Select **Undo Organization** from the main menu to restore previously organized files.

**Note:** The organizer operates on the Downloads folder of the user running the program. Always use Preview Mode before organizing files.

## Safety

Use Preview Mode before organizing files.
Since this is operating on your Downloads folder test the preview mode first.
Test Undo functionality with sample files first.

## Future Improvements

- Improved collision handling.
- Better error handling.
- More file categories.
- Automated testing.
