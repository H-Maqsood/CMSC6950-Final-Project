from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)

def magnitude_depth_correlation(magnitudes, depths):
    """Compute Pearson correlation between magnitude and depth."""
    df = pd.DataFrame({
        "Magnitude": magnitudes,
        "Depth/km": depths
    }).dropna()

    if len(df) < 2:
        raise ValueError("At least two valid observations are required.")

    return df["Magnitude"].corr(df["Depth/km"])

if __name__ == "__main__":
    df = pd.read_csv(DATA_FILE)

    correlation = magnitude_depth_correlation(
        df["Magnitude"],
        df["Depth/km"]
    )

    print("Total earthquakes:", len(df))
    print(f"Minimum depth: {df['Depth/km'].min():.2f} km")
    print(f"Maximum depth: {df['Depth/km'].max():.2f} km")
    print(f"Mean depth: {df['Depth/km'].mean():.2f} km")
    print(f"Correlation between magnitude and depth: {correlation:.4f}")