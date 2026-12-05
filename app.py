import streamlit as st
import pandas as pd
import importlib.util, pathlib

st.set_page_config(page_title="X-PRATZ", layout="wide")
st.title("X-PRATZ")
st.caption("Predict. Robot. Trade. | By Zaheeruddin | Sirf Personal Use")

# --- SIGNATURE BOARD - Home pe dikhega ---
st.subheader("🩺 Files ka Signature Board - Sab Nayi Hain ya Nahi?")
files = [
    ("prediction/market.py", "MARKET"),
    ("prediction/rsi.py", "RSI"),
    ("prediction/volume.py", "VOLUME"),
    ("prediction/news_sensor.py", "NEWS"),
    ("prediction/brain.py", "BRAIN"),
    ("prediction/history.py", "HISTORY"),
    ("robot/robot.py", "ROBOT"),
    ("platform/scanner.py", "SCANNER"),
]
for path, name in files:
    try:
        full = pathlib.Path(__file__).parent / path
        spec = importlib.util.spec_from_file_location("sig_mod", full)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sig = getattr(mod, "SIGNATURE", "SIGNATURE NAHI HAI - PURANI FILE")
        if "v2.0" in sig:
            st.success(f"✅ {name} - {sig}")
        else:
            st.error(f"❌ {name} - {sig} - PURANI HAI, DOBARA REPLACE KARO")
    except Exception as e:
        st.error(f"❌ {name} - FILE NAHI MILI: {e}")

st.divider()

# --- Asli App ---
from prediction.brain import predict
from robot.robot import robot_trade
try:
    _spec = importlib.util.spec_from_file_location("my_scanner", pathlib.Path(__file__).parent / "platform" / "scanner.py")
    _my_scanner = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_my_scanner)
    scan_all = _my_scanner.scan_all
    scan_top_5 = _my_scanner.scan_top_5
except Exception as e:
    st.error(f"Scanner me error: {e}")
    st.stop()
try:
    from prediction.history import save_prediction
except:
    def save_prediction(*a, **k):
        pass

if st.button("🔄 FULL SCAN KARO"):
    with st.spinner("Poora Binance Scan ho raha hai..."):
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
            rows.append({"Coin": p['coin'], "Price": p['price'], "RSI / Score": p['score'], "Signal": p['prediction'], "Robot": r['action'], "Wajah": p['wajah']})
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, height=600)
