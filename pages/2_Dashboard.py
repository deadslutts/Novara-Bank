import streamlit as st
import pandas as pd

st.title("Welcome to Novara Bank")
st.header("Dashboard")

try:
    df = pd.read_csv("data.csv")
except:
    df = pd.DataFrame(columns=["Type", "Amount"])

if len(df) > 0:
    deposits = df[df["Type"] == "Deposit"]["Amount"].sum()
    withdrawals = df[df["Type"] == "Withdrawal"]["Amount"].sum()
else:
    deposits = 0
    withdrawals = 0

balance = deposits - withdrawals

st.metric("Total Balance", f"$ {balance}")
st.metric("Total Deposits", f"$ {deposits}")
st.metric("Total Withdrawals", f"$ {withdrawals}")

st.subheader("Recent Transactions")
st.dataframe(df)