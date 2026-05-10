import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("images", exist_ok=True)


def plot_closing_price(data, ticker):

    plt.figure(figsize=(12, 6))

    plt.plot(data['Date'], data['Close'], label='Closing Price')

    plt.title(f'{ticker} Closing Price')

    plt.xlabel('Date')

    plt.ylabel('Price')

    plt.legend()

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("images/closing_price.png")

    plt.close()


def plot_moving_averages(data, ticker):

    plt.figure(figsize=(12, 6))

    plt.plot(data['Date'], data['Close'], label='Closing Price')

    plt.plot(data['Date'], data['MA20'], label='20-Day MA')

    plt.plot(data['Date'], data['MA50'], label='50-Day MA')

    plt.title(f'{ticker} Moving Averages')

    plt.xlabel('Date')

    plt.ylabel('Price')

    plt.legend()

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("images/moving_average.png")

    plt.close()


def plot_return_distribution(data):

    plt.figure(figsize=(10, 5))

    sns.histplot(data['Daily Return'].dropna(), bins=50, kde=True)

    plt.title("Daily Return Distribution")

    plt.tight_layout()

    plt.savefig("images/daily_returns.png")

    plt.close()