# =============================================================================
# app.py — Flask Web Server for the Rule-Based AI Chatbot
# =============================================================================
# This is the entry point of the web application.
# It exposes two routes:
#   GET  /          → Serves the chat UI (index.html)
#   POST /chat      → Accepts user message, returns bot response as JSON
#
# Project: DecodeLabs AI Industrial Training — Project 1 (Batch 2026)
# =============================================================================

from flask import Flask, render_template, request, jsonify
from chatbot import get_bot_response

# ---------------------------------------------------------------------------
# Flask Application Setup
# ---------------------------------------------------------------------------

app = Flask(__name__)

# Secret key for session security (good practice even if sessions aren't used)
app.secret_key = "codebot-decodelabs-2026-secret"


# ---------------------------------------------------------------------------
# ROUTE 1: Home Page
# Serves the main chat interface
# ---------------------------------------------------------------------------

@app.route("/", methods=["GET"])
def index():
    """
    Render and serve the main chatbot UI.

    Returns:
        Rendered HTML template (templates/index.html).
    """
    return render_template("index.html")


# ---------------------------------------------------------------------------
# ROUTE 2: Chat API Endpoint
# Accepts POST request with JSON body { "message": "..." }
# Returns JSON { "response": "...", "intent": "...", "is_farewell": bool }
# ---------------------------------------------------------------------------

@app.route("/chat", methods=["POST"])
def chat():
    """
    Handle incoming chat messages from the frontend.

    Expects JSON body:
        { "message": "user input string" }

    Returns JSON:
        {
            "response"   : str  — Bot's reply,
            "intent"     : str  — Detected intent label,
            "is_farewell": bool — True if conversation should end,
            "status"     : str  — "success" or "error"
        }

    HTTP Status Codes:
        200 — Successful response
        400 — Bad request (missing or invalid JSON body)
        500 — Internal server error
    """
    try:
        # Parse JSON body from the request
        data = request.get_json(silent=True)

        # Validate that a JSON body was provided
        if data is None:
            return jsonify({
                "response": "Invalid request format. Please send JSON.",
                "intent": "error",
                "is_farewell": False,
                "status": "error",
            }), 400

        # Extract the user's message from the JSON body
        user_message = data.get("message", "").strip()

        # Call the chatbot pipeline (sanitize → classify → respond)
        result = get_bot_response(user_message)

        # Add a status field to indicate success
        result["status"] = "success"

        return jsonify(result), 200

    except Exception as e:
        # Catch any unexpected errors and return a safe error response
        return jsonify({
            "response": "Oops! Something went wrong on my end. Please try again. 🔧",
            "intent": "error",
            "is_farewell": False,
            "status": "error",
            "error": str(e),
        }), 500


# ---------------------------------------------------------------------------
# Application Entry Point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 60)
    print("  CodeBot — Rule-Based AI Chatbot")
    print("  DecodeLabs AI Internship — Project 1 (Batch 2026)")
    print("  Server starting at: http://127.0.0.1:5000")
    print("  Press CTRL+C to stop the server")
    print("=" * 60)

    # Run in debug mode for development (shows error pages & auto-reloads)
    app.run(debug=True, host="0.0.0.0", port=5000)
