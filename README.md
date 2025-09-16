# Noteify API Documentation

A simple RESTful API for managing notes and users, built with Python and
Flask.

## Table of Contents

-   [Features](#features)
-   [Base URL](#base-url)
-   [API Endpoints](#api-endpoints)
-   [Data Models](#data-models)
-   [Validation Rules](#validation-rules)
-   [Error Handling](#error-handling)
-   [Setup Instructions](#setup-instructions)
-   [Usage Examples](#usage-examples)
-   [Testing](#testing)
-   [Project Structure](#project-structure)
-   [Future Enhancements](#future-enhancements)

## Features

-   User management (Create, Read, Update, Delete)
-   Note management with user association
-   Comprehensive input validation
-   Detailed error responses
-   Statistics endpoint for insights
-   RESTful design principles

## Base URL

    http://localhost:5000

## API Endpoints

### Notes Endpoints

  Method   Endpoint        Description
  -------- --------------- ---------------------
  GET      `/notes`        Get all notes
  POST     `/notes`        Create a new note
  GET      `/notes/<id>`   Get a specific note
  PUT      `/notes/<id>`   Update a note
  DELETE   `/notes/<id>`   Delete a note

### Users Endpoints

  Method   Endpoint              Description
  -------- --------------------- --------------------------
  GET      `/users`              Get all users
  POST     `/users`              Create a new user
  GET      `/users/<id>`         Get a specific user
  PUT      `/users/<id>`         Update a user
  DELETE   `/users/<id>`         Delete a user
  GET      `/users/<id>/notes`   Get all notes for a user

### Statistics Endpoint

  Method   Endpoint   Description
  -------- ---------- --------------------------------------
  GET      `/stats`   Get statistics about users and notes

## Data Models

### Note Object

``` json
{
    "id": 1,
    "title": "Note title",
    "content": "Note content",
    "user_id": 1,
    "created_at": "2023-01-01T00:00:00.000000",
    "updated_at": "2023-01-01T00:00:00.000000"
}
```

### User Object

``` json
{
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "created_at": "2023-01-01T00:00:00.000000"
}
```

### Statistics Response

``` json
{
    "total_users": 5,
    "total_notes": 23,
    "users": [
        {
            "user": {
                "id": 1,
                "username": "john_doe",
                "email": "john@example.com",
                "created_at": "2023-01-01T00:00:00.000000"
            },
            "note_count": 3
        }
    ]
}
```

## Validation Rules

-   **Username**: 3-20 characters, alphanumeric and underscores only
-   **Email**: Valid email format
-   **Note title**: 1-100 characters, cannot be empty
-   **Note content**: 1-10000 characters, cannot be empty

## Error Handling

All errors return JSON in the format:

``` json
{
    "message": "Error description",
    "status": 400
}
```

### Common HTTP Status Codes

-   `200` OK: Successful request
-   `201` Created: Resource successfully created
-   `400` Bad Request: Validation error or malformed request
-   `404` Not Found: Resource not found
-   `409` Conflict: Duplicate resource (username/email already exists)
-   `500` Internal Server Error: Server-side error

## Setup Instructions

### Prerequisites

-   Python 3.7+
-   pip (Python package manager)

### Installation

1.  Clone or download the project files

2.  Navigate to the project directory

3.  Create a virtual environment:

    ``` bash
    python -m venv venv
    ```

4.  Activate the virtual environment:

    -   Windows: `venv\Scripts\activate`
    -   macOS/Linux: `source venv/bin/activate`

5.  Install dependencies:

    ``` bash
    pip install flask flask-restful
    ```

6.  Run the application:

    ``` bash
    python app.py
    ```

7.  The API will be available at `http://localhost:5000`

### Project Files

-   `app.py` - Main Flask application
-   `models.py` - Data models and storage logic
-   `validators.py` - Input validation functions
-   `exceptions.py` - Custom exception classes
-   `README.md` - This documentation file

## Usage Examples

### Creating a User

``` bash
curl -X POST http://localhost:5000/users   -H "Content-Type: application/json"   -d '{
    "username": "jane_doe",
    "email": "jane@example.com"
  }'
```

### Creating a Note

``` bash
curl -X POST http://localhost:5000/notes   -H "Content-Type: application/json"   -d '{
    "title": "My First Note",
    "content": "This is the content of my note",
    "user_id": 1
  }'
```

### Getting User Statistics

``` bash
curl http://localhost:5000/stats
```

### Getting All Notes for a User

``` bash
curl http://localhost:5000/users/1/notes
```

## Testing

### Using curl

Examples of testing with curl:

1.  **Get all users:**

    ``` bash
    curl http://localhost:5000/users
    ```

2.  **Create a new user:**

    ``` bash
    curl -X POST -H "Content-Type: application/json" -d '{"username":"testuser","email":"test@example.com"}' http://localhost:5000/users
    ```

3.  **Create a note:**

    ``` bash
    curl -X POST -H "Content-Type: application/json" -d '{"title":"Test Note","content":"Note content","user_id":1}' http://localhost:5000/notes
    ```

### Using Postman

1.  Import the following collection into Postman:

``` json
{
  "info": {
    "name": "Noteify API",
    "description": "Collection for Noteify API endpoints",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Get All Notes",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:5000/notes",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["notes"]
        }
      }
    },
    {
      "name": "Create Note",
      "request": {
        "method": "POST",
        "header": [
          {
            "key": "Content-Type",
            "value": "application/json"
          }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n    \"title\": \"Note Title\",\n    \"content\": \"Note content\",\n    \"user_id\": 1\n}"
        },
        "url": {
          "raw": "http://localhost:5000/notes",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["notes"]
        }
      }
    },
    {
      "name": "Get All Users",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:5000/users",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["users"]
        }
      }
    },
    {
      "name": "Create User",
      "request": {
        "method": "POST",
        "header": [
          {
            "key": "Content-Type",
            "value": "application/json"
          }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n    \"username\": \"testuser\",\n    \"email\": \"test@example.com\"\n}"
        },
        "url": {
          "raw": "http://localhost:5000/users",
          "protocol": "http",
          "host": ["localhost"],
          "port": "5000",
          "path": ["users"]
        }
      }
    }
  ]
}
```

2.  Set up environment variables in Postman if needed
3.  Run requests to test all endpoints

### Testing Error Cases

Test validation by sending invalid data:

``` bash
# Invalid email
curl -X POST -H "Content-Type: application/json" -d '{"username":"test","email":"invalid"}' http://localhost:5000/users

# Short username
curl -X POST -H "Content-Type: application/json" -d '{"username":"ab","email":"test@example.com"}' http://localhost:5000/users

# Empty note title
curl -X POST -H "Content-Type: application/json" -d '{"title":"","content":"content","user_id":1}' http://localhost:5000/notes
```

## Project Structure

    noteify-api/
    ├── app.py              # Main Flask application
    ├── models.py           # Data models and storage
    ├── validators.py       # Input validation functions
    ├── exceptions.py       # Custom exception classes
    ├── requirements.txt    # Python dependencies
    └── README.md          # Project documentation

## Future Enhancements

-   Database integration (SQLite, PostgreSQL, or MongoDB)
-   User authentication and authorization
-   Note categories and tags
-   Search functionality
-   Pagination for large datasets
-   Rate limiting
-   API versioning
-   Deployment configuration

## Support

For issues or questions related to the Noteify API, please check the
validation rules and error messages first. Most common issues are
related to input validation or resource not found errors.

------------------------------------------------------------------------

**Note**: This API uses in-memory storage. All data will be lost when
the server is restarted. For persistent storage, consider implementing a
database solution.

``` javascript
// This is a code block to demonstrate how to download the README
function downloadReadme() {
    const content = document.getElementById('readme-content').innerText;
    const blob = new Blob([content], { type: 'text/markdown' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'README.md';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}
```
