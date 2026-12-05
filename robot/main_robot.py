# MAIN ROBOT - X-PRATZ ka Haath
# Kaam: Brain -> Robot -> History - Ek Coin pe Ek Baar Chalega
# MODE: PAPER - Asli Order nahi lagayega, sirf Likhega

from prediction.brain import predict
from robot.robot import robot_trade
from prediction.history import save_prediction

def run_robot(coin="BTCUSDT"):
    print(f"--- Robot Chal Raha Hai - {coin} ---")

    # 1. Brain se Signal
    p = predict(coin)
    print(f"Brain: {p['prediction']} | Score: {p['score']} | Price: {p['price']}")
    print(f"Wajah: {p['wajah']}")

    # 2. Robot ka Faisla
    r = robot_trade(p)
    print(f"Robot: {r['status']}")

    # 3. History me Save
    try:
        save_prediction(p['coin'], p['prediction'], p['price'], p['score'], p['wajah'])
        print("History me Save ho gaya")
    except Exception as e:
        print(f"History me error: {e}")

    return r

if __name__ == "__main__":
    # Test ke liye - Ek Coin
    run_robot("BTCUSDT")
    run_robot("WINUSDT")
