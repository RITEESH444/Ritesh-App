# FlashMind — Smart Flashcard App

A modern, responsive flashcard application designed to make learning easier through active recall, organized study materials, and progress tracking.

## Features

- Create flashcards with questions, answers, and categories.
- Edit existing flashcards.
- Delete unwanted flashcards.
- Organize flashcards by category.
- Search and filter flashcards.
- Study Mode with answer reveal.
- Navigate between flashcards using Previous and Next.
- Shuffle flashcards for varied practice.
- Mark flashcards as reviewed.
- Track reviewed and unreviewed flashcards.
- View learning progress and statistics.
- Export flashcards as JSON.
- Persistent JSON-based data storage.
- Input validation and error handling.
- Responsive interface for desktop and mobile devices.

## Technologies Used

**Frontend:** HTML, CSS, JavaScript

**Backend:** Python, Flask, Flask-CORS

**Data Storage:** JSON

**Development Tools:** Visual Studio Code, Git, GitHub

## Project Structure

```text
Project 02 - Smart Flashcard App/
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── backend/
│   ├── app.py
│   ├── flashcard.py
│   ├── requirements.txt
│   └── data/
├── assets/
├── venv/
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Open the project directory

Open the project folder in Visual Studio Code.

### 2. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r backend/requirements.txt
```

### 4. Start the backend server

```powershell
python backend/app.py
```

The backend runs at:

`http://127.0.0.1:5000`

### 5. Start the frontend server

Open a second VS Code terminal and run:

```powershell
python -m http.server 5500 --directory frontend
```

### 6. Open the application

Visit:

`http://127.0.0.1:5500`

## Application Sections

- **Dashboard:** Overview of flashcards and learning activity.
- **My Flashcards:** View, search, filter, edit, and delete flashcards.
- **Create Flashcards:** Add new questions and answers.
- **Study Mode:** Practice using answer reveal and navigation.
- **Progress & Statistics:** Monitor study progress and reviewed cards.
- **Settings:** Access application settings.

## Data Storage

FlashMind stores flashcard data in JSON format in the backend data directory. Flashcards remain available after restarting the backend.

## Project Information

**Project Name:** FlashMind — Smart Flashcard App

**Project Number:** 02

**Part of:** Ritesh App Project Portfolio