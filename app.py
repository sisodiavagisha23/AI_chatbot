import os
import sqlite3
from pathlib import Path
from datetime import datetime

import streamlit as st
from google import genai

APP_DIR = Path(__file__).resolve().parent
DB_PATH = APP_DIR / "chat_history.db"
MODEL_NAME = "gemini-3.5-flash-lite"

st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="centered")

def get_api_key():
    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GEMINI_API_KEY", "")

def get_connection():
    conn = sqlite3.connect(DB_PATH, timeout=30, check_same_thread=False)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=30000")
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                feedback TEXT
            )
        """)
        # Ensure older databases have the columns used by this version.
        cols = {row[1] for row in conn.execute("PRAGMA table_info(messages)").fetchall()}
        if "created_at" not in cols:
            conn.execute("ALTER TABLE messages ADD COLUMN created_at TEXT")
            conn.execute("UPDATE messages SET created_at = CURRENT_TIMESTAMP WHERE created_at IS NULL")
        if "feedback" not in cols:
            conn.execute("ALTER TABLE messages ADD COLUMN feedback TEXT")

def load_messages():
    with get_connection() as conn:
        return conn.execute(
            "SELECT id, role, content FROM messages ORDER BY id"
        ).fetchall()

def save_message(role, content):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO messages (role, content, created_at) VALUES (?, ?, ?)",
            (role, content, datetime.now().isoformat(timespec="seconds"))
        )

def clear_messages():
    with get_connection() as conn:
        conn.execute("DELETE FROM messages")

def save_feedback(message_id, value):
    with get_connection() as conn:
        conn.execute("UPDATE messages SET feedback = ? WHERE id = ?", (value, message_id))

def generate_reply(prompt, history, api_key):
    client = genai.Client(api_key=api_key)
    conversation = []
    for role, content in history[-12:]:
        conversation.append(f"{'User' if role == 'user' else 'Assistant'}: {content}")
    conversation.append(f"User: {prompt}")
    contents = (
        "You are a helpful, clear, and polite AI assistant. "
        "Answer accurately. If you are unsure, say so.\n\n"
        + "\n".join(conversation)
        + "\nAssistant:"
    )
    result = client.models.generate_content(model=MODEL_NAME, contents=contents)
    return (result.text or "").strip()

init_db()

st.title("🤖 AI Chatbot")
st.caption("Powered by Google Gemini")

with st.sidebar:
    st.header("Chat controls")
    st.write("Your conversation is stored locally in this project's SQLite database.")
    if st.button("🗑️ Clear chat", use_container_width=True):
        clear_messages()
        st.rerun()
    st.divider()
    st.caption("Model: " + MODEL_NAME)

api_key = get_api_key()
if not api_key:
    st.error("Gemini API key not found. Add GEMINI_API_KEY to .streamlit/secrets.toml.")
    st.stop()

messages = load_messages()
for message_id, role, content in messages:
    with st.chat_message(role):
        st.markdown(content)
        if role == "assistant":
            c1, c2, _ = st.columns([1, 1, 8])
            if c1.button("👍", key=f"up_{message_id}"):
                save_feedback(message_id, "positive")
                st.toast("Thanks for your feedback!")
            if c2.button("👎", key=f"down_{message_id}"):
                save_feedback(message_id, "negative")
                st.toast("Feedback saved.")

prompt = st.chat_input("Ask me anything...")
if prompt:
    save_message("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                history = [(row[1], row[2]) for row in load_messages()[:-1]]
                answer = generate_reply(prompt, history, api_key)
                if not answer:
                    answer = "I couldn't generate a response. Please try again."
                st.markdown(answer)
                save_message("assistant", answer)
            except Exception as exc:
                st.error(f"Something went wrong while contacting Gemini: {exc}")
    st.rerun()
