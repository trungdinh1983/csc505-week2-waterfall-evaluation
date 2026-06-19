# dinh_model.py | CSC505 - Principles of Software Development | Trung Dinh | CSU Global
# Dinh Adaptive Model: a modernized process framework integrating Agile, DevOps, and Spiral
# to address Waterfall limitations (Pressman, 2020, p. 26). Prompts user for each phase name and description.


# --- Default values for the Dinh Adaptive Model's six phases ---
DEFAULTS = {
    1: ("Discovery",                    "Understand user needs, priorities, and system scope"),
    2: ("Iterative Planning",           "Estimate effort, schedule, and assess risks per sprint"),
    3: ("Risk and Feedback Review",     "Stakeholder check-in; evaluate risks before construction"),
    4: ("Construction and Integration", "Code, peer review, and continuous testing"),
    5: ("Deployment Pipeline",          "CI/CD automated delivery to staging and production"),
    6: ("Monitoring and Improvement",   "Collect live data; feed insights back into next cycle"),
}


def print_header():
    """Print the tool header banner."""
    print("=" * 65)
    print("         DINH ADAPTIVE MODEL - PHASE SUMMARY TOOL")
    print("         CSC505 | Principles of Software Development")
    print("         Author: Trung Dinh | CSU Global")
    print("=" * 65)
    print()


def get_phase_input(phase_number):
    """Prompt the user for a phase name and short description."""
    default_name, default_desc = DEFAULTS[phase_number]

    print(f"--- Phase {phase_number} ---")

    # Prompt for phase name
    name = input(f"  Enter phase name (or press Enter for '{default_name}'): ").strip()
    if not name:
        name = default_name
        print(f"  (Using default: {name})")

    # Prompt for phase description
    description = input(f"  Enter a short description (or press Enter for default): ").strip()
    if not description:
        description = default_desc
        print(f"  (Using default: {description})")

    print()
    return {"number": phase_number, "name": name, "description": description}


def print_summary(phases):
    """Print a clean, formatted summary of all phases and model structure."""
    print()
    print("=" * 65)
    print("            DINH ADAPTIVE MODEL - PHASE OVERVIEW")
    print("=" * 65)
    print()

    for phase in phases:
        print(f"  Phase {phase['number']}: {phase['name']} - {phase['description']}")

    print()
    print("=" * 65)
    print("  MODEL STRUCTURE AND KEY FEATURES:")
    print()
    print("  Feedback loops:")
    print("    * Primary loop   : Phase 6 feeds back into Phase 2")
    print("      (Production insights shape the next planning sprint)")
    print("    * Rework loop    : Phase 4 feeds back into Phase 3")
    print("      (Quality issues resolved before advancing)")
    print()
    print("  Methodology sources:")
    print("    * Agile   - Short iterative sprints, stakeholder collaboration")
    print("    * DevOps  - CI/CD pipelines, automated delivery (Phase 5)")
    print("    * Spiral  - Risk assessment at every cycle (Phase 3)")
    print()
    print("  Improvements over traditional Waterfall Model:")
    print("    * Replaces rigid sequential gates with adaptive cycles")
    print("    * Continuous testing (not deferred to a single late phase)")
    print("    * Built-in feedback loops prevent costly late-stage rework")
    print()
    print("  Reference: Pressman, R. S. (2020). Software engineering:")
    print("  A practitioner's approach (9th ed.). McGraw-Hill.")
    print("=" * 65)
    print()
    print("  Model designed by : Trung Dinh")
    print("  Course            : CSC505 - Principles of Software Development")
    print("  Institution       : CSU Global")
    print("=" * 65)


def main():
    print_header()
    print("Welcome! This tool documents the six phases of the Dinh")
    print("Adaptive Model. For each phase, enter a name and description,")
    print("or press Enter to use the pre-defined defaults.")
    print()

    phases = []
    for i in range(1, 7):
        phase = get_phase_input(i)
        phases.append(phase)

    print_summary(phases)


if __name__ == "__main__":
    main()
