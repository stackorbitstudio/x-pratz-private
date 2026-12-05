import requests
BASE = "https://data-api.binance.vision"
SIGNATURE = "RSI v2.0 - 05-Dec-2026 - VISION WALA"

def get_rsi(coin="BTCUSDT", period=14):
    try:
        url = f"{BASE}/api/v3/klines?symbol={coin}&interval=1h&limit=100"
        data = requests.get(url, timeout=10).json()
        if not isinstance(data, list) or len(data) < period + 1:
            return 50.0
        closes = [float(c[4]) for c in data]
        gains, losses = [], []
        for i in range(1, len(closes)):
            diff = closes[i] - closes[i-1]
            if diff > 0:
                gains.append(diff); losses.append(0)
            else:
                gains.append(0); losses.append(abs(diff))
        avg_gain = sum(gains[-period:]) / period
        avg_loss = sum(losses[-period:]) / period
        if avg_loss == 0:
            return 100.0
        rs = avg_gain / avg_loss
        return round(100 - (100 / (1 + rs)), 2)
    except:
        return 50.0
