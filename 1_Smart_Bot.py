import streamlit as st
import os
import json
import requests
from dotenv import load_dotenv

# -----------------------------
# Load environment variables
# -----------------------------
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# -----------------------------
# Streamlit Page Setup
# -----------------------------
st.set_page_config(page_title="🤖 Smart Bot", layout="wide")

st.markdown("""
    <style>
        /* Hide Streamlit default header and footer */
        #MainMenu, header, footer {visibility: hidden;}
        
        /* Page background */
        body {
            background-color: #0e1117;
            color: #fff;
        }

        /* Chat area container */
        .chat-box {
            height: 70vh;
            overflow-y: auto;
            padding: 15px;
            border-radius: 12px;
            background-color: #161b22;
            box-shadow: inset 0 0 10px rgba(255,255,255,0.05);
        }

        /* Chat bubble container */
        .chat-container {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        /* User message (right) */
        .user-message {
            align-self: flex-end;
            background-color: #1E88E5;
            padding: 12px 18px;
            border-radius: 18px;
            color: white;
            max-width: 70%;
            word-wrap: break-word;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
        }

        /* Bot message (left) */
        .bot-message {
            align-self: flex-start;
            background-color: #2C2C2E;
            padding: 12px 18px;
            border-radius: 18px;
            color: #EDEDED;
            max-width: 70%;
            word-wrap: break-word;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
        }

        /* Input box styling */
        .stChatInput input {
            background-color: #1e1e1e !important;
            color: #fff !important;
        }

        /* Clear Chat button */
        .clear-btn {
            display: flex;
            justify-content: center;
            margin-top: 15px;
        }
    </style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.title("🤖 Smart Bot")
st.caption("Your AI farming assistant — ask about crops, soil, or weather 🌾")

# -----------------------------
# Initialize Chat Session
# -----------------------------
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = [
        {"role": "assistant", "content": "👋 Hello! I’m Smart Bot, your AI farming assistant. How can I help you today?"}
    ]

# -----------------------------
# Display Chat Messages
# -----------------------------
chat_html = "<div class='chat-box'><div class='chat-container'>"
for msg in st.session_state["chat_history"]:
    if msg["role"] == "user":
        chat_html += f"<div class='user-message'>{msg['content']}</div>"
    else:
        chat_html += f"<div class='bot-message'>{msg['content']}</div>"
chat_html += "</div></div>"

st.markdown(chat_html, unsafe_allow_html=True)

# -----------------------------
# User Input (ChatGPT style)
# -----------------------------
user_input = st.chat_input("Type your question here...")

if user_input:
    if not OPENAI_API_KEY:
        st.error("⚠ OpenAI API key missing. Please add it in a `.env` file as OPENAI_API_KEY.")
        st.stop()

    # Add user message
    st.session_state["chat_history"].append({"role": "user", "content": user_input})

    # Send message to OpenAI
    with st.spinner("Thinking..."):
        try:
            url = "https://api.openai.com/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {OPENAI_API_KEY}",
                "Content-Type": "application/json"
            }
            data = {
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": "You are Smart Bot, a friendly Indian AI assistant for farmers. You give simple, practical, and clear advice about farming, crops, and soil."},
                    *st.session_state["chat_history"]
                ]
            }

            response = requests.post(url, headers=headers, data=json.dumps(data))
            if response.status_code == 200:
                answer = response.json()["choices"][0]["message"]["content"]
            else:
                answer = f"⚠ API Error {response.status_code}: {response.text}"

        except Exception as e:
            answer = f"⚠ Request failed: {str(e)}"

    # Add bot reply
    st.session_state["chat_history"].append({"role": "assistant", "content": answer})

    # Refresh to show updated chat
    st.rerun()

# -----------------------------
# Clear Chat Option
# -----------------------------
st.markdown("<div class='clear-btn'>", unsafe_allow_html=True)
if st.button("🧹 Clear Chat"):
    st.session_state["chat_history"] = [
        {"role": "assistant", "content": "👋 Chat cleared! How can I assist you again?"}
    ]
    st.rerun()
st.markdown("</div>", unsafe_allow_html=True)
