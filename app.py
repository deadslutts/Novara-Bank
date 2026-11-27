import streamlit as st
from database import init_db
init_db()

st.set_page_config(page_title="NOVARA BANK", layout="wide")

if "user" not in st.session_state:
    st.warning("Please login first")
    st.page_link("pages/1_Login.py", label="Go to Login")
    st.stop()

st.title(f"Welcome, {st.session_state['user']} 👋")
st.subheader("NOVARA BANK - Dashboard")

col1, col2, col3 = st.columns(3)
col1.metric("Balance", "$ 5,000.00")
col2.metric("Total Deposits", "$ 5,000.00")
col3.metric("Total Withdrawals", "$ 0.00")

st.divider()

tab1, tab2, tab3 = st.tabs(["Deposit", "Withdraw", "Transactions"])

with tab1:
    amt = st.number_input("Deposit Amount", min_value=1.0, key="dep")
    if st.button("Deposit"):
        st.success(f"Deposited $ {amt}")

with tab2:
    amt2 = st.number_input("Withdraw Amount", min_value=1.0, key="with")
    if st.button("Withdraw"):
        st.success(f"Withdrew $ {amt2}")

with tab3:
    st.write("No transactions yet")

if st.button("Logout"):
    del st.session_state["user"]
    st.rerun()