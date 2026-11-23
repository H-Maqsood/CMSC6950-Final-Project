
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from earthquake_energy import earthquake_energy


# Project directories
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)

FIGURES_DIR = PROJECT_DIR / "figures"
FIGURES_DIR.mkdir(exist_ok=True)


# Read the cleaned earthquake dataset
df = pd.read_csv(DATA_FILE)

# Convert timestamps into datetime values
df["Time"] = pd.to_datetime(df["Time"], utc=True)

# Calculate estimated energy for each earthquake
df["Energy"] = df["Magnitude"].apply(earthquake_energy)

# Create the figure
fig, ax = plt.subplots(figsize=(10, 5))

ax.scatter(
    df["Time"],
    df["Energy"],
    s=12,
    alpha=0.6,
    color="darkorange"
)

# Use a logarithmic scale for energy
ax.set_yscale("log")

# Add title and axis labels
ax.set_title(
    "Estimated Earthquake Energy in Coastal Western Canada (2020–2025)"
)
ax.set_xlabel("Date")
ax.set_ylabel("Estimated Energy (Joules, log scale)")

# Display only 2020–2025 on the x-axis
ax.set_xlim(
    pd.Timestamp("2020-01-01", tz="UTC"),
    pd.Timestamp("2026-01-01", tz="UTC")
)

ax.set_xticks(
    pd.date_range(
        "2020-01-01",
        "2025-01-01",
        freq="YS",
        tz="UTC"
    )
)

# Add grid
ax.grid(True, alpha=0.3)

# Adjust layout
fig.tight_layout()

# Save the figure
output_file = FIGURES_DIR / "earthquake_energy.png"
fig.savefig(output_file, dpi=300)

# Display the figure
plt.show()

print("Total earthquakes:", len(df))
print("Figure saved to:", output_file)
