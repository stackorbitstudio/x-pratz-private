import json, datetime

def save_prediction(data):
    record = {
        "time": str(datetime.datetime.now())[:19],
        "coin": data["coin"],
        "price": data["price"],
        "prediction": data["prediction"],
        "score": data["score"],
        "wajah": data["wajah"],
        "result": "PENDING" # Baad me Sahi / Ghalat hoga
    }
    try:
        old = json.load(open("history.json"))
    except: old = []
    old.append(record)
    json.dump(old, open("history.json","w"), indent=2)
    print("History me Save ho gaya!")

# Test
save_prediction({"coin":"BTCUSDT","price":90000,"prediction":"UPAR","score":70,"wajah":["RSI Thanda hai"]})
