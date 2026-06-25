import tensorflow as tf

Sequential = tf.keras.models.Sequential
LSTM = tf.keras.layers.LSTM
Dense = tf.keras.layers.Dense

def build_model():

    model = Sequential()

    model.add(
        LSTM(
            50,
            return_sequences=True,
            input_shape=(60, 5)
        )
    )

    model.add(LSTM(50))

    model.add(Dense(25))
    model.add(Dense(1))

    model.compile(
        optimizer='adam',
        loss='mse'
    )

    return model