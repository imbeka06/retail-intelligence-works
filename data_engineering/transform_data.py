
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR / "data" / "processed" / "retail_cleaned.csv"
)

OUTPUT_DIR = BASE_DIR / "data" / "processed"

df = pd.read_csv(INPUT_FILE)

# Convert date back to datetime
df["invoicedate"] = pd.to_datetime(df["invoicedate"])

# STEP 1: Create date dimensions
df["invoice_day"] = df["invoicedate"].dt.date

df["invoice_month"] = (
    df["invoicedate"].dt.to_period("M").astype(str)
)

# STEP 2: Create the introductory sales dataset
sales = df[
    (~df["is_cancellation"]) &
    (df["quantity"] > 0) &
    (df["unitprice"] > 0)
].copy()

# STEP 3: Save the output
output_file = OUTPUT_DIR / "retail_sales.csv"

sales.to_csv(output_file, index=False)

print("Transformation completed.")

print("Total cleaned records:", len(df))

print("Positive sales records:", len(sales))

print("\nSales dataset preview:")
print(sales.head())

print("\nSaved to:", output_file)
