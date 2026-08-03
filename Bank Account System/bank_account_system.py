"""
Bank Account System - Streamlit UI
Encapsulation, Getters/Setters, Object Interaction, Validation
"""

import streamlit as st
import json
from pathlib import Path

# ----------------------------- CONFIG -----------------------------

st.set_page_config(
    page_title="BankVault | Account System",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="expanded",
)

DATABASE = "bank_data.json"


# ----------------------------- DATA LAYER -----------------------------

def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE, "r") as f:
            content = f.read()
            if content:
                return json.loads(content)
    return []


def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


if "data" not in st.session_state:
    st.session_state.data = load_data()


# ----------------------------- BANK ACCOUNT CLASS -----------------------------

class BankAccount:
    """Encapsulated bank account operations backed by the shared JSON store."""

    def __init__(self, data):
        self.__data = data

    # ---- internal helpers (encapsulation) ----
    def __find(self, account_no):
        for acc in self.__data:
            if acc["account_number"] == account_no:
                return acc
        return None

    # ---- public operations ----
    def create_account(self, name, account_no, branch):
        if self.__find(account_no):
            return False, "An account with this number already exists."

        if not name.strip():
            return False, "Name cannot be empty."

        self.__data.append({
            "name": name,
            "account_number": account_no,
            "branch": branch,
            "balance": 0,
        })
        save_data(self.__data)
        return True, "Account created successfully."

    def deposit(self, account_no, amount):
        acc = self.__find(account_no)
        if not acc:
            return False, "This account does not exist."
        if amount <= 0:
            return False, "Deposit amount must be greater than zero."

        acc["balance"] += amount
        save_data(self.__data)
        return True, f"₹{amount} deposited successfully."

    def withdraw(self, account_no, amount):
        acc = self.__find(account_no)
        if not acc:
            return False, "This account does not exist."
        if amount <= 0:
            return False, "Withdrawal amount must be greater than zero."
        if acc["balance"] < amount:
            return False, "Insufficient balance."

        acc["balance"] -= amount
        save_data(self.__data)
        return True, f"₹{amount} withdrawn successfully."

    def get_balance(self, account_no):
        acc = self.__find(account_no)
        if not acc:
            return False, None
        return True, acc["balance"]

    def get_details(self, account_no):
        acc = self.__find(account_no)
        if not acc:
            return False, None
        return True, acc

    def all_accounts(self):
        return self.__data


bank = BankAccount(st.session_state.data)


# ----------------------------- STYLING -----------------------------

# st.markdown(
#     '<div style="background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%); min-height: 100vh; font-family: Inter, sans-serif; color: #e5e3f5;">',
#     unsafe_allow_html=True,
# )


# ----------------------------- HEADER -----------------------------

st.markdown('<div style="font-family: Orbitron, sans-serif; font-weight: 900; font-size: 2.1rem; text-align: center; background: linear-gradient(90deg, #a78bfa, #60a5fa); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 4px; letter-spacing: 1.2px;">🏦 BANKVAULT</div>', unsafe_allow_html=True)
st.markdown('<div style="text-align: center; color: #b8b3d9; font-size: 0.85rem; margin-top: 0; margin-bottom: 16px; letter-spacing: 0.8px;">SECURE · MINIMAL · ACCOUNT MANAGEMENT SYSTEM</div>', unsafe_allow_html=True)


# ----------------------------- SIDEBAR NAV -----------------------------

with st.sidebar:
    st.markdown("### 📋 Menu")
    page = st.radio(
        "Navigation",
        ["Create Account", "Deposit", "Withdraw", "Check Balance", "Account Details", "All Accounts"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown(f"**Total accounts:** {len(st.session_state.data)}")


# ----------------------------- PAGES -----------------------------

if page == "Create Account":
    st.markdown('<div style="background: rgba(255, 255, 255, 0.06); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 18px; padding: 28px 26px; margin-bottom: 20px; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">', unsafe_allow_html=True)
    st.subheader("Create New Account")

    with st.form("create_form"):
        name = st.text_input("Full Name")
        account_no = st.number_input("Account Number", min_value=1, step=1, format="%d")
        branch = st.text_input("Branch")
        submitted = st.form_submit_button("Create Account")

    if submitted:
        ok, msg = bank.create_account(name, int(account_no), branch)
        st.success(msg) if ok else st.error(msg)
    st.markdown('</div>', unsafe_allow_html=True)


elif page == "Deposit":
    st.markdown('<div style="background: rgba(255, 255, 255, 0.06); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 18px; padding: 28px 26px; margin-bottom: 20px; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">', unsafe_allow_html=True)
    st.subheader("Deposit Funds")

    with st.form("deposit_form"):
        account_no = st.number_input("Account Number", min_value=1, step=1, format="%d")
        amount = st.number_input("Amount (₹)", min_value=0, step=100, format="%d")
        submitted = st.form_submit_button("Deposit")

    if submitted:
        ok, msg = bank.deposit(int(account_no), int(amount))
        st.success(msg) if ok else st.error(msg)
    st.markdown('</div>', unsafe_allow_html=True)


elif page == "Withdraw":
    st.markdown('<div style="background: rgba(255, 255, 255, 0.06); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 18px; padding: 28px 26px; margin-bottom: 20px; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">', unsafe_allow_html=True)
    st.subheader("Withdraw Funds")

    with st.form("withdraw_form"):
        account_no = st.number_input("Account Number", min_value=1, step=1, format="%d")
        amount = st.number_input("Amount (₹)", min_value=0, step=100, format="%d")
        submitted = st.form_submit_button("Withdraw")

    if submitted:
        ok, msg = bank.withdraw(int(account_no), int(amount))
        st.success(msg) if ok else st.error(msg)
    st.markdown('</div>', unsafe_allow_html=True)


elif page == "Check Balance":
    st.markdown('<div style="background: rgba(255, 255, 255, 0.06); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 18px; padding: 28px 26px; margin-bottom: 20px; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">', unsafe_allow_html=True)
    st.subheader("Check Balance")

    account_no = st.number_input("Account Number", min_value=1, step=1, format="%d")
    if st.button("Check Balance"):
        ok, balance = bank.get_balance(int(account_no))
        if ok:
            st.markdown(f"""
            <div style="text-align: center; padding: 26px; border-radius: 16px; background: linear-gradient(135deg, rgba(124,58,237,0.18), rgba(59,130,246,0.18)); border: 1px solid rgba(255,255,255,0.12);">
                <div style="color: #b8b3d9; letter-spacing: 1px; font-size: 0.85rem; text-transform: uppercase;">Available Balance</div>
                <div style="font-family: Orbitron, sans-serif; font-size: 2.3rem; font-weight: 700; background: linear-gradient(90deg, #c4b5fd, #93c5fd); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">₹ {balance}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error("This account does not exist.")
    st.markdown('</div>', unsafe_allow_html=True)


elif page == "Account Details":
    st.markdown('<div style="background: rgba(255, 255, 255, 0.06); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 18px; padding: 28px 26px; margin-bottom: 20px; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">', unsafe_allow_html=True)
    st.subheader("Account Details")

    account_no = st.number_input("Account Number", min_value=1, step=1, format="%d")
    if st.button("Fetch Details"):
        ok, acc = bank.get_details(int(account_no))
        if ok:
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.08); color: #e5e3f5; font-size: 0.98rem;"><span style="color: #9d97c9;">Name</span><span style="font-weight: 600;">{acc['name']}</span></div>
            <div style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.08); color: #e5e3f5; font-size: 0.98rem;"><span style="color: #9d97c9;">Account Number</span><span style="font-weight: 600;">{acc['account_number']}</span></div>
            <div style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.08); color: #e5e3f5; font-size: 0.98rem;"><span style="color: #9d97c9;">Branch</span><span style="font-weight: 600;">{acc['branch']}</span></div>
            <div style="display: flex; justify-content: space-between; padding: 10px 0; color: #e5e3f5; font-size: 0.98rem;"><span style="color: #9d97c9;">Balance</span><span style="font-weight: 600;">₹ {acc['balance']}</span></div>
            """, unsafe_allow_html=True)
        else:
            st.error("This account does not exist.")
    st.markdown('</div>', unsafe_allow_html=True)


elif page == "All Accounts":
    st.markdown('<div style="background: rgba(255, 255, 255, 0.06); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 18px; padding: 28px 26px; margin-bottom: 20px; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">', unsafe_allow_html=True)
    st.subheader("All Registered Accounts")

    accounts = bank.all_accounts()
    if accounts:
        st.dataframe(
            accounts,
            use_container_width=True,
            column_config={
                "name": "Name",
                "account_number": "Account No.",
                "branch": "Branch",
                "balance": "Balance (₹)",
            },
            hide_index=True,
        )
    else:
        st.info("No accounts registered yet.")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
