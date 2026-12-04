from market import get_live_rate
from rsi import get_rsi
from volume import get_volume

def predict(symbol="BTCUSDT"):
    price = get_live_rate(symbol)
    rsi = get_rsi(symbol)
    vol, avg, vol_sig = get_volume(symbol)
    
    score = 0
    wajah = []
    
    if rsi < 30:
        score += 40
        wajah.append("RSI Thanda hai, Upar jayega")
    if vol_sig == "TEZ":
        score += 30
        wajah.append("Volume TEZ hai, Log khareed rahe hain")
    
    # 100 ka Target, 10 pe Profit
    target = 100
    take_profit = 10
    
    return {
        "coin": symbol,
        "price": price,
        "score": score,
        "prediction": "UPAR" if score >= 40 else "RUKO",
        "target": target,
        "take_profit": take_profit,
        "wajah": wajah
    }

print(predict("BTCUSDT"))
