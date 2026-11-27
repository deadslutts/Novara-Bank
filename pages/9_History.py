import streamlit as st
import pandas as pd
import os

st.title("History")
st.header("Transaction History")

if os.path.exists("data.csv"):
    df = pd.read_csv("data.csv")
    
    if len(df) == 0:
        st.info("No transactions yet")
    else:
        # Show table - newest first
        st.dataframe(df[::-1], use_container_width=True)
        
        st.divider()
        deposits = df[df["Type"] == "Deposit"]["Amount"].sum()
        withdrawals = df[df["Type"] == "Withdraw"]["Amount"].sum()
        transfers = df[df["Type"] == "Transfer"]["Amount"].sum()
        balance = deposits - withdrawals - transfers

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Deposits", f"$ {deposits}")
        col2.metric("Total Withdrawals", f"$ {withdrawals}")
        col3.metric("Total Transfers", f"$ {transfers}")
        col4.metric("Balance", f"$ {balance}")
else:
    st.info("No transactions yet")