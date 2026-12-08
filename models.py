"""
Database models and object-oriented helper classes for the Student Performance Tracker.
This module defines the SQLAlchemy models as well as business-logic classes
required by the project specification.
"""

from database import db


class Student(db.Model):
    """
    Student model representing a learner in the system.

    This class is both an SQLAlchemy model and the required OOP Student class.
    """

    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    roll_number = db.Column(db.String(50), unique=True, nullable=False)
    student_class = db.Column(db.String(50), nullable=False)
    section = db.Column(db.String(10), nullable=False)
    email = db.Column(db.String(120), nullable=True)

    grades = db.relationship(
        'Grade',
        backref='student',
        lazy=True,
        cascade='all, delete-orphan'
    )

    def __repr__(self):
        """Developer-friendly representation of a Student object."""
        return f"<Student {self.roll_number} - {self.name}>"

    def to_dict(self):
        """Return a dictionary version of the student for reuse or APIs."""
        return {
            'id': self.id,
            'name': self.name,
            'roll_number': self.roll_number,
            'student_class': self.student_class,
            'section': self.section,
            'email': self.email,
        }


class Grade(db.Model):
    """Grade model representing marks obtained by a student in a subject."""

    __tablename__ = 'grades'

    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(100), nullable=False)
    marks = db.Column(db.Float, nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)

    def __repr__(self):
        """Developer-friendly representation of a Grade object."""
        return f"<Grade {self.subject} - {self.marks}>"


class StudentTracker:
    """
    Business-logic service class for student and grade analytics.

    This class fulfills the required OOP StudentTracker class and centralizes
    reusable operations such as average calculation, topper selection, and
    grade insert/update behavior.
    """

    def __init__(self, session):
        """Store the SQLAlchemy session for database operations."""
        self.session = session

    def add_or_update_grade(self, student_id, subject, marks):
        """
        Add a new grade for a student, or update it if the subject already exists.
        """
        existing_grade = Grade.query.filter_by(student_id=student_id, subject=subject).first()
        if existing_grade:
            existing_grade.marks = marks
            self.session.commit()
            return existing_grade

        new_grade = Grade(student_id=student_id, subject=subject, marks=marks)
        self.session.add(new_grade)
        self.session.commit()
        return new_grade

    def calculate_average_marks(self, student_id):
        """Calculate the average marks for a single student."""
        student = Student.query.get(student_id)
        if not student or not student.grades:
            return 0.0

        total = sum(grade.marks for grade in student.grades)
        return round(total / len(student.grades), 2)

    def subject_wise_topper(self, subject):
        """Return the grade record having the highest marks in a subject."""
        return (
            Grade.query.filter_by(subject=subject)
            .order_by(Grade.marks.desc())
            .first()
        )

    def class_average(self):
        """Calculate the average marks across all grade records in the class."""
        grades = Grade.query.all()
        if not grades:
            return 0.0

        total = sum(grade.marks for grade in grades)
        return round(total / len(grades), 2)

    def total_students(self):
        """Return the total number of students in the database."""
        return Student.query.count()

    def total_grades_entries(self):
        """Return the total number of grade records in the database."""
        return Grade.query.count()
