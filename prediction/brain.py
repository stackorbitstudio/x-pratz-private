# BRAIN - Sabko Jor ke Faisla karega
from prediction.market import get_live_rate
from prediction.rsi import get_rsi
from prediction.volume import get_volume
from prediction.news_sensor import get_news_signal

def predict(coin="BTCUSDT"):
    price = get_live_rate(coin)
    if price is None:
        price = 0
    rsi = get_rsi(coin)
    vol, avg, vol_sig = get_volume(coin)
    news, news_score = get_news_signal(coin)

    score = 50
    wajah = []
    if rsi < 30:
        score += 30
        wajah.append(f"RSI {rsi} Oversold")
    elif rsi > 70:
        score += 30
        wajah.append(f"RSI {rsi} Overbought")
    else:
        wajah.append(f"RSI {rsi} Normal")

    if vol_sig == "HIGH":
        score += 10
        wajah.append("Volume HIGH")

    if rsi < 30 and score >= 70:
        pred = "BUY"
    elif rsi > 70 and score >= 70:
        pred = "SELL"
    else:
        pred = "RUKO"
        score = 50 if score < 70 else score

    return {"coin": coin, "price": price, "prediction": pred, "score": score, "wajah": " | ".join(wajah)}
