# validators.py
import re
from datetime import datetime

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        raise ValueError("Invalid email format")
    return email

def validate_username(username):
    """Validate username (3-20 chars, alphanumeric and underscores)"""
    if not 3 <= len(username) <= 20:
        raise ValueError("Username must be between 3 and 20 characters")
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        raise ValueError("Username can only contain letters, numbers, and underscores")
    return username

def validate_note_title(title):
    """Validate note title (1-100 chars)"""
    if not title or len(title.strip()) == 0:
        raise ValueError("Note title cannot be empty")
    if len(title) > 100:
        raise ValueError("Note title cannot exceed 100 characters")
    return title.strip()

def validate_note_content(content):
    """Validate note content (1-10000 chars)"""
    if not content or len(content.strip()) == 0:
        raise ValueError("Note content cannot be empty")
    if len(content) > 10000:
        raise ValueError("Note content cannot exceed 10000 characters")
    return content.strip()

def validate_user_id(user_id, users_store):
    """Validate that user_id exists in the store"""
    if not users_store.get_user(user_id):
        raise ValueError("User does not exist")
    return user_id

def validate_note_id(note_id, notes_store):
    """Validate that note_id exists in the store"""
    if not notes_store.get_note(note_id):
        raise ValueError("Note does not exist")
    return note_id