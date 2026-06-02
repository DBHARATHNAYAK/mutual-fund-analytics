import os
import pandas as pd

RAW_DIR = "data/raw"

csv_files = [f for f in os.listdir(RAW_DIR) if f.endswith(".csv")]

for file_name in csv_files:

    path = os.path.join(RAW_DIR, file_name)

    df = pd.read_csv(path)

    print("=" * 60)
    print(f"File: {file_name}")
    print("Shape:", df.shape)
    print("\nDtypes:\n", df.dtypes)
    print("\nHead:\n", df.head())
    print("\nMissing values:\n", df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
    