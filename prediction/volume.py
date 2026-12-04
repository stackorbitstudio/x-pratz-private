import requests

def get_volume(symbol="BTCUSDT"):
    url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1m&limit=10"
    data = requests.get(url).json()
    
    last_vol = float(data[-1][5])
    avg_vol = sum(float(c[5]) for c in data[:-1]) / 9
    
    signal = "TEZ" if last_vol > avg_vol * 1.5 else "NORMAL"
    return round(last_vol, 2), round(avg_vol, 2), signal

vol, avg, sig = get_volume()
print(f"Volume: {vol} | Avg: {avg} | Signal: {sig}")
