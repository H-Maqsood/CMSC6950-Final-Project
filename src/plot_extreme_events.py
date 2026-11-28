
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from extreme_analysis import extreme_statistics


PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)

FIGURES_DIR = PROJECT_DIR / "figures"
FIGURES_DIR.mkdir(exist_ok=True)

# Load cleaned earthquake data
df = pd.read_csv(DATA_FILE)

# Magnitude thresholds for sensitivity analysis
thresholds = [3.0, 3.5, 4.0, 4.5, 5.0]

counts = []
percentages = []

# Calculate statistics for each threshold
for threshold in thresholds:
    count, percentage = extreme_statistics(
        df["Magnitude"], threshold
    )

    counts.append(count)
    percentages.append(percentage)

# Create bar chart
fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.bar(
    [f"M ≥ {t:.1f}" for t in thresholds],
    counts,
    color="steelblue",
    width=0.6
)

# Display count and percentage above each bar
for bar, count, percentage in zip(
    bars, counts, percentages
):
    ax.annotate(
        f"{count}\n({percentage:.2f}%)",
        xy=(bar.get_x() + bar.get_width() / 2,
            bar.get_height()),
        xytext=(0, 5),
        textcoords="offset points",
        ha="center",
        va="bottom",
        fontsize=9
    )

ax.set_title(
    "Earthquake Frequency Above Magnitude Thresholds (2020–2025)"
)
ax.set_xlabel("Magnitude Threshold")
ax.set_ylabel("Number of Earthquakes")

ax.set_ylim(0, max(counts) * 1.15)
ax.grid(axis="y", alpha=0.3)
ax.set_axisbelow(True)

fig.tight_layout()

# Save figure
output_file = FIGURES_DIR / "extreme_earthquakes.png"
fig.savefig(output_file, dpi=300)

plt.show()

print("Figure saved to:", output_file)
