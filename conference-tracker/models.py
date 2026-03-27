"""
Database models for the Conference Event Tracker application.

This module defines the SQLAlchemy data models used to represent
conference events within the system. It strictly adheres to PEP 8 standards.
"""

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Event(db.Model):
    """
    Represents a conference event in the database.
    
    Attributes:
        id (int): Primary key for the event record.
        title (str): The official name of the conference.
        date (date): The date the conference begins.
        location (str): The physical or virtual location of the conference.
        description (str): A detailed summary or description of the event.
        url (str): The official website URL for the user to learn more.
    """
    __tablename__ = 'events'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    date = db.Column(db.Date, nullable=False)
    location = db.Column(db.String(200), nullable=True)
    description = db.Column(db.Text, nullable=True)
    url = db.Column(db.String(255), nullable=True)
    
    def __repr__(self) -> str:
        """String representation of an Event instance."""
        return f"<Event {self.title} on {self.date}>"
