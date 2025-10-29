# summary_app/app_summary.py
import streamlit as st
import json
from pathlib import Path
from datetime import datetime
import pandas as pd

DATA_PATH = "/data/expenses.json"
st.set_page_config(page_title="Expense Summary", page_icon="📊")

st.title("Expense Summary")

def read_data():
    p = Path(DATA_PATH)
    if not p.exists():
        return []
    try:
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

data = read_data()
if not data:
    st.info("No expenses recorded yet. Go to /add to add expenses.")
else:
    df = pd.DataFrame(data)
    df['amount'] = df['amount'].astype(float)
    df['date'] = pd.to_datetime(df['date'])
    st.subheader("Recent expenses")
    st.dataframe(df.sort_values("date", ascending=False).reset_index(drop=True))

    st.subheader("Totals by category")
    cat_totals = df.groupby("category")['amount'].sum().reset_index()
    st.bar_chart(cat_totals.set_index("category"))

    st.subheader("Monthly spend (last 6 months)")
    df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()
    monthly = df.groupby("month")['amount'].sum().reset_index().sort_values("month")
    last = monthly.tail(6).set_index("month")
    st.line_chart(last)
