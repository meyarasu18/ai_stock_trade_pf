import numpy as np

returns = [

    0.02,
    -0.01,
    0.03,
    -0.02,
    0.01,
    0.04,
    -0.01
]

volatility = np.std(
    returns
)

print(
    "Portfolio Volatility:",
    round(
        volatility,
        4
    )
)