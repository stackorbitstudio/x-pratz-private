import requests
BASE = "https://data-api.binance.vision"
SIGNATURE = "MARKET v2.0 - 05-Dec-2026 - VISION WALA"

def get_live_rate(coin="BTCUSDT"):
    try:
        url = f"{BASE}/api/v3/ticker/price?symbol={coin}"
        data = requests.get(url, timeout=10).json()
        if "price" not in data:
            return None
        return float(data["price"])
    except:
        return None

def get_klines(coin="BTCUSDT", limit=100):
    try:
        url = f"{BASE}/api/v3/klines?symbol={coin}&interval=1h&limit={limit}"
        data = requests.get(url, timeout=10).json()
        return data
    except:
        return []
