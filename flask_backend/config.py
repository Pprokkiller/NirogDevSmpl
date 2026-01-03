import os

class Config:
    """Base configuration class."""
    
    # Get the absolute path of the directory where this file is
    basedir = os.path.abspath(os.path.dirname(__file__))

    # --- Database Configuration ---
    # Use SQLite, placing the .db file in the base directory
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'database.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # --- JWT Configuration ---
    # IMPORTANT: Change this to a random, secret string!
    # Run in terminal: python -c "import secrets; print(secrets.token_hex(16))"
    JWT_SECRET_KEY = '0c3b7b4fa22d4e5054dc9ac11f3bdedf' 


    JWT_CSRF_CHECK_FORM = False
    JWT_CSRF_IN_COOKIES = False
    # --- Google AI API Key ---
    # PASTE YOUR API KEY HERE
    GOOGLE_API_KEY = 'AIzaSyC1712aJPYUE1QtXlk6Kwjk--eo4HKzoJQ'
