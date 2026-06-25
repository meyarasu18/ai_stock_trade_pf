import pandas as pd

def fetch_news():

    news = [
        "TCS reports record quarterly profits",
        "Infosys stock falls after weak guidance",
        "Reliance announces major expansion plan",
        "Market remains stable amid global uncertainty",
        "Banking sector shows strong growth"
    ]

    return pd.DataFrame(
        {"News": news}
    )

if __name__ == "__main__":

    df = fetch_news()

    print(df)