
import sys
from pathlib import Path

import pytest

# Allow importing functions from src
sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "src")
)

from extreme_analysis import extreme_statistics


def test_extreme_count():
    magnitudes = [2.5, 3.0, 3.5, 4.0, 5.0]

    count, percentage = extreme_statistics(magnitudes, 4.0)

    assert count == 2
    assert percentage == pytest.approx(40.0)


def test_all_events_extreme():
    magnitudes = [4.0, 4.5, 5.0]

    count, percentage = extreme_statistics(magnitudes, 4.0)

    assert count == 3
    assert percentage == pytest.approx(100.0)


def test_no_events_extreme():
    magnitudes = [2.5, 3.0, 3.5]

    count, percentage = extreme_statistics(magnitudes, 5.0)

    assert count == 0
    assert percentage == pytest.approx(0.0)


def test_threshold_inclusive():
    magnitudes = [3.0, 4.0, 5.0]

    count, percentage = extreme_statistics(magnitudes, 4.0)

    assert count == 2


def test_empty_data():
    with pytest.raises(ValueError):
        extreme_statistics([], 4.0)
