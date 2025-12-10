import streamlit as st
from ai_assistant import process

st.set_page_config(page_title="AI + Snowflake Assistant", layout="wide")

st.title("Hi, I'm your AI Assistant (Backup for Monesh)")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Chat input
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your request...")
    submit = st.form_submit_button("Send")

if submit and user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get AI response
    response = process(user_input)
    st.session_state.messages.append({"role": "assistant", "content": response})

# Display chat messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div style='text-align:right; background-color:#DCF8C6; padding:8px; border-radius:10px; margin:5px 0;'>{msg['content']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div style='text-align:left; background-color:#F1F0F0; padding:8px; border-radius:10px; margin:5px 0;'>{msg['content']}</div>", unsafe_allow_html=True)
