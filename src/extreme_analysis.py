
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)


def extreme_statistics(magnitudes, threshold):
    """Calculate count and percentage of events above a threshold."""
    magnitudes = pd.Series(magnitudes).dropna()

    total = len(magnitudes)

    if total == 0:
        raise ValueError("Magnitude data cannot be empty.")

    count = int((magnitudes >= threshold).sum())
    percentage = 100 * count / total

    return count, percentage


if __name__ == "__main__":
    # Load the cleaned earthquake data
    df = pd.read_csv(DATA_FILE)

    thresholds = [3.0, 3.5, 4.0, 4.5, 5.0]

    print("Total earthquakes:", len(df))
    print("\nExtreme earthquake statistics:")
    print("-" * 40)
    print(f"{'Threshold':<12}{'Count':<12}{'Percentage'}")

    for threshold in thresholds:
        count, percentage = extreme_statistics(
            df["Magnitude"], threshold
        )

        print(
            f"M >= {threshold:<7}"
            f"{count:<12}"
            f"{percentage:.2f}%"
        )
