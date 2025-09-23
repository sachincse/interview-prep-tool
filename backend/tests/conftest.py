import pytest
from backend import create_app, db
from backend.models import User
import json

@pytest.fixture
def app():
    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'SECRET_KEY': 'test-key',
        'JWT_SECRET_KEY': 'jwt-test-key'
    })
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def test_user(app):
    with app.app_context():
        user = User(username='testuser', email='testuser@example.com')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
        user_id = user.id
        
    # Return a fresh instance of the user in a new session
    with app.app_context():
        user = db.session.get(User, user_id)
        return user

@pytest.fixture
def auth_headers(app, client, test_user):
    # Login to get JWT token
    response = client.post('/api/auth/login', json={
        'email': test_user.email,
        'password': 'password123'
    })
    resp_data = json.loads(response.data)
    print(f'Login response: {resp_data}')
    token = resp_data['access_token']
    return {'Authorization': f'Bearer {token}'}