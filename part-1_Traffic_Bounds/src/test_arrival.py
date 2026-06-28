# [[file:../../../org/projects.org::*Arrival Tests (test_/arrival.py)][Arrival Tests (test_/arrival.py):1]]
from arrival import Periodic, Poisson
import pytest

def test_periodic_pattern():
    assert list(Periodic(interval=3, units=1).stream(10)) == [1, 0, 0, 1, 0, 0, 1, 0, 0, 1]
    assert list(Periodic(interval=6, units=2).stream(12)) == [2, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0]

def test_rate_matches():
    s = list(Periodic(interval=3, units=1).stream(3000))
    assert abs(sum(s) / len(s) - 1/3) < 0.01

def test_interval_zero_raises():
    with pytest.raises(AssertionError):
        list(Periodic(interval=0).stream(5))

def test_poisson_rate_matches():
    s = list(Poisson(rate=0.3, seed=42).stream(20000))
    assert abs(sum(s) / len(s) - 0.3) < 0.02        # law of large numbers

def test_poisson_reproducible():
    a = list(Poisson(rate=0.3, seed=42).stream(100))
    b = list(Poisson(rate=0.3, seed=42).stream(100))
    assert a == b                                   # same seed -> same stream
def test_poisson_seeds_differ():
    a = list(Poisson(rate=0.3, seed=1).stream(200))
    b = list(Poisson(rate=0.3, seed=2).stream(200))
    assert a != b                                   # different seeds differ (a.s.)
# Arrival Tests (test_/arrival.py):1 ends here
