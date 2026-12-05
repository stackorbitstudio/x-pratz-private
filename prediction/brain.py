import requests
BASE = "https://data-api.binance.vision"
SIGNATURE = "BRAIN v2.0 - 05-Dec-2026 - KHUD PRICE LEGA"

def get_price(coin):
    try:
        d = requests.get(f"{BASE}/api/v3/ticker/price?symbol={coin}", timeout=10).json()
        if "price" in d:
            return float(d["price"])
        return 0
    except:
        return 0

def get_rsi_local(coin):
    try:
        d = requests.get(f"{BASE}/api/v3/klines?symbol={coin}&interval=1h&limit=100", timeout=10).json()
        if not isinstance(d, list) or len(d) < 15:
            return 50.0
        closes = [float(c[4]) for c in d]
        gains, losses = [], []
        for i in range(1, len(closes)):
            diff = closes[i] - closes[i-1]
            if diff > 0:
                gains.append(diff); losses.append(0)
            else:
                gains.append(0); losses.append(abs(diff))
        avg_gain = sum(gains[-14:]) / 14
        avg_loss = sum(losses[-14:]) / 14
        if avg_loss == 0:
            return 100.0
        rs = avg_gain / avg_loss
        return round(100 - (100 / (1 + rs)), 2)
    except:
        return 50.0

def predict(coin="BTCUSDT"):
    price = get_price(coin)
    rsi = get_rsi_local(coin)
    score = 50
    wajah = []
    if rsi < 30:
        score += 30; wajah.append(f"RSI {rsi} Oversold")
    elif rsi > 70:
        score += 30; wajah.append(f"RSI {rsi} Overbought")
    else:
        wajah.append(f"RSI {rsi} Normal")
    if rsi < 30 and score >= 70:
        pred = "BUY"
    elif rsi > 70 and score >= 70:
        pred = "SELL"
    else:
        pred = "RUKO"
    return {"coin": coin, "price": price, "prediction": pred, "score": score, "wajah": " | ".join(wajah)}
