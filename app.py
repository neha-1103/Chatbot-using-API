import sys
import os

print("Python:", sys.executable)
print("Python version:", sys.version)
print("Current directory:", os.getcwd())
import streamlit as st
from llm.chatbot import get_response

st.set_page_config(
    page_title="Chatbot"
)

st.title("AI Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []

# Display previous messages
for role, message in st.session_state.history:
    with st.chat_message(role):
        st.markdown(message)

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:

    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.history.append(("user", prompt))

    response = get_response(
        st.session_state.history[:-1],
        prompt
    )

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.history.append(("assistant", response))