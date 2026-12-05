SIGNATURE = "ROBOT v2.0 - 05-Dec-2026 - OK"

def robot_trade(prediction):
    score = prediction.get("score", 0)
    pred = prediction.get("prediction", "RUKO")
    if pred == "BUY" and score >= 70:
        return {"status": "BUY Karna Hai", "action": "BUY"}
    if pred == "SELL" and score >= 70:
        return {"status": "SELL Karna Hai", "action": "SELL"}
    return {"status": "RUKO - Trade Nahi Karna", "action": "RUKO"}
