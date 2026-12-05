import requests
BASE = "https://data-api.binance.vision"
SIGNATURE = "VOLUME v2.0 - 05-Dec-2026 - VISION WALA"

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
    except:
        return 0, 0, "NORMAL"
