"""
Database configuration file for the Student Performance Tracker project.
This module initializes SQLAlchemy and provides a reusable setup function.
"""

from flask_sqlalchemy import SQLAlchemy

# Create the SQLAlchemy object globally so it can be imported by multiple modules.
db = SQLAlchemy()


def init_db(app):
    """Initialize the SQLAlchemy database object with the Flask app."""
    db.init_app(app)
