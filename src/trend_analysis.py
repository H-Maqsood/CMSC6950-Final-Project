
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import linregress

from monthly_analysis import monthly_earthquake_counts


PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)


def calculate_trend(counts):
    """Fit a linear trend to monthly earthquake counts.

    Returns slope, p-value, and R-squared.
    """
    values = np.asarray(counts, dtype=float)

    if len(values) < 3:
        raise ValueError("At least three months are required.")

    if not np.all(np.isfinite(values)):
        raise ValueError("Counts must contain finite values.")

    months = np.arange(len(values))

    result = linregress(months, values)

    return result.slope, result.pvalue, result.rvalue**2


if __name__ == "__main__":
    # Load earthquake data
    df = pd.read_csv(DATA_FILE)

    # Calculate monthly counts
    counts = monthly_earthquake_counts(
        df["Time"],
        "2020-01-01",
        "2025-12-31"
    )

    # Linear regression
    slope, p_value, r_squared = calculate_trend(counts)

    print("Statistical Trend Analysis (2020–2025)")
    print("-" * 45)

    print("Number of months:", len(counts))
    print("Total earthquakes:", counts.sum())

    print(f"\nRegression slope: {slope:.4f} earthquakes/month²")
    print(f"P-value: {p_value:.6f}")
    print(f"R-squared: {r_squared:.4f}")

    if p_value < 0.05:
        print("\nResult: Statistically significant linear trend.")
    else:
        print("\nResult: No statistically significant linear trend.")

    # Check sensitivity to the largest monthly spike
    peak_month = counts.idxmax()
    counts_without_peak = counts.copy()
    counts_without_peak.loc[peak_month] = np.nan

    valid = counts_without_peak.notna()
    original_month_indices = np.arange(len(counts))[valid]

    sensitivity = linregress(
        original_month_indices,
        counts_without_peak[valid].to_numpy()
    )

    print("\nSensitivity check:")
    print("Excluded peak month:", peak_month)
    print(f"Slope without peak: {sensitivity.slope:.4f}")
    print(f"P-value without peak: {sensitivity.pvalue:.6f}")
