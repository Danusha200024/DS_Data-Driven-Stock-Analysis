import os
import pandas as pd

DATA_PATH = "data/processed_csv/stocks"


def add_cumulative_returns():
    """Add cumulative return column to each stock CSV."""
    for file_name in os.listdir(DATA_PATH):
        file_path = os.path.join(DATA_PATH, file_name)
        df = pd.read_csv(file_path)

        df["daily_return"] = df["close"].pct_change()
        df["cumulative_return"] = (1 + df["daily_return"]).cumprod() - 1

        df.to_csv(file_path, index=False)


if __name__ == "__main__":
    add_cumulative_returns()
    print("Cumulative returns calculated successfully.")
