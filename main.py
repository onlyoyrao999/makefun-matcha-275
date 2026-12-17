#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — recipe entry for make.fun."""
import os

TEXT = (
    "Sift 4g ceremonial matcha. Whisk with 60g water at 75°C in a W motion "
    "until glossy, no clumps. Fill a glass with ice, add 150g cold oat milk "
    "and 10g honey syrup, stir. Slowly pour the matcha over the back of a "
    "spoon for clean layers. Tip: never use boiling water — it turns matcha "
    "bitter; cold milk keeps the green floating."
)


def validate(text: str) -> str:
    """Return the stripped recipe, enforcing the 1-500 character limit."""
    cleaned = " ".join(text.split())
    assert cleaned, "recipe must not be empty"
    assert 1 <= len(cleaned) <= 500, f"recipe is {len(cleaned)} chars, limit is 500"
    for token in ("4g", "60g", "150g", "10g", "75°C"):
        assert token in cleaned, f"recipe is missing {token}"
    return cleaned


def main() -> None:
    entry = validate(TEXT)
    assert entry == TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(f"({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
