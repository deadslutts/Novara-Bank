import streamlit as st
from database import init_db, check_login, create_user
init_db()



st.title("NOVARA BANK")
st.subheader("Login")

tab1, tab2 = st.tabs(["Login", "Create Account"])

with tab1:
    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")
    if st.button("Login", use_container_width=True):
        user = check_login(username, password)
        if user:
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            st.session_state["user"]= username
            st.success("Login successful!")
            st.switch_page("pages/2_Dashboard.py")
        else:
            st.error("Wrong username or password. Try admin / admin123")

with tab2:
    new_user = st.text_input("New Username", key="reg_user")
    new_name = st.text_input("Full Name", key="reg_name")
    new_pass = st.text_input("New Password", type="password", key="reg_pass")
    if st.button("Create Account", use_container_width=True):
        if create_user(new_user, new_pass, new_name):
            st.success("Account created! Now go to Login tab and login.")
        else:
            st.error("Username already exists, try another.")