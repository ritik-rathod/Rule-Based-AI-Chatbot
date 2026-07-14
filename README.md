# 🤖 CodeBot — Rule-Based AI Chatbot

> **DecodeLabs AI Industrial Training · Project 1 · Batch 2026**

A professional, industry-grade **Rule-Based AI Chatbot** built with pure Python `if-elif-else` logic, a Flask backend, and a stunning dark glassmorphism UI — strictly following the DecodeLabs Project 1 specification.

---

## 📋 Project Overview

This is the **foundation phase** of the DecodeLabs AI Internship. Rather than using machine learning or external APIs, CodeBot demonstrates how deterministic, rule-based logic forms the backbone of trustworthy AI systems.

> *"Before you can manage the chaos of a probability engine, you must master the precision of a logic engine."* — DecodeLabs

The chatbot implements the **IPO (Input → Process → Output)** model:
- **Input**: Raw user text → sanitized (lowercase + punctuation removal)
- **Process**: Keyword-based intent classification via Python dictionaries
- **Output**: Predefined responses selected by `if-elif-else` control flow

---

## ✨ Features

### 🧠 AI Logic (Rule-Based)
- Pure Python `if-elif-else` decision engine
- Dictionary-based knowledge base with **10+ intents**
- Keyword matching with substring detection
- Input sanitization (lowercase conversion + punctuation removal)
- Randomized responses per intent for natural variety
- Graceful fallback for unrecognized inputs
- Continuous conversation loop (managed by Flask)

### 🌐 Web Interface
- **Dark theme** glassmorphism UI (GitHub-inspired dark palette)
- **ChatGPT-inspired** chat bubble layout
- **Typing animation** (three-dot bounce indicator)
- **Auto-scroll** to latest message
- **Auto-resize** textarea input
- **Timestamp** on every message
- **User & Bot avatars** on all bubbles
- **Intent badge** displayed under each bot reply
- **Quick command sidebar** with clickable shortcuts
- **Welcome chips** for one-click conversation starters
- **Character counter** with warning colors
- **Clear chat** button with smooth animation
- **Toast notifications** for system events
- **Send via Enter** (Shift+Enter for new line)
- **Fully responsive** (mobile + desktop)

### 🏗️ Architecture
- **Modular Python** (3 separate backend files)
- **Clean separation of concerns** (routes / logic / data)
- **Comprehensive comments** — beginner-friendly
- **Production-quality** error handling
- **CLI mode** — test chatbot without running Flask

---

## 📁 Folder Structure

```
RuleBased_AI_Chatbot/
│
├── app.py              # Flask server — routes & API endpoints
├── chatbot.py          # Core logic — sanitize, classify, respond
├── responses.py        # Knowledge base — all responses & keywords
│
├── templates/
│   └── index.html      # Chat UI — HTML5 structure
│
├── static/
│   ├── style.css       # Dark glassmorphism CSS
│   ├── script.js       # Vanilla JS — UI interactions & API calls
│   └── chatbot.png     # Bot avatar image (optional)
│
├── requirements.txt    # Python dependencies (only Flask!)
└── README.md           # This file
```

---

## ⚙️ Tech Stack

| Layer      | Technology         | Purpose                            |
|------------|--------------------|------------------------------------|
| Backend    | Python 3.8+        | Core language                      |
| Framework  | Flask 3.x          | Web server & REST API              |
| AI Logic   | if-elif-else       | Intent routing (no ML!)            |
| Data       | Python dict        | Knowledge base & response storage  |
| Frontend   | HTML5              | Page structure                     |
| Styling    | CSS3               | Glassmorphism dark theme           |
| Interactivity | Vanilla JS      | Chat UI, API calls, animations     |

**No ML. No OpenAI. No LangChain. No database. Just Python. ✅**

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip

### Step 1 — Clone / Download the project
```bash
# If using git:
git clone <your-repo-url>
cd RuleBased_AI_Chatbot

# Or simply unzip the downloaded folder and cd into it
```

### Step 2 — Create a virtual environment (recommended)
```bash
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on macOS/Linux:
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the Flask server
```bash
python app.py
```

### Step 5 — Open in browser
```
http://127.0.0.1:5000
```

---

## 🖥️ CLI Mode (Test without browser)

You can test the chatbot logic directly in your terminal:

```bash
python chatbot.py
```

Sample session:
```
============================================================
  CodeBot — Rule-Based AI Chatbot (CLI Mode)
  DecodeLabs AI Internship — Project 1
  Type 'help' for commands | Type 'bye' to exit
============================================================

You: hello
CodeBot: Hey there! 👋 I'm CodeBot, your rule-based AI assistant. How can I help you today?

You: what is ai
CodeBot: 🤖 Artificial Intelligence (AI) is the simulation of human intelligence...

You: bye
CodeBot: Goodbye! 👋 Keep coding and stay curious. See you next time!

Session ended. Goodbye! 👋
```

---

## 💬 Supported Commands

| Input            | Intent Triggered    |
|------------------|---------------------|
| `hello`, `hi`    | Greeting            |
| `how are you`    | How Are You         |
| `what is ai`     | About AI            |
| `what is python` | About Python        |
| `what is flask`  | About Flask         |
| `rule based ai`  | Rule-Based AI       |
| `internship`     | About Project       |
| `who made you`   | Creator Info        |
| `thank you`      | Thank You           |
| `help`           | Help Menu           |
| `bye`, `exit`    | Farewell            |

---

## 📸 Screenshots

> *(Add screenshots here after running the project)*

| View | Description |
|------|-------------|
| `screenshot_welcome.png` | Welcome screen with quick-start chips |
| `screenshot_chat.png` | Active conversation with bot bubbles |
| `screenshot_mobile.png` | Responsive mobile layout |

---

## 🔌 API Reference

### `POST /chat`

**Request:**
```json
{
  "message": "hello"
}
```

**Response:**
```json
{
  "response": "Hey there! 👋 I'm CodeBot...",
  "intent": "greeting",
  "is_farewell": false,
  "status": "success"
}
```

---

## 🗺️ How the Logic Works

```
User Input: "Hello World!"
      ↓
sanitize_input()  →  "hello world"  (lowercase + strip punctuation)
      ↓
classify_intent() →  checks "hello" in GREETING keywords  →  "greeting"
      ↓
generate_response() →  if intent == "greeting": get_random_response("greeting")
      ↓
Output: "Hey there! 👋 I'm CodeBot..."
```

This is a **White Box** system — every decision is fully traceable.

---

## 🔮 Future Improvements

These can be explored in upcoming DecodeLabs projects:

- **Project 2**: NLP-based intent detection using TF-IDF / cosine similarity
- **Project 3**: Machine Learning classifier (Naive Bayes / SVM)
- **Project 4**: Deep Learning with LSTM / Transformer
- **Project 5**: LLM integration (OpenAI / Gemini) as probabilistic fallback
- **Add context memory** — track conversation history within a session
- **Add a database** — store conversations with SQLite or MongoDB
- **Multi-language support** — translate input/output
- **Voice interface** — Web Speech API integration

---

## 📄 License

This project is created for educational purposes as part of the **DecodeLabs AI Industrial Training Program**.

---

## 📞 Contact — DecodeLabs

| Channel | Details |
|---------|---------|
| 📞 Phone | +91 89330 06408 |
| ✉️ Email | decodelabs.tech@gmail.com |
| 🌐 Website | www.decodelabs.tech |
| 📍 Location | Greater Lucknow, India |

---

> *"An LLM without rules is a hallucination engine. Today, we build the skeleton that holds the intelligence."* — DecodeLabs Project 1
