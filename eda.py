import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def plot_monthly_expense(df):
    df['Month'] = pd.to_datetime(df['Date']).dt.to_period('M')
    monthly = df.groupby('Month')['Amount'].sum().reset_index()
    monthly['Month'] = monthly['Month'].astype(str)

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.lineplot(data=monthly, x='Month', y='Amount', marker='o', ax=ax)
    ax.set_title("Monthly Expenses Trend")
    ax.set_ylabel("Total Amount Spent")
    ax.set_xlabel("Month")
    ax.tick_params(axis='x', rotation=45)
    plt.tight_layout()
    return fig

def plot_category_expense(df):
    cat = df.groupby('Category')['Amount'].sum().reset_index()
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=cat, x='Category', y='Amount', ax=ax)
    ax.set_title("Total Expenses by Category")
    ax.set_ylabel("Amount")
    ax.set_xlabel("Category")
    ax.tick_params(axis='x', rotation=45)
    plt.tight_layout()
    return fig

def plot_daily_expense(df):
    df['Date'] = pd.to_datetime(df['Date'])
    daily = df.groupby('Date')['Amount'].sum().reset_index()
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.lineplot(data=daily, x='Date', y='Amount', marker='o', ax=ax)
    ax.set_title("Daily Expense Trend")
    ax.set_ylabel("Amount")
    ax.set_xlabel("Date")
    plt.xticks(rotation=45)
    plt.tight_layout()
    return fig
