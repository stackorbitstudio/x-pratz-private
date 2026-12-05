import requests
from prediction.brain import predict
from concurrent.futures import ThreadPoolExecutor
BASE = "https://data-api.binance.vision"
SIGNATURE = "SCANNER v3.0 - 06-Dec-2026 - TEZ WALA - 20 EK SAATH"
METALS = ["XAUUSDT", "XAGUSDT"]

def get_all_usdt_symbols():
    try:
        url = f"{BASE}/api/v3/exchangeInfo"
        data = requests.get(url, timeout=15).json()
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
    all_coins = get_all_usdt_symbols()
    with ThreadPoolExecutor(max_workers=20) as ex:
        results = list(ex.map(predict, all_coins))
    return results

def scan_top_5():
    all_res = scan_all()
    top = [r for r in all_res if r.get("score", 0) >= 70]
    top.sort(key=lambda x: x.get("score", 0), reverse=True)
    return top[:5]
