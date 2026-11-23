
import sys
from pathlib import Path

import pytest

# Allow importing Python files from the src folder
sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "src")
)

from earthquake_energy import earthquake_energy


def test_energy_magnitude_0():
    """Check the energy calculation for magnitude 0."""
    assert earthquake_energy(0) == pytest.approx(10**4.8)


def test_energy_magnitude_3():
    """Check the energy calculation for magnitude 3."""
    assert earthquake_energy(3) == pytest.approx(10**9.3)


def test_energy_magnitude_5():
    """Check the energy calculation for magnitude 5."""
    assert earthquake_energy(5) == pytest.approx(10**12.3)


def test_energy_increases_with_magnitude():
    """A larger magnitude should produce more energy."""
    assert earthquake_energy(6) > earthquake_energy(5)


def test_energy_ratio():
    """A one-unit magnitude increase multiplies energy by 10**1.5."""
    ratio = earthquake_energy(6) / earthquake_energy(5)
    assert ratio == pytest.approx(10**1.5)
