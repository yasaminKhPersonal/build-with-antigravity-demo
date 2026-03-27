"""
Main entry point for the Conference Event Tracker web application.

This Flask application provides routes for viewing the dashboard of
upcoming events, as well as adding new conference events to the SQLite database.
Follows PEP 8 coding guidelines and includes detailed docstrings.
"""

import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Event

# Configuration
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_URI = f"sqlite:///{os.path.join(BASE_DIR, 'conference_events.db')}"

def create_app() -> Flask:
    """
    Application factory function that creates and configures the Flask app.
    
    Returns:
        Flask: The configured Flask application instance.
    """
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = DB_URI
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'
    
    # Initialize plugins
    db.init_app(app)
    
    # Ensure tables are created
    with app.app_context():
        db.create_all()
        
    # Register Routes
    register_routes(app)
    
    return app

def register_routes(app: Flask) -> None:
    """
    Registers application routes with the Flask instance.
    
    Args:
        app (Flask): The Flask application instance to bind routes to.
    """
    
    @app.route('/')
    def index():
        """
        Dashboard route: Fetches all upcoming events mapped from the database.
        
        Events are ordered chronologically by date.
        
        Returns:
            Rendered HTML template for the main dashboard ('index.html').
        """
        # Fetch events ordered by date (earliest first)
        events = Event.query.order_by(Event.date.asc()).all()
        return render_template('index.html', events=events)

    @app.route('/about')
    def about():
        """
        About route: Displays the static About Us page.
        """
        return render_template('about.html')

    @app.route('/add', methods=['GET', 'POST'])
    def add_event():
        """
        Add event route: Handles both the display of the form, and the 
        processing of submitted new event data.
        
        Returns:
            Rendered HTML template ('add_event.html') on GET, mapping to a 
            redirect upon successful POST to / (dashboard).
        """
        if request.method == 'POST':
            # Extract form data
            title = request.form.get('title')
            date_str = request.form.get('date')
            location = request.form.get('location')
            description = request.form.get('description')
            url = request.form.get('url')
            
            # Simple validation to ensure required fields are present
            if not title or not date_str:
                flash('Title and Date are required fields.', 'danger')
                return redirect(url_for('add_event'))
                
            try:
                # Convert date string (YYYY-MM-DD from HTML5 input) to Python date object
                event_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            except ValueError:
                flash('Invalid date format. Please use the date picker.', 'danger')
                return redirect(url_for('add_event'))
                
            # Create a new Event database record
            new_event = Event(
                title=title,
                date=event_date,
                location=location,
                description=description,
                url=url
            )
            
            try:
                # Add to DB session and commit
                db.session.add(new_event)
                db.session.commit()
                flash('Successfully tracking your new conference!', 'success')
                return redirect(url_for('index'))
            except Exception as e:
                db.session.rollback()
                flash('An error occurred while saving to database.', 'danger')
                # Log error in real environment; currently simple rollback
                print(f"Error saving event: {e}")
                
        return render_template('add_event.html')

if __name__ == '__main__':
    # Launch application in local development server
    app = create_app()
    app.run(debug=True, port=5000)
