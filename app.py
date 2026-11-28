
import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os
from datetime import date

FILE_NAME = "expenses.json"

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# ---------- Styling ----------
st.markdown("""
<style>
.stApp {
    background-color: #F4F6FB;
}
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E5E7EB;
}
h1, h2, h3 {
    color: #252B45;
}
</style>
""", unsafe_allow_html=True)


# ---------- Data Functions ----------
def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_expenses(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


if "expenses" not in st.session_state:
    st.session_state.expenses = load_expenses()

expenses = st.session_state.expenses

# ---------- Sidebar ----------
st.sidebar.title("💰 Expense Tracker")
st.sidebar.write("Manage your money smartly")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Add Expense", "Transactions"]
)

# ---------- Dashboard ----------
if page == "Dashboard":

    st.title("📊 Expense Dashboard")
    st.caption("Welcome! Here's your financial overview.")

    if expenses:
        df = pd.DataFrame(expenses)
        df["date"] = pd.to_datetime(df["date"])
        df["amount"] = pd.to_numeric(df["amount"])

        total = df["amount"].sum()
        count = len(df)
        average = df["amount"].mean()

        current_month = pd.Timestamp.today().to_period("M")
        monthly_df = df[df["date"].dt.to_period("M") == current_month]
        monthly_total = monthly_df["amount"].sum()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Expenses", f"₹{total:,.2f}")
        col2.metric("This Month", f"₹{monthly_total:,.2f}")
        col3.metric("Transactions", count)
        col4.metric("Average Expense", f"₹{average:,.2f}")

        st.divider()

        left, right = st.columns(2)

        with left:
            st.subheader("Expenses by Category")
            category_data = df.groupby(
                "category"
            )["amount"].sum().reset_index()

            fig = px.pie(
                category_data,
                names="category",
                values="amount",
                hole=0.55,
                title="Category Breakdown"
            )
            st.plotly_chart(fig, use_container_width=True)

        with right:
            st.subheader("Monthly Spending")

            monthly_data = df.copy()
            monthly_data["month"] = (
                monthly_data["date"].dt.to_period("M").astype(str)
            )

            monthly_data = monthly_data.groupby(
                "month"
            )["amount"].sum().reset_index()

            fig2 = px.bar(
                monthly_data,
                x="month",
                y="amount",
                title="Monthly Expenses",
                labels={"month": "Month", "amount": "Amount (₹)"}
            )
            st.plotly_chart(fig2, use_container_width=True)

        st.subheader("Recent Transactions")
        recent = df.sort_values("date", ascending=False).head(5)
        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No expenses yet. Add your first expense!")

# ---------- Add Expense ----------
elif page == "Add Expense":

    st.title("➕ Add New Expense")
    st.write("Enter your transaction details below.")

    with st.form("expense_form"):

        name = st.text_input("Expense Name")

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.01,
            step=10.0
        )

        category = st.selectbox(
            "Category",
            [
                "Education",
                "Food",
                "Travel",
                "Shopping",
                "Health",
                "Entertainment",
                "Other"
            ]
        )

        expense_date = st.date_input(
            "Expense Date",
            value=date.today()
        )

        submitted = st.form_submit_button(
            "Save Expense",
            use_container_width=True
        )

        if submitted:
            if not name.strip():
                st.error("Please enter an expense name.")
            else:
                new_expense = {
                    "name": name.strip(),
                    "amount": amount,
                    "category": category,
                    "date": str(expense_date)
                }

                expenses.append(new_expense)
                save_expenses(expenses)

                st.success("Expense added successfully!")
                st.rerun()

# ---------- Transactions ----------
elif page == "Transactions":

    st.title("📋 All Transactions")

    if expenses:

        df = pd.DataFrame(expenses)

        search = st.text_input("Search expense")

        categories = ["All"] + sorted(
            df["category"].dropna().unique().tolist()
        )

        selected_category = st.selectbox(
            "Filter by Category",
            categories
        )

        filtered = df.copy()

        if search:
            filtered = filtered[
                filtered["name"].str.contains(
                    search, case=False, na=False
                )
            ]

        if selected_category != "All":
            filtered = filtered[
                filtered["category"] == selected_category
            ]

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Delete a Transaction")

        selected_index = st.selectbox(
            "Choose transaction",
            range(len(expenses)),
            format_func=lambda i: (
                f"{i+1}. {expenses[i]['name']} - "
                f"₹{expenses[i]['amount']}"
            )
        )

        if st.button("🗑️ Delete Selected Expense"):
            expenses.pop(selected_index)
            save_expenses(expenses)
            st.success("Transaction deleted!")
            st.rerun()

    else:
        st.info("No transactions available yet.")

# ---------- Footer ----------
st.sidebar.divider()
st.sidebar.caption("Personal Expense Tracker | Python Project")
st.sidebar.caption("Built with Python & Streamlit")
