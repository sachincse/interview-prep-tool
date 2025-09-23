from flask import Blueprint, jsonify, request, session, g
from backend import db
from backend.models import User # Import the User model

bp = Blueprint('api', __name__, url_prefix='/api')

@bp.route('/')
def index():
    return jsonify({"message": "Welcome to the Interview Prep API!"})

@bp.before_app_request
def load_logged_in_user():
    user_id = session.get('user_id')
    if user_id is None:
        g.user = None
    else:
        g.user = User.query.get(user_id)

@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not email or not password:
        return jsonify({"error": "Missing username, email, or password"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"error": "Username already exists"}), 409
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already registered"}), 409

    user = User(username=username, email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User registered successfully", "user_id": user.id}), 201

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Missing username or password"}), 400

    user = User.query.filter_by(username=username).first()

    if user is None or not user.check_password(password):
        return jsonify({"error": "Invalid username or password"}), 401

    session['user_id'] = user.id
    return jsonify({"message": "Logged in successfully", "user_id": user.id, "username": user.username}), 200

@bp.route('/logout', methods=['POST'])
def logout():
    session.pop('user_id', None)
    return jsonify({"message": "Logged out successfully"}), 200

@bp.route('/user', methods=['GET'])
def get_current_user():
    if g.user:
        return jsonify({"user_id": g.user.id, "username": g.user.username, "email": g.user.email}), 200
    return jsonify({"error": "Not logged in"}), 401