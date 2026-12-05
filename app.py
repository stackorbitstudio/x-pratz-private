import streamlit as st
import pandas as pd
import importlib.util, pathlib

st.set_page_config(page_title="X-PRATZ", layout="wide")
st.title("X-PRATZ")
st.caption("Predict. Robot. Trade. | By Zaheeruddin | DEMO MODE - Asli Paise Nahi")

# --- SIGNATURE BOARD ---
st.subheader("🩺 Files ka Signature Board")
files = [
    ("prediction/market.py", "MARKET"),
    ("prediction/rsi.py", "RSI"),
    ("prediction/volume.py", "VOLUME"),
    ("prediction/news_sensor.py", "NEWS"),
    ("prediction/brain.py", "BRAIN"),
    ("prediction/history.py", "HISTORY"),
    ("robot/robot.py", "ROBOT"),
    ("platform/scanner.py", "SCANNER"),
    ("prediction/live.py", "LIVE"),
    ("prediction/binance_trade.py", "BINANCE_TRADE"),
]
for path, name in files:
    try:
        full = pathlib.Path(__file__).parent / path
        spec = importlib.util.spec_from_file_location("sig_mod", full)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sig = getattr(mod, "SIGNATURE", "NAHI HAI")
        st.success(f"✅ {name} - {sig}")
    except Exception as e:
        st.error(f"❌ {name} - FILE NAHI MILI: {e}")

st.divider()

# --- DEMO SETTINGS - Secrets se Key aayegi, Code me nahi ---
st.subheader("🔑 DEMO ACCOUNT - Testnet")
st.info("Testnet ki Key Streamlit Secrets me dalo. GitHub me Key kabhi mat likhna. Jab tak Key nahi, App sirf Signal dikhayegi, Trade nahi lagayegi.")
try:
    API_KEY = st.secrets["BINANCE_TESTNET_KEY"]
    API_SECRET = st.secrets["BINANCE_TESTNET_SECRET"]
    st.success("✅ Demo Key Mil Gayi - Demo Trade Ready Hai")
except:
    API_KEY = ""
    API_SECRET = ""
    st.warning("⚠️ Demo Key Nahi Mili - Pehle Secrets me dalo, Tab Demo Trade Chalega")

DEMO_MODE = st.checkbox("🧪 DEMO MODE ON - Sirf Testnet pe Trade", value=True)
QTY = st.number_input("Kitna Lagana Hai? (Demo Qty)", min_value=0.001, value=10.0, step=1.0)

from prediction.brain import predict
from robot.robot import robot_trade
from prediction.live import get_live_prices
from prediction.binance_trade import place_demo_order, get_demo_balance

try:
    _spec = importlib.util.spec_from_file_location("my_scanner", pathlib.Path(__file__).parent / "platform" / "scanner.py")
    _my_scanner = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_my_scanner)
    scan_all = _my_scanner.scan_all
except Exception as e:
    st.error(f"Scanner me error: {e}")
    st.stop()
try:
    from prediction.history import save_prediction
except:
    def save_prediction(*a, **k):
        pass

if API_KEY and st.button("💰 DEMO BALANCE DEKHO"):
    st.write(get_demo_balance(API_KEY, API_SECRET))

st.subheader("STEP 1: Top 5 Dhoondo")
if st.button("🔄 FULL SCAN KARO - Top 5 Dhoondo"):
    with st.spinner("Top 5 dhoond raha hun... 1-2 Min"):
        all_results = scan_all()
        top = [r for r in all_results if r.get("score", 0) >= 70]
        top = sorted(top, key=lambda x: x.get("score", 0), reverse=True)[:5]
        st.session_state["top5"] = top
        if not top:
            st.warning("Aaj koi Pakka Signal nahi")
        else:
            for t in top:
                r = robot_trade(t)
                st.success(f"{t['coin']} | {t['prediction']} | Score: {t['score']} | Price: {t['price']} | TP: {r['tp']} | SL: {r['sl']} | {r['status']}")

if "top5" in st.session_state and st.session_state["top5"]:
    st.divider()
    st.subheader("STEP 2: 🔴 LIVE MONITOR + TP/SL + DEMO TRADE")
    top_coins = [t["coin"] for t in st.session_state["top5"]]
    live = get_live_prices(top_coins)
    for t in st.session_state["top5"]:
        coin = t["coin"]
        live_price = live.get(coin, t["price"])
        r = robot_trade(t)
        st.info(f"🔴 LIVE {coin} | {t['prediction']} | Scan: {t['price']} | LIVE: {live_price} | TP: {r['tp']} | SL: {r['sl']} | Robot: {r['action']}")
        if r["action"] in ["BUY", "SELL"] and DEMO_MODE and API_KEY:
            if st.button(f"🧪 DEMO TRADE LAGAO - {coin} {r['action']}", key=f"trade_{coin}"):
                side = "BUY" if r["action"] == "BUY" else "SELL"
                res = place_demo_order(API_KEY, API_SECRET, coin, side, QTY)
                if res["ok"]:
                    st.success(res["msg"])
                    st.write(f"TP Yad Rakho: {r['tp']} | SL Yad Rakho: {r['sl']}")
                else:
                    st.error(res["msg"])
        elif r["action"] in ["BUY", "SELL"] and not API_KEY:
            st.write(f"Demo Trade ke liye pehle Testnet Key dalo. TP: {r['tp']} | SL: {r['sl']}")
    if st.button("🔄 LIVE REFRESH KARO"):
        st.rerun()
