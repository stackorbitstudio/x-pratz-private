# MARKET - Live Price
import requests

BASE = "https://data-api.binance.vision"

def get_live_rate(coin="BTCUSDT"):
    try:
        url = f"{BASE}/api/v3/ticker/price?symbol={coin}"
        data = requests.get(url, timeout=10).json()
        if "price" not in data:
            print(f"{coin} ka Price nahi mila: {data}")
            return None
        return float(data["price"])
    except Exception as e:
        print(f"{coin} me error: {e}")
        return None

def get_klines(coin="BTCUSDT", limit=100):
    try:
        url = f"{BASE}/api/v3/klines?symbol={coin}&interval=1h&limit={limit}"
        data = requests.get(url, timeout=10).json()
        return data
    except Exception as e:
        print(f"Klines me error: {e}")
        return []
