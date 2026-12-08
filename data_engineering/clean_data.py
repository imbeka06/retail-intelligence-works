
from pathlib import Path
import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = BASE_DIR / "data" / "raw" / "Online Retail.xlsx"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

# Create output directory if it does not exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Loading original dataset...")

df = pd.read_excel(RAW_FILE)

print("Original rows:", len(df))

# STEP 1: Standardise column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# STEP 2: Remove exact duplicate records
duplicates = df.duplicated().sum()

df = df.drop_duplicates()

print("Duplicates removed:", duplicates)

# STEP 3: Convert data types
df["invoicedate"] = pd.to_datetime(
    df["invoicedate"],
    errors="coerce"
)

df["quantity"] = pd.to_numeric(
    df["quantity"],
    errors="coerce"
)

df["unitprice"] = pd.to_numeric(
    df["unitprice"],
    errors="coerce"
)

# STEP 4: Remove rows missing essential fields
required_columns = [
    "invoiceno",
    "stockcode",
    "invoicedate",
    "quantity",
    "unitprice"
]

before = len(df)

df = df.dropna(subset=required_columns)

print("Rows removed for missing essential fields:",
      before - len(df))

# STEP 5: Handle missing descriptive information
df["description"] = df["description"].fillna("UNKNOWN")

df["country"] = df["country"].fillna("UNKNOWN")

# We deliberately retain missing CustomerID values.

# STEP 6: Identify cancellations
df["is_cancellation"] = (
    df["invoiceno"]
    .astype(str)
    .str.upper()
    .str.startswith("C")
)

# STEP 7: Identify non-positive quantities and prices
df["is_nonpositive_quantity"] = df["quantity"] <= 0

df["is_nonpositive_unit_price"] = df["unitprice"] <= 0

# STEP 8: Calculate transaction-line revenue
df["line_revenue"] = (
    df["quantity"] * df["unitprice"]
)

# STEP 9: Save cleaned transaction events
output_file = OUTPUT_DIR / "retail_cleaned.csv"

df.to_csv(output_file, index=False)

print("\n========== CLEANING SUMMARY ==========")

print("Original records:", 541909)
print("Records after cleaning:", len(df))

print("Cancellation records:", df["is_cancellation"].sum())

print("Non-positive quantity records:",
      df["is_nonpositive_quantity"].sum())

print("Missing CustomerID records:",
      df["customerid"].isna().sum())

print("\nCleaned dataset saved to:")
print(output_file)

print("\nCleaning completed successfully.")
