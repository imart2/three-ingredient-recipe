"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (152 characters) to /output/entry.txt: eggs, chili crisp
and feta, elevated by lacy crisp whites over cold whipped feta.
Deterministic, standard library only.
"""

import os

ENTRY = (
    "Fry eggs in chili crisp until the whites go lacy and crisp, "
    "then slide them over cold whipped feta \u2014 hot, salty, tangy "
    "brunch you'd happily pay $18 for."
)


def main():
    # Gate checks, verified before writing: one line, 1-160 characters,
    # and all three ingredients named (eggs, chili crisp, feta).
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    for ingredient in ("eggs", "chili crisp", "feta"):
        assert ingredient in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
