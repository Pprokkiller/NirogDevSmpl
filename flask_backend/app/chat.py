from flask import Blueprint, request, jsonify
from app.models import Hospital
from app.services import get_gemini_response
# Removed User and jwt imports since not needed
# from app.models import User
# from flask_jwt_extended import jwt_required, get_jwt_identity

chat_bp = Blueprint('chat_bp', __name__)

@chat_bp.route('/chat', methods=['POST'])
def chat():
    """
    Public endpoint for Emergency Assistant.
    Takes a message from Flutter, sends it to Gemini AI,
    and returns first aid + hospital info.
    """
    data = request.json
    user_message = data.get('message')

    if not user_message:
        return jsonify({"message": "No message provided"}), 400

    # 1️⃣ Get AI response
    ai_text_response = get_gemini_response(user_message)

    # 2️⃣ Fetch hospitals from DB
    hospitals_query = Hospital.query.all()
    hospitals_list = [
        {
            "name": h.name,
            "distance": h.distance,
            "doctors": h.doctors,
            "beds": h.beds,
            "ventilators": h.ventilators,
            "blood": h.blood
        }
        for h in hospitals_query
    ]

    # 3️⃣ Return response
    return jsonify({
        "text": ai_text_response,
        "hospitals": hospitals_list
    }), 200
