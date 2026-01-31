import os
import pandas as pd

STOCKS_PATH = "data/processed_csv/stocks"
OUTPUT_PATH = "data/processed_csv/master_stock_data.csv"


def create_master_dataset():
    all_dfs = []

    for file in os.listdir(STOCKS_PATH):
        if file.endswith(".csv"):
            file_path = os.path.join(STOCKS_PATH, file)
            df = pd.read_csv(file_path)

            symbol = file.replace(".csv", "")
            df["symbol"] = symbol

            all_dfs.append(df)

    master_df = pd.concat(all_dfs, ignore_index=True)
    master_df.to_csv(OUTPUT_PATH, index=False)

    print("Master dataset created successfully!")


if __name__ == "__main__":
    create_master_dataset()
