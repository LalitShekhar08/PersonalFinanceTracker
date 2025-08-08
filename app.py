import streamlit as st
import pandas as pd
from src.preprocess import load_and_clean_data
from src.eda import plot_monthly_expense, plot_category_expense, plot_daily_expense
from src.model import predict_next_month_expense

st.set_page_config(page_title="Personal Finance Tracker", layout="wide")

st.title("💰 Personal Finance Tracker")

uploaded_file = st.file_uploader("Upload your expenses CSV file", type=['csv'])

if uploaded_file:
    df = load_and_clean_data(uploaded_file)
    
    st.subheader("📅 Daily Expenses")
    st.pyplot(plot_daily_expense(df))
    
    st.subheader("📊 Category-wise Expense")
    st.pyplot(plot_category_expense(df))
    
    st.subheader("📈 Monthly Expense Trend")
    st.pyplot(plot_monthly_expense(df))

    st.subheader("📌 Predicted Next Month's Expense")
    next_month, predicted = predict_next_month_expense(df)
    st.success(f"Estimated expense for **{next_month}**: ₹{predicted}")
