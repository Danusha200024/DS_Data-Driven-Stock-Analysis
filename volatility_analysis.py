import os
import pandas as pd

DATA_PATH = "data/processed_csv/stocks"


def calculate_volatility():
    """Calculate volatility using standard deviation of daily returns."""
    volatility_data = []

    for file_name in os.listdir(DATA_PATH):
        df = pd.read_csv(os.path.join(DATA_PATH, file_name))
        df["daily_return"] = df["close"].pct_change()

        volatility = df["daily_return"].std()

        volatility_data.append(
            {
                "symbol": file_name.replace(".csv", ""),
                "volatility": volatility,
            }
        )

    return pd.DataFrame(volatility_data)


if __name__ == "__main__":
    vol_df = calculate_volatility()
    print(vol_df.sort_values("volatility", ascending=False).head(10))
