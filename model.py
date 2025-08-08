import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def predict_next_month_expense(df):
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df.dropna(subset=['Date', 'Amount'], inplace=True)

    # Group by month
    df['Month'] = df['Date'].dt.to_period('M').dt.to_timestamp()
    monthly = df.groupby('Month')['Amount'].sum().reset_index()

    # Convert to numeric for regression
    monthly['Month_num'] = (monthly['Month'] - monthly['Month'].min()).dt.days
    X = monthly[['Month_num']]
    y = monthly['Amount']

    model = LinearRegression()
    model.fit(X, y)

    next_month_num = X['Month_num'].max() + 30  # Approx 1 month ahead
    predicted_amount = model.predict([[next_month_num]])[0]
    next_month_date = monthly['Month'].max() + pd.DateOffset(months=1)

    return next_month_date.strftime("%B %Y"), round(predicted_amount, 2)
