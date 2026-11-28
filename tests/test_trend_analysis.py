
import sys
from pathlib import Path

import pytest

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "src")
)

from trend_analysis import calculate_trend


def test_positive_trend():
    counts = [2, 4, 6, 8, 10]

    slope, p_value, r_squared = calculate_trend(counts)

    assert slope == pytest.approx(2.0)
    assert r_squared == pytest.approx(1.0)
    assert p_value < 0.05


def test_negative_trend():
    counts = [10, 8, 6, 4, 2]

    slope, p_value, r_squared = calculate_trend(counts)

    assert slope == pytest.approx(-2.0)
    assert r_squared == pytest.approx(1.0)
    assert p_value < 0.05


def test_no_trend():
    counts = [5, 5, 5, 5, 5]

    slope, p_value, r_squared = calculate_trend(counts)

    assert slope == pytest.approx(0.0)


def test_insufficient_data():
    with pytest.raises(ValueError):
        calculate_trend([5, 10])


def test_invalid_values():
    with pytest.raises(ValueError):
        calculate_trend([5, float("nan"), 10])
