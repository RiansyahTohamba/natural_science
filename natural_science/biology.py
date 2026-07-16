"""Biology entity — inherits the shared traits, overrides the different ones."""

from __future__ import annotations

from typing import Sequence

from .base import NaturalScience
from .mathematics import Mathematics


class Biology(NaturalScience):
    """Studies living organisms and life processes."""

    def __init__(self, math_tool: Mathematics) -> None:
        super().__init__("Biology", math_tool)

    # ---- What makes biology different ----

    def object_of_study(self) -> str:
        return "living organisms: their structure, function, growth and evolution"

    def fundamental_unit(self) -> str:
        return "the cell (basic unit of life)"

    def core_question(self) -> str:
        return "How do living things function, reproduce and evolve?"

    def apply_mathematics(self) -> str:
        # Biology uses statistics and growth models.
        population = self.math.exponential_growth(initial=100, rate=0.05, time=10)
        return f"Biology uses math: population after 10 periods = {population:.0f} (N = N0*e^rt)"

    # ---- Behavior only biology has ----

    def classify(self, organism: str, kingdom: str) -> str:
        """Taxonomy is unique to biology."""
        return f"{organism} belongs to kingdom {kingdom}"

    def population_variability(self, sample_sizes: Sequence[float]) -> float:
        """Field data is noisy, so biology relies on statistics from Mathematics."""
        return self.math.standard_deviation(sample_sizes)
