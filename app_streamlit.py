import streamlit as st
import random
import json
import nltk
from nltk.stem import WordNetLemmatizer
import numpy as np
import pickle

# Load your chatbot model and intents
lemmatizer = WordNetLemmatizer()
intents = json.loads(open('intents.json').read())

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

st.title("🤖 AI Chatbot")

# Multi-line user input
user_input = st.text_area("You:", "", height=100)

if st.button("Send") and user_input.strip() != "":
    # Append user message
    st.session_state.chat_history.append({"sender": "user", "message": user_input})

    # --- Very simple reply logic (replace this with your model later) ---
    response = "I didn't quite get that."
    for intent in intents['intents']:
        for pattern in intent['patterns']:
            if pattern.lower() in user_input.lower():
                response = random.choice(intent['responses'])
                break
    # Append bot response
    st.session_state.chat_history.append({"sender": "bot", "message": response})

# --- Display chat history ---
for chat in st.session_state.chat_history:
    if chat["sender"] == "user":
        st.markdown(f"**You:** {chat['message']}")
    else:
        st.markdown(f"**🤖 Bot:** {chat['message']}")
