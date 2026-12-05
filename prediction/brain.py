# BRAIN - X-PRATZ ka Dimagh
# LOCKED RULES:
# Entry Score 70+ = Trade, warna RUKO
# RSI < 30 = BUY, RSI > 70 = SELL

from prediction.market import get_live_rate
from prediction.rsi import get_rsi
from prediction.volume import get_volume
from prediction.news_sensor import check_news_mood

def predict(coin):
    price = get_live_rate(coin)
    if price is None:
        return {"coin": coin, "price": None, "prediction": "RUKO", "score": 0, "wajah": "Rate nahi mila", "target": 100, "take_profit": 10, "stop_loss": 5}

    rsi = get_rsi(coin)
    vol = get_volume(coin)
    news = check_news_mood()

    # --- BUY Score ---
    buy_score = 0
    # --- SELL Score ---
    sell_score = 0
    wajah = []

    # 1. RSI - Sabse Bada Sensor
    if rsi is not None and rsi < 30:
        buy_score += 40
        wajah.append(f"RSI {rsi} < 30 - Oversold")
    elif rsi is not None and rsi > 70:
        sell_score += 40
        wajah.append(f"RSI {rsi} > 70 - Overbought")
    else:
        wajah.append(f"RSI {rsi} - Normal")

    # 2. Volume
    if vol == "TEZ":
        buy_score += 30
        sell_score += 30
        wajah.append("Volume TEZ")
    else:
        wajah.append("Volume NORMAL")

    # 3. News
    if news == "POSITIVE":
        buy_score += 30
        wajah.append("News POSITIVE")
    elif news == "NEGATIVE":
        sell_score += 30
        wajah.append("News NEGATIVE")
    else:
        wajah.append("News NEUTRAL")

    # --- Final Faisla - Locked Rule 70 ---
    if buy_score >= 70:
        return {"coin": coin, "price": price, "prediction": "BUY", "score": buy_score, "wajah": " | ".join(wajah), "target": 100, "take_profit": 10, "stop_loss": 5}
    elif sell_score >= 70:
        return {"coin": coin, "price": price, "prediction": "SELL", "score": sell_score, "wajah": " | ".join(wajah), "target": 100, "take_profit": 10, "stop_loss": 5}
    else:
        final_score = max(buy_score, sell_score)
        return {"coin": coin, "price": price, "prediction": "RUKO", "score": final_score, "wajah": " | ".join(wajah), "target": 100, "take_profit": 10, "stop_loss": 5}
