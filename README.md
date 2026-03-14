# Crypto Price Tracker 🚀

A modern web-based cryptocurrency price tracking application built with Python Flask and CoinGecko API.

## Features

✅ **Real-time Price Tracking**
- Live cryptocurrency prices from CoinGecko (10+ coins)
- 24-hour price change percentage
- Market cap information

✅ **Interactive Charts**
- 7-day price trend visualization
- Beautiful gradient charts with color-coded trends
- Responsive design

✅ **Portfolio Management**
- Add and track your cryptocurrency holdings
- Calculate total portfolio value in real-time
- Persistent portfolio storage (JSON)

✅ **Modern Web Interface**
- Beautiful gradient UI with smooth animations
- Responsive design (works on desktop and mobile)
- Real-time data updates

## Supported Cryptocurrencies

- Bitcoin (BTC)
- Ethereum (ETH)
- Solana (SOL)
- Dogecoin (DOGE)
- Cardano (ADA)
- Ripple (XRP)
- Litecoin (LTC)
- Polkadot (DOT)
- Bitcoin Cash (BCH)
- Chainlink (LINK)

## Installation

### Prerequisites
- Python 3.9+
- pip

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/crypto-price-tracker.git
cd crypto-price-tracker
```

2. Create a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run the Web Application

```bash
python app.py
```

Then open your browser and navigate to: **http://127.0.0.1:8000**

### Run the Command-Line Tracker

```bash
python main.py
```

## Project Structure

```
crypto-tracker/
├── app.py                 # Flask web application
├── tracker.py             # API calls to CoinGecko
├── chart.py               # Chart data generation
├── main.py                # CLI version
├── gui.py                 # Tkinter GUI (legacy)
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # HTML template
├── static/
│   ├── style.css         # Styling
│   └── script.js         # Frontend logic
└── portfolio.json        # User portfolio data (auto-generated)
```

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Charts**: Chart.js
- **API**: CoinGecko (free, no API key required)
- **Data Processing**: Pandas, Requests

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main page |
| `/api/price/<coin_id>` | GET | Get coin price and chart data |
| `/api/portfolio` | GET | Get user portfolio |
| `/api/portfolio` | POST | Add coin to portfolio |

## Features Coming Soon

- 📊 Advanced price alerts
- 💱 Currency conversion
- 📈 Technical analysis indicators
- 🔔 Push notifications
- 📱 Mobile app

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Built with ❤️ using Python and Flask
