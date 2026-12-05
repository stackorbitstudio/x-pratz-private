# X-PRATZ - Final App
# Ab ye alag Logic nahi chalata, seedha Framework se jura hai:
# prediction/brain.py -> robot/robot.py -> platform/scanner.py

import streamlit as st
from prediction.brain import predict
from robot.robot import robot_trade
from platform.scanner import scan_top_5, ALL
from prediction.history import save_prediction

st.set_page_config(page_title="X-PRATZ", layout="wide")
st.title("X-PRATZ")
st.caption("Predict. Robot. Trade. | By Zaheeruddin | Sirf Personal Use")

# --- TOP 5 SCANNER ---
st.subheader("🔥 Top 5 Pakke Signals - Platform Scanner")
top5 = scan_top_5()

if not top5:
    st.warning("Aaj koi Pakka Signal nahi - Sab RUKO / WAIT - Score 70+ koi nahi")
else:
    for t in top5:
        r = robot_trade(t)
        st.success(f"{t['coin']} | {t['prediction']} | Score: {t['score']} | Price: {t['price']} | {r['status']}")
        # History me save
        try:
            save_prediction(t['coin'], t['prediction'], t['price'], t['score'], t['wajah'])
        except:
            pass

st.divider()

# --- POORA PLATFORM ---
st.subheader("📊 Poora Platform - Sab Coins")
for coin in ALL:
    try:
        p = predict(coin)
        r = robot_trade(p)
        col1, col2, col3, col4 = st.columns(4)
        col1.write(f"**{coin}**")
        col2.write(f"Price: {p['price']}")
        col3.write(f"Score: {p['score']} | {p['prediction']}")
        if r['action'] == "RUKO":
            col4.warning("RUKO")
        elif r['action'] == "BUY":
            col4.success("BUY - LONG")
        else:
            col4.error("SELL - SHORT")
        st.caption(f"Wajah: {p['wajah']}")
        st.divider()
    except Exception as e:
        st.error(f"{coin} me error: {e}")

st.caption("Rules Locked: Entry 70+ | TP 10 | SL 5 | Kam Trade, Pakke Trade")
