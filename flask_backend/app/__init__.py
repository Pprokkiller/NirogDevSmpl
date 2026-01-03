from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
import google.generativeai as genai
from config import Config

# Initialize extensions (not tied to app yet)
db = SQLAlchemy()
bcrypt = Bcrypt()
jwt = JWTManager()

def create_app(config_class=Config):
    """
    The application factory.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # --- Initialize Extensions with the app ---
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)

    # --- Configure Gemini ---
    try:
        genai.configure(api_key=app.config['GOOGLE_API_KEY'])
        gemini_model = genai.GenerativeModel('gemini-2.5-flash-preview-09-2025')
        app.gemini_model = gemini_model  # ✅ store it inside app context
        print("Gemini Model configured successfully.")
    except Exception as e:
        print(f"Error configuring Gemini API: {e}")
        app.gemini_model = None  # make sure it's defined

    # --- Register Blueprints (Routes) ---
    from app.auth import auth_bp
    from app.chat import chat_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api')
    app.register_blueprint(chat_bp, url_prefix='/api')

    # --- Home Route (optional) ---
    @app.route('/')
    def home():
        return jsonify({"message": "Welcome to the Flutter App Backend!"}), 200

    return app
