
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from monthly_analysis import (
    monthly_earthquake_counts,
    moving_average,
)


# Project directories
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)

FIGURES_DIR = PROJECT_DIR / "figures"
FIGURES_DIR.mkdir(exist_ok=True)


# Read cleaned earthquake data
df = pd.read_csv(DATA_FILE)

# Calculate monthly counts and moving average
counts = monthly_earthquake_counts(
    df["Time"],
    "2020-01-01",
    "2025-12-31"
)

average_6m = moving_average(counts, window=6)

# Convert monthly periods to dates for plotting
dates = counts.index.to_timestamp()

# Create the figure
fig, ax = plt.subplots(figsize=(10, 5))

# Monthly earthquake counts
ax.plot(
    dates,
    counts.values,
    color="steelblue",
    linewidth=1.5,
    marker="o",
    markersize=3,
    label="Monthly earthquake count"
)

# Six-month moving average
ax.plot(
    dates,
    average_6m.values,
    color="darkorange",
    linewidth=2.5,
    label="6-month moving average"
)

# Mark the month with the highest count
peak_month = counts.idxmax()
peak_count = counts.max()
peak_date = peak_month.to_timestamp()

ax.scatter(
    peak_date,
    peak_count,
    color="darkred",
    s=55,
    zorder=5
)

ax.annotate(
    f"{peak_month}: {peak_count} events",
    xy=(peak_date, peak_count),
    xytext=(-115, -35),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->", color="darkred"),
    fontsize=9
)

# Titles and labels
ax.set_title(
    "Monthly Earthquake Frequency in Coastal Western Canada (2020–2025)"
)
ax.set_xlabel("Date")
ax.set_ylabel("Number of Earthquakes")

# Set the date range
ax.set_xlim(
    pd.Timestamp("2020-01-01"),
    pd.Timestamp("2026-01-01")
)

ax.set_xticks(
    pd.date_range("2020-01-01", "2025-01-01", freq="YS")
)

# Appearance
ax.grid(True, alpha=0.3)
ax.legend()

fig.tight_layout()

# Save figure
output_file = FIGURES_DIR / "monthly_earthquake_frequency.png"
fig.savefig(output_file, dpi=300)

plt.show()

print("Total months:", len(counts))
print("Total earthquakes:", counts.sum())
print("Peak month:", peak_month)
print("Peak monthly count:", peak_count)
print("Figure saved to:", output_file)
