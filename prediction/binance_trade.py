import requests, time, hmac, hashlib
SIGNATURE = "BINANCE_TRADE v1.0 - 06-Dec-2026 - DEMO TESTNET WALA"

# DEMO - Testnet ka Rasta, Asli Binance ka nahi
BASE = "https://testnet.binance.vision"

def place_demo_order(api_key, api_secret, symbol, side, quantity, price=None):
    try:
        if not api_key or not api_secret:
            return {"ok": False, "msg": "API Key nahi mili - Pehle Secrets me dalo"}
        ts = int(time.time() * 1000)
        params = f"symbol={symbol}&side={side}&type=MARKET&quantity={quantity}&timestamp={ts}&recvWindow=5000"
        sig = hmac.new(api_secret.encode(), params.encode(), hashlib.sha256).hexdigest()
        url = f"{BASE}/api/v3/order?{params}&signature={sig}"
        headers = {"X-MBX-APIKEY": api_key}
        r = requests.post(url, headers=headers, timeout=10)
        data = r.json()
        if "orderId" in data:
            return {"ok": True, "msg": f"DEMO Order Lag Gaya! OrderId: {data['orderId']} | {symbol} {side} {quantity}"}
        return {"ok": False, "msg": f"Demo Order Fail: {data}"}
    except Exception as e:
        return {"ok": False, "msg": f"Error: {e}"}

def get_demo_balance(api_key, api_secret):
    try:
        if not api_key or not api_secret:
            return "Key nahi hai"
        ts = int(time.time() * 1000)
        params = f"timestamp={ts}&recvWindow=5000"
        sig = hmac.new(api_secret.encode(), params.encode(), hashlib.sha256).hexdigest()
        url = f"{BASE}/api/v3/account?{params}&signature={sig}"
        headers = {"X-MBX-APIKEY": api_key}
        data = requests.get(url, headers=headers, timeout=10).json()
        bals = []
        for b in data.get("balances", []):
            free = float(b["free"])
            if free > 0:
                bals.append(f"{b['asset']}: {free}")
        return " | ".join(bals[:10]) if bals else "Balance Khali Hai"
    except Exception as e:
        return f"Error: {e}"
