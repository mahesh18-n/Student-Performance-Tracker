# Student Performance Tracker

Student Performance Tracker is a Flask-based web application that helps schools, teachers, or students manage academic records in a simple and responsive interface. It supports student management, grade tracking, analytics, and searchable records using SQLite.

## Features

- Add, edit, and delete student records.
- Add, update, and delete grades.
- View detailed student profiles.
- Calculate average marks for each student.
- Find the subject-wise topper.
- View overall class average and subject averages.
- Search student by roll number.
- Automatically creates the SQLite database on first run.
- Ready for local execution, Render, and Heroku-style deployment.

## Technology Stack

- Python 3
- Flask
- SQLite
- SQLAlchemy
- HTML, CSS, Bootstrap 5

## Project Structure

```text
Student-Performance-Tracker/
│
├── app.py
├── models.py
├── database.py
├── requirements.txt
├── Procfile
├── README.md
├── student.db
│
├── templates/
│   ├── index.html
│   ├── add_student.html
│   ├── add_grades.html
│   ├── students.html
│   ├── student_details.html
│   ├── topper.html
│   └── class_average.html
│
└── static/
    └── style.css
```

## Installation Steps

1. Clone or extract the ZIP file.
2. Open a terminal in the `Student-Performance-Tracker` folder.
3. Create and activate a virtual environment.
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the project:
   ```bash
   python app.py
   ```
6. Open your browser and go to:
   ```text
   http://127.0.0.1:5000/
   ```

## Database Behavior

- The project uses SQLite.
- The database file is named `student.db`.
- Tables are created automatically on the first run using `db.create_all()`.

## Deployment Notes

### Render

- Create a new Web Service.
- Upload the project or connect the repository.
- Build command:
  ```bash
  pip install -r requirements.txt
  ```
- Start command:
  ```bash
  gunicorn app:app
  ```

### Heroku

- Ensure `requirements.txt` and `Procfile` are present.
- Deploy using Git or GitHub integration.
- Start process is already defined as `web: gunicorn app:app`.

## User Guide

### Home Page
- Shows overall metrics such as total students, class average, and total grade entries.

### Add Student
- Fill in the student form and save the record.

### Students List
- View all students, search by roll number, edit records, and open student details.

### Student Details
- Review profile information, all grades, and computed average marks.

### Add Grades
- Add a subject and marks for a selected student.
- If the same subject already exists, the marks are updated automatically.

### Subject Topper
- Select a subject to see the student with the highest marks in that subject.

### Class Average
- View the overall average across all grades and per-subject averages.

## Sample Screenshots

Add screenshots after running the application locally:

- Home page dashboard screenshot
- Students list screenshot
- Student details screenshot
- Subject topper screenshot
- Class average screenshot

You may place screenshots in a `screenshots/` folder later and link them here.

## Suggested Improvements

- User authentication for admin and teacher roles.
- CSV export for student performance reports.
- Graphs for subject trends.
- Pagination for larger student lists.

## Author Notes

This project is structured to be beginner-friendly, readable, and suitable for academic submission, mini-projects, and deployment demonstrations.

## Sample Screenshots

### Home Dashboard
![Home]("C:\Users\91959\OneDrive\Desktop\student_perforance_tracker\f7c4e224\Student-Performance-Tracker\screenshots\home dashboard.png")

### Students List
![Students]("C:\Users\91959\OneDrive\Desktop\student_perforance_tracker\f7c4e224\Student-Performance-Tracker\screenshots\student list.png")

### Add Student
![Add Student]("C:\Users\91959\OneDrive\Desktop\student_perforance_tracker\f7c4e224\Student-Performance-Tracker\screenshots\add student.png")

### Student Details
![Details]("C:\Users\91959\OneDrive\Desktop\student_perforance_tracker\f7c4e224\Student-Performance-Tracker\screenshots\student list.png")

### Subject Topper
![Topper]("C:\Users\91959\OneDrive\Desktop\student_perforance_tracker\f7c4e224\Student-Performance-Tracker\screenshots\suject topper.png")

### Class Average
![Average]("C:\Users\91959\OneDrive\Desktop\student_perforance_tracker\f7c4e224\Student-Performance-Tracker\screenshots\class average.png")
