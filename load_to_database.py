import pandas as pd
from sqlalchemy import create_engine

DB_URL = "sqlite:///database/nifty50.db"
CSV_PATH = "data/processed_csv/master_stock_data.csv"

def load_data():
    engine = create_engine(DB_URL)
    df = pd.read_csv(CSV_PATH)
    df.to_sql("nifty50_stock_data", engine, if_exists="replace",
              index=False, chunksize=1000)
    print("Data loaded into SQL database")

if __name__ == "__main__":
    load_data()
