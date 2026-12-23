# CGPA and SGPA Calculator

A desktop application built with Python and Tkinter to calculate Semester Grade Point Average (SGPA) and Cumulative Grade Point Average (CGPA). It also maintains calculation history for future reference.

## Features

- **SGPA Calculator:** Calculate SGPA using subject credits and grade points.
- **CGPA Calculator:** Calculate CGPA using semester SGPA and total credits.
- **Calculation History:** Automatically saves SGPA and CGPA calculations.
- **History Management:** View, refresh, and clear calculation history.
- **Input Validation:** Handles invalid inputs and checks grade point values.
- **Dynamic Entries:** Add or remove subjects and semesters as required.
- **Persistent Storage:** Calculation history remains available after closing and reopening the application.
- **Desktop Interface:** Simple graphical interface with separate SGPA, CGPA, and History tabs.

## Technologies Used

- Python
- Tkinter
- JSON
- PyInstaller
- Git and GitHub

## How to Run

### Option 1: Run using Python (Recommended)

1. Install Python on your Windows computer.
2. Download or clone this repository.
3. Open the project folder in VS Code or PowerShell.
4. Run:

```powershell
python main.py
```

### Option 2: Standalone Executable

A Windows executable is available in the `dist` folder:

`CGPA_SGPA_Calculator.exe`

**Note:** The executable is currently unsigned. Windows Smart App Control may block it. Keep Windows security enabled. Use the Python version if Windows blocks the executable.

## Calculation History Storage

Calculation history is stored locally at:

```text
%LOCALAPPDATA%\RiteshApp\CGPA_SGPA_Calculator\calculation_history.json
```

The application automatically creates the required directory and saves calculation records there.

History includes:
- Date and time
- Calculation type
- Calculated SGPA or CGPA
- Total credits
- Total grade points

## Project Structure

```text
CGPA and SGPA Calculator/
│
├── main.py
├── README.md
├── PROJECT-INFO.txt.docx
├── calculation_history.json
├── dist/
│   └── CGPA_SGPA_Calculator.exe
└── build/
```

*Note: The history JSON file may be created in the application's data directory rather than the project folder. Build and distribution folders are generated during packaging.*

## Formula

**SGPA**

SGPA = Sum of (Credits × Grade Points) / Total Credits

**CGPA**

CGPA = Sum of (Semester SGPA × Semester Credits) / Total Credits

## Developer

**Ritesh Yadav**

GitHub: https://github.com/RITEESH444

Repository: https://github.com/RITEESH444/Ritesh-App

## Project Status

Version 4.0 — Desktop Edition Completed | Web Edition Live

This project was developed as part of the Ritesh App project portfolio.

## 🌐 Live Web Application

**GradePoint — SGPA & CGPA Calculator**

Try the live web version here:

👉 https://riteesh444.github.io/Ritesh-App/

### Web Features
- SGPA Calculator
- CGPA Calculator
- Calculation History
- Responsive design for desktop and mobile
- Browser-based history storage

### Technologies
HTML, CSS, JavaScript, Browser Local Storage, GitHub Pages.