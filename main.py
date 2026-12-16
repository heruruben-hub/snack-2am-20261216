"""A 2 a.m. snack built from exactly three things already in the house."""

import os

RECIPE = "\n".join(
    [
        "2 a.m. Peanut-Banana Toast",
        "Ingredients (exactly 3): 1 slice of bread, 1 tablespoon of "
        "peanut butter, 1/2 a banana.",
        "1. Toast the bread until the edges turn golden.",
        "2. Spread the peanut butter right out to the corners.",
        "3. Slice the banana over the top and eat it immediately, "
        "standing in the fridge light like it owes you money.",
    ]
)
# Bread, peanut butter, banana: three ingredients, nothing to cook or wash up.
CAP = 600


def main() -> None:
    if len(RECIPE) > CAP:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, cap is {CAP}")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
