
from pathlib import Path
import pandas as pd
import sqlite3

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR / "data" / "processed" / "retail_sales.csv"
)

DATABASE_FILE = (
    BASE_DIR / "data" / "processed" / "retail.db"
)

df = pd.read_csv(INPUT_FILE)

connection = sqlite3.connect(DATABASE_FILE)

df.to_sql(
    "retail_sales",
    connection,
    if_exists="replace",
    index=False
)

# Verify that the records were loaded
result = pd.read_sql_query(
    "SELECT COUNT(*) AS total_records FROM retail_sales",
    connection
)

print(result)

connection.close()

print("Data successfully loaded into SQLite.")
