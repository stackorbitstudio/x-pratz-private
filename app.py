# X-PRATZ - Final App + System Check
import streamlit as st
import pandas as pd
import importlib.util, pathlib, traceback

st.set_page_config(page_title="X-PRATZ", layout="wide")
st.title("X-PRATZ")
st.caption("Predict. Robot. Trade. | By Zaheeruddin | Sirf Personal Use")

# --- SYSTEM CHECK BUTTON ---
if st.button("🩺 SYSTEM CHECK - Kaunsi File Kaam Kar Rahi Hai?"):
    st.subheader("System Check Result:")
    files_to_check = {
        "prediction/brain.py": "predict",
        "prediction/market.py": "get_live_rate",
        "prediction/rsi.py": "get_rsi",
        "prediction/volume.py": "get_volume",
        "prediction/news_sensor.py": "get_news_signal",
        "prediction/history.py": "save_prediction",
        "robot/robot.py": "robot_trade",
        "platform/scanner.py": "scan_all",
    }
    for path, func_name in files_to_check.items():
        try:
            full = pathlib.Path(__file__).parent / path
            if not full.exists():
                st.error(f"❌ {path} - FILE HI NAHI HAI")
                continue
            spec = importlib.util.spec_from_file_location("check_mod", full)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if hasattr(mod, func_name):
                st.success(f"✅ {path} - OK Hai, {func_name} Mil Gaya")
            else:
                st.error(f"❌ {path} - File hai, Lekin {func_name} Nahi Mila - Purani File Hai")
        except Exception as e:
            st.error(f"❌ {path} - ERROR: {e}")

    st.divider()
    st.write("Agar koi ❌ aaye to samjho wo File Deploy nahi hui ya Purani hai.")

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

st.info("Poora Binance Scan - 2-3 Minute lag sakte hain")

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
            rows.append({"Coin": p['coin'], "Price": p['price'], "RSI / Score": p['score'], "Signal": p['prediction'], "Robot": r['action'], "Wajah": p['wajah']})
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, height=600)
        st.caption("Rules Locked: Entry 70+ | TP 10 | SL 5")
else:
    st.write("Upar wala Button dabao taake Full Scan shuru ho.")
