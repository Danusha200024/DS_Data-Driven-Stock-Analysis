import os
import pandas as pd

DATA_PATH = "data/processed_csv/stocks"


def clean_stock_data():
    """Clean and validate stock CSV files."""
    for file_name in os.listdir(DATA_PATH):
        file_path = os.path.join(DATA_PATH, file_name)
        df = pd.read_csv(file_path)

        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values("date")
        df = df.drop_duplicates()
        df = df.dropna()

        df.to_csv(file_path, index=False)


if __name__ == "__main__":
    clean_stock_data()
    print("Stock data cleaned successfully.")
