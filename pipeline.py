import pandas as pd
import os

# -----------------------------
# Paths
# -----------------------------
RAW_PATH = "data/raw/raw_data.csv"
PROCESSED_DIR = "data/processed"
PROCESSED_PATH = os.path.join(PROCESSED_DIR, "processed_data.csv")

# -----------------------------
# Make sure processed folder exists
# -----------------------------
os.makedirs(PROCESSED_DIR, exist_ok=True)

# -----------------------------
# Load raw data
# -----------------------------
print("📥 Loading raw data...")
df = pd.read_csv(RAW_PATH)

print("\nRaw data preview:")
print(df.head())

# -----------------------------
# Data cleaning
# -----------------------------
print("\n🧹 Cleaning data...")

# Convert sales to numeric (handle missing values)
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

# Fill missing sales with 0
df["sales"] = df["sales"].fillna(0)

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# -----------------------------
# Data processing
# -----------------------------
print("\n⚙️ Processing data...")

summary = (
    df.groupby("date")["sales"]
    .sum()
    .reset_index()
    .rename(columns={"sales": "total_sales"})
)

# -----------------------------
# Save processed data
# -----------------------------
summary.to_csv(PROCESSED_PATH, index=False)

print("\n✅ Pipeline finished successfully!")
print("📁 Saved to:", PROCESSED_PATH)

print("\nProcessed data preview:")
print(summary.head())
