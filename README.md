# Back End API Project

A simple Flask REST API that serves clubs and users from a SQLite database. Designed as an exemplar for students learning to build APIs.

## Project Structure

```
app/
  __init__.py      # Flask app setup
  models.py        # User and Club models
  routes.py        # API endpoints
run.py             # Start the server
seed.py            # Populate database with sample data
```

## Setup

```bash
pip install -r requirements.txt
python seed.py
python run.py
```

The API will run at `http://localhost:5000`

## API Endpoints

### Users

- `GET /users` - Get all users
- `GET /users/<id>` - Get a user by ID
- `POST /users` - Create a user
- `PUT /users/<id>` - Update a user
- `DELETE /users/<id>` - Delete a user

### Clubs

- `GET /clubs` - Get all clubs
- `GET /clubs/<id>` - Get a club by ID
- `POST /clubs` - Create a club
- `PUT /clubs/<id>` - Update a club
- `DELETE /clubs/<id>` - Delete a club

## Example Requests

```bash
# Get all users
curl http://localhost:5000/users

# Get user by ID
curl http://localhost:5000/users/1

# Create a user
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{
    "id": "10",
    "name": "John Doe",
    "email": "john@example.com",
    "password": "pass123",
    "avatar": "https://example.com/avatar.jpg"
  }'

# Update a user
curl -X PUT http://localhost:5000/users/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Doe",
    "email": "jane@example.com",
    "password": "newpass",
    "avatar": "https://example.com/jane.jpg"
  }'

# Delete a user
curl -X DELETE http://localhost:5000/users/1

# Get all clubs
curl http://localhost:5000/clubs

# Create a club
curl -X POST http://localhost:5000/clubs \
  -H "Content-Type: application/json" \
  -d '{
    "id": "10",
    "name": "New Club",
    "description": "A new club",
    "thumbnail": "https://example.com/thumb.jpg",
    "users": ["1", "2", "3"]
  }'
```

---

# Building This API: A Step-by-Step Guide

This guide walks you through building this Flask API from scratch, step by step. By the end, you'll understand how to build a simple REST API that serves JSON data from a database.

## What You'll Learn

- How to create models for your data
- How to build REST endpoints (GET, POST, PUT, DELETE)
- How to connect a database to your API
- How to serialize data to JSON
- How to seed a database with sample data

## Step 1: Create the Project Structure

```bash
mkdir back_end_api_project
cd back_end_api_project
mkdir app
touch requirements.txt run.py seed.py
touch app/__init__.py app/models.py app/routes.py
```

Your folder should now look like:
```
back_end_api_project/
  app/
    __init__.py
    models.py
    routes.py
  run.py
  seed.py
  requirements.txt
```

## Step 2: Add Dependencies to requirements.txt

Create the `requirements.txt` file with:

```
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
python-dateutil==2.8.2
```

Install them:
```bash
pip install -r requirements.txt
```

## Step 3: Create the Flask App Factory

In `app/__init__.py`, set up the Flask app and database:

```python
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///api.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    
    with app.app_context():
        from app.models import User, Club
        from app.routes import users_bp, clubs_bp
        
        db.create_all()
        app.register_blueprint(users_bp)
        app.register_blueprint(clubs_bp)
    
    return app
```

**What this does:**
- Creates a Flask app
- Configures SQLite database (`api.db`)
- Initializes the database
- Registers the blueprints (route groups)

## Step 4: Create Your Models

In `app/models.py`, define what data looks like:

```python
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
```

**What this does:**
- Defines columns (what data each model stores)
- Uses `db.Column()` to describe each field
- The `__init__` method lets you create instances with arguments
- The `to_dict()` method converts the model to JSON

## Step 5: Build Your Routes

In `app/routes.py`, create the endpoints that handle requests:

```python
from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Club

users_bp = Blueprint('users', __name__, url_prefix='/users')
clubs_bp = Blueprint('clubs', __name__, url_prefix='/clubs')

# GET all users
@users_bp.route('', methods=['GET'])
def get_users():
    users = User.query.all()
    result = []
    for user in users:
        result.append(user.to_dict())
    return jsonify(result)

# GET one user by ID
@users_bp.route('/<id>', methods=['GET'])
def get_user(id):
    user = User.query.get(id)
    return jsonify(user.to_dict())

# POST create a new user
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

# PUT update a user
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

# DELETE a user
@users_bp.route('/<id>', methods=['DELETE'])
def delete_user(id):
    user = User.query.get(id)
    db.session.delete(user)
    db.session.commit()
    return '', 204

# Same pattern for clubs...
@clubs_bp.route('', methods=['GET'])
def get_clubs():
    clubs = Club.query.all()
    result = []
    for club in clubs:
        result.append(club.to_dict())
    return jsonify(result)

# ... and so on
```

**What this does:**
- Creates blueprints (groups of routes)
- `@route()` decorators map URLs to functions
- `GET` retrieves data
- `POST` creates data
- `PUT` updates data
- `DELETE` removes data
- `db.session.commit()` saves changes to the database

## Step 6: Seed the Database

In `seed.py`, populate your database with sample data:

```python
from app import create_app, db
from app.models import User, Club

app = create_app()

with app.app_context():
    User.query.delete()
    Club.query.delete()
    
    users = [
        User(id="1", name="Robin Tillman", email="robin@example.com", password="pass123", avatar="https://example.com/avatar.jpg"),
        User(id="2", name="Ross Muller", email="ross@example.com", password="pass456", avatar="https://example.com/ross.jpg"),
    ]
    
    clubs = [
        Club(id="1", name="Art Club", description="For artists", thumbnail="https://example.com/art.jpg", users=["1", "2"]),
        Club(id="2", name="Chess Club", description="For chess lovers", thumbnail="https://example.com/chess.jpg", users=["1"]),
    ]
    
    db.session.add_all(users)
    db.session.add_all(clubs)
    db.session.commit()
    
    print("✓ Database seeded")
```

Run it:
```bash
python seed.py
```

## Step 7: Create the Entry Point

In `run.py`, start your server:

```python
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

Run it:
```bash
python run.py
```

Your API is now live at `http://localhost:5000`

## Step 8: Test Your API

Use `curl` or Postman to test:

```bash
# Get all users
curl http://localhost:5000/users

# Create a user
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"id":"10","name":"John","email":"john@example.com","password":"pass","avatar":"https://example.com/john.jpg"}'

# Update a user
curl -X PUT http://localhost:5000/users/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"Robin Updated","email":"robin@new.com","password":"newpass","avatar":"https://example.com/new.jpg"}'

# Delete a user
curl -X DELETE http://localhost:5000/users/1
```

## Understanding REST

Every action uses one of four HTTP methods:

| Method | Action | Example |
|--------|--------|---------|
| `GET` | Read data | Get all users, get one user |
| `POST` | Create data | Add a new user |
| `PUT` | Update data | Change a user's email |
| `DELETE` | Remove data | Delete a user |

The URL path tells you what resource, and the method tells you what to do to it.

## Key Concepts

**Models:** Define what data looks like (User, Club)

**Blueprints:** Group related routes together (`users_bp`, `clubs_bp`)

**Routes:** Map URLs to functions that handle requests

**to_dict():** Converts a model instance to JSON so it can be sent over the internet

**db.session:** Tracks changes and saves them to the database with `commit()`

**Query:** `User.query.all()` gets all users, `User.query.get(id)` gets one

## Challenges to Try Next

1. Add a third resource, like `events`
2. Add validation (make sure emails are real email addresses)
3. Add error handling (what if a user doesn't exist?)
4. Add filtering (get clubs with more than 3 members)
5. Add sorting (sort users alphabetically)
6. Create a frontend that uses this API


