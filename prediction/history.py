import os, csv
from datetime import datetime
SIGNATURE = "HISTORY v2.0 - 05-Dec-2026 - OK"

def save_prediction(coin, prediction, price, score, wajah):
    try:
        file_exists = os.path.exists("history.csv")
        with open("history.csv", "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if not file_exists:
                w.writerow(["Date", "Coin", "Prediction", "Price", "Score", "Wajah"])
            w.writerow([datetime.now().strftime("%d-%m-%Y %H:%M"), coin, prediction, price, score, wajah])
    except:
        pass
