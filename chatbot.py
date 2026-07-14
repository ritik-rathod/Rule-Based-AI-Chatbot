# =============================================================================
# chatbot.py — Rule-Based AI Chatbot Core Logic Engine
# =============================================================================
# This module contains the entire brain of the chatbot.
# Architecture: Pure Python if-elif-else + dictionary-based intent matching.
# No ML. No APIs. No external AI models.
# Project: DecodeLabs AI Industrial Training — Project 1 (Batch 2026)
# =============================================================================

import string
from responses import (
    INTENT_KEYWORDS,
    get_random_response,
    get_fallback_response,
)


# ---------------------------------------------------------------------------
# PHASE 1: INPUT SANITIZATION
# Clean raw user input before intent matching.
# ---------------------------------------------------------------------------

def sanitize_input(raw_input: str) -> str:
    """
    Sanitize and normalize raw user input.

    Steps:
      1. Strip leading/trailing whitespace.
      2. Convert to lowercase (case-insensitive matching).
      3. Remove punctuation (so "hello!" matches "hello").

    Args:
        raw_input (str): The raw string received from the user.

    Returns:
        str: A cleaned, normalized string ready for intent matching.

    Example:
        >>> sanitize_input("  Hello, World!  ")
        'hello world'
    """
    # Step 1: Strip whitespace
    cleaned = raw_input.strip()

    # Step 2: Convert to lowercase
    cleaned = cleaned.lower()

    # Step 3: Remove punctuation characters
    # string.punctuation = '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
    cleaned = cleaned.translate(str.maketrans("", "", string.punctuation))

    return cleaned


# ---------------------------------------------------------------------------
# PHASE 2: INTENT CLASSIFICATION
# Match the cleaned input against known keyword lists.
# ---------------------------------------------------------------------------

def classify_intent(clean_input: str) -> str:
    """
    Classify the user's intent by matching keywords against INTENT_KEYWORDS.

    Algorithm:
      - Tokenize the cleaned input into individual words.
      - For multi-word keywords: check if the phrase appears in the full string.
      - For single-word keywords: check if the exact word is in the word list.
      - Longer keywords are checked before shorter ones (prevents "hi" matching "this").
      - Return the first matched intent label, or "unknown" if nothing matches.

    This is an O(n) linear scan — intentional for a small knowledge base.
    For production scale, a hash map / trie would be used (see Project 2).

    Args:
        clean_input (str): Sanitized user input string.

    Returns:
        str: Intent label (e.g. "greeting", "help") or "unknown".

    Example:
        >>> classify_intent("hello there")
        'greeting'
    """
    # Tokenize the input into words (for single-word exact matching)
    input_words = set(clean_input.split())

    # Iterate over every intent and its keyword list
    for intent, keywords in INTENT_KEYWORDS.items():
        # Sort keywords by length descending so longer phrases match first
        # (prevents "hi" from matching before "how are you")
        sorted_keywords = sorted(keywords, key=len, reverse=True)

        for keyword in sorted_keywords:
            if " " in keyword:
                # Multi-word keyword: check as phrase (substring of full input)
                if keyword in clean_input:
                    return intent
            else:
                # Single-word keyword: check exact word match (no false substrings)
                if keyword in input_words:
                    return intent

    # No keyword matched — return unknown intent
    return "unknown"


# ---------------------------------------------------------------------------
# PHASE 3: RESPONSE GENERATION
# Generate the appropriate response based on classified intent.
# ---------------------------------------------------------------------------

def generate_response(intent: str) -> str:
    """
    Generate a response string for the given intent.

    Uses if-elif-else control flow to handle special cases
    (like 'farewell') before delegating to the response router.

    Args:
        intent (str): The classified intent label.

    Returns:
        str: The chatbot's response text.
    """
    # ------------------------------------------------------------------
    # Handle special intents that need extra logic flags
    # ------------------------------------------------------------------

    if intent == "farewell":
        # Return a goodbye message (caller should also signal session end)
        return get_random_response("farewell")

    elif intent == "greeting":
        return get_random_response("greeting")

    elif intent == "how_are_you":
        return get_random_response("how_are_you")

    elif intent == "thank_you":
        return get_random_response("thank_you")

    elif intent == "about_ai":
        return get_random_response("about_ai")

    elif intent == "about_python":
        return get_random_response("about_python")

    elif intent == "about_flask":
        return get_random_response("about_flask")

    elif intent == "rule_based":
        return get_random_response("rule_based")

    elif intent == "internship":
        return get_random_response("internship")

    elif intent == "creator":
        return get_random_response("creator")

    elif intent == "help":
        return get_random_response("help")

    else:
        # Unknown intent — return a fallback response
        return get_fallback_response()


# ---------------------------------------------------------------------------
# MAIN CHATBOT FUNCTION — Public API
# This is the single entry point called by app.py
# ---------------------------------------------------------------------------

def get_bot_response(user_message: str) -> dict:
    """
    Full pipeline: sanitize → classify → respond.

    This is the ONLY function that app.py needs to call.
    It encapsulates all three phases of chatbot logic.

    Args:
        user_message (str): Raw user input from the web interface.

    Returns:
        dict: {
            "response"  : str  — The chatbot's reply text,
            "intent"    : str  — The detected intent label,
            "is_farewell": bool — True if user said goodbye (signals UI),
        }

    Example:
        >>> get_bot_response("Hello!")
        {
            "response": "Hey there! 👋 I'm CodeBot...",
            "intent": "greeting",
            "is_farewell": False
        }
    """
    # Guard: handle empty or whitespace-only input
    if not user_message or not user_message.strip():
        return {
            "response": "Please type something so I can help you! 😊",
            "intent": "empty",
            "is_farewell": False,
        }

    # --- Phase 1: Sanitize ---
    clean_input = sanitize_input(user_message)

    # --- Phase 2: Classify intent ---
    intent = classify_intent(clean_input)

    # --- Phase 3: Generate response ---
    response_text = generate_response(intent)

    # Determine if this is a farewell message
    is_farewell = (intent == "farewell")

    return {
        "response": response_text,
        "intent": intent,
        "is_farewell": is_farewell,
    }


# ---------------------------------------------------------------------------
# STANDALONE CLI MODE
# Run this file directly to test the chatbot in your terminal.
# Usage: python chatbot.py
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 60)
    print("  CodeBot — Rule-Based AI Chatbot (CLI Mode)")
    print("  DecodeLabs AI Internship — Project 1")
    print("  Type 'help' for commands | Type 'bye' to exit")
    print("=" * 60)
    print()

    # Continuous conversation loop
    while True:
        try:
            # Get input from the terminal user
            user_input = input("You: ")

            # Get the bot's response using the full pipeline
            result = get_bot_response(user_input)

            # Print the bot's response
            print(f"CodeBot: {result['response']}")
            print()

            # Exit the loop if it was a farewell
            if result["is_farewell"]:
                print("Session ended. Goodbye! 👋")
                break

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\nCodeBot: Goodbye! Session interrupted. 👋")
            break
