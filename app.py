from flask import Flask, render_template, request, jsonify
from tracker import get_crypto_prices
from chart import get_historical_prices
import json
import os

app = Flask(__name__)
PORTFOLIO_FILE = "portfolio.json"

COINS = [
    ("Bitcoin", "bitcoin"),
    ("Ethereum", "ethereum"),
    ("Solana", "solana"),
    ("Dogecoin", "dogecoin"),
    ("Cardano", "cardano"),
    ("Ripple", "ripple"),
    ("Litecoin", "litecoin"),
    ("Polkadot", "polkadot"),
    ("Bitcoin Cash", "bitcoin-cash"),
    ("Chainlink", "chainlink"),
]

def load_portfolio():
    if os.path.exists(PORTFOLIO_FILE):
        with open(PORTFOLIO_FILE, "r") as f:
            return json.load(f)
    return {}

def save_portfolio(portfolio):
    with open(PORTFOLIO_FILE, "w") as f:
        json.dump(portfolio, f, indent=2)

@app.route('/')
def index():
    return render_template('index.html', coins=COINS)

@app.route('/api/price/<coin_id>')
def get_price(coin_id):
    try:
        data = get_crypto_prices([coin_id])[0]
        prices, times = get_historical_prices(coin_id)
        return jsonify({
            "name": data["name"],
            "symbol": data["symbol"],
            "price": data["current_price"],
            "change_24h": data["price_change_percentage_24h"],
            "market_cap": data["market_cap"],
            "prices": prices,
            "times": times
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/portfolio', methods=['GET', 'POST'])
def portfolio():
    portfolio = load_portfolio()
    
    if request.method == 'POST':
        data = request.json
        coin_id = data.get('coin_id')
        amount = float(data.get('amount', 0))
        
        if coin_id not in portfolio:
            portfolio[coin_id] = 0
        portfolio[coin_id] += amount
        save_portfolio(portfolio)
        return jsonify({"success": True})
    
    # GET - return portfolio
    try:
        coin_ids = list(portfolio.keys())
        if not coin_ids:
            return jsonify({"portfolio": {}, "total_value": 0})
        
        data = get_crypto_prices(coin_ids)
        total_value = 0
        result = {}
        
        for coin in data:
            coin_id = coin["id"]
            amount = portfolio[coin_id]
            price = coin["current_price"]
            value = amount * price
            total_value += value
            result[coin_id] = {
                "name": coin["name"],
                "symbol": coin["symbol"],
                "amount": amount,
                "price": price,
                "value": value
            }
        
        return jsonify({"portfolio": result, "total_value": total_value})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False, port=8000, host='127.0.0.1')
