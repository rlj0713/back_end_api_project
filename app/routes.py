from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Club

users_bp = Blueprint('users', __name__, url_prefix='/users')
clubs_bp = Blueprint('clubs', __name__, url_prefix='/clubs')


# ========== USER ROUTES ==========

@users_bp.route('', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([user.to_dict() for user in users]), 200


@users_bp.route('/<user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user.to_dict()), 200


@users_bp.route('', methods=['POST'])
def create_user():
    data = request.get_json()
    
    # Validate required fields
    if not data or not all(key in data for key in ['id', 'name', 'email', 'password']):
        return jsonify({'error': 'Missing required fields: id, name, email, password'}), 400
    
    # Check if user already exists
    if User.query.get(data['id']):
        return jsonify({'error': 'User with this ID already exists'}), 400
    
    try:
        user = User(
            id=data['id'],
            name=data['name'],
            email=data['email'],
            password=data['password'],
            avatar=data.get('avatar', None)
        )
        db.session.add(user)
        db.session.commit()
        return jsonify(user.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@users_bp.route('/<user_id>', methods=['PUT'])
def update_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        if 'name' in data:
            user.name = data['name']
        if 'email' in data:
            user.email = data['email']
        if 'password' in data:
            user.password = data['password']
        if 'avatar' in data:
            user.avatar = data['avatar']
        
        db.session.commit()
        return jsonify(user.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@users_bp.route('/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    try:
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': 'User deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


# ========== CLUB ROUTES ==========

@clubs_bp.route('', methods=['GET'])
def get_clubs():
    clubs = Club.query.all()
    return jsonify([club.to_dict() for club in clubs]), 200


@clubs_bp.route('/<club_id>', methods=['GET'])
def get_club(club_id):
    club = Club.query.get(club_id)
    if not club:
        return jsonify({'error': 'Club not found'}), 404
    return jsonify(club.to_dict()), 200


@clubs_bp.route('', methods=['POST'])
def create_club():
    data = request.get_json()
    
    # Validate required fields
    if not data or not all(key in data for key in ['id', 'name']):
        return jsonify({'error': 'Missing required fields: id, name'}), 400
    
    # Check if club already exists
    if Club.query.get(data['id']):
        return jsonify({'error': 'Club with this ID already exists'}), 400
    
    try:
        club = Club(
            id=data['id'],
            name=data['name'],
            description=data.get('description', None),
            thumbnail=data.get('thumbnail', None),
            users=data.get('users', [])
        )
        db.session.add(club)
        db.session.commit()
        return jsonify(club.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@clubs_bp.route('/<club_id>', methods=['PUT'])
def update_club(club_id):
    club = Club.query.get(club_id)
    if not club:
        return jsonify({'error': 'Club not found'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        if 'name' in data:
            club.name = data['name']
        if 'description' in data:
            club.description = data['description']
        if 'thumbnail' in data:
            club.thumbnail = data['thumbnail']
        if 'users' in data:
            club.users = data['users']
        
        db.session.commit()
        return jsonify(club.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@clubs_bp.route('/<club_id>', methods=['DELETE'])
def delete_club(club_id):
    club = Club.query.get(club_id)
    if not club:
        return jsonify({'error': 'Club not found'}), 404
    
    try:
        db.session.delete(club)
        db.session.commit()
        return jsonify({'message': 'Club deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
