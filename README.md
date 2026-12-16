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
    "id": "58",
    "name": "John Doe",
    "email": "john@example.com",
    "password": "pass123",
    "avatar": "https://example.com/avatar.jpg"
  }'

# Update a user
curl -X PUT http://localhost:5000/users/58 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Doe",
    "email": "jane@example.com",
    "password": "newpass",
    "avatar": "https://example.com/jane.jpg"
  }'

# Delete a user
curl -X DELETE http://localhost:5000/users/58

# Get all clubs
curl http://localhost:5000/clubs

# Create a club
curl -X POST http://localhost:5000/clubs \
  -H "Content-Type: application/json" \
  -d '{
    "id": "18",
    "name": "New Club",
    "description": "A new club",
    "thumbnail": "https://example.com/thumb.jpg",
    "users": ["1", "2", "3"]
  }'
```

---

# Building Your Own API

Now that you understand the concepts from the Flask Bootcamp, you're ready to build your own API!

**Complete guide available in:** [FLASK_BOOTCAMP_DAY_7_10.ipynb](./student_guide/FLASK_BOOTCAMP_DAY_7_10.ipynb)

The BUILD_GUIDE walks you through:

1. **Designing your app** (18 questions to plan everything before you code)
2. **Building your app step-by-step** (8 steps from setup to testing)
3. **Understanding REST** (HTTP methods and patterns)

## Quick Start

1. Open [FLASK_BOOTCAMP_DAY_7_10.ipynb](./student_guide/FLASK_BOOTCAMP_DAY_7_10.ipynb)
3. Answer all 18 design questions
4. Create a design document
5. Follow the 8-step implementation guide
6. Test your API with curl

