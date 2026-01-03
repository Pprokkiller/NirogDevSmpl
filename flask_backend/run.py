from app import create_app, db
from app.models import seed_data

# Create the app using our factory
app = create_app()

def initialize_database(app_context):
    """Create tables and seed data within the app context."""
    with app_context:
        print("Creating database tables...")
        db.create_all() # Creates User and Hospital tables
        seed_data() # Add hospital data

if __name__ == '__main__':
    # We must create an app_context to run db.create_all()
    app_context = app.app_context()
    
    # Initialize the database
    initialize_database(app_context)
    
    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5000)
