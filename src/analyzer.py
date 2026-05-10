import pandas as pd
import numpy as np


def clean_data(data):
    """
    Remove missing values
    """

    data.dropna(inplace=True)

    return data


def calculate_daily_returns(data):
    """
    Calculate daily percentage returns
    """

    data['Daily Return'] = data['Close'].pct_change()

    return data


def calculate_moving_averages(data):
    """
    Calculate moving averages
    """

    data['MA20'] = data['Close'].rolling(window=20).mean()

    data['MA50'] = data['Close'].rolling(window=50).mean()

    return data


def calculate_volatility(data):
    """
    Calculate stock volatility
    """

    volatility = data['Daily Return'].std()

    return volatility


def highest_lowest_price(data):
    """
    Find highest and lowest price
    """

    highest = data['High'].max()

    lowest = data['Low'].min()

    return highest, lowest