
import sys
from pathlib import Path

import pytest

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "src")
)

from depth_analysis import magnitude_depth_correlation


def test_positive_correlation():
    magnitudes = [2, 3, 4, 5]
    depths = [5, 10, 15, 20]

    result = magnitude_depth_correlation(magnitudes, depths)

    assert result == pytest.approx(1.0)


def test_negative_correlation():
    magnitudes = [2, 3, 4, 5]
    depths = [20, 15, 10, 5]

    result = magnitude_depth_correlation(magnitudes, depths)

    assert result == pytest.approx(-1.0)


def test_no_correlation():
    magnitudes = [2, 3, 4, 5]
    depths = [10, 20, 20, 10]

    result = magnitude_depth_correlation(magnitudes, depths)

    assert result == pytest.approx(0.0)


def test_insufficient_data():
    with pytest.raises(ValueError):
        magnitude_depth_correlation([3], [10])
