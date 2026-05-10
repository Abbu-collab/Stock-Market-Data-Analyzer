import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Stock Market Data Analyzer",
    layout="wide"
)

st.title("📈 Stock Market Data Analyzer")

st.sidebar.header("User Input")

ticker = st.sidebar.text_input(
    "Enter Stock Ticker",
    "AAPL"
)

start_date = st.sidebar.date_input(
    "Start Date"
)

end_date = st.sidebar.date_input(
    "End Date"
)

# Fetch Data
data = yf.download(
    ticker,
    start=start_date,
    end=end_date
)

if not data.empty:

    data.reset_index(inplace=True)

    # Daily Returns
    data['Daily Return'] = data['Close'].pct_change()

    # Moving Averages
    data['MA20'] = data['Close'].rolling(20).mean()

    data['MA50'] = data['Close'].rolling(50).mean()

    # Metrics
    highest = data['High'].max()

    lowest = data['Low'].min()

    volatility = data['Daily Return'].std()

    avg_return = data['Daily Return'].mean()

    # Dashboard Metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Highest Price", round(highest, 2))

    col2.metric("Lowest Price", round(lowest, 2))

    col3.metric("Volatility", round(volatility, 4))

    col4.metric("Average Return", round(avg_return, 4))

    # Dataset Preview
    st.subheader("📊 Dataset Preview")

    st.dataframe(data)

    # Closing Price Chart
    st.subheader("📈 Closing Price Trend")

    fig1, ax1 = plt.subplots(figsize=(12, 5))

    ax1.plot(data['Date'], data['Close'])

    ax1.set_title("Closing Price")

    st.pyplot(fig1)

    # Moving Average Chart
    st.subheader("📉 Moving Averages")

    fig2, ax2 = plt.subplots(figsize=(12, 5))

    ax2.plot(data['Date'], data['Close'], label='Close')

    ax2.plot(data['Date'], data['MA20'], label='MA20')

    ax2.plot(data['Date'], data['MA50'], label='MA50')

    ax2.legend()

    st.pyplot(fig2)

    # Return Distribution
    st.subheader("📌 Daily Return Distribution")

    fig3, ax3 = plt.subplots(figsize=(10, 5))

    ax3.hist(data['Daily Return'].dropna(), bins=50)

    st.pyplot(fig3)

else:
    st.error("No stock data found.")