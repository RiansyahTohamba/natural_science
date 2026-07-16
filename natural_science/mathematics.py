"""Mathematics entity.

Mathematics is deliberately NOT a subclass of NaturalScience.

It does not study nature and does not use the empirical scientific method
(observation / experiment); it works from axioms and proofs. Instead it is
the shared LANGUAGE and TOOL of every natural science, so each science holds
a reference to it (composition: "Physics HAS-A Mathematics") rather than
inheriting from it.
"""

from __future__ import annotations

import math
import statistics
from typing import Sequence


class Mathematics:
    """The formal science that every natural science uses as a tool."""

    name = "Mathematics"
    method = "axioms, logic and proof (deductive, not empirical)"

    # ---- Generic services: every science calls these -----------------

    def analyze_data(self, measurements: Sequence[float]) -> float:
        """Turn raw measurements into a single summary number (the mean)."""
        return statistics.fmean(measurements) if measurements else 0.0

    def build_model(self, phenomenon: str, equation: str) -> str:
        """Express a natural relationship as a symbolic equation."""
        return f"Mathematical model of '{phenomenon}': {equation}"

    # ---- Discipline-specific services ---------------------------------
    # (how math interacts with each individual science)

    def solve_differential_equation(self, equation: str) -> str:
        """Physics leans on calculus/ODEs for motion, waves and fields."""
        return f"Solving ODE for physics: {equation}"

    def negative_log10(self, value: float) -> float:
        """Chemistry leans on logarithms, e.g. pH = -log10[H+]."""
        return -math.log10(value)

    def ratio(self, a: float, b: float) -> float:
        """Chemistry leans on ratios for stoichiometry (mole ratios)."""
        return a / b

    def exponential_growth(self, initial: float, rate: float, time: float) -> float:
        """Biology leans on growth models, e.g. N(t) = N0 * e^(rt)."""
        return initial * math.exp(rate * time)

    def standard_deviation(self, sample: Sequence[float]) -> float:
        """Biology leans on statistics for populations and experiments."""
        return statistics.pstdev(sample) if len(sample) > 1 else 0.0
