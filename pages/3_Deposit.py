import streamlit as st
import pandas as pd
import os

st.title("Deposit")
st.header("Deposit Money")

amount = st.number_input("Enter amount to deposit ($)", min_value=0.0, step=10.0)

if st.button("Deposit"):
    if amount <= 0:
        st.error("Please enter an amount greater than 0")
    else:
        new_data = pd.DataFrame([{"Type": "Deposit", "Amount": amount}])

        if os.path.exists("data.csv"):
            old_data = pd.read_csv("data.csv")
            df = pd.concat([old_data, new_data], ignore_index=True)
        else:
            df = new_data

        df.to_csv("data.csv", index=False)
        st.success(f"Successfully deposited ${amount}")
        st.balloons()