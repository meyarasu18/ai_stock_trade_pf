import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def preprocess_data(file_path):

    df = pd.read_csv(file_path)

    df.dropna(inplace=True)

    features = df[
        ['Open', 'High', 'Low', 'Close', 'Volume']
    ]

    scaler = MinMaxScaler()

    scaled_data = scaler.fit_transform(features)

    return scaled_data, scaler