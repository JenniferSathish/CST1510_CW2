import streamlit as st
import bcrypt

if "users" not in st.session_state:
    st.session_state.users = {}

def register(username, password):
    if username in st.session_state.users:
        return False
    st.session_state.users[username]=bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True

def login(username, password):
    hashed= st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)

with st.form("register_form"):
    new_username= st.text_input("choose a username")
    new_password= st.text_input("choose a password", type="password")
    submitted= st.form_submit_button("register")

if submitted:
    if register(new_username, new_password):
        st.success(f"registered {new_username}.")
    else:
        st.error("that username is already taken")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    with st.form("login_form"):
        username= st.text_input("username")
        password= st.text_input("password", type="password")
        login_submitted= st.form_submit_button("log in")

    if login_submitted:
        if login(username, password):
            st.session_state.logged_in= True
            st.rerun()
        else:
            st.error("incorrect login")
else:
    st.success("you are logged in")

#if st.session_state.logged_in:
 #   st.write("Monitoring dashboard unlocked for this staff member.")


