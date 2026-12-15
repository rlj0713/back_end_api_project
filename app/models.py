from datetime import datetime
from app import db

class User(db.Model):
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(255))
    email = db.Column(db.String(255))
    password = db.Column(db.String(255))
    avatar = db.Column(db.String(500))
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __init__(self, id, name, email, password, avatar):
        self.id = id
        self.name = name
        self.email = email
        self.password = password
        self.avatar = avatar
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'password': self.password,
            'avatar': self.avatar,
            'createdAt': self.createdAt.isoformat() + 'Z'
        }

class Club(db.Model):
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(255))
    description = db.Column(db.Text)
    thumbnail = db.Column(db.String(500))
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)
    users = db.Column(db.JSON, default=list)
    
    def __init__(self, id, name, description, thumbnail, users):
        self.id = id
        self.name = name
        self.description = description
        self.thumbnail = thumbnail
        self.users = users
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'thumbnail': self.thumbnail,
            'users': self.users or [],
            'createdAt': self.createdAt.isoformat() + 'Z'
        }

