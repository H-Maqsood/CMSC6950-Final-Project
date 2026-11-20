
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_2020_2025.txt"
)

OUTPUT_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)

# Read the original dataset
df = pd.read_csv(INPUT_FILE, sep="|")
original_count = len(df)

# Remove duplicate earthquake IDs
df = df.drop_duplicates(subset="#EventID")
after_duplicates = len(df)

# Convert timestamps to datetime
df["Time"] = pd.to_datetime(df["Time"], utc=True)

# Select the coastal Western Canada study region
df = df[
    df["Latitude"].between(49.5, 56)
    & df["Longitude"].between(-132, -122)
].copy()

after_region = len(df)

# Exclude the identified Alaska-related event
df = df[
    df["#EventID"] != "20211021.0331005"
].copy()

# Sort earthquakes chronologically
df = df.sort_values("Time")

# Save cleaned data
df.to_csv(OUTPUT_FILE, index=False)

print("Original records:", original_count)
print("After duplicate removal:", after_duplicates)
print("After geographic filtering:", after_region)
print("Final cleaned records:", len(df))
print("Cleaned file saved to:", OUTPUT_FILE)
