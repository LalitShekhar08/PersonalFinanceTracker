import pandas as pd

def load_and_clean_data(file):
    df = pd.read_csv(file)

    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')

    df.dropna(subset=['Date', 'Amount'], inplace=True)
    return df
