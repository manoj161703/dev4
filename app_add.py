# add_app/app_add.py
import streamlit as st
from datetime import date
import json
import os
from pathlib import Path
from filelock import FileLock

DATA_PATH = "/data/expenses.json"
LOCK_PATH = "/data/expenses.lock"

st.set_page_config(page_title="Add Expense", page_icon="💸")

st.title("Add Expense")

with st.form("expense_form", clear_on_submit=True):
    item = st.text_input("Item / Note", placeholder="Lunch, Taxi, Coffee...")
    amount = st.number_input("Amount (USD)", min_value=0.0, format="%.2f")
    category = st.selectbox("Category", ["Food", "Transport", "Bills", "Shopping", "Other"])
    expense_date = st.date_input("Date", value=date.today())
    submitted = st.form_submit_button("Add expense")

def ensure_data_file():
    path = Path(DATA_PATH)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("[]")

def append_expense(record):
    lock = FileLock(LOCK_PATH)
    with lock:
        with open(DATA_PATH, "r+", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
            data.append(record)
            f.seek(0)
            json.dump(data, f, indent=2)
            f.truncate()

ensure_data_file()

if submitted:
    record = {
        "item": item,
        "amount": float(amount),
        "category": category,
        "date": expense_date.isoformat()
    }
    append_expense(record)
    st.success(f"Added {item} — ${amount:.2f}")
    st.experimental_rerun()

st.markdown("---")
st.write("Quick preview of latest 5 entries")
try:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    for e in data[-5:][::-1]:
        st.write(f"{e['date']} — {e['category']} — {e['item']} — ${e['amount']:.2f}")
except Exception:
    st.info("No expenses yet.")
