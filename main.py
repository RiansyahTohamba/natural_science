"""Demo: what physics, chemistry and biology share, where they differ,
and how each one interacts with mathematics."""

from natural_science import Biology, Chemistry, Mathematics, NaturalScience, Physics


def main() -> None:
    math_tool = Mathematics()  # ONE shared tool, injected into every science

    sciences: list[NaturalScience] = [
        Physics(math_tool),
        Chemistry(math_tool),
        Biology(math_tool),
    ]

    print("=== SHARED characteristics (inherited from NaturalScience) ===")
    for science in sciences:
        print(f"- {science.name}: studies_nature={science.studies_nature}, "
              f"empirical={science.is_empirical}, "
              f"scientific_method={science.uses_scientific_method}")
        print(f"  {science.observe('a natural phenomenon')}")
        print(f"  shared data analysis via math -> mean = "
              f"{science.analyze_results([9.8, 10.1, 9.9]):.2f}")

    print("\n=== DIFFERENT characteristics (each subclass overrides) ===")
    for science in sciences:
        print(f"- {science.describe()}")

    print("\n=== How each science interacts with the Mathematics entity ===")
    for science in sciences:
        print(f"- {science.apply_mathematics()}")

    print("\n=== Behavior unique to each science ===")
    physics, chemistry, biology = sciences
    print(f"- Physics:   F = m*a = {physics.compute_force(mass=2.0, acceleration=9.8)} N")
    print(f"- Chemistry: {chemistry.react('2H2', 'O2', '2H2O')}, "
          f"moles of O2 for 4 mol H2 = {chemistry.moles_needed(4, coeff_a=2, coeff_b=1)}")
    print(f"- Biology:   {biology.classify('Homo sapiens', 'Animalia')}, "
          f"sample std dev = {biology.population_variability([12, 15, 11, 14]):.2f}")


if __name__ == "__main__":
    main()
