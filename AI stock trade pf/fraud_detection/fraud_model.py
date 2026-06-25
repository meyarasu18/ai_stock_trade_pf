def fraud_score(trade_value):

    if trade_value > 1000000:
        return 95, "HIGH"

    elif trade_value > 500000:
        return 70, "MEDIUM"

    else:
        return 20, "LOW"


trade_value = 1500000

score, risk = fraud_score(
    trade_value
)

print("Fraud Score:", score)
print("Risk Level:", risk)