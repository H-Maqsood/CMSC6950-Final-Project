
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR / "data"
    / "western_canada_earthquakes_clean.csv"
)


def monthly_earthquake_counts(dates, start_date, end_date):
    """Count earthquakes for each month within a date range.

    Months with no earthquakes are included with a count of zero.
    """
    dates = pd.to_datetime(pd.Series(dates), utc=True)

    start = pd.Timestamp(start_date, tz="UTC")
    end = pd.Timestamp(end_date, tz="UTC")

    if start > end:
        raise ValueError("Start date must not be after end date.")

    # Convert timestamps to monthly periods
    months = dates.dt.tz_localize(None).dt.to_period("M")

    # Count earthquakes occurring within the selected months
    month_range = pd.period_range(
        start=start.tz_localize(None),
        end=end.tz_localize(None),
        freq="M"
    )

    counts = months.value_counts().reindex(
        month_range, fill_value=0
    )

    return counts.sort_index()


def moving_average(counts, window=6):
    """Calculate a moving average of monthly earthquake counts."""
    if window < 1:
        raise ValueError("Window must be at least 1.")

    return counts.rolling(
        window=window,
        min_periods=window
    ).mean()


if __name__ == "__main__":
    df = pd.read_csv(DATA_FILE)

    counts = monthly_earthquake_counts(
        df["Time"],
        "2020-01-01",
        "2025-12-31"
    )

    averages = moving_average(counts, window=6)

    print("Number of months:", len(counts))
    print("Total earthquakes:", counts.sum())

    print("\nFirst six months:")
    print(counts.head(6))

    print("\nLast six months:")
    print(counts.tail(6))

    print("\nMaximum monthly count:", counts.max())
    print("Month with highest count:", counts.idxmax())

    print("\nSix-month moving average:")
    print(averages.dropna().head())
