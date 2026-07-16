"""Chemistry entity — inherits the shared traits, overrides the different ones."""

from __future__ import annotations

from .base import NaturalScience
from .mathematics import Mathematics


class Chemistry(NaturalScience):
    """Studies the composition, structure and transformation of substances."""

    def __init__(self, math_tool: Mathematics) -> None:
        super().__init__("Chemistry", math_tool)

    # ---- What makes chemistry different ----

    def object_of_study(self) -> str:
        return "substances: their composition, structure and reactions"

    def fundamental_unit(self) -> str:
        return "atom / molecule (interacting via chemical bonds)"

    def core_question(self) -> str:
        return "How do substances combine and transform into new substances?"

    def apply_mathematics(self) -> str:
        # Chemistry uses ratios (stoichiometry) and logarithms (pH).
        ph = self.math.negative_log10(1e-7)  # neutral water
        return f"Chemistry uses math: pH of pure water = -log10(1e-7) = {ph:.1f}"

    # ---- Behavior only chemistry has ----

    def react(self, reactant_a: str, reactant_b: str, product: str) -> str:
        """Model a chemical reaction: A + B -> product."""
        return f"{reactant_a} + {reactant_b} -> {product}"

    def moles_needed(self, moles_a: float, coeff_a: int, coeff_b: int) -> float:
        """Stoichiometry: mole ratio via the Mathematics entity."""
        return moles_a * self.math.ratio(coeff_b, coeff_a)
