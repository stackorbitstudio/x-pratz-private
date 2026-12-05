import streamlit as st
import requests, json
st.set_page_config(page_title="X-PRATZ", layout="wide")
st.title("X-PRATZ - Full Trading Robot")
st.write("Crypto + Gold + Oil | Kam Trade, Pakke Trade | Auto Refresh")
H={"User-Agent":"Mozilla/5.0"}
def get_rsi(closes):
    c=closes[-15:]
    diffs=[c[i]-c[i-1] for i in range(1,len(c))]
    g=sum([max(0,d) for d in diffs])/14
    l=sum([max(0,-d) for d in diffs])/14
    return 100-(100/(1+g/(l+0.000001)))
def signal(closes):
    rsi=get_rsi(closes)
    up=closes[-1]>closes[-5]
    down=closes[-1]<closes[-5]
    if rsi<30 and up: return "BUY", "green", rsi
    if rsi>70 and down: return "SELL", "blue", rsi
    return "RUKO", "red", rsi
st.subheader("Crypto - Binance")
info=requests.get("https://data-api.binance.vision/api/v3/exchangeInfo").json()
coins=[s["symbol"] for s in info["symbols"] if s["symbol"].endswith("USDT") and s["status"]=="TRADING"][:100]
cols=st.columns(5)
i=0
for coin in coins:
    data=requests.get(f"https://data-api.binance.vision/api/v3/klines?symbol={coin}&interval=15m&limit=20").json()
    closes=[float(x[4]) for x in data] if isinstance(data,list) else [1]*20
    s,color,rsi=signal(closes)
    with cols[i%5]:
        st.markdown(f"**{coin}**<br>{round(closes[-1],4)} | RSI {round(rsi,1)}<br>:{color}[{s}]", unsafe_allow_html=True)
    i+=1
st.subheader("Gold / Oil / Metals")
for sym,name in [("GC=F","GOLD"),("SI=F","SILVER"),("CL=F","CRUDE-OIL"),("BZ=F","BRENT-OIL"),("HG=F","COPPER"),("NG=F","NAT-GAS")]:
    txt=requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=15m&range=1d",headers=H).text
    d=json.loads(txt) if txt.startswith("{") else {"chart":{"result":[]}}
    closes=d["chart"]["result"][0]["indicators"]["quote"][0]["close"] if d["chart"]["result"] else [1]*20
    closes=[x for x in closes if x is not None]
    s,color,rsi=signal(closes)
    st.write(f"{name}: {round(closes[-1],2)} | RSI {round(rsi,1)} | {s}")
st.button("Refresh")
