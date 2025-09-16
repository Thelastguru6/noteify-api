# exceptions.py
class NoteifyError(Exception):
    """Base exception for Noteify API"""
    status_code = 500
    message = "An unexpected error occurred"

    def __init__(self, message=None, status_code=None, payload=None):
        super().__init__()
        if message is not None:
            self.message = message
        if status_code is not None:
            self.status_code = status_code
        self.payload = payload

    def to_dict(self):
        rv = dict(self.payload or ())
        rv['message'] = self.message
        rv['status'] = self.status_code
        return rv

class ValidationError(NoteifyError):
    """Raised when input validation fails"""
    status_code = 400
    message = "Validation failed"

class NotFoundError(NoteifyError):
    """Raised when a resource is not found"""
    status_code = 404
    message = "Resource not found"

class ConflictError(NoteifyError):
    """Raised when there's a conflict (e.g., duplicate username/email)"""
    status_code = 409
    message = "Resource conflict"