"""Physics entity — inherits the shared traits, overrides the different ones."""

from __future__ import annotations

from .base import NaturalScience
from .mathematics import Mathematics


class Physics(NaturalScience):
    """Studies matter, energy, motion, and the fundamental forces."""

    def __init__(self, math_tool: Mathematics) -> None:
        super().__init__("Physics", math_tool)

    # ---- What makes physics different ----

    def object_of_study(self) -> str:
        return "matter, energy, motion, space, time and forces"

    def fundamental_unit(self) -> str:
        return "elementary particle / physical quantity (e.g. mass, charge)"

    def core_question(self) -> str:
        return "What universal laws govern matter and energy?"

    def apply_mathematics(self) -> str:
        # Physics is the most heavily mathematical science:
        # calculus and differential equations describe motion and fields.
        return self.math.solve_differential_equation("F = m * d2x/dt2")

    # ---- Behavior only physics has ----

    def compute_force(self, mass: float, acceleration: float) -> float:
        """Newton's second law: F = m * a."""
        return mass * acceleration

    def kinetic_energy(self, mass: float, velocity: float) -> float:
        """Ek = 1/2 * m * v^2."""
        return 0.5 * mass * velocity**2
