def confidence_score(rsi, macd):

    score = 50

    if rsi < 30:
        score += 20

    if macd > 0:
        score += 20

    return min(score, 100)