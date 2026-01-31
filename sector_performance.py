import os
import pandas as pd

STOCK_PATH = "data/processed_csv/stocks"
SECTOR_PATH = "data/Sector_data - Sheet1.csv"


def normalize_symbol(symbol: str) -> str:
    """Normalize stock symbols for safe merging."""
    return (
        str(symbol)
        .upper()
        .strip()
        .replace(" ", "")
    )


def extract_symbol(symbol_text: str) -> str:
    """
    Extract actual ticker from sector file symbol column.
    Example: 'AXIS BANK: AXISBANK' -> 'AXISBANK'
    """
    if ":" in symbol_text:
        return symbol_text.split(":")[-1]
    return symbol_text


def calculate_sector_performance():
    sector_df = pd.read_csv(SECTOR_PATH)

    # Normalize column names
    sector_df.columns = sector_df.columns.str.strip().str.lower()

    # Rename Symbol column safely
    sector_df.rename(columns={"symbol": "raw_symbol"}, inplace=True)

    # Extract clean symbol
    sector_df["symbol"] = (
        sector_df["raw_symbol"]
        .apply(extract_symbol)
        .apply(normalize_symbol)
    )

    returns = []

    for file_name in os.listdir(STOCK_PATH):
        df = pd.read_csv(os.path.join(STOCK_PATH, file_name))

        yearly_return = (
            (df.iloc[-1]["close"] - df.iloc[0]["close"])
            / df.iloc[0]["close"]
        ) * 100

        symbol = normalize_symbol(file_name.replace(".csv", ""))

        returns.append(
            {
                "symbol": symbol,
                "yearly_return": yearly_return,
            }
        )

    returns_df = pd.DataFrame(returns)

    merged_df = returns_df.merge(sector_df, on="symbol", how="inner")

    sector_performance = (
        merged_df
        .groupby("sector", as_index=False)["yearly_return"]
        .mean()
        .sort_values("yearly_return", ascending=False)
    )

    return sector_performance


if __name__ == "__main__":
    df = calculate_sector_performance()
    print(df)
