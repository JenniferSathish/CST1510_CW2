import json
import os

import bcrypt
import pandas as pd
import streamlit as st

url = "https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv"
USERS_FILE = "users.json"


def load_users() -> dict:
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        raw = json.load(f)
    # Convert stored hex/utf-8 hash strings back to bytes for bcrypt.checkpw
    return {user: pw_hash.encode("utf-8") for user, pw_hash in raw.items()}


def save_users(users: dict) -> None:
    serializable = {
        user: (pw_hash.decode("utf-8") if isinstance(pw_hash, bytes) else pw_hash)
        for user, pw_hash in users.items()
    }
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(serializable, f, indent=2)


if "users" not in st.session_state:
    st.session_state.users = load_users()


def register(username, password):
    if not username or not password:
        return False
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = bcrypt.hashpw(
        password.encode(), bcrypt.gensalt()
    )
    save_users(st.session_state.users)
    return True


def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)


@st.cache_data(ttl=300)
def data(url: str) -> pd.DataFrame:
    return pd.read_csv(url)


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    with st.form("register_form"):
        new_username = st.text_input("choose a username")
        new_password = st.text_input("choose a password", type="password")
        submitted = st.form_submit_button("register")

    if submitted:
        if register(new_username, new_password):
            st.success(f"registered {new_username}.")
        else:
            st.error("that username is already taken")

    with st.form("login_form"):
        username = st.text_input("username")
        password = st.text_input("password", type="password")
        login_submitted = st.form_submit_button("log in")

    if login_submitted:
        if login(username, password):
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("incorrect login")

else:
    top_left, top_right = st.columns([5, 1])
    with top_left:
        st.success("you are logged in")
    with top_right:
        if st.button("log out"):
            st.session_state.logged_in = False
            st.rerun()

    st.write("Monitoring dashboard unlocked for this staff member.")

    try:
        df = data(url)
        st.dataframe(df)
    except Exception:
        st.error("loading failed")

