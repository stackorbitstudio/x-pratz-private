# X-PRATZ - Final App - Sahi Wala
import streamlit as st
import pandas as pd
import importlib.util, pathlib

from prediction.brain import predict
from robot.robot import robot_trade

# --- FIX 1: Scanner ko Seedha File se uthayenge, platform naam se nahi ---
_spec = importlib.util.spec_from_file_location("my_scanner", pathlib.Path(__file__).parent / "platform" / "scanner.py")
_my_scanner = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_my_scanner)
scan_all = _my_scanner.scan_all
scan_top_5 = _my_scanner.scan_top_5

# --- FIX 2: History na chale to App na gire ---
try:
    from prediction.history import save_prediction
except:
    def save_prediction(*a, **k):
        pass

st.set_page_config(page_title="X-PRATZ", layout="wide")
st.title("X-PRATZ")
st.caption("Predict. Robot. Trade. | By Zaheeruddin | Sirf Personal Use")
st.info("Poora Binance Scan ho raha hai - 2-3 Minute lag sakte hain, ye Normal hai (Colab jaisa)")

if st.button("🔄 FULL SCAN KARO"):
    with st.spinner("Poora Binance + Gold / Silver Scan ho raha hai..."):
        all_results = scan_all()

        st.subheader("🔥 Top 5 Pakke Signals - Score 70+")
        top = [r for r in all_results if r.get("score", 0) >= 70]
        top = sorted(top, key=lambda x: x.get("score", 0), reverse=True)[:5]

        if not top:
            st.warning("Aaj koi Pakka Signal nahi - Sab RUKO / WAIT")
        else:
            for t in top:
                r = robot_trade(t)
                st.success(f"{t['coin']} | {t['prediction']} | Score: {t['score']} | Price: {t['price']} | {r['status']}")
                try:
                    save_prediction(t['coin'], t['prediction'], t['price'], t['score'], t['wajah'])
                except:
                    pass

        st.divider()
        st.subheader(f"📊 Poora Platform - Total {len(all_results)} Coins")
        rows = []
        for p in all_results:
            r = robot_trade(p)
            rows.append({
                "Coin": p['coin'],
                "Price": p['price'],
                "RSI / Score": p['score'],
                "Signal": p['prediction'],
                "Robot": r['action'],
                "Wajah": p['wajah']
            })
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, height=600)
        st.caption("Rules Locked: Entry 70+ | TP 10 | SL 5 | Kam Trade, Pakke Trade | RSI < 30 = BUY, RSI > 70 = SELL")
else:
    st.write("Upar wala Button dabao taake Full Scan shuru ho.")
    st.write("Pehle Scan me WINUSDT jaisa koi Coin BUY me aayega to wahi Top 5 me dikhega.")
