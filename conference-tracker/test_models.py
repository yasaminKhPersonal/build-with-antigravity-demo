"""
Unit tests for the models module.
"""

from datetime import date
from models import Event

def test_event_creation():
    """Test that creating an Event object sets the fields correctly."""
    event = Event(
        title="Google Cloud Next 2026",
        date=date(2026, 6, 1),
        location="Las Vegas",
        description="A great conference.",
        url="https://cloud.google.com/next"
    )
    assert event.title == "Google Cloud Next 2026"
    assert event.date == date(2026, 6, 1)
    assert event.location == "Las Vegas"
    assert event.description == "A great conference."
    assert event.url == "https://cloud.google.com/next"

def test_event_repr():
    """Test the __repr__ method of the Event model."""
    event = Event(
        title="Python Web Conf",
        date=date(2026, 3, 20)
    )
    assert repr(event) == "<Event Python Web Conf on 2026-03-20>"
