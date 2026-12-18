import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date
from database import init_db, add_expense, get_expenses, delete_expense, get_summary

st.set_page_config(page_title="FinPulse | Expense Tracker", page_icon="💸", layout="wide")
init_db()

st.markdown("""
<style>
.main {background: #f7f9fc;}
[data-testid="stMetric"] {background: white; padding: 16px; border-radius: 12px; border: 1px solid #e8edf5;}
div.stButton > button {border-radius: 8px;}
</style>
""", unsafe_allow_html=True)

st.title("💸 FinPulse")
st.caption("Personal Expense Tracker · Track spending, understand habits, stay in control.")

with st.sidebar:
    st.header("Add an expense")
    with st.form("expense_form", clear_on_submit=True):
        amount = st.number_input("Amount (₹)", min_value=0.01, step=10.0, format="%.2f")
        category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Education", "Health", "Entertainment", "Other"])
        spent_on = st.date_input("Date", value=date.today())
        note = st.text_input("Description", placeholder="e.g. Lunch, bus pass")
        submitted = st.form_submit_button("Add expense", use_container_width=True)
        if submitted:
            if amount <= 0:
                st.error("Enter an amount greater than zero.")
            else:
                add_expense(float(amount), category, spent_on.isoformat(), note.strip())
                st.success("Expense saved.")
                st.rerun()

expenses = get_expenses()
df = pd.DataFrame(expenses, columns=["id", "amount", "category", "spent_on", "note"])
if not df.empty:
    df["spent_on"] = pd.to_datetime(df["spent_on"])
    df["amount"] = pd.to_numeric(df["amount"])

total, count, average = get_summary()
c1, c2, c3 = st.columns(3)
c1.metric("Total expenses", f"₹{total:,.2f}")
c2.metric("Transactions", count)
c3.metric("Average expense", f"₹{average:,.2f}")

st.divider()
left, right = st.columns([1.25, 1])
with left:
    st.subheader("Recent transactions")
    if df.empty:
        st.info("No expenses yet. Add your first expense from the sidebar.")
    else:
        categories = ["All"] + sorted(df["category"].unique().tolist())
        selected = st.selectbox("Filter by category", categories)
        view = df if selected == "All" else df[df["category"] == selected]
        display = view.sort_values("spent_on", ascending=False).copy()
        display["Date"] = display["spent_on"].dt.strftime("%d %b %Y")
        display = display.rename(columns={"amount":"Amount (₹)", "category":"Category", "note":"Description"})
        st.dataframe(display[["Date","Category","Description","Amount (₹)"]], use_container_width=True, hide_index=True)
        csv = view.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download CSV", csv, "finpulse_expenses.csv", "text/csv")
        delete_id = st.selectbox("Select transaction ID to delete", [None] + view["id"].tolist())
        if st.button("Delete selected expense", disabled=delete_id is None):
            delete_expense(int(delete_id))
            st.rerun()

with right:
    st.subheader("Spending by category")
    if df.empty:
        st.info("Your category chart will appear after you add expenses.")
    else:
        chart = df.groupby("category", as_index=False)["amount"].sum()
        fig = px.pie(chart, names="category", values="amount", hole=0.55)
        fig.update_layout(margin=dict(t=10,b=10,l=10,r=10), legend_title_text="Category")
        st.plotly_chart(fig, use_container_width=True)
        st.subheader("Monthly spending")
        monthly = df.assign(month=df["spent_on"].dt.to_period("M").astype(str)).groupby("month", as_index=False)["amount"].sum()
        bar = px.bar(monthly, x="month", y="amount", labels={"month":"Month","amount":"Amount (₹)"})
        st.plotly_chart(bar, use_container_width=True)

st.caption("FinPulse stores data locally in SQLite. This student project is for educational demonstration.")
