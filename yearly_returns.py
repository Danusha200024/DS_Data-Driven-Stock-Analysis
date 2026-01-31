import os
import pandas as pd

DATA_PATH = "data/processed_csv/stocks"


def calculate_yearly_returns():
    """Calculate yearly return for each stock."""
    results = []

    for file_name in os.listdir(DATA_PATH):
        df = pd.read_csv(os.path.join(DATA_PATH, file_name))
        first_close = df.iloc[0]["close"]
        last_close = df.iloc[-1]["close"]

        yearly_return = ((last_close - first_close) / first_close) * 100

        results.append(
            {
                "symbol": file_name.replace(".csv", ""),
                "yearly_return": yearly_return,
            }
        )

    return pd.DataFrame(results)


if __name__ == "__main__":
    returns_df = calculate_yearly_returns()

    print("Top 10 Gainers")
    print(returns_df.sort_values(
        "yearly_return", ascending=False).head(10))

    print("\nTop 10 Losers")
    print(returns_df.sort_values("yearly_return").head(10))
