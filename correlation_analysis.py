import os
import pandas as pd

DATA_PATH = "data/processed_csv/stocks"


def calculate_correlation():
    """Calculate correlation matrix of stock closing prices."""
    price_df = pd.DataFrame()

    for file_name in os.listdir(DATA_PATH):
        df = pd.read_csv(os.path.join(DATA_PATH, file_name))
        price_df[file_name.replace(".csv", "")] = df["close"]

    return price_df.corr()


if __name__ == "__main__":
    correlation_matrix = calculate_correlation()
    print(correlation_matrix)
