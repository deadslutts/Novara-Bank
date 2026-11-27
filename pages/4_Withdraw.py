import streamlit as st
import pandas as pd
import os

st.title("Withdraw")
st.header("Withdraw Money")

# Show current balance
balance = 0
if os.path.exists("data.csv"):
    df = pd.read_csv("data.csv")
    deposits = df[df["Type"] == "Deposit"]["Amount"].sum()
    withdrawals = df[df["Type"] == "Withdraw"]["Amount"].sum()
    balance = deposits - withdrawals

st.info(f"Your current balance is: ${balance}")

amount = st.number_input("Enter amount to withdraw ($)", min_value=0.0, step=10.0)

if st.button("Withdraw"):
    if amount <= 0:
        st.error("Please enter an amount greater than 0")
    elif amount > balance:
        st.error(f"Not enough balance! You only have ${balance}")
    else:
        new_data = pd.DataFrame([{"Type": "Withdraw", "Amount": amount}])

        if os.path.exists("data.csv"):
            old_data = pd.read_csv("data.csv")
            df = pd.concat([old_data, new_data], ignore_index=True)
        else:
            df = new_data

        df.to_csv("data.csv", index=False)
        st.success(f"Successfully withdrew ${amount}")
        st.balloons()