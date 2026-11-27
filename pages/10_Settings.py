import streamlit as st

st.title("Settings")
st.header("App Settings")

name = st.text_input("Display Name", value="User")
currency = st.selectbox("Currency", ["USD ($)", "EUR (€)", "GBP (£)"])
notifications = st.toggle("Turn ON Notifications", value=True)
dark_mode = st.toggle("Dark Mode", value=False)

if st.button("Save Settings"):
    st.success(f"Settings saved for {name}!")
    st.info(f"Currency: {currency} | Notifications: {notifications} | Dark Mode: {dark_mode}")