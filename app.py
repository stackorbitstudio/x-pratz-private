import streamlit as st
import pandas as pd
import importlib.util, pathlib, time

st.set_page_config(page_title="X-PRATZ", layout="wide")
st.title("X-PRATZ")
st.caption("Predict. Robot. Trade. | By Zaheeruddin | ON/OFF ROBOT")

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

# --- MASTER ON/OFF - Yehi Asli Button Hai ---
st.subheader("🤖 ROBOT MASTER SWITCH")
if "robot_on" not in st.session_state:
    st.session_state["robot_on"] = False

col1, col2 = st.columns([1, 3])
with col1:
    if not st.session_state["robot_on"]:
        if st.button("🟢 ROBOT ON KARO", type="primary"):
            st.session_state["robot_on"] = True
            st.rerun()
    else:
        if st.button("🔴 ROBOT OFF KARO", type="primary"):
            st.session_state["robot_on"] = False
            st.rerun()
with col2:
    if st.session_state["robot_on"]:
        st.success("🟢 ROBOT ON HAI - Nonstop Chal Raha Hai - Khud Top 5 Dekhega, Khud TP/SL ke Saath Trade Lagayega, Background me Market/News Dekhega")
    else:
        st.error("🔴 ROBOT OFF HAI - Trade Band Hai - Sirf Dekhega, Lagayega Nahi")

ROBOT_ON = st.session_state["robot_on"]
AUTO_REFRESH_SEC = st.slider("Kitni Der me Dobara Scan Kare? (Second)", 30, 300, 60)

try:
    API_KEY = st.secrets["BINANCE_TESTNET_KEY"]
    API_SECRET = st.secrets["BINANCE_TESTNET_SECRET"]
    st.success("✅ Demo Key Mil Gayi")
except:
    API_KEY = ""
    API_SECRET = ""
    st.warning("⚠️ Demo Key Nahi Mili - Abhi DRY-RUN Chalega - Asli Trade Nahi Lagayega")

DEMO_MODE = st.checkbox("🧪 DEMO MODE ON - Sirf Testnet pe Trade", value=True)
QTY = st.number_input("Kitna Lagana Hai? (Demo Qty)", min_value=0.001, value=10.0, step=1.0)

from prediction.brain import predict
from robot.robot import robot_trade
from prediction.live import get_live_prices
from prediction.news_sensor import get_news_signal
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

# --- NONSTOP LOGIC ---
# Agar ROBOT ON hai to Khud Scan karega, Button dabane ki zaroorat nahi
if ROBOT_ON:
    st.subheader("🔴 LIVE - ROBOT ON - Nonstop Trading Chal Rahi Hai")
    st.write(f"Robot har {AUTO_REFRESH_SEC} Second me Khud Scan karega. Background me Market + News bhi dekh raha hai.")
    with st.spinner("Robot Khud Top 5 Dhoond Raha Hai..."):
        all_results = scan_all()
        clean = [r for r in all_results if isinstance(r, dict) and r.get("coin") and r.get("price") is not None]
        top = [r for r in clean if r.get("score", 0) >= 70]
        top = sorted(top, key=lambda x: x.get("score", 0), reverse=True)[:5]
        st.session_state["top5"] = top
        # Background News Check
        news, nscore = get_news_signal("BTCUSDT")
        st.write(f"📰 Background News Check: {news} | Score: {nscore}")
        if not top:
            st.warning("Robot ON Hai - Lekin Abhi Koi Pakka Signal Nahi - RUKO, Trade Nahi Lagayega")
        else:
            top_coins = [t.get("coin") for t in top]
            live = get_live_prices(top_coins)
            for t in top:
                coin = t.get("coin", "?")
                live_price = live.get(coin, t.get("price"))
                r = robot_trade(t, robot_on=True)
                st.info(f"🔴 LIVE {coin} | {t.get('prediction')} | Scan: {t.get('price')} | LIVE: {live_price} | TP: {r.get('tp')} | SL: {r.get('sl')} | {r.get('status')}")
                if r.get("action") in ["BUY", "SELL"]:
                    if API_KEY and DEMO_MODE:
                        side = "BUY" if r.get("action") == "BUY" else "SELL"
                        res = place_demo_order(API_KEY, API_SECRET, coin, side, QTY)
                        if res.get("ok"):
                            st.success(f"🤖 AUTOMATIC TRADE LAG GAYA: {res.get('msg')} | TP: {r.get('tp')} | SL: {r.get('sl')}")
                            try:
                                save_prediction(coin, t.get("prediction"), t.get("price"), t.get("score"), t.get("wajah"))
                            except:
                                pass
                        else:
                            st.error(res.get("msg"))
                    else:
                        st.warning(f"🤖 DRY-RUN: {coin} {r.get('action')} Lagna Tha - Key Nahi Hai Isliye Nahi Lagaya. TP: {r.get('tp')} | SL: {r.get('sl')}")
    st.write(f"⏳ {AUTO_REFRESH_SEC} Second me Dobara Scan Hoga - App Khuli Rakho, Band Mat Karo")
    time.sleep(AUTO_REFRESH_SEC)
    st.rerun()

else:
    # ROBOT OFF - Sirf Manual Dekho
    st.subheader("👀 ROBOT OFF - Sirf Dekho Mode")
    st.write("Robot OFF hai - Trade Nahi Lagayega. ON Karo to Nonstop Shuru Hoga.")
    if st.button("🔄 EK BAAR MANUAL SCAN KARO - Sirf Dekhne ke Liye"):
        with st.spinner("Scan ho raha hai..."):
            all_results = scan_all()
            clean = [r for r in all_results if isinstance(r, dict) and r.get("coin") and r.get("price") is not None]
            top = [r for r in clean if r.get("score", 0) >= 70]
            top = sorted(top, key=lambda x: x.get("score", 0), reverse=True)[:5]
            st.session_state["top5"] = top
            if not top:
                st.warning("Koi Pakka Signal Nahi")
            else:
                for t in top:
                    r = robot_trade(t, robot_on=False)
                    st.success(f"{t.get('coin')} | {t.get('prediction')} | Score: {t.get('score')} | Price: {t.get('price')} | {r.get('status')}")
    if "top5" in st.session_state and st.session_state["top5"]:
        st.write("Top 5 Dekh Liye - Trade ke liye Upar ROBOT ON Karo")
