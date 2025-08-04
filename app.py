import streamlit as st

# Title
st.title("🧠 Simple Python Chatbot")

# Session state for conversation memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Define your bot's logic
def chatbot_response(user_input):
    # Basic rule-based responses
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "your name" in user_input:
        return "I'm a Streamlit Chatbot created in Python!"
    elif "bye" in user_input:
        return "Goodbye! Have a great day."
    else:
        return "I'm not sure how to respond to that yet."

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get bot response
    response = chatbot_response(user_input)
    st.session_state.messages.append({"role": "bot", "content": response})

# Display conversation
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
