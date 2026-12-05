import streamlit as st
import pandas as pd
import importlib.util, pathlib, time

st.set_page_config(page_title="X-PRATZ", layout="wide")
st.title("X-PRATZ")
st.caption("Predict. Robot. Trade. | By Zaheeruddin | Sirf Personal Use")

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
]
for path, name in files:
    try:
        full = pathlib.Path(__file__).parent / path
        spec = importlib.util.spec_from_file_location("sig_mod", full)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sig = getattr(mod, "SIGNATURE", "SIGNATURE NAHI HAI - PURANI")
        if "v2.0" in sig or "v3.0" in sig or "v1.0" in sig:
            st.success(f"✅ {name} - {sig}")
        else:
            st.error(f"❌ {name} - {sig}")
    except Exception as e:
        st.error(f"❌ {name} - FILE NAHI MILI: {e}")

st.divider()

# --- Imports ---
from prediction.brain import predict
from robot.robot import robot_trade
from prediction.live import get_live_prices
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

# --- STEP 1: DISCOVERY - 15 Min me 1 Baar ---
st.subheader("STEP 1: Shikar Dhoondo - 536 Coins Scan")
if st.button("🔄 FULL SCAN KARO - Top 5 Dhoondo"):
    with st.spinner("Top 5 dhoond raha hun... 1-2 Min"):
        all_results = scan_all()
        top = [r for r in all_results if r.get("score", 0) >= 70]
        top = sorted(top, key=lambda x: x.get("score", 0), reverse=True)[:5]
        st.session_state["top5"] = top
        st.session_state["all"] = all_results
        if not top:
            st.warning("Aaj koi Pakka Signal nahi")
        else:
            for t in top:
                st.success(f"{t['coin']} | {t['prediction']} | Score: {t['score']} | Price: {t['price']}")

# --- STEP 2: LIVE MONITOR - Har 3 Sec Rate Update ---
if "top5" in st.session_state and st.session_state["top5"]:
    st.divider()
    st.subheader("STEP 2: 🔴 LIVE MONITOR - Robot isi pe Nazar Rakhega - Har 3 Sec Update")
    st.write("Ye wala Rate Live hai - Robot isi Rate pe Trade karega, Purane Rate pe nahi.")
    top_coins = [t["coin"] for t in st.session_state["top5"]]
    live = get_live_prices(top_coins)
    for t in st.session_state["top5"]:
        coin = t["coin"]
        live_price = live.get(coin, t["price"])
        purana = t["price"]
        farq = ""
        if purana and live_price:
            pct = ((live_price - purana) / purana) * 100
            farq = f" | Farq: {pct:+.2f}%"
        r = robot_trade(t)
        st.info(f"🔴 LIVE {coin} | Signal: {t['prediction']} | Scan Price: {purana} | LIVE Price: {live_price}{farq} | Robot: {r['action']}")

    if st.button("🔄 LIVE REFRESH KARO - 3 Sec me Naya Rate"):
        st.rerun()

    st.caption("Robot Rule: Agar LIVE Price aur Scan Price me zyada Farq aa jaye to Robot Trade NAHI karega, Dobara Scan karega. Isse Ghalat Rate pe Trade nahi hoga.")
else:
    st.write("Pehle Upar wala FULL SCAN KARO dabao, phir LIVE MONITOR khulega.")
