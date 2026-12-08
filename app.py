"""
Main Flask application for the Student Performance Tracker project.
This file contains route definitions, form handling, business logic wiring,
and page rendering for the web application.
"""

import os

from flask import Flask, render_template, request, redirect, url_for, flash
from sqlalchemy import func
from database import db, init_db
from models import Student, Grade, StudentTracker


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///student.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-only-change-this-secret-key')

# Initialize database configuration with the Flask app.
init_db(app)


@app.route('/')
def index():
    """Render the dashboard home page with summary metrics."""
    tracker = StudentTracker(db.session)
    total_students = tracker.total_students()
    class_average = tracker.class_average()
    total_grades = tracker.total_grades_entries()
    recent_students = Student.query.order_by(Student.id.desc()).limit(5).all()

    return render_template(
        'index.html',
        total_students=total_students,
        class_average=class_average,
        total_grades=total_grades,
        recent_students=recent_students
    )


@app.route('/students')
def students():
    """Display all students in the system."""
    all_students = Student.query.order_by(Student.roll_number.asc()).all()
    return render_template('students.html', students=all_students)


@app.route('/students/add', methods=['GET', 'POST'])
def add_student():
    """Add a new student record using form input."""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        roll_number = request.form.get('roll_number', '').strip()
        student_class = request.form.get('student_class', '').strip()
        section = request.form.get('section', '').strip()
        email = request.form.get('email', '').strip()

        if not name or not roll_number or not student_class or not section:
            flash('Please fill in all required fields.', 'danger')
            return redirect(url_for('add_student'))

        existing_student = Student.query.filter_by(roll_number=roll_number).first()
        if existing_student:
            flash('A student with this roll number already exists.', 'warning')
            return redirect(url_for('add_student'))

        student = Student(
            name=name,
            roll_number=roll_number,
            student_class=student_class,
            section=section,
            email=email
        )
        db.session.add(student)
        db.session.commit()

        flash('Student added successfully.', 'success')
        return redirect(url_for('students'))

    return render_template('add_student.html')


@app.route('/students/edit/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    """Edit an existing student record."""
    student = Student.query.get_or_404(student_id)

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        roll_number = request.form.get('roll_number', '').strip()
        student_class = request.form.get('student_class', '').strip()
        section = request.form.get('section', '').strip()
        email = request.form.get('email', '').strip()

        if not name or not roll_number or not student_class or not section:
            flash('Please fill in all required fields.', 'danger')
            return redirect(url_for('edit_student', student_id=student.id))

        duplicate_roll = Student.query.filter(
            Student.roll_number == roll_number,
            Student.id != student.id
        ).first()
        if duplicate_roll:
            flash('Another student already uses that roll number.', 'warning')
            return redirect(url_for('edit_student', student_id=student.id))

        student.name = name
        student.roll_number = roll_number
        student.student_class = student_class
        student.section = section
        student.email = email
        db.session.commit()

        flash('Student updated successfully.', 'success')
        return redirect(url_for('student_details', student_id=student.id))

    return render_template('add_student.html', student=student, edit_mode=True)


@app.route('/students/delete/<int:student_id>', methods=['POST'])
def delete_student(student_id):
    """Delete a student and all related grade records."""
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    flash('Student deleted successfully.', 'success')
    return redirect(url_for('students'))


@app.route('/students/<int:student_id>')
def student_details(student_id):
    """Display full details for a single student, including grades and average."""
    student = Student.query.get_or_404(student_id)
    tracker = StudentTracker(db.session)
    average = tracker.calculate_average_marks(student.id)
    return render_template('student_details.html', student=student, average=average)


@app.route('/grades/<int:student_id>/add', methods=['GET', 'POST'])
def add_grades(student_id):
    """Add a new subject grade or update an existing one for a student."""
    student = Student.query.get_or_404(student_id)

    if request.method == 'POST':
        subject = request.form.get('subject', '').strip()
        marks_raw = request.form.get('marks', '').strip()

        if not subject or not marks_raw:
            flash('Subject and marks are required.', 'danger')
            return redirect(url_for('add_grades', student_id=student.id))

        try:
            marks = float(marks_raw)
        except ValueError:
            flash('Marks must be a valid number.', 'danger')
            return redirect(url_for('add_grades', student_id=student.id))

        if marks < 0 or marks > 100:
            flash('Marks must be between 0 and 100.', 'warning')
            return redirect(url_for('add_grades', student_id=student.id))

        tracker = StudentTracker(db.session)
        tracker.add_or_update_grade(student.id, subject, marks)
        flash('Grade saved successfully.', 'success')
        return redirect(url_for('student_details', student_id=student.id))

    return render_template('add_grades.html', student=student)


@app.route('/grades/<int:grade_id>/edit', methods=['GET', 'POST'])
def edit_grade(grade_id):
    """Update an existing grade entry."""
    grade = Grade.query.get_or_404(grade_id)
    student = grade.student

    if request.method == 'POST':
        subject = request.form.get('subject', '').strip()
        marks_raw = request.form.get('marks', '').strip()

        if not subject or not marks_raw:
            flash('Subject and marks are required.', 'danger')
            return redirect(url_for('edit_grade', grade_id=grade.id))

        try:
            marks = float(marks_raw)
        except ValueError:
            flash('Marks must be numeric.', 'danger')
            return redirect(url_for('edit_grade', grade_id=grade.id))

        if marks < 0 or marks > 100:
            flash('Marks must be between 0 and 100.', 'warning')
            return redirect(url_for('edit_grade', grade_id=grade.id))

        grade.subject = subject
        grade.marks = marks
        db.session.commit()
        flash('Grade updated successfully.', 'success')
        return redirect(url_for('student_details', student_id=student.id))

    return render_template('add_grades.html', student=student, grade=grade, edit_mode=True)


@app.route('/grades/<int:grade_id>/delete', methods=['POST'])
def delete_grade(grade_id):
    """Delete a specific grade entry."""
    grade = Grade.query.get_or_404(grade_id)
    student_id = grade.student_id
    db.session.delete(grade)
    db.session.commit()
    flash('Grade deleted successfully.', 'success')
    return redirect(url_for('student_details', student_id=student_id))


@app.route('/search', methods=['GET', 'POST'])
def search_student():
    """Search a student by roll number and redirect to the details page if found."""
    if request.method == 'POST':
        roll_number = request.form.get('roll_number', '').strip()
        student = Student.query.filter_by(roll_number=roll_number).first()
        if student:
            return redirect(url_for('student_details', student_id=student.id))

        flash('No student found with the given roll number.', 'warning')
        return redirect(url_for('students'))

    return redirect(url_for('students'))


@app.route('/topper', methods=['GET', 'POST'])
def subject_topper():
    """Find the topper for a selected subject."""
    topper_record = None
    subject_name = None
    subjects = [row[0] for row in db.session.query(Grade.subject).distinct().order_by(Grade.subject.asc()).all()]

    if request.method == 'POST':
        subject_name = request.form.get('subject', '').strip()
        if subject_name:
            tracker = StudentTracker(db.session)
            topper_record = tracker.subject_wise_topper(subject_name)
            if topper_record is None:
                flash('No grades found for the selected subject.', 'warning')

    return render_template('topper.html', topper=topper_record, subjects=subjects, subject_name=subject_name)


@app.route('/class-average')
def class_average():
    """Display class average across all student grades."""
    tracker = StudentTracker(db.session)
    average = tracker.class_average()

    subject_averages = (
        db.session.query(Grade.subject, func.avg(Grade.marks))
        .group_by(Grade.subject)
        .order_by(Grade.subject.asc())
        .all()
    )

    return render_template('class_average.html', average=average, subject_averages=subject_averages)


with app.app_context():
    # Automatically create the SQLite database and required tables on first run.
    db.create_all()


if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1')
