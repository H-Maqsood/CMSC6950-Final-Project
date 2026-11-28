from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from depth_analysis import magnitude_depth_correlation

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)

FIGURES_DIR = PROJECT_DIR / "figures"
FIGURES_DIR.mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_FILE)

# Remove missing values just in case
df = df[["Magnitude", "Depth/km"]].dropna()

# Compute correlation
correlation = magnitude_depth_correlation(
    df["Magnitude"],
    df["Depth/km"]
)

# Create figure
fig, ax = plt.subplots(figsize=(10, 5))

ax.scatter(
    df["Depth/km"],
    df["Magnitude"],
    s=18,
    alpha=0.55,
    color="purple"
)

ax.set_title(
    "Earthquake Magnitude vs. Depth in Coastal Western Canada (2020–2025)"
)
ax.set_xlabel("Depth (km)")
ax.set_ylabel("Earthquake Magnitude")

ax.grid(True, alpha=0.3)

# Add correlation text on plot
ax.text(
    0.02,
    0.95,
    f"Correlation = {correlation:.4f}",
    transform=ax.transAxes,
    ha="left",
    va="top",
    fontsize=10,
    bbox=dict(facecolor="white", alpha=0.8, edgecolor="gray")
)

fig.tight_layout()

# Save figure
output_file = FIGURES_DIR / "magnitude_vs_depth.png"
fig.savefig(output_file, dpi=300)

plt.show()

print("Total earthquakes:", len(df))
print(f"Correlation between magnitude and depth: {correlation:.4f}")
print("Figure saved to:", output_file)