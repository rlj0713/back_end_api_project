from datetime import datetime
from app import db

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    avatar = db.Column(db.String(500), nullable=True)
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'password': self.password,
            'avatar': self.avatar,
            'createdAt': self.createdAt.isoformat() + 'Z' if self.createdAt else None
        }
    
    def __repr__(self):
        return f'<User {self.id}: {self.name}>'


class Club(db.Model):
    __tablename__ = 'clubs'
    
    id = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    thumbnail = db.Column(db.String(500), nullable=True)
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)
    users = db.Column(db.JSON, default=list)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'thumbnail': self.thumbnail,
            'users': self.users or [],
            'createdAt': self.createdAt.isoformat() + 'Z' if self.createdAt else None
        }
    
    def __repr__(self):
        return f'<Club {self.id}: {self.name}>'
