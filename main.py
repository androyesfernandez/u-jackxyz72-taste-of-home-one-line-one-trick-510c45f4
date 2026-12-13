"""Taste of Home: one line, one trick — klepon.

The line below is both a recipe and a warning. It walks through the
whole making of klepon in a single breath: pandan juice kneaded into
glutinous rice dough, a pea-sized lump of palm sugar sealed inside
each ball, then a boil until they bob to the surface. The trick is
the last clause — bite slowly, because the sugar sealed inside has
melted into a molten burst, and every cousin at the table has
learned that the hard way, exactly once. A whole home kitchen,
compressed into 160 characters.
"""

import os

LINE = (
    "Klepon: knead pandan juice into the dough, seal in a pea of "
    "palm sugar, boil till they float; bite slow, that molten burst "
    "has burned every cousin exactly once."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
