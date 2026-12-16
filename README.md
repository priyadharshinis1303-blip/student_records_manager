# Student Records Manager

## About the Project

A menu-driven Python application for managing student records and courses.
This project is the Week 1 assignment for Yuvaa Academy's Python Full Stack Development program.

## Features

- Add, list, search, update and delete students.
- Add and list courses.
- Enroll students in courses and prevent duplicate enrollment.
- Save and load records using a JSON file.
- Validate numeric input, names, and record IDs.
- Remove a deleted student's enrollment from all courses.

## How to Run

Python 3 is required. No external packages are needed.

Open a terminal inside the project folder and create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

If activation is restricted, use `venv\Scripts\python.exe main.py` directly.

On macOS or Linux:

```bash
source venv/bin/activate
```

Run the application:

```bash
python main.py
```

Choose an option from 1 to 8 or enter 0 to exit. Changes are saved automatically.

## Project Files

- models.py: Record, Student and Course classes using inheritance.
- storage.py: JSON saving and loading functions.
- main.py: Menu, input validation, and student/course operations.
- data.json: Persistent student and course information.
- test_models.py: Model and enrollment tests.
- test_storage.py: JSON storage tests.
- test_main.py: End-to-end menu and persistence tests.

## Testing

Run all tests with:

```bash
python -m unittest discover -v
```

Tests use temporary data files, so they do not overwrite the real student records.

## Student Details

Name: PRIYADHARSHINI S

Roll Number: 37

## Technology Used

- Python 3
- JSON
- Object-oriented programming
- Python unittest
