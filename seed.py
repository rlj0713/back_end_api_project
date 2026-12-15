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
        User(id="7", name="Elias Predovic", email="Braxton.Purdy64@yahoo.com", password="S6XM0arfDCXm6QQ", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/95.jpg"),
        User(id="8", name="Rosemarie Cruickshank", email="Verla_Hills78@gmail.com", password="n36qtMCuB7aCK1I", avatar="https://avatars.githubusercontent.com/u/72385201"),
        User(id="9", name="Dr. Helen Waelchi DDS", email="Athena.Armstrong96@yahoo.com", password="u9uGaT8BgbRbMaM", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/12.jpg"),
        User(id="10", name="Clinton Feest", email="Garfield.Predovic@hotmail.com", password="Bg5z3kbKSVFbpPz", avatar="https://avatars.githubusercontent.com/u/28079102"),
        User(id="11", name="Carlos Raynor", email="Jo20@gmail.com", password="r_jX7VAQXFGCtqf", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/37.jpg"),
        User(id="12", name="Bobbie Wilderman Jr.", email="Janet.Boehm25@gmail.com", password="3Y2FeGS6Wt95Gam", avatar="https://avatars.githubusercontent.com/u/92363669"),
        User(id="13", name="Muriel Hahn", email="Pierre.Keeling@gmail.com", password="dIqhmC9wiNh6ULQ", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/77.jpg"),
        User(id="14", name="Miss Celia Roob", email="Christian_Bruen36@hotmail.com", password="FK0pKX4eD0h7INd", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/63.jpg"),
        User(id="15", name="Kathy Parisian IV", email="Raina.Daugherty48@yahoo.com", password="Z9v9Oh4HVdualgY", avatar="https://avatars.githubusercontent.com/u/53684865"),
        User(id="16", name="Drew Kunde", email="Chad.Boehm3@hotmail.com", password="M5PUKMxm3bKS2Ha", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/21.jpg"),
        User(id="17", name="Josephine Von", email="Margarete.Ziemann@hotmail.com", password="vLUlYLQyfAceLkF", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/24.jpg"),
        User(id="18", name="Terrance Sawayn", email="Mabel.Walter@gmail.com", password="6myNA7jssfI1seS", avatar="https://avatars.githubusercontent.com/u/52109062"),
        User(id="19", name="Candace Parisian", email="Ambrose93@gmail.com", password="ZQRVQIxKvQGc4s6", avatar="https://avatars.githubusercontent.com/u/93749979"),
        User(id="20", name="Wallace Hoeger", email="Vincent_Leannon53@gmail.com", password="Hf9SNy_kgKj7Rcd", avatar="https://avatars.githubusercontent.com/u/55249434"),
        User(id="21", name="Samuel Hessel", email="Norbert.Lueilwitz77@hotmail.com", password="mRVyIlzuDsjeNQT", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/79.jpg"),
        User(id="22", name="Scott Prosacco", email="Jamil51@hotmail.com", password="QxtfucbImBoRkIz", avatar="https://avatars.githubusercontent.com/u/6567998"),
        User(id="24", name="Warren Jones", email="Ford3@yahoo.com", password="UlES_6uuRv7jW_h", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/20.jpg"),
        User(id="25", name="Winifred Emmerich", email="Dariana.Lind@hotmail.com", password="tqbP6SGyjvCouEZ", avatar="https://avatars.githubusercontent.com/u/96555269"),
        User(id="26", name="Kay Stracke", email="Gerardo_Jacobs53@hotmail.com", password="2UFunIW86xetlVS", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/71.jpg"),
        User(id="27", name="Shelly Rodriguez", email="Frieda94@yahoo.com", password="lJlQ7BBwCqNMwDE", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/4.jpg"),
        User(id="28", name="Kristy Herman", email="Demetris_Ferry@hotmail.com", password="mBhLYEXws3O4NF1", avatar="https://avatars.githubusercontent.com/u/46632507"),
        User(id="29", name="Wade Kub", email="Ashley.Cole80@yahoo.com", password="XJ5SpYx108DC6XB", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/0.jpg"),
        User(id="30", name="Ms. Courtney Bartell", email="Annamae76@hotmail.com", password="DLq_6RCCI4gYowc", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/80.jpg"),
        User(id="31", name="Kenneth O'Keefe", email="Chaz_Gibson19@yahoo.com", password="MHQt8XFy2G8rqqy", avatar="https://avatars.githubusercontent.com/u/78603162"),
        User(id="32", name="Mr. Roosevelt Pacocha", email="Jordane_Metz@yahoo.com", password="G6_t5dEXbjYaQfm", avatar="https://avatars.githubusercontent.com/u/89633751"),
        User(id="33", name="Mrs. Molly Jacobson", email="Geraldine_Wilkinson64@yahoo.com", password="r8jsKJs1JPI8FMF", avatar="https://avatars.githubusercontent.com/u/77234187"),
        User(id="34", name="Miss Desiree Adams", email="Arnaldo56@hotmail.com", password="HGUDeo9iPDXa37C", avatar="https://avatars.githubusercontent.com/u/30599602"),
        User(id="35", name="Laurence Beer", email="Margaretta_Rempel@gmail.com", password="BaDprAc0_Sm_Lhb", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/77.jpg"),
        User(id="36", name="Kellie Harris", email="Dusty78@hotmail.com", password="1XLCPovFErYVnea", avatar="https://avatars.githubusercontent.com/u/66381632"),
        User(id="37", name="Jeanette Roberts", email="Walter.Vandervort-Stoltenberg@hotmail.com", password="MjWfbtkq4JrAg9X", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/32.jpg"),
        User(id="38", name="Mack Murazik V", email="Marcel_Skiles@gmail.com", password="VUxPV1KPafwhUqL", avatar="https://avatars.githubusercontent.com/u/59507754"),
        User(id="39", name="Lewis Leffler", email="Mckenna.Barrows83@yahoo.com", password="NeWdTKRpfvZaoar", avatar="https://avatars.githubusercontent.com/u/6245450"),
        User(id="40", name="Glenda Towne", email="Candice_Lowe26@hotmail.com", password="_4LgM7C_9WcxgUO", avatar="https://avatars.githubusercontent.com/u/6991583"),
        User(id="41", name="Pat Hyatt", email="Teagan.Mraz@hotmail.com", password="COC0ippWxcrO0or", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/35.jpg"),
        User(id="42", name="Earl Rohan", email="Elian.Wilderman@yahoo.com", password="ih21TeU8nRwQnCI", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/10.jpg"),
        User(id="43", name="Noel Veum", email="Mercedes.Carroll-Feil49@yahoo.com", password="RMWiVnbrEByEbVE", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/95.jpg"),
        User(id="44", name="Shelia Borer-Mills", email="Mckayla_Dicki@hotmail.com", password="VNYxDy9WTj4LZda", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/0.jpg"),
        User(id="45", name="Karl Dickinson", email="Mckenzie_Blanda40@hotmail.com", password="2i1pZgCXtTYhOaE", avatar="https://avatars.githubusercontent.com/u/34331354"),
        User(id="46", name="Louise Nader", email="Kennith87@gmail.com", password="euUoVNyFKWwddpE", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/female/512/51.jpg"),
        User(id="47", name="Gary Kunze", email="Christa_Bartoletti64@yahoo.com", password="ucT3hT6Z1EZrNKO", avatar="https://cdn.jsdelivr.net/gh/faker-js/assets-person-portrait/male/512/93.jpg"),
        User(id="48", name="Tim Kemmer V", email="Pete.Larkin-Morar@yahoo.com", password="lY2q6Bo2eHZM34k", avatar="https://avatars.githubusercontent.com/u/10444541"),
        User(id="49", name="Geoffrey Rutherford", email="Jerod48@hotmail.com", password="qRCQTjfZocQFYBt", avatar="https://avatars.githubusercontent.com/u/48728101"),
        User(id="50", name="Dr. Pat MacGyver", email="Charles_Ernser4@hotmail.com", password="9NDHeV43Y18mO2O", avatar="https://avatars.githubusercontent.com/u/97930490"),
        User(id="51", name="Bob Ross", email="bross@theartguy.net", password="AOOPt6YEe1Juy2a", avatar="https://yt3.googleusercontent.com/_JeSHmzSY045bgMXcxOIXTSdURg8BvhrlUFIXqcmbL5hZONejX8eOuoErMYdaerrXqkP1LasaQ=s900-c-k-c0x00ffffff-no-rj"),
        User(id="52", name="Mr Puzzles", email="totally_legit@notarealemail", password="H8nJEtsLxHMX_Zi", avatar="https://api.dicebear.com/9.x/initials/svg?seed=Mr%20Puzzles"),
        User(id="54", name="DRAGON", email="dragon@zilla", password="HqcYBgpmMPbqZQV", avatar="https://api.dicebear.com/9.x/initials/svg?seed=DRAGON"),
        User(id="55", name="DZ", email="DEEZ@DEEZ", password="JoF_VtDJP6XChdY", avatar="https://api.dicebear.com/9.x/initials/svg?seed=DZ"),
        User(id="56", name="MARLON", email="marlonissus@m", password="AfBplqLkayBDhrS", avatar="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRoFxbsUCsrf7FRbqViPE15GuQdGvqI_bPyvQvSzQ8DKA&s=10"),
        User(id="57", name="Wei Shi Lindon Arelius", email="none@gmail.com", password="6KCJ592xEV6BTFX", avatar="https://api.dicebear.com/9.x/initials/svg?seed=Wei%20Shi%20Lindon%20Arelius"),
    ]
    
    clubs = [
        Club(id="1", name="Boringest Club 2", description="A boring club of boring things", thumbnail="https://picsum.photos/seed/huVoj4t/3156/924?grayscale&blur=4", users=["51", "5", "45", "48"]),
        Club(id="2", name="Fescue", description="Solio thymbra cogito sortitus sortitus sono arcesso spargo. Corrumpo thermae tenuis vobis comis ancilla ulciscor clibanus concedo. Dapifer suggero dolores dolore.", thumbnail="https://picsum.photos/seed/V9CHGMUGh/1426/126?grayscale&blur=5", users=["51", "12", "19", "11", "5", "56"]),
        Club(id="3", name="wombat", description="Creo cerno consequuntur degenero causa avarus campana. Temeritas crudelis necessitatibus cupiditas bestia cupiditas vomica. Sursum patior veritas.", thumbnail="https://picsum.photos/seed/gHOKSl2Wa/1830/3493?blur=8", users=[]),
        Club(id="4", name="disadvantage", description="Creber subvenio nemo addo. Amplus dicta architecto vilitas sui corrupti crastinus repudiandae. Adfero deleo nemo colo vulpes.", thumbnail="https://picsum.photos/seed/EapxL00pbE/3749/1657?blur=7", users=[]),
        Club(id="5", name="provider", description="Capto comminor vulnus. Adiuvo ventito compono aro ventosus cumque carus tendo defleo nulla. Conitor validus exercitationem curtus circumvenio attero ulterius.", thumbnail="https://picsum.photos/seed/uWZxoKSu8/2877/3196?blur=1", users=[]),
        Club(id="7", name="porter", description="Conqueror provident ante tantum tamquam tertius vulgivagus. Civis beneficium absum cultellus tubineus custodia. Tam vulgaris volup damnatio sperno.", thumbnail="https://picsum.photos/seed/bT8vN/832/996?grayscale&blur=2", users=[]),
        Club(id="8", name="integer", description="Alter provident corona tenax valeo eum volaticus. Cinis cauda vesper conventus vinitor ullus illo conventus supra. Aqua desino beatae.", thumbnail="https://picsum.photos/seed/AqZ7x5ku2/250/1029?grayscale&blur=7", users=[]),
        Club(id="9", name="humidity", description="Tutis culpo angelus eius bene degusto aggredior cuppedia deduco peccatus. Sortitus spectaculum curis vicissitudo. Uxor quibusdam temperantia tamdiu alter exercitationem crux.", thumbnail="https://picsum.photos/seed/PrBdeL/1019/2898?grayscale&blur=8", users=[]),
        Club(id="10", name="calculus", description="Careo vitae pecus nam acquiro valetudo tandem timidus pauci. Reprehenderit velum antea derideo cubitum consequatur vir. Mollitia tabernus validus talio decet tergeo.", thumbnail="https://picsum.photos/seed/tPgSZ4/1578/803?blur=4", users=[]),
        Club(id="11", name="electronics", description="Demum appositus debilito omnis derideo sumo audax. Tribuo tergiversatio adipiscor basium eius sumo commemoro. Vulticulus tribuo triduana deinde triumphus.", thumbnail="https://picsum.photos/seed/8wyUMKA7/2285/3799", users=[]),
        Club(id="12", name="minor", description="Adnuo caritas sursum. Benigne asper casus ad desidero color alter culpa tui subnecto. Ara baiulus sulum ciminatio cunae curis.", thumbnail="https://picsum.photos/seed/1kTJ1d/2962/1431?blur=7", users=[]),
        Club(id="13", name="sailor", description="Apparatus utique adfectus artificiose campana. Sufficio molestias demo commodi agnitio urbs valeo. Voco curatio alioqui adflicto.", thumbnail="https://picsum.photos/seed/kBcl3E/2885/2010?blur=8", users=[]),
        Club(id="15", name="Art Club 2", description="This is an art club!", thumbnail="https://www.moma.org/media/W1siZiIsIjQ2NzUxNyJdLFsicCIsImNvbnZlcnQiLCItcXVhbGl0eSA5MCAtcmVzaXplIDIwMDB4MjAwMFx1MDAzZSJdXQ.jpg?sha=314ebf8cc678676f", users=["51", "42", "40", "17", "47"]),
        Club(id="16", name="TV Heads", description="For those who love TV, want to be a TV, are a TV, or cut off their face and put a TV in it's place! This place is for YOU!!!!", thumbnail="https://picsum.photos/seed/TV%20Heads/600/400", users=["52"]),
        Club(id="17", name="trobto", description="sadfasf", thumbnail="https://picsum.photos/seed/trobto/600/400", users=[]),
    ]
    
    db.session.add_all(users)
    db.session.add_all(clubs)
    db.session.commit()
    
    print("✓ Database seeded")
