# CGPA and SGPA Calculator

A student-focused application developed as part of the Ritesh App portfolio. It provides tools to calculate Semester Grade Point Average (SGPA) and Cumulative Grade Point Average (CGPA), with calculation history.

The project includes a Python desktop edition and a responsive web edition called **GradePoint**.

## Features

- **SGPA Calculator:** Calculate SGPA using subject credits and grade points.
- **CGPA Calculator:** Calculate CGPA using semester SGPA and total credits.
- **Calculation History:** View previous SGPA and CGPA calculations.
- **History Management:** Refresh and clear calculation history.
- **Input Validation:** Checks inputs and validates grade point values.
- **Dynamic Entries:** Add or remove subjects and semesters.
- **Persistent Storage:** Saves calculation history for future reference.
- **Responsive Web Interface:** Access the web application on desktop and mobile devices.

## Technologies Used

### Python Edition
- Python
- Tkinter
- JSON

### Web Edition
- HTML5
- CSS3
- JavaScript
- Browser Local Storage
- GitHub Pages

### Development Tools
- Visual Studio Code
- Git
- GitHub

## How to Run the Python Edition

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code or PowerShell.
4. Run:

```powershell
python main.py
```

## 🌐 Live Web Application

**GradePoint — SGPA & CGPA Calculator**

Access the application:

**https://riteesh444.github.io/Ritesh-App/**

### Web Features
- SGPA Calculator
- CGPA Calculator
- Calculation History
- Add and remove subjects or semesters
- Input validation
- Responsive desktop and mobile layout
- Browser-based history storage

The web application runs directly in a browser without requiring Python installation.

## Calculation Formulas

### SGPA

SGPA = Sum of (Credits × Grade Points) / Total Credits

### CGPA

CGPA = Sum of (Semester SGPA × Semester Credits) / Total Credits

## Calculation History Storage

### Python Edition

Calculation history is stored locally at:

```text
%LOCALAPPDATA%\RiteshApp\CGPA_SGPA_Calculator\calculation_history.json
```

### Web Edition

Calculation history is stored in the browser's Local Storage. It remains available in the same browser unless the stored site data is cleared.

## Project Structure

```text
CGPA and SGPA Calculator/
│
├── docs/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── main.py
├── README.md
├── .gitignore
└── CGPA_SGPA_Calculator.spec
```

## Developer

**Ritesh Yadav**

GitHub Profile:  
https://github.com/RITEESH444

GitHub Repository:  
https://github.com/RITEESH444/Ritesh-App

## Project Status

**Version 4.0 — Python Edition and Web Edition**

- Python application: Completed
- GradePoint web application: Live
- GitHub repository: Published
- GitHub Pages deployment: Active

Developed as part of the **Ritesh App Project Portfolio**.