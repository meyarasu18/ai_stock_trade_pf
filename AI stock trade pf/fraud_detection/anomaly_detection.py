from sklearn.ensemble import IsolationForest
import pandas as pd

trade_data = pd.DataFrame({
    "trade_value": [
        10000,
        15000,
        12000,
        18000,
        500000
    ]
})

model = IsolationForest(
    contamination=0.1,
    random_state=42
)

trade_data["anomaly"] = model.fit_predict(
    trade_data[["trade_value"]]
)

print(trade_data)