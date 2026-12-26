#!/usr/bin/env python3
"""Write one cookable sentence to the gate output: grilled cheese.

Why this line, clause by clause:
- Thick sourdough holds up through a slow cook and tastes like
  something, unlike soft sandwich bread that steams itself limp.
- Cheese is grated, never sliced, so it melts evenly at low heat
  before the crust can scorch; sharp cheddar brings flavour,
  Gruyère brings the stretch.
- The trick worth remembering is the crust: mayonnaise spread to
  the very edges with Parmesan pressed into it fries into a lacy,
  savoury frico shell on both faces.
- A lid traps gentle heat for the centre, three minutes a side
  sets the colour, and a short rest lets the cheese settle into
  clean pulls instead of spilling out at the first cut.
"""

from pathlib import Path

GATE_OUTPUT = Path("/output/entry.txt")
CHARACTER_LIMIT = 200

SENTENCE = (
    "Spread 1 tsp mayo edge-to-edge outside 2 thick sourdough slices, "
    "press in 1 tbsp Parmesan, fill with 60g grated sharp cheddar + "
    "40g Gruyère, cook covered low 3 min/side to deep gold, rest "
    "1 min, cut."
)


def checked(text: str) -> str:
    """Fail before writing if the sentence breaks the gate rules."""
    if not text.strip():
        raise ValueError("the recipe must not be blank")
    if any(mark in text for mark in ("\n", "\r")):
        raise ValueError("the recipe must stay on one line")
    if len(text) > CHARACTER_LIMIT:
        raise ValueError(
            f"the recipe runs {len(text)} characters; "
            f"the limit is {CHARACTER_LIMIT}"
        )
    return text


def main() -> None:
    recipe = checked(SENTENCE)
    GATE_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    GATE_OUTPUT.write_text(recipe, encoding="utf-8")
    print(f"{len(recipe)} characters written to {GATE_OUTPUT}")


if __name__ == "__main__":
    main()
