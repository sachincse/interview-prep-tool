from backend import db
from backend.models import Note, User
from datetime import datetime
import json

def test_create_note(app, client, test_user, auth_headers):
    # Test creating a new note
    response = client.post('/api/notes', json={
        'title': 'Test Note',
        'content': 'Test Content',
        'type': 'personal',
        'is_public': False,
        'tags': 'test,sample'
    }, headers=auth_headers)
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['title'] == 'Test Note'
    assert data['content'] == 'Test Content'
    assert not data['is_public']

def test_get_notes(app, client, test_user, auth_headers):
    # Create some test notes
    with app.app_context():
        notes = [
            Note(
                title=f'Note {i}',
                content=f'Content {i}',
                user_id=test_user.id,
                type='personal',
                tags=f'tag{i}'
            ) for i in range(3)
        ]
        db.session.add_all(notes)
        db.session.commit()
    
    # Test getting all notes
    response = client.get('/api/notes', headers=auth_headers)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data['notes']) == 3
    assert data['total'] == 3

def test_get_note(app, client, test_user, auth_headers):
    # Create a test note
    with app.app_context():
        note = Note(
            title='Test Note',
            content='Test Content',
            user_id=test_user.id,
            type='personal'
        )
        db.session.add(note)
        db.session.commit()
        note_id = note.id
    
    # Test getting the note
    response = client.get(f'/api/notes/{note_id}', headers=auth_headers)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['title'] == 'Test Note'
    assert data['content'] == 'Test Content'

def test_update_note(app, client, test_user, auth_headers):
    # Create a test note
    with app.app_context():
        note = Note(
            title='Test Note',
            content='Test Content',
            user_id=test_user.id,
            type='personal'
        )
        db.session.add(note)
        db.session.commit()
        note_id = note.id
    
    # Test updating the note
    response = client.put(f'/api/notes/{note_id}', json={
        'title': 'Updated Title',
        'content': 'Updated Content'
    }, headers=auth_headers)
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['title'] == 'Updated Title'
    assert data['content'] == 'Updated Content'

def test_delete_note(app, client, test_user, auth_headers):
    # Create a test note
    with app.app_context():
        note = Note(
            title='Test Note',
            content='Test Content',
            user_id=test_user.id,
            type='personal'
        )
        db.session.add(note)
        db.session.commit()
        note_id = note.id
    
    # Test deleting the note
    response = client.delete(f'/api/notes/{note_id}', headers=auth_headers)
    assert response.status_code == 200
    
    # Verify note is deleted
    response = client.get(f'/api/notes/{note_id}', headers=auth_headers)
    assert response.status_code == 404

def test_note_search(app, client, test_user, auth_headers):
    # Create some test notes
    with app.app_context():
        notes = [
            Note(
                title='Python Interview',
                content='Python programming questions',
                user_id=test_user.id,
                type='interview',
                tags='python,programming'
            ),
            Note(
                title='React Tips',
                content='React best practices',
                user_id=test_user.id,
                type='personal',
                tags='react,frontend'
            )
        ]
        db.session.add_all(notes)
        db.session.commit()
    
    # Test searching notes
    response = client.get('/api/notes?q=python', headers=auth_headers)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data['notes']) == 1
    assert data['notes'][0]['title'] == 'Python Interview'
    
    # Test filtering by type
    response = client.get('/api/notes?type=interview', headers=auth_headers)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data['notes']) == 1
    assert data['notes'][0]['type'] == 'interview'

def test_public_note_access(app, client, auth_headers):
    # Create another user and a public note
    with app.app_context():
            # Create the other user first
            other_user = User(username='other', email='other@example.com')
            other_user.set_password('password123')
            db.session.add(other_user)
            db.session.commit()
            
            # Create the note with the user_id after committing the user
            note = Note(
                title='Public Note',
                content='Public Content',
                user_id=other_user.id,
                type='personal',
                is_public=True
            )
            db.session.add(note)
            db.session.commit()
            note_id = note.id    # Test accessing public note
    response = client.get(f'/api/notes/{note_id}', headers=auth_headers)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['title'] == 'Public Note'
    
    # Test listing public notes
    response = client.get('/api/notes?show_public=true', headers=auth_headers)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert any(note['title'] == 'Public Note' for note in data['notes'])