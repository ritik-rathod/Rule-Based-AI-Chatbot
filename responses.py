# =============================================================================
# responses.py — Knowledge Base for the Rule-Based AI Chatbot
# =============================================================================
# This module stores all predefined responses as Python dictionaries.
# No ML, No AI APIs — pure deterministic logic.
# Each intent maps to a list of possible responses for variety.
# =============================================================================

import random

# ---------------------------------------------------------------------------
# GREETING RESPONSES
# Triggered by: hello, hi, hey, greetings, good morning, etc.
# ---------------------------------------------------------------------------
GREETING_RESPONSES = [
    "Hey there! 👋 I'm CodeBot, your rule-based AI assistant. How can I help you today?",
    "Hello! Great to see you. I'm CodeBot — built with pure Python logic. What's on your mind?",
    "Hi! 👋 I'm CodeBot. Ask me anything about AI, Python, or this internship project!",
    "Greetings, human! 🤖 I'm CodeBot. Fire away with your questions!",
]

# ---------------------------------------------------------------------------
# FAREWELL / EXIT RESPONSES
# Triggered by: bye, goodbye, exit, quit, see you, later, etc.
# ---------------------------------------------------------------------------
FAREWELL_RESPONSES = [
    "Goodbye! 👋 Keep coding and stay curious. See you next time!",
    "Bye! It was great talking with you. Happy coding! 🚀",
    "See you later! Remember: every expert was once a beginner. Keep going! 💪",
    "Farewell! 🌟 The best way to learn AI is to build — so keep building!",
]

# ---------------------------------------------------------------------------
# HOW ARE YOU RESPONSES
# Triggered by: how are you, how are you doing, what's up, hows it going, etc.
# ---------------------------------------------------------------------------
HOW_ARE_YOU_RESPONSES = [
    "I'm just a program, but I'm running perfectly! 😄 All my if-else branches are healthy. How about you?",
    "I'm doing great — no bugs today! 🐛✅ How are you doing?",
    "Running at 100% efficiency! I'm a rule-based bot, so no bad days for me. 😊 You?",
    "I'm fantastic! Every query I receive makes me feel more useful. 🤖 How about yourself?",
]

# ---------------------------------------------------------------------------
# THANK YOU RESPONSES
# Triggered by: thank you, thanks, thank u, ty, thx, appreciate it, etc.
# ---------------------------------------------------------------------------
THANK_YOU_RESPONSES = [
    "You're welcome! 😊 That's what I'm here for. Anything else I can help with?",
    "Happy to help! 🙌 Feel free to ask me anything else.",
    "Anytime! I'm always here. Don't hesitate to ask more questions. 🤖",
    "No problem at all! It's my pleasure. Keep exploring and learning! 🌟",
]

# ---------------------------------------------------------------------------
# ABOUT AI RESPONSES
# Triggered by: what is ai, artificial intelligence, explain ai, tell me about ai, etc.
# ---------------------------------------------------------------------------
ABOUT_AI_RESPONSES = [
    (
        "🤖 **Artificial Intelligence (AI)** is the simulation of human intelligence by machines.\n\n"
        "AI has two main flavours:\n"
        "  • **Narrow AI** — designed for a specific task (like me!).\n"
        "  • **General AI** — hypothetical human-level intelligence across all domains.\n\n"
        "I myself am a **Rule-Based AI** — the simplest and most transparent form of AI, "
        "built on pure if-else logic with zero machine learning. 🧠"
    ),
    (
        "🧠 **AI** stands for Artificial Intelligence — the field of computer science focused on "
        "creating machines that can simulate intelligent behaviour.\n\n"
        "Key branches include:\n"
        "  • Machine Learning\n"
        "  • Deep Learning\n"
        "  • Natural Language Processing\n"
        "  • Computer Vision\n"
        "  • Rule-Based Systems (that's me! 🤖)\n\n"
        "Fun fact: Rule-Based AI like this chatbot has **zero hallucination risk** — "
        "every response is 100% deterministic and hard-coded."
    ),
]

# ---------------------------------------------------------------------------
# ABOUT PYTHON RESPONSES
# Triggered by: what is python, tell me about python, python programming, etc.
# ---------------------------------------------------------------------------
ABOUT_PYTHON_RESPONSES = [
    (
        "🐍 **Python** is a high-level, general-purpose programming language created by Guido van Rossum in 1991.\n\n"
        "Why Python is loved:\n"
        "  • Clean, readable syntax\n"
        "  • Massive ecosystem of libraries (NumPy, Pandas, Flask, Django...)\n"
        "  • The #1 language for AI & Data Science\n"
        "  • Beginner-friendly yet industry-grade\n\n"
        "This entire chatbot is built in Python! 🚀"
    ),
    (
        "🐍 **Python** is ranked the most popular programming language in the world (TIOBE Index).\n\n"
        "Python powers:\n"
        "  • AI & Machine Learning (TensorFlow, PyTorch)\n"
        "  • Web Development (Flask, Django, FastAPI)\n"
        "  • Data Science (Pandas, NumPy, Matplotlib)\n"
        "  • Automation & Scripting\n"
        "  • This Rule-Based Chatbot you're talking to right now! 😄"
    ),
]

# ---------------------------------------------------------------------------
# ABOUT THE INTERNSHIP PROJECT
# Triggered by: internship, project, decodelabs, this project, rule based, etc.
# ---------------------------------------------------------------------------
INTERNSHIP_RESPONSES = [
    (
        "📋 **Project 1: Rule-Based AI Chatbot** by DecodeLabs\n\n"
        "This is the **foundation phase** of the AI internship.\n\n"
        "What I'm built with:\n"
        "  • 🐍 Python (pure if-elif-else logic)\n"
        "  • 🌐 Flask (web framework)\n"
        "  • 🎨 HTML5 + CSS3 + Vanilla JS\n"
        "  • 📖 Dictionary-based knowledge base\n"
        "  • 🔄 Continuous input loop\n\n"
        "No LLMs. No APIs. No ML. Just clean, transparent, rule-based logic! ✅"
    ),
    (
        "🚀 **DecodeLabs Industrial Training — Project 1**\n\n"
        "Goal: Build a rule-based chatbot that responds to predefined inputs.\n\n"
        "Key requirements met:\n"
        "  ✅ Continuous while-loop for conversation\n"
        "  ✅ Input sanitization (lowercase + strip)\n"
        "  ✅ Dictionary-based knowledge base (5+ intents)\n"
        "  ✅ Fallback response for unknown inputs\n"
        "  ✅ Clean exit strategy\n"
        "  ✅ Professional Flask + HTML/CSS/JS UI\n\n"
        "This builds the logical foundation before moving to ML in future projects!"
    ),
]

# ---------------------------------------------------------------------------
# ABOUT FLASK RESPONSES
# Triggered by: flask, web framework, what is flask, etc.
# ---------------------------------------------------------------------------
ABOUT_FLASK_RESPONSES = [
    (
        "🌐 **Flask** is a lightweight Python web framework — perfect for building web apps quickly.\n\n"
        "Why Flask for this project:\n"
        "  • Minimal setup, maximum control\n"
        "  • Easy routing with `@app.route()`\n"
        "  • Built-in development server\n"
        "  • Jinja2 templating for HTML\n"
        "  • Ideal for REST APIs\n\n"
        "Flask is the backbone connecting this chatbot's Python brain to the browser UI. 🔗"
    ),
]

# ---------------------------------------------------------------------------
# ABOUT RULE-BASED AI
# Triggered by: rule based, deterministic, white box, etc.
# ---------------------------------------------------------------------------
RULE_BASED_RESPONSES = [
    (
        "⚙️ **Rule-Based AI** is the most transparent form of AI — often called a 'White Box' system.\n\n"
        "Key properties:\n"
        "  • **Traceability**: Input → Logic → Output. No mystery.\n"
        "  • **Safety**: Zero hallucination risk. 100% hard-coded.\n"
        "  • **Compliance**: Essential for Finance & Healthcare.\n"
        "  • **Predictable**: Same input always gives same output.\n\n"
        "Used widely in: customer service bots, FAQ systems, medical triage, banking chatbots. 🏦"
    ),
]

# ---------------------------------------------------------------------------
# HELP COMMAND RESPONSES
# Triggered by: help, commands, what can you do, features, etc.
# ---------------------------------------------------------------------------
HELP_RESPONSES = [
    (
        "🆘 **Here's what I can help with:**\n\n"
        "  💬 `hello` / `hi` — Greet me\n"
        "  ❓ `how are you` — Check on my wellbeing\n"
        "  🤖 `what is ai` — Learn about Artificial Intelligence\n"
        "  🐍 `what is python` — Learn about Python\n"
        "  🌐 `what is flask` — Learn about Flask\n"
        "  ⚙️ `rule based ai` — Understand rule-based systems\n"
        "  📋 `internship project` — About this DecodeLabs project\n"
        "  🙏 `thank you` — Express gratitude\n"
        "  👋 `bye` / `exit` — End the conversation\n"
        "  🗑️ Use the **Clear Chat** button to reset\n\n"
        "Try any of the above! 🚀"
    ),
]

# ---------------------------------------------------------------------------
# CREATOR / ABOUT BOT RESPONSES
# Triggered by: who made you, who built you, your creator, about you, etc.
# ---------------------------------------------------------------------------
CREATOR_RESPONSES = [
    (
        "🤖 **About Me — CodeBot**\n\n"
        "I'm a Rule-Based AI Chatbot built as **Project 1** of the DecodeLabs "
        "AI Industrial Training Program (Batch 2026).\n\n"
        "My architecture:\n"
        "  • Brain: Python if-elif-else logic\n"
        "  • Memory: Python dictionaries\n"
        "  • Server: Flask\n"
        "  • Face: HTML5 + CSS3 + Vanilla JS\n\n"
        "I have **no ML model, no neural network, no external API**. "
        "Just pure, transparent programmatic logic! 🧠"
    ),
]

# ---------------------------------------------------------------------------
# FALLBACK / UNKNOWN INPUT RESPONSES
# Used when no keyword matches the user's input
# ---------------------------------------------------------------------------
FALLBACK_RESPONSES = [
    "🤔 I'm not sure how to respond to that. Try asking about AI, Python, Flask, or type `help` to see what I can do!",
    "❓ That's outside my rule-based knowledge. Type `help` to see the list of things I understand!",
    "🧩 Hmm, I don't have a rule for that yet. My knowledge is limited to predefined topics — type `help` for guidance.",
    "💭 I didn't quite catch that. Remember, I'm a rule-based bot — I only know what I've been programmed to know. Try `help`!",
    "🤖 My if-elif chain has no match for that input. Type `help` to discover what I can discuss!",
]

# ---------------------------------------------------------------------------
# KEYWORD MAPPING — The core routing dictionary
# Maps keywords/phrases → intent label
# The chatbot.py module uses this to classify user input.
# ---------------------------------------------------------------------------
INTENT_KEYWORDS = {
    "greeting": [
        "hello", "hi", "hey", "hiya", "howdy", "greetings",
        "good morning", "good afternoon", "good evening", "sup", "what's up",
        "whats up", "yo", "namaste",
    ],
    "farewell": [
        "bye", "goodbye", "exit", "quit", "see you", "see ya",
        "later", "cya", "take care", "adios", "farewell", "peace out",
    ],
    "how_are_you": [
        "how are you", "how are u", "how do you do", "how's it going",
        "hows it going", "how you doing", "you ok", "are you ok",
        "how r u", "what's good", "whats good",
    ],
    "thank_you": [
        "thank you", "thanks", "thank u", "ty", "thx", "thnx",
        "appreciate it", "appreciate", "cheers", "grateful",
    ],
    "about_ai": [
        "what is ai", "artificial intelligence", "explain ai",
        "tell me about ai", "about ai", "define ai", "what is artificial",
        "ai meaning", "ai definition",
    ],
    "about_python": [
        "what is python", "python language", "tell me about python",
        "about python", "python programming", "explain python",
        "python definition", "python meaning",
    ],
    "about_flask": [
        "what is flask", "flask framework", "tell me about flask",
        "about flask", "explain flask", "flask web", "flask python",
    ],
    "rule_based": [
        "rule based", "rule-based", "deterministic", "white box",
        "if else", "if-else", "decision tree", "hard coded", "hardcoded",
    ],
    "internship": [
        "internship", "project", "decodelabs", "this project",
        "your project", "training", "batch 2026", "project 1",
        "industrial training", "decode labs",
    ],
    "creator": [
        "who made you", "who built you", "your creator", "about you",
        "about yourself", "who are you", "what are you", "tell me about yourself",
        "introduce yourself",
    ],
    "help": [
        "help", "commands", "what can you do", "features", "capabilities",
        "menu", "options", "guide", "instructions", "how to use",
    ],
}

# ---------------------------------------------------------------------------
# RESPONSE ROUTER — Maps intent label → response list
# ---------------------------------------------------------------------------
RESPONSE_ROUTER = {
    "greeting":    GREETING_RESPONSES,
    "farewell":    FAREWELL_RESPONSES,
    "how_are_you": HOW_ARE_YOU_RESPONSES,
    "thank_you":   THANK_YOU_RESPONSES,
    "about_ai":    ABOUT_AI_RESPONSES,
    "about_python": ABOUT_PYTHON_RESPONSES,
    "about_flask": ABOUT_FLASK_RESPONSES,
    "rule_based":  RULE_BASED_RESPONSES,
    "internship":  INTERNSHIP_RESPONSES,
    "creator":     CREATOR_RESPONSES,
    "help":        HELP_RESPONSES,
}


def get_random_response(intent: str) -> str:
    """
    Return a random response string for a given intent label.

    Args:
        intent (str): The classified intent (e.g. 'greeting', 'help').

    Returns:
        str: A randomly selected response from the intent's response list.
             Returns a fallback string if intent is not found.
    """
    responses = RESPONSE_ROUTER.get(intent, FALLBACK_RESPONSES)
    return random.choice(responses)


def get_fallback_response() -> str:
    """
    Return a random fallback response for unrecognised input.

    Returns:
        str: A randomly selected fallback message.
    """
    return random.choice(FALLBACK_RESPONSES)
