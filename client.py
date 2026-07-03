import socket
import base64
import streamlit as st
from Crypto.Cipher import AES
from phishing_detector import is_phishing_isolationforest

KEY = b'ThisIsASecretKey'
IV = b'ThisIsAnIV123456'

def encrypt_message(message):
    cipher = AES.new(KEY, AES.MODE_CFB, IV)
    encrypted = cipher.encrypt(message.encode())
    return base64.b64encode(encrypted)

# 🎨 Define color palette
COLORS = {
    "encryption": "#2ECC71",   # Green
    "phishing": "#E74C3C",     # Red/Orange
    "server": "#3498DB",       # Blue
    "client": "#9B59B6",       # Purple
    "background": "#F4F6F7",   # Light Gray
    "accent": "#F1C40F"        # Yellow
}

# 🎨 Global CSS styling
st.markdown(
    f"""
    <style>
        body {{
            background-color: {COLORS['background']};
        }}
        .stButton>button {{
            background-color: {COLORS['accent']};
            color: black;
            font-weight: bold;
            border-radius: 8px;
        }}
        .safe-message {{
            background-color: {COLORS['encryption']};
            color: white;
            padding: 8px;
            border-radius: 5px;
            margin: 5px 0;
        }}
        .phishing-message {{
            background-color: {COLORS['phishing']};
            color: white;
            padding: 8px;
            border-radius: 5px;
            margin: 5px 0;
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# Streamlit UI
st.markdown(f"<h1 style='color:{COLORS['server']};'>🔐 Secure Chat Client with Isolation Forest Detection</h1>", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Connect to server once
if "sock" not in st.session_state:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('localhost', 5555))
    st.session_state.sock = sock

# Chat display with colors
for msg in st.session_state.messages:
    if "PHISHING" in msg:
        st.markdown(f"<div class='phishing-message'>{msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='safe-message'>{msg}</div>", unsafe_allow_html=True)

# Input box
user_input = st.text_input("Type your message:")

if st.button("Send"):
    if user_input:
        if is_phishing_isolationforest(user_input):
            st.session_state.messages.append("⚠️ PHISHING DETECTED: Message blocked.")
        else:
            encrypted = encrypt_message(user_input)
            st.session_state.sock.send(encrypted)
            st.session_state.messages.append(f"You: {user_input}")
