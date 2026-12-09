# SmartFile Organizer

A Python-based file organization tool that automatically sorts files into categorized folders based on their extensions.

Developed as part of the **Python Development Internship at Synent Technologies**.

## Project Overview

SmartFile Organizer helps users keep their directories clean and organized by automatically identifying file types and moving them into appropriate folders.

The application is designed with simplicity, reliability, and safe file handling in mind.

## Features

- **Automatic File Organization:** Sorts files into folders according to their extensions.
- **File Categorization:** Supports images, documents, videos, audio files, archives, and code files.
- **Recursive Organization:** Scans files inside nested subdirectories.
- **Preview Mode:** Displays the planned file operations without moving files.
- **Duplicate Name Handling:** Prevents overwriting existing files by generating unique filenames (e.g., `report_1.pdf`).
- **Unsupported File Detection:** Identifies and skips unsupported file types.
- **Error Handling:** Handles invalid paths and file operation errors.
- **Organization Summary:** Reports moved files, skipped files, and errors.

## Technologies Used

- Python 3
- OS module
- Shutil module
- Pytest

## Project Structure

```text
P2-synent-task5-file-organizer-rahma/
│
├── src/
│   ├── __init__.py
│   ├── organizer.py
│   └── main.py
│
├── tests/
│   └── test_organizer.py
│
├── Downloads/
│   └── (sample files for testing)
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/RahmaFkh24/synent-task5-file-organizer-rahma
cd P2-synent-task5-file-organizer-rahma
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application from the project root directory:

```bash
python -m src.main
```

Follow the instructions displayed in the terminal to select the directory you want to organize and the operation mode.

The application supports previewing planned operations before applying changes.

## Supported File Categories

| Category | Examples |
|---|---|
| Images | JPG, JPEG, PNG, GIF, SVG, WEBP |
| Documents | PDF, DOCX, TXT, PPTX, XLSX, CSV |
| Videos | MP4, AVI, MKV, MOV, WEBM |
| Audio | MP3, WAV, AAC |
| Archives | ZIP, RAR, TAR, GZ |
| Code | PY, JAVA, JS, HTML, CSS |

## Running Tests

Run the automated test suite:

```bash
python -m pytest tests/test_organizer.py -v
```

The tests cover file categorization, organization, preview mode, duplicate handling, recursive processing, and error handling.

## Learning Objectives

Through this project, I strengthened my practical skills in:

- Python file and directory management.
- File system automation.
- Exception handling.
- Modular software development.
- Recursive algorithms.
- Automated testing with Pytest.
- Git and GitHub version control.

## Internship Project

**Organization:** Synent Technologies  
**Internship:** Python Development Internship  
**Task:** Task 5 – File Organizer  
**Developer:** Rahma Fakhfakh

---

*Built with Python to make file organization simpler, safer, and more efficient.*
