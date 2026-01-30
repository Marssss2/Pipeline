import pandas as pd
import os
import logging
from datetime import datetime
import shutil

# =============================
# BASE DIRECTORY (safe kahit saan ka mag-run)
# =============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RAW_DIR = os.path.join(BASE_DIR, "data")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
ARCHIVE_DIR = os.path.join(BASE_DIR, "data", "archive")
LOG_DIR = os.path.join(BASE_DIR, "logs")

REQUIRED_COLUMNS = {"id", "name", "date", "sales"}

# =============================
# CREATE FOLDERS IF NOT EXIST
# =============================
for folder in [RAW_DIR, PROCESSED_DIR, ARCHIVE_DIR, LOG_DIR]:
    os.makedirs(folder, exist_ok=True)

# =============================
# LOGGING SETUP (NO EMOJI)
# =============================
log_file = os.path.join(LOG_DIR, "pipeline.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logging.info("Pipeline started")

# =============================
# FUNCTIONS
# =============================
def validate_columns(df, filename):
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"{filename} missing columns: {missing}")

def process_file(filepath):
    filename = os.path.basename(filepath)
    logging.info(f"Processing file: {filename}")

    df = pd.read_csv(filepath)

    validate_columns(df, filename)

    # Cleaning
    df["sales"] = pd.to_numeric(df["sales"], errors="coerce").fillna(0)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df = df.dropna(subset=["date"])

    # Aggregation
    summary = (
        df.groupby("date")["sales"]
        .sum()
        .reset_index()
        .rename(columns={"sales": "total_sales"})
    )

    # Save output
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"processed_{timestamp}.csv"
    output_path = os.path.join(PROCESSED_DIR, output_file)

    summary.to_csv(output_path, index=False)
    logging.info(f"Saved processed file: {output_file}")

    # Archive raw file
    archive_path = os.path.join(ARCHIVE_DIR, filename)
    shutil.move(filepath, archive_path)
    logging.info(f"Archived raw file: {filename}")

def run_pipeline():
    csv_files = [f for f in os.listdir(RAW_DIR) if f.endswith(".csv")]

    if not csv_files:
        logging.info("No CSV files found in raw folder")
        return

    for csv_file in csv_files:
        try:
            process_file(os.path.join(RAW_DIR, csv_file))
        except Exception as e:
            logging.error(f"Failed processing {csv_file}: {e}")

# =============================
# RUN
# =============================
if __name__ == "__main__":
    run_pipeline()
    logging.info("Pipeline finished")
#HAHAHAHAHAH