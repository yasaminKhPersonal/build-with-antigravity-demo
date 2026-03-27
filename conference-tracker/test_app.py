"""
Unit tests for the Flask application module (app.py).
"""

import pytest
from datetime import date
from app import create_app
from models import db, Event

@pytest.fixture
def app():
    """Create and configure a new app instance for each test."""
    app = create_app()
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })

    with app.app_context():
        # Ensure fresh tables for every test
        db.drop_all()
        db.create_all()
        yield app

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()

@pytest.fixture
def runner(app):
    """A test runner for the app's Click commands (if any)."""
    return app.test_cli_runner()

def test_app_creation():
    """Test that the app is created correctly and holds test configuration."""
    app = create_app()
    assert app.config['SECRET_KEY'] is not None

def test_index_empty(client):
    """Test the dashboard when no events exist."""
    response = client.get('/')
    assert response.status_code == 200
    assert b"No Events Tracked Yet" in response.data

def test_index_with_events(client, app):
    """Test the dashboard populated with an event."""
    with app.app_context():
        event = Event(title="Test Conf", date=date(2026, 10, 10), location="Test City")
        db.session.add(event)
        db.session.commit()

    response = client.get('/')
    assert response.status_code == 200
    assert b"Test Conf" in response.data
    assert b"Test City" in response.data

def test_add_event_get(client):
    """Test that the add event form renders successfully."""
    response = client.get('/add')
    assert response.status_code == 200
    assert b"Track New Conference" in response.data
    assert b"<form" in response.data

def test_add_event_post_success(client, app):
    """Test successfully adding a new event via form POST."""
    response = client.post('/add', data={
        "title": "New Cool Conference",
        "date": "2026-11-15",
        "location": "Paris, France",
        "description": "Tech gathering",
        "url": "https://example.com"
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b"Successfully tracking your new conference!" in response.data
    assert b"New Cool Conference" in response.data
    assert b"Paris, France" in response.data
    
    with app.app_context():
        created = Event.query.filter_by(title="New Cool Conference").first()
        assert created is not None
        assert created.date == date(2026, 11, 15)

def test_add_event_post_missing_data(client, app):
    """Test form submission with missing required fields (title/date)."""
    response = client.post('/add', data={
        "title": "",
        "date": ""
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b"Title and Date are required fields." in response.data
    
    with app.app_context():
        assert Event.query.count() == 0

def test_add_event_post_invalid_date(client, app):
    """Test form submission with a malformed date."""
    response = client.post('/add', data={
        "title": "Invalid Date Conf",
        "date": "not-a-date"
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b"Invalid date format" in response.data
