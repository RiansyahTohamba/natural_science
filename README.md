# Natural Science Entity Model

A Python object-oriented model showing **what physics, chemistry and biology have in
common**, **how they differ**, and **how mathematics interacts with each of them**.

Run the demo:

```bash
python3 main.py
```

## Class model

```mermaid
classDiagram
    class NaturalScience {
        <<abstract>>
        +name: str
        +studies_nature: bool = True
        +is_empirical: bool = True
        +uses_scientific_method: bool = True
        +uses_experiments: bool = True
        +math: Mathematics
        +observe(phenomenon) str
        +formulate_hypothesis(question) str
        +experiment(hypothesis) str
        +analyze_results(measurements) float
        +describe() str
        +object_of_study()* str
        +fundamental_unit()* str
        +core_question()* str
        +apply_mathematics()* str
    }

    class Physics {
        +object_of_study() "matter, energy, motion, forces"
        +fundamental_unit() "elementary particle"
        +core_question() str
        +apply_mathematics() "calculus / ODEs"
        +compute_force(mass, acceleration) float
        +kinetic_energy(mass, velocity) float
    }

    class Chemistry {
        +object_of_study() "substances and reactions"
        +fundamental_unit() "atom / molecule"
        +core_question() str
        +apply_mathematics() "logarithms (pH), ratios"
        +react(a, b, product) str
        +moles_needed(moles, coeff_a, coeff_b) float
    }

    class Biology {
        +object_of_study() "living organisms"
        +fundamental_unit() "the cell"
        +core_question() str
        +apply_mathematics() "statistics, growth models"
        +classify(organism, kingdom) str
        +population_variability(sample) float
    }

    class Mathematics {
        +name: str
        +method: "axioms and proof, not experiments"
        +analyze_data(measurements) float
        +build_model(phenomenon, equation) str
        +solve_differential_equation(eq) str
        +negative_log10(value) float
        +ratio(a, b) float
        +exponential_growth(n0, rate, t) float
        +standard_deviation(sample) float
    }

    NaturalScience <|-- Physics : inherits shared traits
    NaturalScience <|-- Chemistry : inherits shared traits
    NaturalScience <|-- Biology : inherits shared traits
    NaturalScience o-- Mathematics : uses as a tool (composition)
```

## Design decisions

### What the three sciences SHARE → concrete members of `NaturalScience`

| Shared characteristic | Where in code |
|---|---|
| They all study the natural world | `studies_nature = True` |
| They are empirical (evidence-based) | `is_empirical = True` |
| They follow the scientific method | `observe()`, `formulate_hypothesis()`, `experiment()` |
| They validate with experiments | `uses_experiments = True` |
| They all analyze data with mathematics | `analyze_results()` delegates to `Mathematics.analyze_data()` |

Because these are identical for all three, they live **once** in the abstract base
class and are inherited — no subclass repeats them.

### How the three sciences DIFFER → abstract methods each subclass overrides

| Difference | Physics | Chemistry | Biology |
|---|---|---|---|
| `object_of_study()` | matter, energy, motion, forces | substances and their reactions | living organisms |
| `fundamental_unit()` | elementary particle / physical quantity | atom / molecule | the cell |
| `core_question()` | what universal laws govern matter? | how do substances transform? | how does life function and evolve? |
| Unique behavior | `compute_force()`, `kinetic_energy()` | `react()`, `moles_needed()` | `classify()`, `population_variability()` |

### Why `Mathematics` is NOT a subclass of `NaturalScience`

Mathematics does not study nature and does not use experiments — it works from
axioms and proofs (a *formal* science, not a *natural* one). So it would be wrong
to model it with inheritance. Instead every science **has** a `Mathematics`
instance (composition), modeling the real relationship: math is the shared
language and tool of science.

### How mathematics interacts with each science

Each subclass's `apply_mathematics()` calls a different part of the `Mathematics` entity:

- **Physics → calculus**: `solve_differential_equation("F = m * d²x/dt²")` — motion,
  waves and fields are described by differential equations.
- **Chemistry → logarithms and ratios**: `negative_log10(1e-7)` gives pH = 7;
  `ratio()` drives stoichiometry (mole ratios in reactions).
- **Biology → statistics and growth models**: `exponential_growth()` models
  populations (N = N₀·e^rt); `standard_deviation()` handles noisy field data.
- **All three → shared analysis**: every science's `analyze_results()` hands raw
  measurements to `Mathematics.analyze_data()`.

## Project layout

```
natural_science/
├── main.py                      # runnable demo
└── natural_science/
    ├── __init__.py
    ├── base.py                  # abstract NaturalScience (shared traits)
    ├── physics.py               # Physics entity
    ├── chemistry.py             # Chemistry entity
    ├── biology.py               # Biology entity
    └── mathematics.py           # Mathematics entity (tool, not a science)
```
