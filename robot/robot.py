SIGNATURE = "ROBOT v4.0 - 06-Dec-2026 - TP/SL WALA"

def calc_tp_sl(price, prediction):
    if price == 0:
        return 0, 0
    if prediction == "BUY":
        tp = round(price * 1.10, 6)
        sl = round(price * 0.95, 6)
    elif prediction == "SELL":
        tp = round(price * 0.90, 6)
        sl = round(price * 1.05, 6)
    else:
        tp = 0
        sl = 0
    return tp, sl

def robot_trade(prediction):
    score = prediction.get("score", 0)
    pred = prediction.get("prediction", "RUKO")
    price = prediction.get("price", 0)
    tp, sl = calc_tp_sl(price, pred)
    base = {"tp": tp, "sl": sl, "price": price}
    if pred == "BUY" and score >= 70:
        return {**base, "status": f"BUY Karna Hai | TP: {tp} | SL: {sl}", "action": "BUY"}
    if pred == "SELL" and score >= 70:
        return {**base, "status": f"SELL Karna Hai | TP: {tp} | SL: {sl}", "action": "SELL"}
    return {**base, "status": "RUKO - Trade Nahi Karna", "action": "RUKO"}
