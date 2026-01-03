import sys
from flask import current_app

def get_gemini_response(prompt):
    """
    Sends a prompt to the Gemini API and gets a response.
    """
    gemini_model = getattr(current_app, "gemini_model", None)

    if not gemini_model:
        print("Error: AI Model not configured.", file=sys.stderr)
        return "Error: AI Model is not configured."
        
    system_prompt = (
        "You are an Emergency Assistant. A user is describing a medical situation. "
        "Your response must be in two parts:\n"
        "1. Acknowledge their symptoms.\n"
        "2. Provide 3-5 simple, clear, actionable first-aid steps they can take *while waiting for help*.\n"
        "**CRITICAL:** End with: 'This is not medical advice. Please call emergency services immediately if symptoms are severe.'"
    )

    full_prompt = f"{system_prompt}\n\nUser says: '{prompt}'"

    try:
        response = gemini_model.generate_content([full_prompt])
        if not response.parts:
            return "I'm sorry, I cannot provide a response on that topic. Please call emergency services if you are in a crisis."
        return response.text
    except Exception as e:
        print(f"Error calling Gemini: {e}", file=sys.stderr)
        return "I'm sorry, I'm having trouble connecting right now. Please call emergency services if this is serious."
