import requests
import time
BASE = "https://data-api.binance.vision"
SIGNATURE = "LIVE v1.0 - 06-Dec-2026 - LIVE RATE - HAR 3 SEC"

def get_live_prices(coins):
    # Ek hi Call me Sab Coins ka Live Rate - Isliye Tez hai
    try:
        url = f"{BASE}/api/v3/ticker/price"
        data = requests.get(url, timeout=5).json()
        price_map = {d["symbol"]: float(d["price"]) for d in data}
        result = {}
        for c in coins:
            if c in price_map:
                result[c] = price_map[c]
        return result
    except:
        return {}

def get_live_one(coin="BTCUSDT"):
    try:
        d = requests.get(f"{BASE}/api/v3/ticker/price?symbol={coin}", timeout=5).json()
        return float(d["price"])
    except:
        return 0
