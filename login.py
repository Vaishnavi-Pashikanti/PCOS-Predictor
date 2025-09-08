import streamlit as st

st.set_page_config(page_title="Login - PCOD App", page_icon="🔐", layout="centered")

# --- Background & CSS ---
st.markdown("""
    <style>
    .stApp {
        background-image: url("https://img.freepik.com/free-photo/medical-equipment-desk-with-copy-space_23-2148519754.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    
    .title {
        font-size: 2rem;
        font-weight: bold;
        color: black;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        width: 100%;
    }
    header, footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- Dummy Credentials ---
USERNAME = "admin"
PASSWORD = "admin123"

# --- Login Form ---
st.markdown('<div class="login-box">', unsafe_allow_html=True)
st.markdown('<div class="title">🔐 PCOD App Login</div>', unsafe_allow_html=True)

username = st.text_input("Username", placeholder="Enter your username")
password = st.text_input("Password", type="password", placeholder="Enter your password")

if st.button("Login"):
    if username == USERNAME and password == PASSWORD:
        st.session_state.logged_in = True
        st.success("Login successful! Redirecting...")
        st.switch_page("pages/app.py")
    else:
        st.error("Invalid credentials. Please try again.")

st.markdown("</div>", unsafe_allow_html=True)
