import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import requests
from bs4 import BeautifulSoup

#  Tesla Stock Data

tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="1mo")
tesla_data.reset_index(inplace=True)
print("\nTesla Stock Data (First 5 rows)")
print(tesla_data.head())


#  Tesla Revenue Data

tesla_financials = tesla.quarterly_financials

tesla_financials = tesla_financials.T

tesla_revenue = tesla_financials[['Total Revenue']].reset_index()
tesla_revenue.columns = ['Date', 'Revenue']
print("\nTesla Revenue Data (last 5 rows)")
print(tesla_revenue.tail())


#  GameStop Stock Data

gme = yf.Ticker("GME")
gme_data = gme.history(period="1mo")
gme_data.reset_index(inplace=True)
print("\nGameStop Stock Data (First 5 rows)")
print(gme_data.head())


#  GameStop Revenue Data

gme_financials = gme.quarterly_financials

gme_financials = gme_financials.T

gme_revenue = gme_financials[['Total Revenue']].reset_index()
gme_revenue.columns = ['Date', 'Revenue']
print("\nGameStop Revenue Data(last 5 rows)")
print(gme_revenue.tail())

#  Graphing Function

def make_graph(df, stock_name, color='blue'):
    plt.figure(figsize=(12,6))
    plt.plot(df['Date'], df['Close'], color=color, marker='o', linestyle='-', label='Closing Price')
    plt.title(f"{stock_name} Stock Price Over Time", fontsize=16)
    plt.xlabel("Date", fontsize=12)
    plt.ylabel("Closing Price (USD)", fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

#Tesla Stock Graph
make_graph(tesla_data, "Tesla (TSLA)", color='red')

#GameStop Stock Graph
make_graph(gme_data, "GameStop (GME)", color='green')
