
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# Project directories
PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)

FIGURES_DIR = PROJECT_DIR / "figures"
FIGURES_DIR.mkdir(exist_ok=True)


# Load cleaned earthquake data
df = pd.read_csv(DATA_FILE)

magnitudes = df["Magnitude"].dropna()

# Calculate descriptive statistics
mean_magnitude = magnitudes.mean()
median_magnitude = magnitudes.median()
max_magnitude = magnitudes.max()

print("Total earthquakes:", len(magnitudes))
print(f"Mean magnitude: {mean_magnitude:.2f}")
print(f"Median magnitude: {median_magnitude:.2f}")
print(f"Maximum magnitude: {max_magnitude:.2f}")

# Create histogram bins of width 0.25
bins = np.arange(
    2.5,
    max_magnitude + 0.5,
    0.25
)

# Create figure
fig, ax = plt.subplots(figsize=(10, 5))

ax.hist(
    magnitudes,
    bins=bins,
    color="steelblue",
    edgecolor="white",
    alpha=0.85
)

# Show mean and median magnitudes
ax.axvline(
    mean_magnitude,
    color="darkred",
    linestyle="--",
    linewidth=2,
    label=f"Mean = {mean_magnitude:.2f}"
)

ax.axvline(
    median_magnitude,
    color="darkgreen",
    linestyle=":",
    linewidth=2,
    label=f"Median = {median_magnitude:.2f}"
)

# Labels and title
ax.set_title(
    "Earthquake Magnitude Distribution in Coastal Western Canada (2020–2025)"
)
ax.set_xlabel("Earthquake Magnitude")
ax.set_ylabel("Number of Earthquakes")

ax.grid(axis="y", alpha=0.3)
ax.set_axisbelow(True)
ax.legend()

fig.tight_layout()

# Save the figure
output_file = FIGURES_DIR / "magnitude_distribution.png"
fig.savefig(output_file, dpi=300)

plt.show()

print("Figure saved to:", output_file)
