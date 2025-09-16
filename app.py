# app.py (Flask App)
from flask import Flask, request, jsonify
from flask_restful import Api, Resource, reqparse
from models import Notestore
from exceptions import NoteifyError, ValidationError, NotFoundError, ConflictError
from validators import validate_user_id, validate_note_id

app = Flask(__name__)
api = Api(app)

# Initialize our data store
notes_store = Notestore()

# Request parsers
notes_parser = reqparse.RequestParser()
notes_parser.add_argument('title', type=str, required=True, help="Title cannot be blank!")
notes_parser.add_argument('content', type=str, required=True, help="Content cannot be blank!")
notes_parser.add_argument('user_id', type=int, required=True, help="User ID is required!")

user_parser = reqparse.RequestParser()
user_parser.add_argument('username', type=str, required=True, help="Username cannot be blank!")
user_parser.add_argument('email', type=str, required=True, help="Email cannot be blank!")

# Error handlers
@app.errorhandler(NoteifyError)
def handle_noteify_error(error):
    response = jsonify(error.to_dict())
    response.status_code = error.status_code
    return response

@app.errorhandler(404)
def not_found(error):
    return jsonify({"message": "Resource not found", "status": 404}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"message": "Internal server error", "status": 500}), 500

# Notes Resources
class NotesResources(Resource):
    def get(self):
        # List all notes
        try:
            return notes_store.list_notes(), 200
        except Exception as e:
            raise NoteifyError(str(e))

    def post(self):
        # Create a new note
        try:
            args = notes_parser.parse_args()
            # Check if user exists - if not, raise NotFoundError
            if not notes_store.get_user(args['user_id']):
                raise NotFoundError("User not found")
            note = notes_store.add_note(args['title'], args['content'], args['user_id'])
            return note.to_dict(), 201
        except NotFoundError as e:
            raise e  # Re-raise the NotFoundError
        except ValueError as e:
            raise ValidationError(str(e))
        except Exception as e:
            raise NoteifyError(str(e))

class NoteResource(Resource):
    def get(self, note_id):
        # Get a specific note
        try:
            note = notes_store.get_note(note_id)
            if not note:
                raise NotFoundError("Note not found")
            return note.to_dict(), 200
        except NotFoundError as e:
            raise e
        except Exception as e:
            raise NoteifyError(str(e))

    def put(self, note_id):
        # Update an existing note
        try:
            note = notes_store.get_note(note_id)
            if not note:
                raise NotFoundError("Note not found")
            
            args = notes_parser.parse_args()
            # Check if user exists
            if not notes_store.get_user(args['user_id']):
                raise NotFoundError("User not found")
            
            updated_note = notes_store.update_note(note_id, args['title'], args['content'])
            return updated_note.to_dict(), 200
        except NotFoundError as e:
            raise e
        except ValueError as e:
            raise ValidationError(str(e))
        except Exception as e:
            raise NoteifyError(str(e))
    
    def delete(self, note_id):
        # Delete a note
        try:
            note = notes_store.get_note(note_id)
            if not note:
                raise NotFoundError("Note not found")
                
            if notes_store.delete_note(note_id):
                return {'message': 'Note deleted successfully'}, 200
            raise NotFoundError("Note not found")
        except NotFoundError as e:
            raise e
        except Exception as e:
            raise NoteifyError(str(e))

# User Resources
class UsersResources(Resource):
    def get(self):
        # List all users
        try:
            return notes_store.list_users(), 200
        except Exception as e:
            raise NoteifyError(str(e))

    def post(self):
        # Create a new user
        try:
            args = user_parser.parse_args()
            user = notes_store.add_user(args['username'], args['email'])
            return user.to_dict(), 201
        except (ValueError, ConflictError) as e:
            if isinstance(e, ConflictError):
                raise e
            raise ValidationError(str(e))
        except Exception as e:
            raise NoteifyError(str(e))

class UserResource(Resource):
    def get(self, user_id):
        # Get a specific user
        try:
            user = notes_store.get_user(user_id)
            if not user:
                raise NotFoundError("User not found")
            return user.to_dict(), 200
        except NotFoundError as e:
            raise e
        except Exception as e:
            raise NoteifyError(str(e))

    def put(self, user_id):
        # Update an existing user
        try:
            user = notes_store.get_user(user_id)
            if not user:
                raise NotFoundError("User not found")
            
            args = user_parser.parse_args()
            updated_user = notes_store.update_user(user_id, args['username'], args['email'])
            return updated_user.to_dict(), 200
        except (ValueError, ConflictError) as e:
            if isinstance(e, ConflictError):
                raise e
            raise ValidationError(str(e))
        except NotFoundError as e:
            raise e
        except Exception as e:
            raise NoteifyError(str(e))
    
    def delete(self, user_id):
        # Delete a user
        try:
            user = notes_store.get_user(user_id)
            if not user:
                raise NotFoundError("User not found")
                
            if notes_store.delete_user(user_id):
                return {'message': 'User deleted successfully'}, 200
            raise NotFoundError("User not found")
        except NotFoundError as e:
            raise e
        except Exception as e:
            raise NoteifyError(str(e))

class UserNotesResource(Resource):
    def get(self, user_id):
        # Get all notes for a specific user
        try:
            user = notes_store.get_user(user_id)
            if not user:
                raise NotFoundError("User not found")
                
            notes = notes_store.get_user_notes(user_id)
            return [note.to_dict() for note in notes], 200
        except NotFoundError as e:
            raise e
        except Exception as e:
            raise NoteifyError(str(e))

class StatsResource(Resource):
    def get(self):
        # Get statistics about users and notes
        try:
            return notes_store.get_stats(), 200
        except Exception as e:
            raise NoteifyError(str(e))

# Add the resources to the API with appropriate routes
api.add_resource(NotesResources, '/notes')
api.add_resource(NoteResource, '/notes/<int:note_id>')
api.add_resource(UsersResources, '/users')
api.add_resource(UserResource, '/users/<int:user_id>')
api.add_resource(UserNotesResource, '/users/<int:user_id>/notes')
api.add_resource(StatsResource, '/stats')

@app.route('/')
def hello():
    return {"message": "Welcome to Noteify API!", "version": "1.0.0"}

if __name__ == '__main__':
    print("Starting Noteify API server...")
    print("API Documentation available at: http://localhost:5000/")
    print("Press Ctrl+C to stop the server")
    app.run(debug=True, host='0.0.0.0')