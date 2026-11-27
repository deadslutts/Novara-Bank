# Novara Bank

Novara Bank is a modern, secure, and user-friendly digital banking application built with Python and Streamlit. It simulates a complete retail banking experience — from account creation and secure login to transfers, deposits, savings goals, transaction history, and real-time balance management.

Built for learning, demos, and as a foundation for a real fintech product.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

---

## ✨ Features

### 🔐 Authentication & Security
- Secure user registration with validation
- Password hashing (no plain-text passwords stored)
- Session-based login / logout
- Protected dashboard - only logged-in users can access banking features

### 💳 Accounts & Banking
- Create and manage multiple accounts
- Checking, Savings, and Business account types
- Real-time balance updates
- Unique account numbers for every account
- Account overview with total balance

### 💸 Transactions
- Deposit money instantly
- Withdraw with balance checks
- Transfer between your own accounts
- Transfer to other Novara users
- Full transaction history with date, type, amount, and description
- Search and filter transactions

### 🎯 Savings Goals
- Create savings goals (e.g. New Car, Emergency Fund, Travel)
- Set target amount and deadline
- Track progress with visual progress bars
- Add money to goals directly from your account

### 📊 Dashboard & Insights
- Clean, modern dashboard
- Total balance, income vs expenses overview
- Recent transactions at a glance
- Monthly spending breakdown
- Beautiful, responsive UI for desktop and mobile

### 🛠️ Admin & Extras
- Demo data seeding for quick testing
- Persistent storage with SQLite / local database
- Export-ready transaction data

---

## 🛠️ Tech Stack

- Frontend / UI: Streamlit
- Language: Python 3.10+
- Database: SQLite (via SQLAlchemy / sqlite3)
- Authentication: Hashing
