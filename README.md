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

## How to Run

1. Clone this repository.
2. Open the project folder.
3. Run:

   python organizer.py

## Safety

Use Preview Mode before organizing files.
Test Undo functionality with sample files first.

## Future Improvements

- Improved collision handling.
- Better error handling.
- More file categories.
- Automated testing.