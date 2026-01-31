import os
import yaml
import pandas as pd

RAW_DATA_PATH = "data/raw_yaml/2024"
OUTPUT_PATH = "data/processed_csv/stocks"


def convert_yaml_to_csv():
    """
    Convert nested daily YAML files into symbol-wise CSV files.
    Uses 'Ticker' as stock symbol and 'date' from YAML content.
    """
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    stock_records = {}

    for month_folder in os.listdir(RAW_DATA_PATH):
        month_path = os.path.join(RAW_DATA_PATH, month_folder)

        if not os.path.isdir(month_path):
            continue

        for file_name in os.listdir(month_path):
            if not file_name.endswith(".yaml"):
                continue

            file_path = os.path.join(month_path, file_name)

            with open(file_path, "r", encoding="utf-8") as file:
                daily_data = yaml.safe_load(file)

            if not isinstance(daily_data, list):
                continue

            for record in daily_data:
                symbol = record.get("Ticker")

                if not symbol:
                    continue

                stock_entry = {
                    "date": record.get("date"),
                    "open": record.get("open"),
                    "high": record.get("high"),
                    "low": record.get("low"),
                    "close": record.get("close"),
                    "volume": record.get("volume"),
                }

                stock_records.setdefault(symbol, []).append(stock_entry)

    for symbol, records in stock_records.items():
        df = pd.DataFrame(records)

        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df.dropna(subset=["date"], inplace=True)
        df.sort_values("date", inplace=True)

        df.to_csv(f"{OUTPUT_PATH}/{symbol}.csv", index=False)

    print(f"CSV files created for {len(stock_records)} stocks.")


if __name__ == "__main__":
    convert_yaml_to_csv()
