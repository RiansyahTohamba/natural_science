"""Abstract base entity: NaturalScience.

Everything defined CONCRETELY in this class is a characteristic that
physics, chemistry and biology all SHARE. Everything declared as an
@abstractmethod is a point where the three sciences DIFFER, so each
subclass must supply its own answer.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Sequence

from .mathematics import Mathematics


class NaturalScience(ABC):
    """Base entity for every empirical science of nature."""

    def __init__(self, name: str, math_tool: Mathematics) -> None:
        # ---- SHARED characteristics (same for physics/chemistry/biology) ----
        self.name = name
        self.studies_nature = True                  # all study the natural world
        self.is_empirical = True                    # all rely on evidence
        self.uses_scientific_method = True          # observe -> hypothesize -> test
        self.uses_experiments = True                # all validate in the lab/field
        self.math = math_tool                       # all USE mathematics (composition)

    # ---- SHARED behavior: identical workflow for all three sciences ----

    def observe(self, phenomenon: str) -> str:
        return f"[{self.name}] observing phenomenon: {phenomenon}"

    def formulate_hypothesis(self, question: str) -> str:
        return f"[{self.name}] hypothesis for: {question}"

    def experiment(self, hypothesis: str) -> str:
        return f"[{self.name}] testing by experiment: {hypothesis}"

    def analyze_results(self, measurements: Sequence[float]) -> float:
        """Every science hands its raw data to mathematics — shared interaction."""
        return self.math.analyze_data(measurements)

    def describe(self) -> str:
        return (
            f"{self.name}: studies {self.object_of_study()}, "
            f"fundamental unit = {self.fundamental_unit()}, "
            f"core question = '{self.core_question()}'"
        )

    # ---- DIFFERENT characteristics: each science must answer its own way ----

    @abstractmethod
    def object_of_study(self) -> str:
        """WHAT the science studies (matter/energy vs substances vs life)."""

    @abstractmethod
    def fundamental_unit(self) -> str:
        """The basic building block each science reasons about."""

    @abstractmethod
    def core_question(self) -> str:
        """The kind of question the science tries to answer."""

    @abstractmethod
    def apply_mathematics(self) -> str:
        """HOW this particular science uses the Mathematics entity."""
