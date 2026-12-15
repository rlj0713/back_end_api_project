from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Club

users_bp = Blueprint('users', __name__, url_prefix='/users')
clubs_bp = Blueprint('clubs', __name__, url_prefix='/clubs')

# ========== USERS ==========

@users_bp.route('', methods=['GET'])
def get_users():
    users = User.query.all()
    result = []
    for user in users:
        result.append(user.to_dict())
    return jsonify(result)

@users_bp.route('/<id>', methods=['GET'])
def get_user(id):
    user = User.query.get(id)
    return jsonify(user.to_dict())

@users_bp.route('', methods=['POST'])
def create_user():
    data = request.get_json()
    user = User(
        id=data['id'],
        name=data['name'],
        email=data['email'],
        password=data['password'],
        avatar=data['avatar']
    )
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201

@users_bp.route('/<id>', methods=['PUT'])
def update_user(id):
    user = User.query.get(id)
    data = request.get_json()
    user.name = data['name']
    user.email = data['email']
    user.password = data['password']
    user.avatar = data['avatar']
    db.session.commit()
    return jsonify(user.to_dict())

@users_bp.route('/<id>', methods=['DELETE'])
def delete_user(id):
    user = User.query.get(id)
    db.session.delete(user)
    db.session.commit()
    return '', 204

# ========== CLUBS ==========

@clubs_bp.route('', methods=['GET'])
def get_clubs():
    clubs = Club.query.all()
    result = []
    for club in clubs:
        result.append(club.to_dict())
    return jsonify(result)

@clubs_bp.route('/<id>', methods=['GET'])
def get_club(id):
    club = Club.query.get(id)
    return jsonify(club.to_dict())

@clubs_bp.route('', methods=['POST'])
def create_club():
    data = request.get_json()
    club = Club(
        id=data['id'],
        name=data['name'],
        description=data['description'],
        thumbnail=data['thumbnail'],
        users=data['users']
    )
    db.session.add(club)
    db.session.commit()
    return jsonify(club.to_dict()), 201

@clubs_bp.route('/<id>', methods=['PUT'])
def update_club(id):
    club = Club.query.get(id)
    data = request.get_json()
    club.name = data['name']
    club.description = data['description']
    club.thumbnail = data['thumbnail']
    club.users = data['users']
    db.session.commit()
    return jsonify(club.to_dict())

@clubs_bp.route('/<id>', methods=['DELETE'])
def delete_club(id):
    club = Club.query.get(id)
    db.session.delete(club)
    db.session.commit()
    return '', 204
