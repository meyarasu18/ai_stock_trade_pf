def calculate_risk(portfolio):

    total_investment = sum(
        stock["investment"]
        for stock in portfolio
    )

    weighted_risk = 0

    for stock in portfolio:

        weight = (
            stock["investment"]
            / total_investment
        )

        weighted_risk += (
            weight
            * stock["risk_score"]
        )

    return round(
        weighted_risk,
        2
    )


portfolio = [

    {
        "stock": "TCS",
        "investment": 420000,
        "risk_score": 20
    },

    {
        "stock": "Reliance",
        "investment": 320000,
        "risk_score": 40
    },

    {
        "stock": "HDFC Bank",
        "investment": 260000,
        "risk_score": 30
    }
]

risk = calculate_risk(
    portfolio
)

print(
    "Portfolio Risk Score:",
    risk
)