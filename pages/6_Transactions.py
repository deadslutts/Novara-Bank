import streamlit as st
import pandas as pd
import os

st.title("Transfer")
st.header("Transfer Money")

balance = 0
if os.path.exists("data.csv"):
    df = pd.read_csv("data.csv")
    deposits = df[df["Type"] == "Deposit"]["Amount"].sum()
    withdrawals = df[df["Type"] == "Withdraw"]["Amount"].sum()
    transfers = df[df["Type"] == "Transfer"]["Amount"].sum()
    balance = deposits - withdrawals - transfers

st.info(f"Your current balance is: ${balance}")

receiver = st.text_input("Receiver Account Name / Number")
amount = st.number_input("Enter amount to transfer ($)", min_value=0.0, step=10.0)

if st.button("Transfer"):
    if not receiver:
        st.error("Please enter receiver name")
    elif amount <= 0:
        st.error("Please enter an amount greater than 0")
    elif amount > balance:
        st.error(f"Not enough balance! You only have ${balance}")
    else:
        new_data = pd.DataFrame([{"Type": "Transfer", "Amount": amount}])

        if os.path.exists("data.csv"):
            old_data = pd.read_csv("data.csv")
            df = pd.concat([old_data, new_data], ignore_index=True)
        else:
            df = new_data

        df.to_csv("data.csv", index=False)
        st.success(f"Successfully transferred ${amount} to {receiver}")
        st.balloons()