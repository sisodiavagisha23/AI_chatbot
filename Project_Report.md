# AI-Powered Chatbot – Project Report

## 1. Introduction
The project is an AI-powered chatbot that accepts user messages and generates conversational
responses using Google's Gemini generative AI model. It provides a simple browser-based interface
built with Streamlit.

## 2. Objectives
- Build a user-friendly chat interface.
- Connect the application to a generative AI model.
- Store conversation messages for later viewing.
- Provide a way to clear the conversation and submit response feedback.
- Keep the API key outside the source code.

## 3. Technologies Used
- Python: application logic.
- Streamlit: web interface.
- Google Gemini API (`google-genai`): AI-generated responses.
- SQLite: local message storage.
- VS Code: development environment.

## 4. System Workflow
1. The user enters a message in the Streamlit chat box.
2. The application stores the user message in SQLite.
3. The application sends the conversation context to Gemini.
4. Gemini returns a response.
5. The application displays and stores the response.
6. The user can clear the conversation or rate an assistant response.

## 5. Implemented Features
- Browser-based chatbot interface.
- Gemini API integration.
- Local SQLite chat history.
- Clear-chat control.
- Positive/negative feedback buttons.
- API key loaded from Streamlit secrets.
- Basic exception handling for API failures.

## 6. Testing
The application should be tested by:
- Starting it with `py -3.13 -m streamlit run app.py`.
- Sending a greeting and checking that Gemini responds.
- Sending a second message and checking that conversation history remains visible.
- Refreshing the page and checking that stored messages remain.
- Using Clear chat and checking that messages are removed.
- Checking that an API error is shown clearly if the service is unavailable.

## 7. Limitations and Future Scope
This version is a working prototype. It does not currently implement user registration/login,
MongoDB storage, Socket.IO/WebSocket transport, multi-user accounts, or an admin analytics panel.
These can be added in future versions. The current application stores chat history locally in
SQLite and requires an internet connection for Gemini responses.

## 8. Conclusion
The project demonstrates how Python, Streamlit, SQLite, and a generative AI API can be combined
to create a functional AI chatbot. It provides the core conversational workflow and a foundation
for future full-stack development.
