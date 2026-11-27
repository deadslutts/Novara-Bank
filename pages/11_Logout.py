import streamlit as st

st.title("Logout")

st.header("Are you sure you want to logout?")

if st.button("Logout"):
    st.success("You have been logged out successfully!")
    st.balloons()
    st.info("Go back to Login page to login again.")