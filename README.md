<div align="center">    
<img src="image.png" width=100 />
</div>

# <div align="center"> Files Automation </div>

A simple Qt-based file browser built with PySide6. This app helps you navigate directories, display files and folders, and remember the currently selected directory.

</br>
<div align="center">    
<img src="Screenshot 2026-07-31 004753.png"  />

</div>

## Features

- Browse directories using a file selector
- Display folders and files in separate lists
- Navigate into folders by selecting them
- Go back to the parent folder using a fixed ".." entry
- Remember the currently selected folder and update the UI

## Requirements

- Python 3.13 or newer
- PySide6

## Installation

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install pyside6
   ```

## Running the App

Run the main application:

```powershell
python main.py
```

## Project Structure

- `main.py` - Application entry point and main window logic
- `ui/design.py` - Auto-generated Qt UI layout
- `design.ui` - Qt Designer source file for the UI
- `pyproject.toml` - Project metadata and dependencies

## Current Behavior

- The app starts in the current working directory
- The selected folder name is shown in the UI header
- Clicking `Open` opens a directory chooser dialog
- Folder entries are shown in the left list and file entries in the right list
- Selecting `..` navigates to the parent directory

## Future Enhancements

These are potential next steps:

- Create new files
- Open and read file contents
- Delete selected files
- Select multiple files at once
- Filter files by extension or name
- Add search functionality
- Persist the last opened location between sessions

## Notes

This is an early version of the app and is intended as a starting point for file management features.
