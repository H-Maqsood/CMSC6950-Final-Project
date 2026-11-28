
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "src")
)

from monthly_analysis import (
    monthly_earthquake_counts,
    moving_average,
)


def test_monthly_counts():
    dates = [
        "2020-01-05",
        "2020-01-15",
        "2020-02-10",
    ]

    result = monthly_earthquake_counts(
        dates, "2020-01-01", "2020-03-31"
    )

    assert result.tolist() == [2, 1, 0]


def test_empty_months():
    dates = ["2020-01-10", "2020-03-20"]

    result = monthly_earthquake_counts(
        dates, "2020-01-01", "2020-03-31"
    )

    assert result.tolist() == [1, 0, 1]


def test_total_counts():
    dates = [
        "2020-01-05",
        "2020-02-10",
        "2020-02-20",
        "2020-03-15",
    ]

    result = monthly_earthquake_counts(
        dates, "2020-01-01", "2020-03-31"
    )

    assert result.sum() == 4


def test_moving_average():
    counts = pd.Series([10, 20, 30, 40, 50, 60])

    result = moving_average(counts, window=3)

    assert pd.isna(result.iloc[0])
    assert pd.isna(result.iloc[1])
    assert result.iloc[2] == pytest.approx(20.0)
    assert result.iloc[5] == pytest.approx(50.0)


def test_invalid_window():
    counts = pd.Series([10, 20, 30])

    with pytest.raises(ValueError):
        moving_average(counts, window=0)


def test_invalid_date_range():
    with pytest.raises(ValueError):
        monthly_earthquake_counts(
            ["2020-01-05"],
            "2020-03-31",
            "2020-01-01"
        )
