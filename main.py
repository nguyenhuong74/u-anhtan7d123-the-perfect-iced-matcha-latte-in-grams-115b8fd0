#!/usr/bin/env python3
"""Write one short iced matcha latte recipe to /output/entry.txt.

The recipe is deliberately fixed and deterministic: gram quantities for
ceremonial matcha, water, milk and sweetener, plain whisking and layering
steps, and a single water-temperature tip.  OUTPUT_PATH may override the
destination for local testing; the default is the grader's path.
"""

import os

ENTRY = """Perfect Iced Matcha Latte (1 glass)
3g ceremonial matcha, 50g water, 150g cold whole milk, 10g honey, 100g ice.
1. Sift matcha into a bowl, add 75°C water, and whisk in a W motion for 20-30 seconds until smooth and foamy, no lumps. Stir in the honey while warm so it dissolves.
2. Put the milk and ice in a glass.
3. Pour the matcha slowly over the ice so it layers on top; stir before drinking.
Tip: use 75°C water, never boiling—hotter water scalds matcha and turns it bitter.
"""

# The gate accepts UTF-8 text of 1 to 500 characters, not only white space.
MAX_CHARS = 500
REQUIRED = ("ceremonial matcha", "water", "milk", "honey", "whisk", "layers", "75°C")


def validate(entry: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} characters; limit is {MAX_CHARS}")
    if not entry.strip():
        raise ValueError("entry is only white space")
    entry.encode("utf-8")  # raises if the text is not encodable as UTF-8
    missing = [term for term in REQUIRED if term not in entry]
    if missing:
        raise ValueError(f"entry is missing required terms: {missing}")


def main() -> None:
    validate(ENTRY)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
