# [[file:../../../org/projects.org::*Arrival Traffic (arrival.py)][Arrival Traffic (arrival.py):1]]
"""arrival.py - traffic arrival models"""
from __future__ import annotations
import numpy as np
from dataclasses import dataclass
from typing import Iterator
# Arrival Traffic (arrival.py):1 ends here

# [[file:../../../org/projects.org::*Code][Code:1]]
@dataclass
class Periodic:
    """
    `units` of work every `interval` ticks.
    Realises alpha(t) = (rho * t) + sigma.
    """

    interval: int
    units: int = 1

    def stream(self, n_ticks:int) -> Iterator[int]:
        # Assert interval >= 1
        assert self.interval >= 1, "ERROR: The interval must be greater or equal to 1."

        # Loop over and yield units on activation ticks
        for t in range(n_ticks):
            yield self.units if t % self.interval == 0 else 0
# Code:1 ends here

# [[file:../../../org/projects.org::*Code][Code:1]]
@dataclass
class Poisson:
    """
    Bernoulli-per-tick stochastic source
    Each tick emits `units` with probability `rate`, else 0. Mean rate -> rate;
    No deterministic burst bound (no finite (sigma, rho) curve).
    """
    
    rate: float
    units: int = 1
    seed: int = 0
    
    def stream(self, n_ticks:int) -> Iterator[int]:
        # Assert 0 < rate < 1
        assert 0 < self.rate < 1, "ERROR: The rate must be a fraction between 0 and 1."

        # RNG
        rng = np.random.default_rng(self.seed)

        # Loop over and yield units
        for t in range(n_ticks):
            yield self.units if rng.random() < self.rate else 0
# Code:1 ends here
