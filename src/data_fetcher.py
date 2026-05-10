import yfinance as yf
import pandas as pd

def fetch_stock_data(ticker, start_date, end_date):
    """
    Fetch stock data using Yahoo Finance
    """

    data = yf.download(ticker, start=start_date, end=end_date)

    if data.empty:
        print("No data found.")
        return None

    data.reset_index(inplace=True)

    return data


def load_csv_data(file_path):
    """
    Load stock data from CSV
    """

    data = pd.read_csv(file_path)

    return data