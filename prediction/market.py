# MARKET - Live Price lega, Test wala Print nahi hoga
import requests

def get_live_rate(coin="BTCUSDT"):
    """Binance se Live Price - Agar na mile to Error nahi, None dega"""
    try:
        url = f"https://api.binance.com/api/v3/ticker/price?symbol={coin}"
        data = requests.get(url, timeout=10).json()
        if "price" not in data:
            print(f"{coin} ka Price nahi mila: {data}")
            return None
        return float(data["price"])
    except Exception as e:
        print(f"{coin} me error: {e}")
        return None

def get_klines(coin="BTCUSDT", limit=100):
    """RSI ke liye Candles"""
    try:
        url = f"https://api.binance.com/api/v3/klines?symbol={coin}&interval=1h&limit={limit}"
        data = requests.get(url, timeout=10).json()
        return data
    except Exception as e:
        print(f"Klines me error: {e}")
        return []
