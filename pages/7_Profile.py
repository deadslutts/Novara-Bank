import streamlit as st
import pandas as pd
import os

st.title("Profile")
st.header("My Profile")

# Load saved profile if exists
name = ""
email = ""
phone = ""
account = "1234567890"

if os.path.exists("profile.csv"):
    pdf = pd.read_csv("profile.csv")
    if len(pdf) > 0:
        name = str(pdf.iloc[0]["Name"])
        email = str(pdf.iloc[0]["Email"])
        phone = str(pdf.iloc[0]["Phone"])

st.info(f"Account Number: {account}")

new_name = st.text_input("Full Name", value=name)
new_email = st.text_input("Email", value=email)
new_phone = st.text_input("Phone Number", value=phone)

# Show balance too
balance = 0
if os.path.exists("data.csv"):
    df = pd.read_csv("data.csv")
    deposits = df[df["Type"] == "Deposit"]["Amount"].sum()
    withdrawals = df[df["Type"] == "Withdraw"]["Amount"].sum()
    transfers = df[df["Type"] == "Transfer"]["Amount"].sum()
    balance = deposits - withdrawals - transfers

st.success(f"Your Balance: ${balance}")

if st.button("Save Profile"):
    if not new_name:
        st.error("Please enter your name")
    else:
        new_profile = pd.DataFrame([{"Name": new_name, "Email": new_email, "Phone": new_phone}])
        new_profile.to_csv("profile.csv", index=False)
        st.success("Profile saved successfully!")
        st.balloons()