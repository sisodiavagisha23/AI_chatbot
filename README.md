# AI Chatbot (Gemini + Streamlit)

## Features
- Chat with Google's Gemini model
- Conversation history saved locally in SQLite
- Clear-chat control
- Positive/negative feedback on assistant responses
- API key read from Streamlit secrets (not hard-coded in Python)

## Requirements
- Python 3.10 or newer
- A Gemini API key available to your account under Google's current terms

## Setup (Windows)
1. Open this folder in VS Code.
2. Open the VS Code terminal.
3. Install packages:
   `py -3.13 -m pip install -r requirements.txt`
4. Create `.streamlit/secrets.toml` (copy `secrets.toml.example`) and add:
   `GEMINI_API_KEY = "YOUR_KEY"`
5. Run:
   `py -3.13 -m streamlit run app.py`

## Security
Never upload `.streamlit/secrets.toml` or share your API key. The `.gitignore` excludes it.

## Notes
This submission is a working Streamlit prototype. It implements Gemini chat, local SQLite history,
chat clearing, and response feedback. Authentication, MongoDB, Socket.IO real-time transport,
and an admin analytics dashboard are not implemented in this version.
