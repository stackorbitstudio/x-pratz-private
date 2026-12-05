# SCANNER - X-PRATZ ka Asli Platform Scanner
# Colab wale Logic pe - Poora Binance + Metals
# LOCKED RULE: Score 70+ hi BUY / SELL, baaki RUKO

import requests
from prediction.brain import predict

# Metals jo Binance pe USDT me hain + Yahoo wale alag se App me dikhenge
METALS = ["XAUUSDT", "XAGUSDT"]

def get_all_usdt_symbols():
    """Binance se saare USDT Pairs khud lega - Haath se likhne ki zaroorat nahi"""
    try:
        url = "https://api.binance.com/api/v3/exchangeInfo"
        data = requests.get(url, timeout=10).json()
        symbols = []
        for s in data["symbols"]:
            sym = s["symbol"]
            # Sirf Spot USDT, Leveraged / UP / DOWN / BULL / BEAR nahi
            if sym.endswith("USDT") and s["status"] == "TRADING":
                if "UPUSDT" not in sym and "DOWNUSDT" not in sym and "BULL" not in sym and "BEAR" not in sym:
                    symbols.append(sym)
        # Metals pehle
        for m in METALS:
            if m not in symbols:
                symbols.append(m)
        return sorted(symbols)
    except Exception as e:
        print(f"Symbol list me error: {e}")
        # Backup - Agar Binance list na aaye to
        return ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XAUUSDT", "XAGUSDT", "WINUSDT"]

def scan_all():
    """Poora Platform scan karega - Har Coin pe Brain chalayega"""
    results = []
    all_coins = get_all_usdt_symbols()
    print(f"Total Coins Scan ho rahe hain: {len(all_coins)}")

    for coin in all_coins:
        try:
            p = predict(coin)
            results.append(p)
        except Exception as e:
            print(f"{coin} me error: {e}")
            continue
    return results

def scan_top_5():
    """Sirf Top 5 Pakke Signals - Score 70+ wale"""
    all_res = scan_all()
    top = [r for r in all_res if r.get("score", 0) >= 70]
    top.sort(key=lambda x: x.get("score", 0), reverse=True)
    return top[:5]

if __name__ == "__main__":
    # Test ke liye
    top = scan_top_5()
    if not top:
        print("Aaj koi Pakka Signal nahi - Sab RUKO")
    else:
        for t in top:
            print(t["coin"], "|", t["prediction"], "| Score:", t["score"], "| Price:", t["price"], "|", t["wajah"])
