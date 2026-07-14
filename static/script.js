/**
 * script.js — Frontend Logic for CodeBot Chat UI
 * =====================================================================
 * Responsibilities:
 *   1. Handle user input (textarea, Enter key, Send button)
 *   2. Render user and bot chat bubbles with timestamps
 *   3. POST messages to Flask /chat endpoint
 *   4. Show/hide typing indicator with simulated delay
 *   5. Auto-scroll to latest message
 *   6. Handle quick-command clicks (sidebar + welcome chips)
 *   7. Clear chat functionality
 *   8. Character counter with warnings
 *   9. Auto-resize textarea
 *  10. Toast notifications
 *
 * DecodeLabs AI Internship — Project 1 (Batch 2026)
 * Rule-Based AI Chatbot — Pure Vanilla JavaScript (no frameworks)
 * =====================================================================
 */

"use strict";

// -----------------------------------------------------------------------
// DOM ELEMENT REFERENCES
// -----------------------------------------------------------------------

const messagesContainer = document.getElementById("messagesContainer");
const userInput         = document.getElementById("userInput");
const sendBtn           = document.getElementById("sendBtn");
const typingIndicator   = document.getElementById("typingIndicator");
const clearChatBtn      = document.getElementById("clearChatBtn");
const welcomeScreen     = document.getElementById("welcomeScreen");
const charCounter       = document.getElementById("charCounter");


// -----------------------------------------------------------------------
// CONFIGURATION
// -----------------------------------------------------------------------

const CONFIG = {
    TYPING_DELAY_MIN:  600,   // Minimum simulated typing delay (ms)
    TYPING_DELAY_MAX:  1400,  // Maximum simulated typing delay (ms)
    MAX_CHARS:         500,   // Maximum message character count
    CHAT_ENDPOINT:     "/chat", // Flask API endpoint
    CHAR_WARN_LEVEL:   400,   // Character count at which warning shows
};


// -----------------------------------------------------------------------
// STATE
// -----------------------------------------------------------------------

let isWaitingForResponse = false; // Prevents double-send during API call
let messageCount         = 0;     // Total messages sent this session


// -----------------------------------------------------------------------
// UTILITY: Get current formatted time string
// Returns: "HH:MM AM/PM"
// -----------------------------------------------------------------------

function getCurrentTime() {
    const now = new Date();
    let hours   = now.getHours();
    const mins  = now.getMinutes().toString().padStart(2, "0");
    const ampm  = hours >= 12 ? "PM" : "AM";
    hours = hours % 12 || 12;
    return `${hours}:${mins} ${ampm}`;
}


// -----------------------------------------------------------------------
// UTILITY: Escape HTML to prevent XSS
// -----------------------------------------------------------------------

function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}


// -----------------------------------------------------------------------
// UTILITY: Convert simple **bold** markdown to <strong> tags
// Only handles **text** bold syntax for bot messages.
// -----------------------------------------------------------------------

function renderMarkdown(text) {
    // Escape HTML first for safety
    let escaped = escapeHtml(text);

    // Convert **bold** to <strong>
    escaped = escaped.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");

    // Convert newlines to <br> for display
    escaped = escaped.replace(/\n/g, "<br>");

    return escaped;
}


// -----------------------------------------------------------------------
// UTILITY: Show a toast notification
// -----------------------------------------------------------------------

function showToast(message, duration = 2500) {
    // Remove any existing toast
    const existingToast = document.querySelector(".toast");
    if (existingToast) existingToast.remove();

    const toast = document.createElement("div");
    toast.className = "toast";
    toast.textContent = message;
    document.body.appendChild(toast);

    // Trigger show animation on next frame
    requestAnimationFrame(() => {
        requestAnimationFrame(() => toast.classList.add("show"));
    });

    // Auto-remove after duration
    setTimeout(() => {
        toast.classList.remove("show");
        setTimeout(() => toast.remove(), 400);
    }, duration);
}


// -----------------------------------------------------------------------
// UTILITY: Random integer between min and max (inclusive)
// -----------------------------------------------------------------------

function randomInt(min, max) {
    return Math.floor(Math.random() * (max - min + 1)) + min;
}


// -----------------------------------------------------------------------
// RENDER: Hide the welcome screen when first message is sent
// -----------------------------------------------------------------------

function hideWelcomeScreen() {
    if (welcomeScreen && welcomeScreen.style.display !== "none") {
        welcomeScreen.style.opacity = "0";
        welcomeScreen.style.transform = "translateY(-10px)";
        welcomeScreen.style.transition = "all 0.3s ease";
        setTimeout(() => {
            welcomeScreen.style.display = "none";
        }, 300);
    }
}


// -----------------------------------------------------------------------
// RENDER: Append a USER message bubble to the chat
// -----------------------------------------------------------------------

function appendUserMessage(text) {
    hideWelcomeScreen();

    const timestamp = getCurrentTime();

    const row = document.createElement("div");
    row.className = "message-row user-row";
    row.innerHTML = `
        <div class="message-avatar user-avatar" aria-hidden="true">🧑</div>
        <div class="message-content">
            <span class="message-sender">You</span>
            <div class="user-bubble" role="log" aria-label="Your message">${escapeHtml(text)}</div>
            <span class="message-timestamp">${timestamp}</span>
        </div>
    `;

    messagesContainer.appendChild(row);
    scrollToBottom();
}


// -----------------------------------------------------------------------
// RENDER: Append a BOT message bubble to the chat
// -----------------------------------------------------------------------

function appendBotMessage(text, intent = "") {
    const timestamp = getCurrentTime();

    // Format the intent label nicely for the badge
    const intentLabel = intent
        ? intent.replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase())
        : "Response";

    // Build the badge only for known intents (not "unknown" or "empty")
    const showBadge = intent && intent !== "unknown" && intent !== "empty" && intent !== "error";

    const row = document.createElement("div");
    row.className = "message-row bot-row";
    row.innerHTML = `
        <div class="message-avatar bot-avatar" aria-hidden="true">🤖</div>
        <div class="message-content">
            <span class="message-sender">CodeBot</span>
            <div class="bot-bubble" role="log" aria-label="CodeBot message">${renderMarkdown(text)}</div>
            ${showBadge ? `<span class="intent-badge">⚡ ${intentLabel}</span>` : ""}
            <span class="message-timestamp">${timestamp}</span>
        </div>
    `;

    messagesContainer.appendChild(row);
    scrollToBottom();
}


// -----------------------------------------------------------------------
// RENDER: Scroll chat to the bottom (newest message)
// -----------------------------------------------------------------------

function scrollToBottom() {
    messagesContainer.scrollTo({
        top: messagesContainer.scrollHeight,
        behavior: "smooth",
    });
}


// -----------------------------------------------------------------------
// UI: Show the typing indicator (bot is "thinking")
// -----------------------------------------------------------------------

function showTypingIndicator() {
    typingIndicator.style.display = "flex";
    scrollToBottom();
}


// -----------------------------------------------------------------------
// UI: Hide the typing indicator
// -----------------------------------------------------------------------

function hideTypingIndicator() {
    typingIndicator.style.display = "none";
}


// -----------------------------------------------------------------------
// UI: Update the character counter below the input
// -----------------------------------------------------------------------

function updateCharCounter(length) {
    charCounter.textContent = `${length}/${CONFIG.MAX_CHARS}`;

    charCounter.classList.remove("warn", "limit");
    if (length >= CONFIG.MAX_CHARS) {
        charCounter.classList.add("limit");
    } else if (length >= CONFIG.CHAR_WARN_LEVEL) {
        charCounter.classList.add("warn");
    }
}


// -----------------------------------------------------------------------
// UI: Auto-resize the textarea as the user types
// -----------------------------------------------------------------------

function autoResizeTextarea() {
    userInput.style.height = "auto";
    userInput.style.height = Math.min(userInput.scrollHeight, 120) + "px";
}


// -----------------------------------------------------------------------
// UI: Disable/enable the input while waiting for API response
// -----------------------------------------------------------------------

function setInputDisabled(disabled) {
    userInput.disabled = disabled;
    sendBtn.disabled   = disabled;
    isWaitingForResponse = disabled;

    if (disabled) {
        sendBtn.style.opacity = "0.5";
    } else {
        sendBtn.style.opacity = "1";
        userInput.focus();
    }
}


// -----------------------------------------------------------------------
// CORE: Send message to Flask /chat endpoint
// Full flow: render user bubble → show typing → fetch → render bot bubble
// -----------------------------------------------------------------------

async function sendMessage(messageText) {
    // Trim and validate input
    const trimmed = messageText.trim();
    if (!trimmed || isWaitingForResponse) return;

    // Increment session message count
    messageCount++;

    // Render the user's bubble immediately
    appendUserMessage(trimmed);

    // Clear and reset the input field
    userInput.value = "";
    updateCharCounter(0);
    autoResizeTextarea();

    // Disable input to prevent double-send
    setInputDisabled(true);

    // Show the typing indicator
    showTypingIndicator();

    // Simulate a realistic typing delay (rule-based is instant, so we fake it)
    const typingDelay = randomInt(CONFIG.TYPING_DELAY_MIN, CONFIG.TYPING_DELAY_MAX);

    try {
        // Parallel: wait for API response AND minimum typing delay
        const [response] = await Promise.all([
            fetch(CONFIG.CHAT_ENDPOINT, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ message: trimmed }),
            }),
            new Promise(resolve => setTimeout(resolve, typingDelay)),
        ]);

        // Hide typing indicator before showing bot response
        hideTypingIndicator();

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();

        // Render bot message bubble
        appendBotMessage(data.response, data.intent);

        // If farewell intent, disable input permanently and show hint
        if (data.is_farewell) {
            setTimeout(() => {
                setInputDisabled(true);
                showToast("Session ended. Refresh to start a new chat! 👋");
                userInput.placeholder = "Session ended. Refresh to chat again.";
            }, 500);
            return; // Don't re-enable input
        }

    } catch (error) {
        // Network or parse error
        hideTypingIndicator();
        appendBotMessage(
            "⚠️ Connection error! Please make sure the Flask server is running and try again.",
            "error"
        );
        console.error("ChatBot API Error:", error);
    } finally {
        // Re-enable input (unless farewell)
        if (!isWaitingForResponse) return; // Already handled by farewell
        setInputDisabled(false);
    }
}


// -----------------------------------------------------------------------
// EVENT HANDLER: Send button click
// -----------------------------------------------------------------------

sendBtn.addEventListener("click", () => {
    sendMessage(userInput.value);
});


// -----------------------------------------------------------------------
// EVENT HANDLER: Enter key sends message, Shift+Enter inserts newline
// -----------------------------------------------------------------------

userInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault(); // Prevent newline insertion
        sendMessage(userInput.value);
    }
});


// -----------------------------------------------------------------------
// EVENT HANDLER: Textarea input — update counter and auto-resize
// -----------------------------------------------------------------------

userInput.addEventListener("input", () => {
    updateCharCounter(userInput.value.length);
    autoResizeTextarea();
});


// -----------------------------------------------------------------------
// EVENT HANDLER: Clear chat button
// Resets the entire conversation UI (not the bot's Python state)
// -----------------------------------------------------------------------

clearChatBtn.addEventListener("click", () => {
    // Remove all message rows from the container
    const rows = messagesContainer.querySelectorAll(".message-row, .date-separator");
    rows.forEach(row => {
        row.style.opacity    = "0";
        row.style.transform  = "translateY(-8px)";
        row.style.transition = "all 0.2s ease";
        setTimeout(() => row.remove(), 200);
    });

    // Restore the welcome screen after a brief delay
    setTimeout(() => {
        if (welcomeScreen) {
            welcomeScreen.style.display  = "flex";
            welcomeScreen.style.opacity  = "0";
            welcomeScreen.style.transform = "translateY(10px)";
            requestAnimationFrame(() => {
                requestAnimationFrame(() => {
                    welcomeScreen.style.opacity   = "1";
                    welcomeScreen.style.transform = "translateY(0)";
                    welcomeScreen.style.transition = "all 0.4s ease";
                });
            });
        }
    }, 250);

    // Reset state
    messageCount = 0;
    isWaitingForResponse = false;
    sendBtn.disabled  = false;
    userInput.disabled = false;
    userInput.placeholder = "Type a message... (Press Enter to send)";
    userInput.focus();

    showToast("🗑️ Chat cleared!");
});


// -----------------------------------------------------------------------
// EVENT HANDLER: Sidebar command items (quick-click shortcuts)
// -----------------------------------------------------------------------

document.querySelectorAll(".command-item").forEach(item => {
    item.addEventListener("click", () => {
        const cmd = item.getAttribute("data-cmd");
        if (cmd) {
            sendMessage(cmd);
        }
    });
});


// -----------------------------------------------------------------------
// EVENT HANDLER: Welcome screen chips (quick start buttons)
// -----------------------------------------------------------------------

document.querySelectorAll(".chip").forEach(chip => {
    chip.addEventListener("click", () => {
        const cmd = chip.getAttribute("data-cmd");
        if (cmd) {
            sendMessage(cmd);
        }
    });
});


// -----------------------------------------------------------------------
// INITIALIZATION: Focus input on load
// -----------------------------------------------------------------------

window.addEventListener("DOMContentLoaded", () => {
    userInput.focus();
    updateCharCounter(0);
});
