# tests/test_api.py
import pytest
import json

def test_root_endpoint(client):
    """Test the root endpoint"""
    response = client.get('/')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'message' in data
    assert data['message'] == 'Welcome to Noteify API!'

def test_create_user(client, clean_store):
    """Test creating a user"""
    user_data = {
        'username': 'testuser',
        'email': 'test@example.com'
    }
    
    response = client.post('/users', 
                         data=json.dumps(user_data),
                         content_type='application/json')
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['username'] == 'testuser'
    assert data['email'] == 'test@example.com'
    assert 'id' in data

def test_create_user_duplicate_username(client, clean_store):
    """Test creating a user with duplicate username"""
    # Create first user
    user_data = {
        'username': 'testuser',
        'email': 'test1@example.com'
    }
    client.post('/users', 
               data=json.dumps(user_data),
               content_type='application/json')
    
    # Try to create user with same username
    user_data2 = {
        'username': 'testuser',
        'email': 'test2@example.com'
    }
    response = client.post('/users', 
                         data=json.dumps(user_data2),
                         content_type='application/json')
    
    assert response.status_code == 409

def test_create_user_invalid_email(client, clean_store):
    """Test creating a user with invalid email"""
    user_data = {
        'username': 'testuser',
        'email': 'invalid-email'
    }
    
    response = client.post('/users', 
                         data=json.dumps(user_data),
                         content_type='application/json')
    
    assert response.status_code == 400

def test_get_all_users(client, clean_store):
    """Test getting all users"""
    # Create some users first
    users = [
        {'username': 'user1', 'email': 'user1@example.com'},
        {'username': 'user2', 'email': 'user2@example.com'}
    ]
    
    for user_data in users:
        client.post('/users', 
                   data=json.dumps(user_data),
                   content_type='application/json')
    
    response = client.get('/users')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 2

def test_create_note(client, clean_store):
    """Test creating a note"""
    # First create a user
    user_data = {
        'username': 'testuser',
        'email': 'test@example.com'
    }
    user_response = client.post('/users', 
                              data=json.dumps(user_data),
                              content_type='application/json')
    user_id = json.loads(user_response.data)['id']
    
    # Create a note for the user
    note_data = {
        'title': 'Test Note',
        'content': 'This is a test note',
        'user_id': user_id
    }
    
    response = client.post('/notes', 
                         data=json.dumps(note_data),
                         content_type='application/json')
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['title'] == 'Test Note'
    assert data['content'] == 'This is a test note'
    assert data['user_id'] == user_id

def test_create_note_invalid_user(client, clean_store):
    """Test creating a note with invalid user ID"""
    note_data = {
        'title': 'Test Note',
        'content': 'This is a test note',
        'user_id': 999  # Non-existent user
    }
    
    response = client.post('/notes', 
                         data=json.dumps(note_data),
                         content_type='application/json')
    
    assert response.status_code == 404

def test_get_user_notes(client, clean_store):
    """Test getting all notes for a user"""
    # Create a user
    user_data = {
        'username': 'testuser',
        'email': 'test@example.com'
    }
    user_response = client.post('/users', 
                              data=json.dumps(user_data),
                              content_type='application/json')
    user_id = json.loads(user_response.data)['id']
    
    # Create notes for the user
    notes = [
        {'title': 'Note 1', 'content': 'Content 1', 'user_id': user_id},
        {'title': 'Note 2', 'content': 'Content 2', 'user_id': user_id}
    ]
    
    for note_data in notes:
        client.post('/notes', 
                   data=json.dumps(note_data),
                   content_type='application/json')
    
    # Get user's notes
    response = client.get(f'/users/{user_id}/notes')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 2

def test_get_stats(client, clean_store):
    """Test getting statistics"""
    # Create a user
    user_data = {
        'username': 'testuser',
        'email': 'test@example.com'
    }
    user_response = client.post('/users', 
                              data=json.dumps(user_data),
                              content_type='application/json')
    user_id = json.loads(user_response.data)['id']
    
    # Create notes for the user
    notes = [
        {'title': 'Note 1', 'content': 'Content 1', 'user_id': user_id},
        {'title': 'Note 2', 'content': 'Content 2', 'user_id': user_id}
    ]
    
    for note_data in notes:
        client.post('/notes', 
                   data=json.dumps(note_data),
                   content_type='application/json')
    
    # Get statistics
    response = client.get('/stats')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['total_users'] == 1
    assert data['total_notes'] == 2
    assert len(data['users']) == 1
    assert data['users'][0]['note_count'] == 2

def test_update_user(client, clean_store):
    """Test updating a user"""
    # Create a user
    user_data = {
        'username': 'testuser',
        'email': 'test@example.com'
    }
    user_response = client.post('/users', 
                              data=json.dumps(user_data),
                              content_type='application/json')
    user_id = json.loads(user_response.data)['id']
    
    # Update the user
    update_data = {
        'username': 'updateduser',
        'email': 'updated@example.com'
    }
    
    response = client.put(f'/users/{user_id}', 
                        data=json.dumps(update_data),
                        content_type='application/json')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['username'] == 'updateduser'
    assert data['email'] == 'updated@example.com'

def test_delete_user(client, clean_store):
    """Test deleting a user"""
    # Create a user
    user_data = {
        'username': 'testuser',
        'email': 'test@example.com'
    }
    user_response = client.post('/users', 
                              data=json.dumps(user_data),
                              content_type='application/json')
    user_id = json.loads(user_response.data)['id']
    
    # Delete the user
    response = client.delete(f'/users/{user_id}')
    assert response.status_code == 200
    
    # Verify user is deleted
    response = client.get(f'/users/{user_id}')
    assert response.status_code == 404