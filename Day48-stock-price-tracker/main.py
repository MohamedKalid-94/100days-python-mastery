# Day 48 - Stock Price Tracker
# Concept: Data Scraping
# Goal: Practice extracting stock price data from a real source and
#       working with it - covering both a scraping approach (Day21-style)
#       and the more reliable, realistic approach professionals actually use

# Requires: pip install requests beautifulsoup4 yfinance pandas matplotlib

import requests
from bs4 import BeautifulSoup

# ============================================================
# Part 1: Scraping a stock quote page directly (the "Day21 way")
# ============================================================
# This demonstrates the actual scraping technique, but is fragile in
# practice - finance websites change their HTML structure often, and
# many actively block scrapers. This is why Part 2 exists.

def scrape_stock_price(symbol):
    url = f"https://finance.yahoo.com/quote/{symbol}"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        return f"Could not fetch page: {error}"

    soup = BeautifulSoup(response.text, "html.parser")

    # NOTE: real sites change their HTML/class names frequently, so a
    # selector that works today may break tomorrow - this is the core
    # weakness of scraping compared to using a proper data API/library.
    price_tag = soup.find("fin-streamer", {"data-field": "regularMarketPrice"})

    if price_tag is None:
        return "Could not find price - page structure may have changed, or the request was blocked."

    return price_tag.text


print("--- Part 1: Direct scraping attempt ---")
result = scrape_stock_price("AAPL")
print(f"Scraped price for AAPL: {result}")
print("\n(If this failed or returned nothing useful, that's expected and")
print("exactly why Part 2 below uses a proper library instead.)")


# ============================================================
# Part 2: The realistic, reliable approach - yfinance
# ============================================================
# yfinance is a Python library that fetches real stock data through
# Yahoo Finance's actual data endpoints (technically closer to an API,
# like Day19/Day40) rather than parsing HTML. This is what you'd
# actually use for any real project - far more reliable than scraping.

import yfinance as yf
import pandas as pd

print("\n--- Part 2: Using yfinance (the reliable approach) ---")

ticker = yf.Ticker("AAPL")

# --- Getting basic company info ---
info = ticker.info
print(f"\nCompany: {info.get('longName', 'N/A')}")
print(f"Current price: {info.get('currentPrice', 'N/A')}")
print(f"Market cap: {info.get('marketCap', 'N/A')}")

# --- Getting historical price data as a pandas DataFrame ---
history = ticker.history(period="1mo")   # last 1 month of daily data
print("\n--- Last 5 days of historical data ---")
print(history.tail())

print("\nColumns available:", history.columns.tolist())

# --- Basic analysis using pandas (Day44-style) ---
print(f"\nHighest closing price this month: {history['Close'].max():.2f}")
print(f"Lowest closing price this month: {history['Close'].min():.2f}")
print(f"Average closing price this month: {history['Close'].mean():.2f}")

# --- Plotting the closing price trend (Day45/47-style) ---
import matplotlib.pyplot as plt

history["Close"].plot(title="AAPL Closing Price - Last Month", figsize=(10, 5))
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.grid(True)
plt.tight_layout()
plt.savefig("aapl_price_trend.png")
plt.show()
plt.close()

# --- Saving the data to CSV for later use ---
history.to_csv("aapl_history.csv")
print("\nHistorical data saved to aapl_history.csv")
print("Chart saved to aapl_price_trend.png")


# ============================================================
# A reusable function to track any stock symbol
# ============================================================
def track_stock(symbol, period="1mo"):
    stock = yf.Ticker(symbol)
    hist = stock.history(period=period)

    if hist.empty:
        return f"No data found for symbol '{symbol}'. Check that it's a valid ticker."

    return {
        "symbol": symbol,
        "current_price": stock.info.get("currentPrice", "N/A"),
        "period_high": hist["Close"].max(),
        "period_low": hist["Close"].min(),
        "period_average": hist["Close"].mean(),
    }


# ============================================================
# Interactive part: track a stock of your choice
# ============================================================
print("\n--- Track a Stock ---")
symbol = input("Enter a stock ticker symbol (e.g. AAPL, MSFT, TSLA): ").upper()
result = track_stock(symbol)

if isinstance(result, dict):
    print(f"\n{result['symbol']} Summary:")
    print(f"Current price: {result['current_price']}")
    print(f"Period high: {result['period_high']:.2f}")
    print(f"Period low: {result['period_low']:.2f}")
    print(f"Period average: {result['period_average']:.2f}")
else:
    print(result)