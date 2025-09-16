# tests/conftest.py
import pytest
import sys
import os

# Add the parent directory to the path so we can import app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app as flask_app
from models import Notestore

@pytest.fixture
def app():
    """Create a Flask app instance for testing"""
    flask_app.config['TESTING'] = True
    yield flask_app

@pytest.fixture
def client(app):
    """Create a test client for the Flask app"""
    return app.test_client()

@pytest.fixture
def clean_store():
    """Provide a clean data store for each test"""
    # Store the original store and replace with a clean one
    from app import notes_store
    original_store = notes_store
    
    # Create a new clean store
    new_store = Notestore()
    import app
    app.notes_store = new_store
    
    yield new_store
    
    # Restore the original store
    app.notes_store = original_store