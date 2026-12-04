import sys
sys.path.append('../prediction')
from brain import predict

# Poora Platform - Sab Cheezain
ALL = ["BTCUSDT","ETHUSDT","SOLUSDT","BNBUSDT","XAUUSDT","EURUSDT","GBPUSDT"]

best = []
for coin in ALL:
    r = predict(coin)
    if r["score"] >= 40:
        best.append(r)

# Top 5 - Sab se Zyada Score wale pehle
best = sorted(best, key=lambda x: x["score"], reverse=True)[:5]

for b in best:
    print(f"{b['coin']} | Score: {b['score']} | {b['prediction']}")
