import time

trades = [
    10000,
    25000,
    1500000,
    30000
]

for trade in trades:

    print(
        f"Monitoring Trade: ₹{trade}"
    )

    if trade > 1000000:

        print(
            "ALERT: Suspicious Trade Detected"
        )

    time.sleep(1)