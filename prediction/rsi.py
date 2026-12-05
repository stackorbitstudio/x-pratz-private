# RSI - Sirf Function, Neeche koi Test nahi
import requests

def get_rsi(coin="BTCUSDT", period=14):
    try:
        url = f"https://api.binance.com/api/v3/klines?symbol={coin}&interval=1h&limit=100"
        data = requests.get(url, timeout=10).json()
        # Agar Binance ne Error diya ya Khali List di to 50 de do, App na gire
        if not isinstance(data, list) or len(data) < period + 1:
            return 50.0

        closes = [float(c[4]) for c in data]
        gains, losses = [], []
        for i in range(1, len(closes)):
            diff = closes[i] - closes[i-1]
            if diff > 0:
                gains.append(diff)
                losses.append(0)
            else:
                gains.append(0)
                losses.append(abs(diff))

        avg_gain = sum(gains[-period:]) / period
        avg_loss = sum(losses[-period:]) / period
        if avg_loss == 0:
            return 100.0
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return round(rsi, 2)
    except Exception as e:
        print(f"RSI me error {coin}: {e}")
        return 50.0
