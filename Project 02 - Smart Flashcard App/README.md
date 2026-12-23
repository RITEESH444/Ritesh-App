# FlashMind — Smart Flashcard App

A modern, responsive flashcard application designed to make learning easier through active recall and progress tracking.

## Features

- Create and manage flashcards.
- Organize flashcards by category.
- Search and filter flashcards.
- Study Mode with answer reveal.
- Track reviewed flashcards and study progress.
- View learning statistics.
- Export flashcards as JSON.
- Responsive user interface.

## Technologies Used

**Frontend:** HTML, CSS, JavaScript

**Backend:** Python, Flask, Flask-CORS

**Data Storage:** JSON

## Project Structure

```text
Project 02 - Smart Flashcard App/
├── frontend/
├── backend/
├── assets/
├── venv/
├── README.md
└── .gitignore
```

## How to Run

### 1. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r backend/requirements.txt
```

### 3. Start the backend

```powershell
python backend/app.py
```

### 4. Start the frontend

Open another terminal and run:

```powershell
python -m http.server 5500 --directory frontend
```

### 5. Open the application

Visit:

http://127.0.0.1:5500

## Project

**Name:** FlashMind — Smart Flashcard App

**Part of:** Ritesh App Project Portfolio