#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head (make.fun entry).

Writes one complete, beginner-cookable donut recipe to /output/entry.txt:
exact ingredient amounts, a step-by-step method with times and
temperatures, and a salted maple glaze. Brown-butter brioche: toffee
depth from browned butter in both dough and glaze, a soft crumb that
holds for 24 hours, and every step timed so a first-timer cannot go
wrong.
"""

import os

ENTRY = """BROWN-BUTTER BRIOCHE DONUTS WITH SALTED MAPLE GLAZE \u2014 Makes 12

DOUGH: 500g bread flour, 7g instant yeast, 60g sugar, 10g fine salt, 2 large eggs, 200ml whole milk at 38\u00b0C, 60g butter, browned and cooled, 1 tsp vanilla extract.

METHOD: 1. Mix flour, yeast, sugar and salt. Add eggs, milk and vanilla; knead 8 minutes until smooth and elastic. 2. Knead in the brown butter, 2 minutes more. 3. Cover and rise 1 hour until doubled. 4. Roll 1.5cm thick; cut twelve 8cm rings with 2.5cm holes. 5. Proof 30 minutes until puffy. 6. Fry in 5cm oil at 175\u00b0C, 60\u201375 seconds a side, until deep gold. Drain 2 minutes on a wire rack.

GLAZE: Whisk 150g icing sugar, 60ml maple syrup, 30g brown butter, 1 tbsp milk and a pinch of flaky salt until smooth. Dip the top of each warm donut and set 10 minutes.

Why this one wins: brown butter brings toffee depth a plain glaze cannot touch, the crumb stays soft for 24 hours, and every step is timed so a first-timer cannot go wrong."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
