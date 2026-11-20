
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# Project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Cleaned earthquake dataset
DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)

# Folder for saving figures
FIGURES_DIR = PROJECT_DIR / "figures"
FIGURES_DIR.mkdir(exist_ok=True)

# Read the cleaned earthquake data
df = pd.read_csv(DATA_FILE)

# Convert earthquake timestamps to datetime
df["Time"] = pd.to_datetime(df["Time"], utc=True)

# Create the scatter plot
fig, ax = plt.subplots(figsize=(10, 5))

ax.scatter(
    df["Time"],
    df["Magnitude"],
    s=12,
    alpha=0.6,
    color="steelblue"
)

# Add title and axis labels
ax.set_title(
    "Earthquake Magnitudes in Coastal Western Canada (2020–2025)"
)
ax.set_xlabel("Date")
ax.set_ylabel("Earthquake Magnitude")

# Set the date range from 2020 through 2025
ax.set_xlim(
    pd.Timestamp("2020-01-01", tz="UTC"),
    pd.Timestamp("2026-01-01", tz="UTC")
)

# Display only the years 2020 to 2025
ax.set_xticks(
    pd.date_range(
        "2020-01-01",
        "2025-01-01",
        freq="YS",
        tz="UTC"
    )
)

# Add grid lines
ax.grid(True, alpha=0.3)

# Adjust layout
fig.tight_layout()

# Save the figure
output_file = FIGURES_DIR / "earthquake_magnitudes.png"
fig.savefig(output_file, dpi=300)

# Display the figure
plt.show()

print("Figure saved to:", output_file)
