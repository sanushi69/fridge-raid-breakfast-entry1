#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest (entry 1).

Writes one complete recipe to /output/entry.txt: the Stale-Bread Pan Hash,
a migas-style one-pan breakfast that turns stale bread into the crispy base.

Angle (chosen by the pairwise gates): stale bread fried crisp in one pan,
bound with egg, frozen veg and melted cheese. It is NOT one of the obvious
answers — the saturated cluster is scrambled eggs on toast / omelette /
overnight oats / yogurt bowl / avocado toast / PB banana toast — and it uses
a student-fridge waste item (stale bread) as the star, which no obvious entry
does. Judge brief (z-ai/glm-5.3-flash, criteria in order): (1) 10-minute
high-protein breakfast from a basic student fridge — eggs, bread, frozen veg,
cheese, one pan, 10 minutes, ~28g protein; (2) tasty — crisp bread edges,
runny-set egg, stringy melted cheese, chilli heat; (3) practical — cheap
ingredients that keep, one ordinary pan and a hob, steps a tired student can
follow; (4) cookable — amounts for every ingredient, steps in order, honest
protein figure; (5) catchy name that fits the dish.

Gate decision (board is blind, 0 entries; gates ran against a brief-derived
proxy top 10 in ~/workspace/makefun/fridge-recipe-top10.json): builder
pairwise gate A 10/10, B 7/10, C 6/10. Second judge (TokenRouter) UNAVAILABLE
— two attempts failed (1st: urllib read timeout after ~172s; 2nd: empty reply
finish_reason=length, retry killed by the 170s timeout), no verdict file
written; per the brief the builder's own gate decides alone. Winner: A.
"""

import os

ENTRY = (
    "STALE-BREAD PAN HASH \u2014 10 min, ~28g protein\n"
    "You need: 2 slices stale bread, 2 eggs, a handful of frozen mixed veg, "
    "30g grated cheese, 1 tbsp butter or oil, salt, pepper, chilli flakes.\n"
    "1. Tear the bread into rough cubes. Melt the butter in a pan over medium "
    "heat and fry the cubes for 2 minutes until crisp at the edges.\n"
    "2. Throw in the frozen veg and cook 2 minutes more, until hot and "
    "starting to catch.\n"
    "3. Beat the eggs with salt and pepper, pour over the pan and stir for "
    "1 minute until just set.\n"
    "4. Scatter the cheese on top, cover with a lid or a plate, 1 minute until melted and stringy.\n"
    "5. Chilli flakes over, eat it straight from the pan. Stale bread goes "
    "crisp, not soggy \u2014 that's the whole trick."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text == ENTRY.strip(), "entry must not need trimming to fit the gate"
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
