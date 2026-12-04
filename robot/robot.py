def robot_trade(price, prediction, score):
    # Tumhare Parameters - Yahan se badal sakte ho
    TAKE_PROFIT = 10  # 100 me se 10 pe nikalna hai
    STOP_LOSS = 5     # 5 se zyada loss nahi lena
    ENTRY_SCORE = 70  # 70 se kam pe Trade nahi

    if prediction == "UPAR" and score >= ENTRY_SCORE:
        buy_price = price
        tp_price = buy_price + TAKE_PROFIT
        sl_price = buy_price - STOP_LOSS
        return f"BUY @ {buy_price} | TP: {tp_price} | SL: {sl_price}"
    else:
        return "RUKO - Trade nahi"

# Test
print(robot_trade(90000, "UPAR", 80))
