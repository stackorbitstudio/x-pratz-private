import requests

# Poore Platform ke Symbols - Sirf ek nahi, sab
SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XAUUSDT"]

def get_live_rate(symbol):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    data = requests.get(url).json()
    return float(data['price'])

# Sab ka Rate ek sath
for s in SYMBOLS:
    print(s, ":", get_live_rate(s))
