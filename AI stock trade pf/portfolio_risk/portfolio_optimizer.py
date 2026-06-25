def optimize_portfolio(portfolio):

    recommendations = []

    for stock in portfolio:

        if stock["weight"] > 40:

            recommendations.append(

                f"Reduce exposure in {stock['stock']}"

            )

    return recommendations


portfolio = [

    {
        "stock": "TCS",
        "weight": 45
    },

    {
        "stock": "Reliance",
        "weight": 30
    },

    {
        "stock": "HDFC Bank",
        "weight": 25
    }
]

result = optimize_portfolio(
    portfolio
)

for rec in result:

    print(rec)