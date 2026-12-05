# SCANNER - Poora Binance
import requests
from prediction.brain import predict

BASE = "https://data-api.binance.vision"
METALS = ["XAUUSDT", "XAGUSDT"]

def get_all_usdt_symbols():
    try:
        url = f"{BASE}/api/v3/exchangeInfo"
        data = requests.get(url, timeout=10).json()
        symbols = []
        for s in data["symbols"]:
            sym = s["symbol"]
            if sym.endswith("USDT") and s["status"] == "TRADING":
                if "UPUSDT" not in sym and "DOWNUSDT" not in sym and "BULL" not in sym and "BEAR" not in sym:
                    symbols.append(sym)
        for m in METALS:
            if m not in symbols:
                symbols.append(m)
        return sorted(symbols)
    except Exception as e:
        print(f"Symbol list me error: {e}")
        return ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XAUUSDT", "XAGUSDT", "WINUSDT"]

def scan_all():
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
    all_res = scan_all()
    top = [r for r in all_res if r.get("score", 0) >= 70]
    top.sort(key=lambda x: x.get("score", 0), reverse=True)
    return top[:5]
