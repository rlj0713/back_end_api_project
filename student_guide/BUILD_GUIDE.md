# Build Guide: Design Before You Code

Before you write a single line of code, you need to design your API.

This guide walks you through asking the right questions and planning your project. When you're done, you'll have a complete blueprint to follow while coding.

---

## Part 1: Project Vision

Start with the big picture. What is your app? Who uses it? What problem does it solve?

### Question 1: What is your app called?

Pick a name for your project.

**Example:** "Music Festival API" or "Recipe Database API"

**Your answer:**
```
[Write your app name here]
```

---

### Question 2: What does your app do in one sentence?

Describe the main purpose.

**Example:** "This API manages music festivals and the artists that perform at them."

**Your answer:**
```
[Write one sentence describing your app]
```

---

### Question 3: Who uses this app?

Think about your users. Are they students? Businesses? Fans?

**Example:** "Festival organizers and music fans looking for event information."

**Your answer:**
```
[Write who your users are]
```

---

### Question 4: What problem does it solve?

Why does this app exist? What makes it useful?

**Example:** "It allows fans to quickly find which artists are performing at which festivals without visiting 10 different websites."

**Your answer:**
```
[Write the problem it solves]
```

---

## Part 2: Identify Your Data

Now think about the data your app will manage. What "things" does your app store?

Look at the example API in the README:
- It manages **Users** and **Clubs**
- Users have: name, email, password, avatar, createdAt
- Clubs have: name, description, users (list), thumbnail, createdAt

---

### Question 5: What are your main data types?

What are the 2-3 main "things" your app manages?

**Example:** "Festivals" and "Artists"

**Your answer:**
```
[List 2-3 data types your app manages]
Example:
- Festival
- Artist
```

---

### Question 6: What information does each data type need?

For each type, list the fields (properties) it should have.

**Example:**
```
Festival:
- id
- name
- location
- date
- description
- artists (list of artist IDs)
- thumbnail
- createdAt

Artist:
- id
- name
- genre
- bio
- image
- createdAt
```

**Your answer:**
```
[For each data type, list its fields]
```

---

### Question 7: What data types are best suited for each field?

Should each field be a string, number, list, etc.?

Reference table:
- `String`: Text (names, emails, descriptions)
- `Integer`: Whole numbers (ages, counts)
- `DateTime`: Timestamps (createdAt, updatedAt)
- `JSON/List`: Arrays of data (users in a club)

**Example:**
```
Festival:
- id: String
- name: String
- location: String
- date: String (or DateTime)
- description: String
- artists: List (of strings/IDs)
- thumbnail: String (URL)
- createdAt: DateTime
```

**Your answer:**
```
[For each field, specify its data type]
```

---

## Part 3: Design Your HTTP Endpoints

Now design the API endpoints. For each data type, you'll typically have 5 CRUD endpoints:
- `GET /resource` - Get all
- `GET /resource/<id>` - Get one
- `POST /resource` - Create
- `PUT /resource/<id>` - Update
- `DELETE /resource/<id>` - Delete

---

### Question 8: What are your endpoint URLs?

Design the base URLs for each data type.

**Example:**
```
/festivals
/artists
```

**Your answer:**
```
[List your base endpoint URLs]
```

---

### Question 9: Map out all your endpoints

For each data type, create a full endpoint table.

**Example:**
```
FESTIVALS:
GET    /festivals           - Get all festivals
GET    /festivals/<id>      - Get one festival by ID
POST   /festivals           - Create a new festival
PUT    /festivals/<id>      - Update a festival
DELETE /festivals/<id>      - Delete a festival

ARTISTS:
GET    /artists             - Get all artists
GET    /artists/<id>        - Get one artist by ID
POST   /artists             - Create a new artist
PUT    /artists/<id>        - Update an artist
DELETE /artists/<id>        - Delete an artist
```

**Your answer:**
```
[Map out all your endpoints]
```

---

### Question 10: What data goes IN for POST requests?

When creating new items, what fields does the client send?

**Example:**
```
POST /festivals
Request body (JSON):
{
  "id": "1",
  "name": "Coachella 2024",
  "location": "Indio, California",
  "date": "2024-04-13",
  "description": "Music and arts festival",
  "artists": [],
  "thumbnail": "https://example.com/coachella.jpg"
}
```

**Your answer:**
```
[For each POST endpoint, write the request body in JSON]
```

---

### Question 11: What data comes OUT for GET requests?

What does a successful GET response look like?

**Example:**
```
GET /festivals/1
Response (JSON):
{
  "id": "1",
  "name": "Coachella 2024",
  "location": "Indio, California",
  "date": "2024-04-13",
  "description": "Music and arts festival",
  "artists": ["1", "2", "3"],
  "thumbnail": "https://example.com/coachella.jpg",
  "createdAt": "2024-01-01T12:00:00Z"
}
```

**Your answer:**
```
[For each GET endpoint, write an example response in JSON]
```

---

### Question 12: What data goes IN for PUT requests?

When updating items, what can be changed?

**Example:**
```
PUT /festivals/1
Request body (JSON):
{
  "name": "Coachella 2024 - Updated",
  "location": "Indio, California",
  "date": "2024-04-14",
  "description": "Updated description",
  "artists": ["1", "2", "3", "4"],
  "thumbnail": "https://example.com/coachella-new.jpg"
}
```

**Your answer:**
```
[For each PUT endpoint, write the request body]
```

---

## Part 4: Plan Your Project Structure

Design how your files will be organized.

---

### Question 13: What is your project folder structure?

Copy the structure from the README and modify it for your app.

**Example:**
```
festival_api/
  app/
    __init__.py          # Flask app setup
    models.py            # Festival and Artist models
    routes.py            # API endpoints
  run.py                 # Start the server
  seed.py                # Populate database with sample data
  requirements.txt       # Dependencies
  README.md              # Documentation
```

**Your answer:**
```
[Draw out your folder structure]
```

---

### Question 14: What dependencies will you need?

You'll always need Flask and Flask-SQLAlchemy. Do you need anything else?

**Example:**
```
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
python-dateutil==2.8.2
```

**Your answer:**
```
[List your dependencies]
```

---

## Part 5: Create Your Models (Classes)

Now design your database models. These are the Python classes that represent your data.

---

### Question 15: Write out your model classes (pseudo-code)

For each data type, write out the class structure. You don't need real code yet, just the shape.

**Example:**
```python
class Festival:
    id (String, primary key)
    name (String)
    location (String)
    date (String)
    description (Text)
    artists (List/JSON)
    thumbnail (String)
    createdAt (DateTime, auto-set)
    
    __init__(id, name, location, date, description, artists, thumbnail):
        # Set all properties
    
    to_dict():
        # Return a dictionary with all properties

class Artist:
    id (String, primary key)
    name (String)
    genre (String)
    bio (Text)
    image (String)
    createdAt (DateTime, auto-set)
    
    __init__(id, name, genre, bio, image):
        # Set all properties
    
    to_dict():
        # Return a dictionary with all properties
```

**Your answer:**
```python
[Write out your model classes]
```

---

### Question 16: What sample data will you seed?

Create 2-3 sample records for each data type that you'll put in the database when you start.

**Example:**
```python
festivals = [
    Festival(
        id="1",
        name="Coachella",
        location="Indio, California",
        date="2024-04-13",
        description="Music festival",
        artists=["1", "2"],
        thumbnail="https://example.com/coachella.jpg"
    ),
    Festival(
        id="2",
        name="Burning Man",
        location="Black Rock, Nevada",
        date="2024-08-25",
        description="Art and music festival",
        artists=["1", "3"],
        thumbnail="https://example.com/burningman.jpg"
    ),
]

artists = [
    Artist(
        id="1",
        name="The Weeknd",
        genre="R&B/Pop",
        bio="Canadian pop artist",
        image="https://example.com/weeknd.jpg"
    ),
    Artist(
        id="2",
        name="Billie Eilish",
        genre="Pop",
        bio="American pop singer",
        image="https://example.com/eilish.jpg"
    ),
]
```

**Your answer:**
```python
[Create 2-3 sample records for each of your data types]
```

---

## Part 6: Review Your Design

Before you code, do a final check.

### Question 17: Review and Self-Check

Answer these questions to make sure your design is solid:

1. Can I draw a diagram of my data types and how they relate?
   - YES [ ] NO [ ]

2. Do I know exactly what each GET endpoint returns?
   - YES [ ] NO [ ]

3. Do I know exactly what each POST endpoint receives?
   - YES [ ] NO [ ]

4. Do I have sample data ready to seed?
   - YES [ ] NO [ ]

5. Have I written out all my models with all their fields?
   - YES [ ] NO [ ]

6. Do I know the URL and HTTP method for every action?
   - YES [ ] NO [ ]

If you answered NO to any of these, go back and fill in the missing answers before coding.

---

## Part 7: Create Your Design Document

Before submitting, create a summary document with all your answers.

### Question 18: Create Your Design Document

Copy this template and fill it in with all your answers:

---

**PROJECT DESIGN DOCUMENT**

**Project Name:** [Your answer to Q1]

**What it does:** [Your answer to Q2]

**Users:** [Your answer to Q3]

**Problem it solves:** [Your answer to Q4]

---

**Data Types:** [Your answer to Q5]

**Fields per data type:** [Your answer to Q6]

**Data types (String/Integer/etc):** [Your answer to Q7]

---

**Endpoint base URLs:** [Your answer to Q8]

**All endpoints:** [Your answer to Q9]

**POST request bodies:** [Your answer to Q10]

**GET response bodies:** [Your answer to Q11]

**PUT request bodies:** [Your answer to Q12]

---

**Folder structure:** [Your answer to Q13]

**Dependencies:** [Your answer to Q14]

---

**Model classes:** [Your answer to Q15]

**Sample data:** [Your answer to Q16]

---

Save this document. You'll reference it while coding. When you're done building, compare your actual code to this design document—do they match?

---

## Part 8: Build Your API (Step-by-Step)

Now you're ready to code! Follow these steps to build your API.

---

### Step 1: Create the Project Structure

Open your terminal and create the folders and files:

```bash
mkdir my_api_project
cd my_api_project
mkdir app
touch requirements.txt run.py seed.py
touch app/__init__.py app/models.py app/routes.py
```

Your folder should now look like:
```
my_api_project/
  app/
    __init__.py
    models.py
    routes.py
  run.py
  seed.py
  requirements.txt
```

---

### Step 2: Add Dependencies to requirements.txt

Open `requirements.txt` and add the dependencies you planned (from your answer to Question 14).

If you're not sure, use these:

```
Flask==2.3.3
Flask-SQLAlchemy==3.0.5
python-dateutil==2.8.2
```

Then install them:

```bash
pip install -r requirements.txt
```

---

### Step 3: Create the Flask App Factory

In `app/__init__.py`, copy this code and modify it for your app:

```python
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{basedir}/api.db'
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

Change `User, Club` to your model names. Change `users_bp, clubs_bp` to your blueprint names.

---

### Step 4: Create Your Models

In `app/models.py`, write out your model classes using your answers from Question 15.

Here's the pattern:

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
```

Replace `User` with your model name. Add all the fields from your answers to Questions 6 and 7.

---

### Step 5: Build Your Routes

In `app/routes.py`, create all your endpoints using your answers from Question 9.

Here's the pattern:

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
```

Replace the field names with your model's fields. Create blueprints for each of your data types.

---

### Step 6: Seed the Database

In `seed.py`, use your sample data from Question 16:

```python
from app import create_app, db
from app.models import User, Club

app = create_app()

with app.app_context():
    User.query.delete()
    Club.query.delete()
    
    users = [
        User(id="1", name="Robin", email="robin@example.com", password="pass123", avatar="https://example.com/robin.jpg"),
        User(id="2", name="Ross", email="ross@example.com", password="pass456", avatar="https://example.com/ross.jpg"),
    ]
    
    clubs = [
        Club(id="1", name="Art Club", description="For artists", thumbnail="https://example.com/art.jpg", users=["1", "2"]),
        Club(id="2", name="Chess Club", description="For chess lovers", thumbnail="https://example.com/chess.jpg", users=["1"]),
    ]
    
    db.session.add_all(users)
    db.session.add_all(clubs)
    db.session.commit()
    
    print("Database seeded")
```

Replace the sample data with your data from Question 16.

Run it:

```bash
python seed.py
```

---

### Step 7: Create the Entry Point

In `run.py`, copy this code:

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

---

### Step 8: Test Your API

Use `curl` to test your endpoints. Use your answers from Questions 9-12 as a reference.

Example commands:

```bash
# Get all users
curl http://localhost:5000/users

# Get one user
curl http://localhost:5000/users/1

# Create a user
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"id":"10","name":"John","email":"john@example.com","password":"pass","avatar":"https://example.com/john.jpg"}'

# Update a user
curl -X PUT http://localhost:5000/users/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"Jane","email":"jane@example.com","password":"newpass","avatar":"https://example.com/jane.jpg"}'

# Delete a user
curl -X DELETE http://localhost:5000/users/1
```

---

## Understanding REST

Every action uses one of four HTTP methods:

| Method | Action | Example |
|--------|--------|---------|
| `GET` | Read data | Get all users, get one user |
| `POST` | Create data | Add a new user |
| `PUT` | Update data | Change a user's email |
| `DELETE` | Remove data | Delete a user |

The URL path tells you what resource, and the method tells you what to do to it.

---

## Key Concepts

**Models:** Define what data looks like (User, Club)

**Blueprints:** Group related routes together (users_bp, clubs_bp)

**Routes:** Map URLs to functions that handle requests

**to_dict():** Converts a model instance to JSON so it can be sent over the internet

**db.session:** Tracks changes and saves them to the database with `commit()`

**Query:** `User.query.all()` gets all users, `User.query.get(id)` gets one

---

## Ready to Code?

If you've answered all 18 questions in the design section, you're ready to start building!

1. Use your design document as a reference
2. Start with Step 1: Create the Project Structure
3. Work through each step methodically
4. Test each endpoint as you go

Good luck!
