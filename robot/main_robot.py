import sys
sys.path.append('../prediction')
from brain import predict
from robot import robot_trade
from history import save_prediction

coin = "BTCUSDT"
result = predict(coin)

# Brain -> Robot
order = robot_trade(result["price"], result["prediction"], result["score"])

print(f"Coin: {coin} | Price: {result['price']} | Score: {result['score']}")
print(f"Robot Faisla: {order}")

# History me Robot ka Faisla bhi Save
result["robot_order"] = order
save_prediction(result)
