# Conference Event Tracker

A clean, modern, Flask-based tracking application built to organize your upcoming professional conference events. 

## Features
- **Dashboard Overview:** See all your conferences at a glance.
- **Easy Addition:** Quickly log down new event parameters including location and an official site URL.
- **Robust UI:** Designed beautifully utilizing Bootstrap libraries combined with premium custom styling.
- **Offline Reliability:** Information stored securely in local SQLite databases seamlessly linked via SQLAlchemy.

## Getting Started

1. Clone this repository locally.
2. Initialize and open a virtual environment (`python -m venv venv` and `source venv/bin/activate`).
3. Install the application dependencies (`pip install -r conference-tracker/requirements.txt`).
4. Run the web server using `python conference-tracker/app.py`.
5. Access your new web application at `http://127.0.0.1:5000/`.

## Running unit tests

You can run the end-to-end routing unit testing module (verifying both native code and database schema checks) utilizing `pytest` from the activated virtual environment shell:

```bash
cd conference-tracker
pytest -v
```
