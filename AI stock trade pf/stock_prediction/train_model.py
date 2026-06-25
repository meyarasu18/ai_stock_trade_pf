import numpy as np
from lstm_model import build_model

X_train = np.random.rand(100, 60, 5)
y_train = np.random.rand(100)

model = build_model()

model.fit(
    X_train,
    y_train,
    epochs=5,
    batch_size=32
)

model.save("stock_prediction_model.keras")

print("Model Saved Successfully")