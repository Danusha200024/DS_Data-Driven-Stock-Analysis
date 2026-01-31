import os
import pandas as pd

DATA_PATH = "data/processed_csv/stocks"


def calculate_monthly_returns():
    """Calculate monthly top 5 gainers and losers."""
    all_monthly_data = []

    for file_name in os.listdir(DATA_PATH):
        df = pd.read_csv(os.path.join(DATA_PATH, file_name))
        df["date"] = pd.to_datetime(df["date"])
        df["month"] = df["date"].dt.to_period("M")

        monthly = df.groupby("month").agg(
            first_close=("close", "first"),
            last_close=("close", "last"),
        )

        monthly["monthly_return"] = (
            (monthly["last_close"] - monthly["first_close"])
            / monthly["first_close"]
        ) * 100

        monthly["symbol"] = file_name.replace(".csv", "")
        all_monthly_data.append(monthly.reset_index())

    final_df = pd.concat(all_monthly_data)
    return final_df


if __name__ == "__main__":
    monthly_df = calculate_monthly_returns()

    print("Top 5 Monthly Gainers")
    print(
        monthly_df.sort_values(
            ["month", "monthly_return"],
            ascending=[True, False],
        ).groupby("month").head(5)
    )

    print("\nTop 5 Monthly Losers")
    print(
        monthly_df.sort_values(
            ["month", "monthly_return"]
        ).groupby("month").head(5)
    )
