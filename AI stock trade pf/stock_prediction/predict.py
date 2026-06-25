from tensorflow.keras.models import load_model
import numpy as np

model = load_model("stock_prediction_model.keras",)

X_test = np.random.rand(1, 60, 5)

prediction = model.predict(X_test)

print("Predicted Value:", prediction[0][0])