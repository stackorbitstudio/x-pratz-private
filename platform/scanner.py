# SCANNER - X-PRATZ ka Platform Scanner
# Kaam: Poore Platform se sirf Top 5 Pakke Coins nikalna
# LOCKED RULE: Score 70+ wale hi Top 5 me aayenge

from prediction.brain import predict

ALL = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XAUUSDT", "EURUSDT", "GBPUSDT"]

def scan_top_5():
    results = []
    for coin in ALL:
        try:
            p = predict(coin)
            # Sirf 70+ Score wale - Kam Trade, Pakke Trade
            if p.get("score", 0) >= 70:
                results.append(p)
        except Exception as e:
            print(f"{coin} me error: {e}")
            continue

    # Score ke hisaab se sabse upar wale pehle
    results.sort(key=lambda x: x.get("score", 0), reverse=True)
    return results[:5]

if __name__ == "__main__":
    top = scan_top_5()
    if not top:
        print("Aaj koi Pakka Signal nahi - Sab RUKO")
    else:
        for t in top:
            print(t["coin"], "|", t["prediction"], "| Score:", t["score"], "| Price:", t["price"])
