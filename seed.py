"""
Script to populate the database with sample data
"""
from app import create_app, db
from app.models import User, Club
from datetime import datetime, timedelta

app = create_app()

with app.app_context():
    # Clear existing data
    User.query.delete()
    Club.query.delete()
    db.session.commit()
    
    # Sample users
    users_data = [
        {
            "id": "1",
            "createdAt": datetime(2026, 11, 4, 2, 38, 10, 686000),
            "name": "Robin Tillman",
            "avatar": "https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/71.jpg",
            "password": "0xnqolj7j6wkPqu",
            "email": "Pearlie.Schuster21@yahoo.com"
        },
        {
            "id": "2",
            "createdAt": datetime(2026, 11, 4, 1, 36, 50, 719000),
            "name": "Ross Muller",
            "avatar": "https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/94.jpg",
            "password": "mpyv5tJQab07m6B",
            "email": "Wava.Vandervort31@gmail.com"
        },
        {
            "id": "3",
            "createdAt": datetime(2026, 11, 3, 18, 14, 4, 801000),
            "name": "Judith Gibson",
            "avatar": "https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/17.jpg",
            "password": "IdiJkXms7XI3O_x",
            "email": "Erik79@gmail.com"
        },
        {
            "id": "4",
            "createdAt": datetime(2026, 11, 4, 2, 25, 30, 970000),
            "name": "Renee Robel",
            "avatar": "https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/60.jpg",
            "password": "Ytv4n4YRpRFOQ4S",
            "email": "Rozella_Jenkins64@yahoo.com"
        },
        {
            "id": "5",
            "createdAt": datetime(2026, 11, 4, 3, 13, 21, 703000),
            "name": "Cedric Bradtke",
            "avatar": "https://avatars.githubusercontent.com/u/28267710",
            "password": "EFNUsXRbDLrtxAT",
            "email": "Neal90@gmail.com"
        },
        {
            "id": "6",
            "createdAt": datetime(2026, 11, 4, 3, 17, 57, 146000),
            "name": "Leticia Jakubowski",
            "avatar": "https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/13.jpg",
            "password": "bz2k5Q62GJY5E6N",
            "email": "Neva17@gmail.com"
        }
    ]
    
    # Sample clubs
    clubs_data = [
        {
            "id": "1",
            "createdAt": datetime(2026, 11, 14, 19, 53, 18, 53000),
            "name": "Boringest Club 2",
            "description": "A boring club of boring things",
            "users": ["51", "5", "45", "48"],
            "thumbnail": "https://picsum.photos/seed/huVoj4t/3156/924?grayscale&blur=4"
        },
        {
            "id": "2",
            "createdAt": datetime(2026, 11, 14, 9, 12, 52, 282000),
            "name": "Fescue",
            "description": "Solio thymbra cogito sortitus sortitus sono arcesso spargo. Corrumpo thermae tenuis vobis comis ancilla ulciscor clibanus concedo. Dapifer suggero dolores dolore.",
            "users": ["51", "12", "19", "11", "5", "56"],
            "thumbnail": "https://picsum.photos/seed/V9CHGMUGh/1426/126?grayscale&blur=5"
        },
        {
            "id": "3",
            "createdAt": datetime(2026, 11, 14, 5, 5, 30, 22000),
            "name": "wombat",
            "description": "Creo cerno consequuntur degenero causa avarus campana. Temeritas crudelis necessitatibus cupiditas bestia cupiditas vomica. Sursum patior veritas.",
            "users": [],
            "thumbnail": "https://picsum.photos/seed/gHOKSl2Wa/1830/3493?blur=8"
        }
    ]
    
    # Add users
    for user_data in users_data:
        user = User(**user_data)
        db.session.add(user)
    
    # Add clubs
    for club_data in clubs_data:
        club = Club(**club_data)
        db.session.add(club)
    
    db.session.commit()
    print("Database populated with sample data")
    print(f"Created {len(users_data)} users")
    print(f"Created {len(clubs_data)} clubs")
