def generate_signal(rsi, macd):

    if rsi < 30 and macd > 0:
        return "BUY"

    elif rsi > 70 and macd < 0:
        return "SELL"

    else:
        return "HOLD"