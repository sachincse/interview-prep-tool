from flask import Blueprint, request, jsonify
from backend.models import db, Note
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt, JWTManager
from sqlalchemy import or_

notes = Blueprint('notes', __name__)

# JWT error handlers
jwt = JWTManager()

@jwt.invalid_token_loader
def invalid_token_callback(error):
    print(f"Invalid token: {error}")  # Debug output
    return jsonify({"error": "Invalid token"}), 422

@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_data):
    print(f"Expired token: {jwt_data}")  # Debug output
    return jsonify({"error": "Token has expired"}), 422

# Helper function to get the current user ID from JWT token
def get_current_user_id():
    return get_jwt_identity()

@notes.route('', methods=['POST'])
@jwt_required()
def create_note():
    try:
        jwt_data = get_jwt()
        print(f"Received JWT data: {jwt_data}")  # Debug output
        
        current_user_id = get_current_user_id()
        if current_user_id is None:
            print("No user ID found in token")
            return jsonify({'error': 'Not authenticated'}), 401
            
        print(f"Creating note for user ID: {current_user_id}")
        data = request.get_json()
        print(f"Received data: {data}")  # Debug output
        required_fields = ['title', 'content']
        
        if not all(field in data for field in required_fields):
            print(f"Missing fields. Required: {required_fields}, Got: {list(data.keys())}")
            return jsonify({'error': 'Missing required fields'}), 400
    except Exception as e:
        print(f"Error in create_note: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500
    
    note = Note(
        title=data['title'],
        content=data['content'],
        user_id=current_user_id,
        is_public=data.get('is_public', False),
        type=data.get('type', 'personal'),
        interview_id=data.get('interview_id'),
        tags=data.get('tags', '')
    )
    
    try:
        db.session.add(note)
        db.session.commit()
        return jsonify({
            'id': note.id,
            'title': note.title,
            'content': note.content,
            'is_public': note.is_public,
            'type': note.type,
            'interview_id': note.interview_id,
            'tags': note.tags,
            'created_at': note.created_at.isoformat(),
            'updated_at': note.updated_at.isoformat()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not create note'}), 500

@notes.route('', methods=['GET'])
@jwt_required()
def get_notes():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    type_filter = request.args.get('type')
    search_query = request.args.get('q')
    show_public = request.args.get('show_public', type=bool)
    
    query = Note.query
    
    # Filter by type if specified
    if type_filter:
        query = query.filter(Note.type == type_filter)
    
    # Search in title, content, and tags
    if search_query:
        search = f"%{search_query}%"
        query = query.filter(
            or_(
                Note.title.ilike(search),
                Note.content.ilike(search),
                Note.tags.ilike(search)
            )
        )
    
    # Show either user's notes or public notes
    if show_public:
        query = query.filter(Note.is_public == True)
    else:
        query = query.filter(Note.user_id == get_current_user_id())
    
    # Order by most recently updated
    query = query.order_by(Note.updated_at.desc())
    
    # Paginate results
    pagination = query.paginate(page=page, per_page=per_page)
    
    return jsonify({
        'notes': [{
            'id': note.id,
            'title': note.title,
            'content': note.content,
            'is_public': note.is_public,
            'type': note.type,
            'interview_id': note.interview_id,
            'tags': note.tags,
            'created_at': note.created_at.isoformat(),
            'updated_at': note.updated_at.isoformat()
        } for note in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page
    }), 200

@notes.route('/<int:note_id>', methods=['GET'])
@jwt_required()
def get_note(note_id):
    note = Note.query.get_or_404(note_id)
    
    # Check if user has access to the note
    if not note.is_public and note.user_id != get_current_user_id():
        return jsonify({'error': 'Access denied'}), 403
    
    return jsonify({
        'id': note.id,
        'title': note.title,
        'content': note.content,
        'is_public': note.is_public,
        'type': note.type,
        'interview_id': note.interview_id,
        'tags': note.tags,
        'created_at': note.created_at.isoformat(),
        'updated_at': note.updated_at.isoformat(),
        'author': {
            'id': note.author.id,
            'username': note.author.username
        }
    }), 200

@notes.route('/<int:note_id>', methods=['PUT'])
@jwt_required()
def update_note(note_id):
    note = Note.query.get_or_404(note_id)
    
    # Check if user owns the note
    if note.user_id != get_current_user_id():
        return jsonify({'error': 'Access denied'}), 403
    
    data = request.get_json()
    
    if 'title' in data:
        note.title = data['title']
    if 'content' in data:
        note.content = data['content']
    if 'is_public' in data:
        note.is_public = data['is_public']
    if 'type' in data:
        note.type = data['type']
    if 'tags' in data:
        note.tags = data['tags']
    
    try:
        db.session.commit()
        return jsonify({
            'id': note.id,
            'title': note.title,
            'content': note.content,
            'is_public': note.is_public,
            'type': note.type,
            'interview_id': note.interview_id,
            'tags': note.tags,
            'created_at': note.created_at.isoformat(),
            'updated_at': note.updated_at.isoformat()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not update note'}), 500

@notes.route('/<int:note_id>', methods=['DELETE'])
@jwt_required()
def delete_note(note_id):
    note = Note.query.get_or_404(note_id)
    
    # Check if user owns the note
    if note.user_id != get_current_user_id():
        return jsonify({'error': 'Access denied'}), 403
    
    try:
        db.session.delete(note)
        db.session.commit()
        return jsonify({'message': 'Note deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not delete note'}), 500

@notes.route('/<int:note_id>/pdf', methods=['GET'])
@jwt_required()
def get_note_pdf(note_id):
    note = Note.query.get_or_404(note_id)
    
    # Check if user has access to the note
    if not note.is_public and note.user_id != get_current_user_id():
        return jsonify({'error': 'Access denied'}), 403
    
    try:
        # TODO: Implement PDF generation
        # For now, return a mock response
        return jsonify({'error': 'PDF generation not implemented yet'}), 501
    except Exception as e:
        return jsonify({'error': 'Could not generate PDF'}), 500