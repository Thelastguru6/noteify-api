# models.py
from datetime import datetime
from exceptions import ValidationError, ConflictError
from validators import validate_email, validate_username, validate_note_title, validate_note_content

class Note:
    def __init__(self, note_id, title, content, user_id):
        self.id = note_id
        self.title = validate_note_title(title)
        self.content = validate_note_content(content)
        self.user_id = user_id
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "user_id": self.user_id,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    def update(self, title=None, content=None):
        if title:
            self.title = validate_note_title(title)
        if content:
            self.content = validate_note_content(content)
        self.updated_at = datetime.now()

class User:
    def __init__(self, user_id, username, email):
        self.id = user_id
        self.username = validate_username(username)
        self.email = validate_email(email)
        self.created_at = datetime.now()
    
    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "created_at": self.created_at.isoformat(),
        }

class Notestore:
    def __init__(self):
        self.notes = {}
        self.users = {}
        self.username_index = {}  # For checking duplicate usernames
        self.email_index = {}     # For checking duplicate emails
        self.next_note_id = 1
        self.next_user_id = 1

    def _check_duplicate_user(self, username, email, exclude_user_id=None):
        """Check for duplicate username or email, optionally excluding a user ID"""
        if username in self.username_index:
            # If we're excluding a user, check if the duplicate belongs to that user
            if exclude_user_id is not None and self.username_index[username] == exclude_user_id:
                pass  # It's the same user, so not a duplicate
            else:
                raise ConflictError(f"Username '{username}' already exists")
        
        if email in self.email_index:
            # If we're excluding a user, check if the duplicate belongs to that user
            if exclude_user_id is not None and self.email_index[email] == exclude_user_id:
                pass  # It's the same user, so not a duplicate
            else:
                raise ConflictError(f"Email '{email}' already exists")

    # Note methods
    def add_note(self, title, content, user_id):
        note = Note(self.next_note_id, title, content, user_id)
        self.notes[self.next_note_id] = note
        self.next_note_id += 1
        return note

    def get_note(self, note_id):
        return self.notes.get(note_id)

    def get_user_notes(self, user_id):
        return [note for note in self.notes.values() if note.user_id == user_id]

    def update_note(self, note_id, title=None, content=None):
        note = self.get_note(note_id)
        if note:
            note.update(title, content)
            return note
        return None

    def delete_note(self, note_id):
        if note_id in self.notes:
            del self.notes[note_id]
            return True
        return False

    def list_notes(self):
        return [note.to_dict() for note in self.notes.values()]

    # User methods
    def add_user(self, username, email):
        self._check_duplicate_user(username, email)  # No exclude for new users
        
        user = User(self.next_user_id, username, email)
        self.users[self.next_user_id] = user
        self.username_index[username] = user.id
        self.email_index[email] = user.id
        self.next_user_id += 1
        return user

    def get_user(self, user_id):
        return self.users.get(user_id)

    def get_user_by_username(self, username):
        user_id = self.username_index.get(username)
        return self.users.get(user_id) if user_id else None

    def get_user_by_email(self, email):
        user_id = self.email_index.get(email)
        return self.users.get(user_id) if user_id else None

    def update_user(self, user_id, username=None, email=None):
        user = self.get_user(user_id)
        if user:
            # Check for duplicates if changing username or email
            # But allow keeping the same values (updating with current values)
            if username is not None:
                if username != user.username:  # Only check if username is actually changing
                    self._check_duplicate_user(username, user.email, exclude_user_id=user_id)
                    # Remove old username from index
                    if user.username in self.username_index:
                        del self.username_index[user.username]
                    user.username = validate_username(username)
                    self.username_index[username] = user.id
                # If username is the same, no need to update
            
            if email is not None:
                if email != user.email:  # Only check if email is actually changing
                    self._check_duplicate_user(user.username, email, exclude_user_id=user_id)
                    # Remove old email from index
                    if user.email in self.email_index:
                        del self.email_index[user.email]
                    user.email = validate_email(email)
                    self.email_index[email] = user.id
                # If email is the same, no need to update
            
            return user
        return None

    def delete_user(self, user_id):
        if user_id in self.users:
            user = self.users[user_id]
            # Remove from indexes
            if user.username in self.username_index:
                del self.username_index[user.username]
            if user.email in self.email_index:
                del self.email_index[user.email]
            
            # Also delete all notes by this user
            user_notes = [id for id, note in self.notes.items() if note.user_id == user_id]
            for note_id in user_notes:
                del self.notes[note_id]
                
            del self.users[user_id]
            return True
        return False

    def list_users(self):
        return [user.to_dict() for user in self.users.values()]

    # Statistics method
    def get_stats(self):
        user_stats = []
        for user in self.users.values():
            notes = self.get_user_notes(user.id)
            user_stats.append({
                "user": user.to_dict(),
                "note_count": len(notes)
            })
        
        return {
            "total_users": len(self.users),
            "total_notes": len(self.notes),
            "users": user_stats
        }