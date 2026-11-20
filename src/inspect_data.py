
from pathlib import Path

import pandas as pd


data_file = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "western_canada_earthquakes_2020_2025.txt"
)

df = pd.read_csv(data_file, sep="|")

print("Total earthquake records:", len(df))
print("\nColumns:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate event IDs:")
print(df["#EventID"].duplicated().sum())

print("\nMagnitude range:")
print("Minimum:", df["Magnitude"].min())
print("Maximum:", df["Magnitude"].max())

print("\nMagnitude types:")
print(df["MagType"].value_counts())

print("\nDate range:")
print("Earliest:", df["Time"].min())
print("Latest:", df["Time"].max())
# Identify records mentioning Alaska or the USA
locations = df["EventLocationName"].str.split("/").str[0]

us_events = locations.str.contains(
    r"\bAK\b|\bAlaska\b|\bUSA\b|\bUnited States\b",
    case=False,
    regex=True,
    na=False
)

print("\nRecords mentioning US locations:", us_events.sum())

print("\nSample US-related records:")
print(
    df.loc[
        us_events,
        ["Time", "Latitude", "Longitude", "Magnitude", "EventLocationName"]
    ].head(10).to_string(index=False)
)
# Check a narrower geographic study area
regional_events = df[
    df["Latitude"].between(48, 70)
    & df["Longitude"].between(-141, -114)
]

print("\nRecords in narrower geographic box:", len(regional_events))

print("\nRecords outside narrower box:", len(df) - len(regional_events))

# Test a smaller coastal Western Canada study area
coastal_events = df[
    df["Latitude"].between(49.5, 56)
    & df["Longitude"].between(-132, -122)
]

print("\nCoastal region records:", len(coastal_events))

print(
    "Records outside coastal region:",
    len(df) - len(coastal_events)
)

# Check locations mentioning Alaska
alaska_events = coastal_events[
    coastal_events["EventLocationName"].str.contains(
        r"\bAK\b|\bAlaska\b",
        case=False,
        regex=True,
        na=False
    )
]

print("Records mentioning Alaska:", len(alaska_events))
print("\nAlaska-related earthquake in coastal region:")

print(
    alaska_events[
        ["#EventID", "Time", "Latitude",
         "Longitude", "Magnitude", "EventLocationName"]
    ].to_string(index=False)
)