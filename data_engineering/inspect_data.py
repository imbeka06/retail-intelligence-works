
import pandas as pd

# STEP 1: Load the original Excel dataset
df = pd.read_excel("data/raw/Online Retail.xlsx")

# STEP 2: Display the first five records
print("\n========== FIRST FIVE RECORDS ==========")
print(df.head())

# STEP 3: Check the dataset dimensions
print("\n========== DATASET SHAPE ==========")
print(df.shape)

# STEP 4: Inspect column names and data types
print("\n========== DATASET INFORMATION ==========")
df.info()

# STEP 5: Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# STEP 6: Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

# STEP 7: Generate statistical summaries
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe(include="all"))

print("\nInspection completed.")
