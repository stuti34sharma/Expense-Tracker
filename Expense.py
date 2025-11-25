import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Initialize session state
if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])

# Function to add a new expense
def new_expense(date, category, amount, description):
    new_expense = pd.DataFrame({
    "Date": [date],
    "Category": [category],
    "Amount": [amount],
    "Description": [description]
}, columns=st.session_state.expenses.columns)

    st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)

# Optional: save and load functions
def save_expenses():
    st.session_state.expenses.to_csv("expenses.csv", index=False)
    st.success("Expenses saved successfully!")

def load_expenses():
    try:
        st.session_state.expenses = pd.read_csv("expenses.csv")
        st.success("Expenses loaded successfully!")
    except FileNotFoundError:
        st.error("No saved expenses found!")

def visualize_expenses():
    if st.session_state.expenses.empty:
        st.warning("No data to put into graphs.")
        return
    fig, ax = plt.subplots()
    sns.barplot(data=st.session_state.expenses, x="Category", y="Amount", estimator=sum, ax=ax)
    st.pyplot(fig)

def load_expenses():
    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])
    if uploaded_file is not None:
        st.session_state.expenses = pd.read_csv(uploaded_file)
        st.success("Expenses loaded successfully!")
def save_expenses():
    st.session_state.expenses.to_csv("expenses.csv", index=False)
    st.success("Expenses saved successfully!")

def visualize_expenses():
    if not st.session_state.expenses.empty:
        fig, ax = plt.subplots()
        sns.barplot(data=st.session_state.expenses, x="Category", y="Amount", estimator=sum, ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)
    else:
        st.warning("No expenses to demonstrate.")
# Streamlit UI
st.title("Stu Expense Tracker")

with st.sidebar:
    st.header("Add New Expense")
    date = st.date_input("Date")
    category = st.selectbox("Category", ["Food", "Transport", "Utilities", "Entertainment", "Other"])
    amount = st.number_input("Amount", min_value=0.0, format="%.2f")
    description = st.text_input("Description")

    if st.button("Add Expense"):
        new_expense(date, category, amount, description)
        st.success("Expense added!")

    st.header("File Operations")
    if st.button("Save Expenses"):
        save_expenses()
    if st.button("Load Expenses"):
        load_expenses()

st.header("Expense Records")
st.write(st.session_state.expenses)

st.header("Expense Summary")
if st.button("Show Expenses using a Graph"):
    visualize_expenses()


