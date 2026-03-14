import tkinter as tk
from tkinter import ttk, messagebox
from tracker import get_crypto_prices
from chart import get_historical_prices
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import json
import os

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

PORTFOLIO_FILE = "portfolio.json"

class CryptoTrackerGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Crypto Price Tracker")
        self.geometry("900x700")
        self.selected_coin = tk.StringVar(value=COINS[0][1])
        self.portfolio = self.load_portfolio()
        self.alerts = {}
        self.create_widgets()
        self.update_info()
        self.monitor_alerts()

    def create_widgets(self):
        # Top frame for coin selection
        top_frame = ttk.Frame(self)
        top_frame.pack(pady=10, fill=tk.X)
        
        ttk.Label(top_frame, text="Select Coin:").pack(side=tk.LEFT, padx=5)
        coin_names = [name for name, _ in COINS]
        self.coin_dropdown = ttk.Combobox(top_frame, values=coin_names, state="readonly", width=20)
        self.coin_dropdown.current(0)
        self.coin_dropdown.pack(side=tk.LEFT, padx=5)
        self.coin_dropdown.bind("<<ComboboxSelected>>", self.on_coin_change)

        # Info label
        self.info_label = ttk.Label(self, text="", font=("Arial", 14, "bold"))
        self.info_label.pack(pady=10)

        # Chart area
        self.figure = plt.Figure(figsize=(8, 3), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Button frame
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=10, fill=tk.X)
        
        ttk.Button(button_frame, text="Set Price Alert", command=self.open_alert_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Add to Portfolio", command=self.open_portfolio_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="View Portfolio", command=self.show_portfolio).pack(side=tk.LEFT, padx=5)

    def on_coin_change(self, event):
        idx = self.coin_dropdown.current()
        self.selected_coin.set(COINS[idx][1])
        self.update_info()

    def update_info(self):
        coin_id = self.selected_coin.get()
        try:
            data = get_crypto_prices([coin_id])[0]
            price = data["current_price"]
            change = data["price_change_percentage_24h"]
            color = "green" if change >= 0 else "red"
            self.info_label.config(text=f"{data['name']} (${data['symbol'].upper()}): ${price:,.2f} | 24h: {change:+.2f}%")
            
            # Plot chart
            prices, times = get_historical_prices(coin_id)
            self.ax.clear()
            self.ax.plot(times, prices, linewidth=2, color=color)
            self.ax.set_title(f"{data['name']} Price (Last 7 Days)")
            self.ax.set_xlabel("Time")
            self.ax.set_ylabel("Price (USD)")
            self.ax.grid(True, alpha=0.3)
            self.figure.tight_layout()
            self.canvas.draw()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch data: {e}")

    def load_portfolio(self):
        if os.path.exists(PORTFOLIO_FILE):
            with open(PORTFOLIO_FILE, "r") as f:
                return json.load(f)
        return {}

    def save_portfolio(self):
        with open(PORTFOLIO_FILE, "w") as f:
            json.dump(self.portfolio, f, indent=2)

    def open_alert_window(self):
        alert_window = tk.Toplevel(self)
        alert_window.title("Set Price Alert")
        alert_window.geometry("300x200")
        
        ttk.Label(alert_window, text="Alert Price (USD):").pack(pady=10)
        price_entry = ttk.Entry(alert_window)
        price_entry.pack(pady=5)
        
        ttk.Label(alert_window, text="Alert Type:").pack(pady=10)
        alert_type = ttk.Combobox(alert_window, values=["Price Above", "Price Below"], state="readonly")
        alert_type.current(0)
        alert_type.pack(pady=5)
        
        def set_alert():
            try:
                price = float(price_entry.get())
                coin_id = self.selected_coin.get()
                self.alerts[coin_id] = {"price": price, "type": alert_type.get()}
                messagebox.showinfo("Success", f"Alert set for {coin_id} at ${price}")
                alert_window.destroy()
            except ValueError:
                messagebox.showerror("Error", "Invalid price")
        
        ttk.Button(alert_window, text="Set Alert", command=set_alert).pack(pady=10)

    def open_portfolio_window(self):
        portfolio_window = tk.Toplevel(self)
        portfolio_window.title("Add to Portfolio")
        portfolio_window.geometry("300x200")
        
        ttk.Label(portfolio_window, text="Amount:").pack(pady=10)
        amount_entry = ttk.Entry(portfolio_window)
        amount_entry.pack(pady=5)
        
        def add_to_portfolio():
            try:
                amount = float(amount_entry.get())
                coin_id = self.selected_coin.get()
                if coin_id not in self.portfolio:
                    self.portfolio[coin_id] = 0
                self.portfolio[coin_id] += amount
                self.save_portfolio()
                messagebox.showinfo("Success", f"Added {amount} {coin_id} to portfolio")
                portfolio_window.destroy()
            except ValueError:
                messagebox.showerror("Error", "Invalid amount")
        
        ttk.Button(portfolio_window, text="Add", command=add_to_portfolio).pack(pady=10)

    def show_portfolio(self):
        if not self.portfolio:
            messagebox.showinfo("Portfolio", "Your portfolio is empty")
            return
        
        portfolio_window = tk.Toplevel(self)
        portfolio_window.title("Portfolio")
        portfolio_window.geometry("400x300")
        
        try:
            coin_ids = list(self.portfolio.keys())
            data = get_crypto_prices(coin_ids)
            
            text = "Your Portfolio:\n\n"
            total_value = 0
            for coin in data:
                coin_id = coin["id"]
                amount = self.portfolio[coin_id]
                price = coin["current_price"]
                value = amount * price
                total_value += value
                text += f"{coin['name']}: {amount} coins = ${value:,.2f}\n"
            
            text += f"\nTotal Portfolio Value: ${total_value:,.2f}"
            
            label = ttk.Label(portfolio_window, text=text, justify=tk.LEFT)
            label.pack(padx=10, pady=10)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to calculate portfolio: {e}")

    def monitor_alerts(self):
        try:
            for coin_id, alert in self.alerts.items():
                data = get_crypto_prices([coin_id])[0]
                price = data["current_price"]
                alert_price = alert["price"]
                
                if alert["type"] == "Price Above" and price > alert_price:
                    messagebox.showwarning("Price Alert", f"{coin_id} price (${price}) is above ${alert_price}!")
                    del self.alerts[coin_id]
                elif alert["type"] == "Price Below" and price < alert_price:
                    messagebox.showwarning("Price Alert", f"{coin_id} price (${price}) is below ${alert_price}!")
                    del self.alerts[coin_id]
        except:
            pass
        
        self.after(30000, self.monitor_alerts)  # Check alerts every 30 seconds

if __name__ == "__main__":
    app = CryptoTrackerGUI()
    app.mainloop()
