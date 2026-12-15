"""
Script to populate the database with sample data
"""
from app import create_app, db
from app.models import User, Club

app = create_app()

with app.app_context():
    User.query.delete()
    Club.query.delete()
    
    users = [
        User(id="1", name="Robin Tillman", email="Pearlie.Schuster21@yahoo.com", password="0xnqolj7j6wkPqu", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/71.jpg"),
        User(id="2", name="Ross Muller", email="Wava.Vandervort31@gmail.com", password="mpyv5tJQab07m6B", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/94.jpg"),
        User(id="3", name="Judith Gibson", email="Erik79@gmail.com", password="IdiJkXms7XI3O_x", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/17.jpg"),
        User(id="4", name="Renee Robel", email="Rozella_Jenkins64@yahoo.com", password="Ytv4n4YRpRFOQ4S", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/60.jpg"),
        User(id="5", name="Cedric Bradtke", email="Neal90@gmail.com", password="EFNUsXRbDLrtxAT", avatar="https://avatars.githubusercontent.com/u/28267710"),
        User(id="6", name="Leticia Jakubowski", email="Neva17@gmail.com", password="bz2k5Q62GJY5E6N", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/13.jpg"),
    ]
    
    clubs = [
        Club(id="1", name="Boringest Club 2", description="A boring club of boring things", thumbnail="https://picsum.photos/seed/huVoj4t/3156/924?grayscale&blur=4", users=["51", "5", "45", "48"]),
        Club(id="2", name="Fescue", description="Solio thymbra cogito sortitus sortitus sono arcesso spargo. Corrumpo thermae tenuis vobis comis ancilla ulciscor clibanus concedo. Dapifer suggero dolores dolore.", thumbnail="https://picsum.photos/seed/V9CHGMUGh/1426/126?grayscale&blur=5", users=["51", "12", "19", "11", "5", "56"]),
        Club(id="3", name="wombat", description="Creo cerno consequuntur degenero causa avarus campana. Temeritas crudelis necessitatibus cupiditas bestia cupiditas vomica. Sursum patior veritas.", thumbnail="https://picsum.photos/seed/gHOKSl2Wa/1830/3493?blur=8", users=[]),
    ]
    
    db.session.add_all(users)
    db.session.add_all(clubs)
    db.session.commit()
    
    print("✓ Database seeded")
