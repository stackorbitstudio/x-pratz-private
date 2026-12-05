# ROBOT - X-PRATZ ka Haath
# LOCKED RULES:
# Entry Score 70+ = Trade, warna RUKO
# TP 10 pe Profit, SL 5 pe Band
# Abhi Paper Trade hai - Asli Order Platform wale Hisse me lagega

ENTRY_SCORE = 70
TAKE_PROFIT = 10
STOP_LOSS = 5

def robot_trade(pred):
    coin = pred["coin"]
    price = pred["price"]
    score = pred.get("score", 0)
    signal = pred.get("prediction", "RUKO")

    # Price nahi mila to RUKO
    if price is None:
        return {"coin": coin, "action": "RUKO", "price": None, "take_profit": None, "stop_loss": None, "status": "RUKO - Rate nahi mila"}

    # 1. BUY - LONG
    if signal == "BUY" and score >= ENTRY_SCORE:
        return {
            "coin": coin,
            "action": "BUY",
            "price": price,
            "take_profit": price + TAKE_PROFIT,
            "stop_loss": price - STOP_LOSS,
            "status": f"BUY @ {price} | TP: {price + TAKE_PROFIT} | SL: {price - STOP_LOSS} | Score: {score}"
        }

    # 2. SELL - SHORT
    if signal == "SELL" and score >= ENTRY_SCORE:
        return {
            "coin": coin,
            "action": "SELL",
            "price": price,
            "take_profit": price - TAKE_PROFIT,
            "stop_loss": price + STOP_LOSS,
            "status": f"SELL @ {price} | TP: {price - TAKE_PROFIT} | SL: {price + STOP_LOSS} | Score: {score}"
        }

    # 3. Baaki sab = RUKO
    return {"coin": coin, "action": "RUKO", "price": price, "take_profit": None, "stop_loss": None, "status": f"RUKO - Score {score} < 70"}
