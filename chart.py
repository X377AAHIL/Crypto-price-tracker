import matplotlib.pyplot as plt
import requests

def plot_price_chart(prices, coin_name):
    plt.plot(prices)
    plt.title(f"{coin_name} Price Trend")
    plt.xlabel("Time")
    plt.ylabel("Price USD")
    plt.show()

def get_historical_prices(coin_id):
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
    params = {"vs_currency": "usd", "days": 7}
    response = requests.get(url, params=params)
    data = response.json()
    prices = [p[1] for p in data["prices"]]
    times = list(range(len(prices)))
    return prices, times
