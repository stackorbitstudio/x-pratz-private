from brain import predict
from history import save_prediction

# Poora Platform - Sab pe Nazar
ALL = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XAUUSDT"]

for coin in ALL:
    result = predict(coin)
    print(f"{coin} -> {result['prediction']} | Score: {result['score']} | Wajah: {result['wajah']}")
    save_prediction(result)

print("Done - Sab History me Save ho gaya!")
