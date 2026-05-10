from src.data_fetcher import fetch_stock_data
from src.analyzer import (
    clean_data,
    calculate_daily_returns,
    calculate_moving_averages,
    calculate_volatility,
    highest_lowest_price
)

from src.visualizer import (
    plot_closing_price,
    plot_moving_averages,
    plot_return_distribution
)

from src.report_generator import generate_report

import os

os.makedirs("outputs", exist_ok=True)

# User Input
ticker = input("Enter Stock Ticker: ")

start_date = input("Enter Start Date (YYYY-MM-DD): ")

end_date = input("Enter End Date (YYYY-MM-DD): ")

# Fetch Data
print("\nFetching stock data...")

data = fetch_stock_data(ticker, start_date, end_date)

if data is not None:

    # Save Raw Data
    data.to_csv("outputs/raw_stock_data.csv", index=False)

    # Data Cleaning
    data = clean_data(data)

    # Analysis
    data = calculate_daily_returns(data)

    data = calculate_moving_averages(data)

    volatility = calculate_volatility(data)

    highest, lowest = highest_lowest_price(data)

    avg_return = data['Daily Return'].mean()

    # Visualization
    plot_closing_price(data, ticker)

    plot_moving_averages(data, ticker)

    plot_return_distribution(data)

    # Generate Report
    generate_report(
        ticker,
        highest,
        lowest,
        volatility,
        avg_return
    )

    print("\n===== STOCK ANALYSIS SUMMARY =====")

    print(f"Highest Price: {highest}")

    print(f"Lowest Price: {lowest}")

    print(f"Volatility: {volatility}")

    print(f"Average Return: {avg_return}")

    print("\nCharts saved in images/")

    print("Report saved in reports/")