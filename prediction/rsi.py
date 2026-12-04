import requests

def get_rsi(symbol="BTCUSDT", period=14):
    url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1m&limit=30"
    data = requests.get(url).json()
    closes = [float(c[4]) for c in data]

    gains, losses = [], []
    for i in range(1, len(closes)):
        diff = closes[i] - closes[i-1]
        if diff > 0: gains.append(diff)
        else: losses.append(abs(diff))

    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period
    if avg_loss == 0: return 100
    rs = avg_gain / avg_loss
    return round(100 - (100 / (1 + rs)), 2)

# Check
print("RSI:", get_rsi())
print("70+ = Garam, 30- = Thanda")
