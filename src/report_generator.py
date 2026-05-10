import os

os.makedirs("reports", exist_ok=True)


def generate_report(ticker, highest, lowest, volatility, avg_return):

    report = f"""
STOCK MARKET ANALYSIS REPORT
============================

Ticker: {ticker}

Highest Price: {highest}

Lowest Price: {lowest}

Volatility: {volatility}

Average Daily Return: {avg_return}

"""

    with open("reports/final_report.txt", "w") as file:

        file.write(report)

    print("Report generated successfully.")