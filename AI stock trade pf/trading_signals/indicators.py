import pandas as pd
import ta

def calculate_indicators(df):

    df['RSI'] = ta.momentum.RSIIndicator(
        df['Close']
    ).rsi()

    df['MACD'] = ta.trend.MACD(
        df['Close']
    ).macd()

    df['MA20'] = df['Close'].rolling(
        window=20
    ).mean()

    return df