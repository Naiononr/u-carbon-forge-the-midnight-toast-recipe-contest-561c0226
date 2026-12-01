#!/usr/bin/env python3
"""Midnight Hot-Honey Peanut Toast — make.fun entry.

Writes one short toast recipe to /output/entry.txt: a single thick slice
of white bread plus three ordinary pantry ingredients (crunchy peanut
butter, honey, chili flakes), with quantities and steps a first-time cook
can follow in two minutes. Deterministic, offline, no secrets, no
network: the whole entry is this file plus the recipe it carries.
"""

import os

RECIPE = (
    "Midnight Hot-Honey Peanut Toast\n"
    "\n"
    "Toast one thick slice of white bread until deeply golden and crisp "
    "at the edges. While it is still hot, spread 1 tablespoon of crunchy "
    "peanut butter edge to edge so it softens and sinks in. Drizzle "
    "1 teaspoon of honey in a slow zigzag, then scatter a good pinch of "
    "chili flakes across the top. Sweet honey, salty peanut butter, a "
    "slow warm tingle that builds with every bite \u2014 crunch, melt, "
    "heat. Two minutes, barely a plate to wash. Eat it "
    "standing in the kitchen, too impatient to wait."
)

# The brief's caps, checked here the same way the sealed gate scorer
# applies them: UTF-8 text of 1 to 600 characters, not only white space.
INGREDIENTS = ("crunchy peanut butter", "honey", "chili flakes")


def main() -> None:
    text = RECIPE
    assert text.strip(), "recipe must not be blank"
    assert 1 <= len(text) <= 600, f"recipe is {len(text)} chars, gate is 1-600"
    assert text.encode("utf-8"), "recipe must be valid UTF-8"
    # One slice of bread, at most four ordinary pantry ingredients.
    assert text.lower().count("slice") == 1, "recipe must name exactly one slice"
    for ingredient in INGREDIENTS:
        assert ingredient in text.lower(), f"missing ingredient: {ingredient}"
    assert len(INGREDIENTS) <= 4, "at most four pantry ingredients"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
