#!/usr/bin/env python3
"""Donut Duel entry: brown-butter brioche donuts, salted maple glaze.

The program holds the recipe as a list of lines, joins them into the
single entry text, checks that text against the competition gate
(1-1000 UTF-8 characters, never blank), and only then writes it to
/output/entry.txt. A text that would fail the gate stops the run
with a loud error instead of being shipped.

Recipe design notes, checked against enriched-dough ratios:
500 g flour with 200 ml milk and 2 eggs is about 60% hydration,
60 g sugar and 60 g butter are each 12%, 7 g yeast is 1.4% and
8 g salt is 1.6%. The butter is browned once, 90 g in total:
60 g enriches the dough and 30 g carries the toffee flavour into
the glaze, so the two halves of the donut taste like one recipe.
Frying at 175 C for 60-75 seconds a side cooks a 1.5 cm ring
through while keeping the centre pillowy, and the oil is brought
back to temperature between batches so later donuts do not soak.
"""

import os
import sys

RECIPE_LINES = [
    "Brown-Butter Brioche Donuts, Salted Maple Glaze — 12",
    "DOUGH: 500g bread flour, 7g instant yeast, 60g sugar, 8g salt, "
    "200ml milk (38°C/100°F), 2 large eggs, 90g butter, 1 tsp vanilla.",
    "1. Brown butter on medium, 3–4 min, swirling, till amber/nutty. "
    "Cool 5 min; reserve 30g for glaze.",
    "2. Mix flour, yeast, sugar, salt. Add milk, eggs, vanilla; knead "
    "8 min till smooth, then knead in 60g brown butter 2 min. Soft/"
    "sticky is right — no extra flour. Cover; rise 1 hour "
    "warm, till doubled.",
    "3. Roll 1.5cm thick, floured board; cut 12 rings (8cm, 2.5cm "
    "holes), re-roll scraps once. Proof covered 30 min, till puffy; "
    "fingertip dent springs back slowly.",
    "4. Heat 5cm canola oil to 175°C/350°F (thermometer); fry 3/time, "
    "60–75 sec a side, deep gold. Drain 2 min on rack; reheat "
    "oil to 175°C between batches.",
    "GLAZE: whisk 150g icing sugar, 60ml maple syrup, reserved 30g "
    "brown butter, 1 tbsp milk, 1/4 tsp salt. Dip warm tops, "
    "scatter 40g toasted pecan pieces, set 10 min. Toffee-maple, "
    "pillowy; best in 4 hours.",
]

GATE_MIN = 1
GATE_MAX = 1000
DESTINATION = "/output/entry.txt"


def build_entry():
    """Join the recipe lines into the one text the judge reads."""
    return "\n".join(RECIPE_LINES)


def gate_problem(text):
    """Return why the text would fail the gate, or None if it passes."""
    if not text.strip():
        return "entry is blank"
    if len(text) < GATE_MIN:
        return f"entry is {len(text)} chars, below the {GATE_MIN} minimum"
    if len(text) > GATE_MAX:
        return f"entry is {len(text)} chars, above the {GATE_MAX} maximum"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not valid UTF-8: {exc}"
    return None


def main():
    entry = build_entry()
    problem = gate_problem(entry)
    if problem is not None:
        print(f"gate fail: {problem}", file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    print(f"wrote {DESTINATION}: {len(entry)} chars")


if __name__ == "__main__":
    main()
