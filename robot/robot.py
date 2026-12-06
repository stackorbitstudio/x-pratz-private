import time
SIGNATURE = "ROBOT v6.0 - 06-Dec-2026 - ON/OFF WALA - NONSTOP"

TP_PCT = 0.10
SL_PCT = 0.05
MIN_SCORE = 70
COOLDOWN_SEC = 300

_last_trade = {}

def calc_tp_sl(price, prediction):
    if not price or price == 0:
        return 0, 0
    if prediction == "BUY":
        tp = round(price * (1 + TP_PCT), 6)
        sl = round(price * (1 - SL_PCT), 6)
    elif prediction == "SELL":
        tp = round(price * (1 - TP_PCT), 6)
        sl = round(price * (1 + SL_PCT), 6)
    else:
        tp = 0
        sl = 0
    return tp, sl

def can_trade(coin):
    now = time.time()
    last = _last_trade.get(coin, 0)
    if now - last < COOLDOWN_SEC:
        return False
    return True

def mark_traded(coin):
    _last_trade[coin] = time.time()

def robot_trade(prediction, robot_on=False):
    # OFF hai to Trade hi nahi karega
    if not robot_on:
        return {"tp": 0, "sl": 0, "price": prediction.get("price", 0), "coin": prediction.get("coin", "?"), "status": "🔴 ROBOT OFF Hai - Trade Nahi Lagayega, Sirf Dekhega", "action": "OFF"}
    score = prediction.get("score", 0)
    pred = prediction.get("prediction", "RUKO")
    price = prediction.get("price", 0)
    coin = prediction.get("coin", "?")
    tp, sl = calc_tp_sl(price, pred)
    base = {"tp": tp, "sl": sl, "price": price, "coin": coin}
    if pred == "BUY" and score >= MIN_SCORE:
        if not can_trade(coin):
            return {**base, "status": "Cooldown me Hai - 5 Min Ruko", "action": "COOLDOWN"}
        return {**base, "status": f"🟢 ROBOT ON - AUTOMATIC BUY | TP: {tp} | SL: {sl}", "action": "BUY"}
    if pred == "SELL" and score >= MIN_SCORE:
        if not can_trade(coin):
            return {**base, "status": "Cooldown me Hai - 5 Min Ruko", "action": "COOLDOWN"}
        return {**base, "status": f"🟢 ROBOT ON - AUTOMATIC SELL | TP: {tp} | SL: {sl}", "action": "SELL"}
    return {**base, "status": "🟢 ROBOT ON Hai - Lekin Signal Kamzor Hai - RUKO", "action": "RUKO"}
