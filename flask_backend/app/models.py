from app import db # Import the 'db' object from our app package

# Note: We don't need 'from flask_sqlalchemy import SQLAlchemy'
# because 'db' is already our SQLAlchemy instance.

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)

class Hospital(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    distance = db.Column(db.String(50))
    doctors = db.Column(db.Integer)
    beds = db.Column(db.String(100))
    ventilators = db.Column(db.String(100))
    blood = db.Column(db.String(100))

def seed_data():
    """
    Populates the database with initial hospital data if it's empty.
    """
    if Hospital.query.first():
        print("Hospital data already exists.")
        return

    print("Seeding hospital data...")
    h1 = Hospital(
        name="City General Hospital", distance="0.8 km", doctors=45,
        beds="120 (ICU: 25, Emergency: 30)", ventilators="15 (Available)", blood="Full Stock"
    )
    h2 = Hospital(
        name="Metro Medical Center", distance="1.2 km", doctors=62,
        beds="180 (ICU: 35, Emergency: 45)", ventilators="22 (Available)", blood="Limited Stock"
    )
    h3 = Hospital(
        name="Regional Health Institute", distance="2.1 km", doctors=38,
        beds="95 (ICU: 18, Emergency: 20)", ventilators="12 (Available)", blood="Full Stock"
    )
    
    db.session.add_all([h1, h2, h3])
    db.session.commit()
    print("Hospital data seeded.")
