import requests
import json
import os
from datetime import datetime, timedelta

import gui
import notifications

import asciichartpy

with open("config.json", "r") as f:
    config = json.load(f)

API_KEY = config["api_key"]
STOCKS_FILE = "stock_list.json"

def load_stocks():
    if os.path.exists(STOCKS_FILE):
        with open(STOCKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_stocks(stocks):
    with open(STOCKS_FILE, 'w') as f:
        json.dump(stocks, f)

def add_stock(stock, stock_drop_percentage):
    stocks = load_stocks()
    if stock not in stocks:
        stocks.append(stock)
        stocks.append(stock_drop_percentage)
        save_stocks(stocks)
        print(f"Added stock: {stock}")
    else:
        print(f"Stock {stock} already exists.")

def edit_stock(stock, stock_drop_percentage):
    stocks = load_stocks()
    if stock in stocks:
        stocks[stocks.index(stock) + 1] = stock_drop_percentage
        save_stocks(stocks)
        print(f"Updated stock: {stock}")
    else:
        print(f"Stock {stock} does not exist.")

def remove_stock(stock, stock_drop_percentage):
    stocks = load_stocks()
    if stock in stocks:
        stocks.pop(stocks.index(stock) + 1)
        stocks.remove(stock)
        save_stocks(stocks)
        print(f"Removed stock: {stock}")
    else:
        print(f"Stock {stock} not found.")

def check_stock(stock, stock_drop_percentage, display_type):

    url = "https://www.alphavantage.co/query"
    params = {
        'function': 'TIME_SERIES_DAILY',
        'symbol': stock,
        'apikey': API_KEY,
        'outputsize': 'compact'
    }

    response = requests.get(url, params=params)
    data = response.json()

    time_series = data.get('Time Series (Daily)', {})

    today = datetime.now().date()
    prices = []

    for i in range(32):
        date_str = (today - timedelta(days=i)).strftime('%Y-%m-%d')
        if date_str in time_series:
            d = time_series[date_str]
            prices.append({
                "date": date_str,
                "open": float(d['1. open']),
                "high": float(d['2. high']),
                "low": float(d['3. low']),
                "close": float(d['4. close']),
                "volume": int(d['5. volume'])
            })

    if len(prices) < 2:
        print(f"Not enough data for {stock}")
        return

    prices.reverse() # to make prices from oldest to newest

    initial_price = prices[0]["close"]
    current_price = prices[-1]["close"]
    percentage_change = (current_price - initial_price) / initial_price * 100

    if percentage_change < -stock_drop_percentage:
        notifications.notify_user(stock, percentage_change)
        notifications.send_email(stock, percentage_change)

    if int(display_type) == 1:
        gui.draw_trading_stock_output(stock, percentage_change, prices)
    else:
        gui.draw_regular_stock_output(stock, percentage_change, prices)
