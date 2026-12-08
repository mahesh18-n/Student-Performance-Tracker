# Student Performance Tracker

A Flask-based web application for managing student records and monitoring academic performance. The application supports student management, subject-wise grade tracking, student averages, subject toppers, and class performance summaries.

## Features

- Add, edit, and delete student records.
- Add and update subject-wise grades.
- View individual student details and grade records.
- Calculate each student's average marks.
- Identify the topper for a selected subject.
- View the overall class average and subject-wise averages.
- Search for students using their roll numbers.
- Create the SQLite database tables automatically when the application starts.

## Technology Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **ORM:** Flask-SQLAlchemy, SQLAlchemy
- **Frontend:** HTML, CSS, Bootstrap 5, Jinja2 templates

## Project Structure

```text
Student-Performance-Tracker/
├── app.py
├── database.py
├── models.py
├── requirements.txt
├── Procfile
├── README.md
├── .gitignore
├── screenshots/
│   ├── home dashboard.png
│   ├── student list.png
│   ├── add student.png
│   ├── subject topper.png
│   └── class average.png
├── static/
│   └── style.css
└── templates/
    ├── add_grades.html
    ├── add_student.html
    ├── base.html
    ├── class_average.html
    ├── index.html
    ├── students.html
    ├── student_details.html
    └── topper.html
```

> The SQLite database is generated locally when the application runs. Database files and virtual environments are not included in this repository.

## Requirements

- Python 3.9 or later
- pip (Python package installer)

## Setup and Run Locally

1. Clone this repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/Student-Performance-Tracker.git
   ```

2. Open the project folder:

   ```bash
   cd Student-Performance-Tracker
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment.

   **Windows (Command Prompt):**
   ```bat
   venv\Scripts\activate
   ```

   **Windows (PowerShell):**
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**
   ```bash
   source venv/bin/activate
   ```

5. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. (Recommended) Set a secret key before running the application.

   **Windows (PowerShell):**
   ```powershell
   $env:SECRET_KEY = "replace-with-a-long-random-secret"
   ```

   **macOS / Linux:**
   ```bash
   export SECRET_KEY="replace-with-a-long-random-secret"
   ```

7. Start the application:

   ```bash
   python app.py
   ```

8. Open this address in your browser:

   ```text
   http://127.0.0.1:5000/
   ```

The database tables are created automatically on the first run. The database file is stored locally and should not be committed to GitHub.

## Screenshots

### Home Dashboard
![Home Dashboard]("C:\Users\91959\Downloads\Student-Performance-Tracker-GitHub-Ready\Student-Performance-Tracker-GitHub-Ready\screenshots\home dashboard.png")

### Students List
![Students List](screenshots/student%20list.png)

### Add Student
![Add Student]("C:\Users\91959\Downloads\Student-Performance-Tracker-GitHub-Ready\Student-Performance-Tracker-GitHub-Ready\screenshots\add student.png")

### Subject Topper
![Subject Topper](screenshots/subject%20topper.png)

### Class Average
![Class Average](<img width="1920" height="903" alt="class average" src="https://github.com/user-attachments/assets/ce2b13f0-b308-4592-8ffd-4f39ac09d0ea" />
)

## Deployment Note

For production deployment, configure a strong secret key using the `SECRET_KEY` environment variable. Do not publish secret keys, passwords, or real student information. The included `Procfile` defines the Gunicorn web process.

## Future Enhancements

- User authentication for administrators and teachers.
- Export student performance reports to CSV.
- Graphs for subject-wise performance trends.
- Pagination for larger student datasets.
