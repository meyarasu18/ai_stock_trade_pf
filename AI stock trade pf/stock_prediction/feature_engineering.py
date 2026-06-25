import pandas as pd
import ta

def create_features(df):

    df['RSI'] = ta.momentum.RSIIndicator(
        df['Close']
    ).rsi()

    df['MA20'] = df['Close'].rolling(
        window=20
    ).mean()

    df['MACD'] = ta.trend.MACD(
        df['Close']
    ).macd()

    return df