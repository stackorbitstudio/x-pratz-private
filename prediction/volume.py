# VOLUME - Sirf Function
import requests

BASE = "https://data-api.binance.vision"

def get_volume(coin="BTCUSDT"):
    try:
        url = f"{BASE}/api/v3/klines?symbol={coin}&interval=1h&limit=50"
        data = requests.get(url, timeout=10).json()
        if not isinstance(data, list) or len(data) < 2:
            return 0, 0, "NORMAL"
        vols = [float(c[5]) for c in data]
        last_vol = vols[-1]
        avg = sum(vols) / len(vols)
        sig = "HIGH" if last_vol > avg * 1.5 else "NORMAL"
        return last_vol, avg, sig
    except Exception as e:
        print(f"Volume me error {coin}: {e}")
        return 0, 0, "NORMAL"
