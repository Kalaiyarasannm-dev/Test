import streamlit as st

st.set_page_config(page_title="Login App")

st.title("Hello Streamlit 👋")

# Dummy user credentials
USER_CREDENTIALS = {
    "admin": "admin123",
    "student": "stud123"
}

# Session state initialization
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login(username, password):
    if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
        st.session_state.logged_in = True
        st.session_state.user = username
    else:
        st.error("❌ Invalid username or password")

# Login Page
if not st.session_state.logged_in:
    st.title("🔐 Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        login(username, password)

# Dashboard Page
else:
    st.success(f"✅ Welcome, {st.session_state.user}!")
    st.write("This is your dashboard.")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()



