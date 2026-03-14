import requests

def get_crypto_prices(coins):
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": ",".join(coins)
    }
    response = requests.get(url, params=params)
    return response.json()
