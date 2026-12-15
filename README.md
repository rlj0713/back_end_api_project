# Back End API Project

A Flask-based REST API that serves clubs and users stored in a SQLite database, mimicking mockapi.io.

## Project Structure

```
back_end_api_project/
├── app/
│   ├── __init__.py        # Flask app factory
│   ├── models.py          # SQLAlchemy models
│   └── routes.py          # API endpoints
├── run.py                 # Entry point
├── seed.py                # Sample data seeder
└── requirements.txt       # Dependencies
```

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Populate the database with sample data:**
   ```bash
   python seed.py
   ```

3. **Run the server:**
   ```bash
   python run.py
   ```

The API will be available at `http://localhost:5000`

## API Endpoints

### Users

- **GET** `/users` - Get all users
- **GET** `/users/<id>` - Get a specific user
- **POST** `/users` - Create a new user
- **PUT** `/users/<id>` - Update a user
- **DELETE** `/users/<id>` - Delete a user

### Clubs

- **GET** `/clubs` - Get all clubs
- **GET** `/clubs/<id>` - Get a specific club
- **POST** `/clubs` - Create a new club
- **PUT** `/clubs/<id>` - Update a club
- **DELETE** `/clubs/<id>` - Delete a club

## User Schema

```json
{
  "id": "1",
  "createdAt": "2026-11-04T02:38:10.686Z",
  "name": "Robin Tillman",
  "avatar": "https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/71.jpg",
  "password": "0xnqolj7j6wkPqu",
  "email": "Pearlie.Schuster21@yahoo.com"
}
```

## Club Schema

```json
{
  "id": "1",
  "createdAt": "2026-11-14T19:53:18.053Z",
  "name": "Boringest Club 2",
  "description": "A boring club of boring things",
  "users": ["51", "5", "45", "48"],
  "thumbnail": "https://picsum.photos/seed/huVoj4t/3156/924?grayscale&blur=4"
}
```

## Example Requests

### Get all users
```bash
curl http://localhost:5000/users
```

### Get a specific user
```bash
curl http://localhost:5000/users/1
```

### Create a new user
```bash
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{
    "id": "7",
    "name": "John Doe",
    "email": "john@example.com",
    "password": "securepassword",
    "avatar": "https://example.com/avatar.jpg"
  }'
```

### Update a user
```bash
curl -X PUT http://localhost:5000/users/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Name",
    "email": "newemail@example.com"
  }'
```

### Delete a user
```bash
curl -X DELETE http://localhost:5000/users/1
```

### Get all clubs
```bash
curl http://localhost:5000/clubs
```

### Create a new club
```bash
curl -X POST http://localhost:5000/clubs \
  -H "Content-Type: application/json" \
  -d '{
    "id": "4",
    "name": "New Club",
    "description": "A cool new club",
    "thumbnail": "https://example.com/thumbnail.jpg",
    "users": ["1", "2"]
  }'
```
