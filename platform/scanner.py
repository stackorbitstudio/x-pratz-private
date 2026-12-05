import requests
from prediction.brain import predict
BASE = "https://data-api.binance.vision"
SIGNATURE = "SCANNER v2.0 - 05-Dec-2026 - 536 COINS"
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
    except:
        return ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XAUUSDT", "XAGUSDT", "WINUSDT"]

def scan_all():
    results = []
    for coin in get_all_usdt_symbols():
        try:
            results.append(predict(coin))
        except:
            continue
    return results

def scan_top_5():
    all_res = scan_all()
    top = [r for r in all_res if r.get("score", 0) >= 70]
    top.sort(key=lambda x: x.get("score", 0), reverse=True)
    return top[:5]
