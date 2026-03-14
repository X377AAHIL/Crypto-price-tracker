# Entry point for the Crypto Price Tracker
from tracker import get_crypto_prices
from chart import plot_price_chart

if __name__ == "__main__":
    coins = ["bitcoin", "ethereum"]
    data = get_crypto_prices(coins)
    for coin in data:
        print(f"{coin['name']} (${coin['symbol'].upper()}): ${coin['current_price']} | 24h: {coin['price_change_percentage_24h']}%")
    # Example: plot Bitcoin price trend (dummy data for now)
    # plot_price_chart([65000, 65200, 64800, 66000], "Bitcoin")
