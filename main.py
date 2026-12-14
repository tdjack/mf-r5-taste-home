"""A recipe card flattened into one line.

Revision pass: vague 'cook with love' wording was replaced by one
concrete, doable move -- garlic fried in chicken fat, stirred in last --
plus the steam-fogged glasses that make it read like home.
"""
from pathlib import Path

CARD = {
    "dish": "Mom's chicken soup",
    "trick": "fry sliced garlic in chicken fat until deep gold, "
             "one second shy of burnt, and stir it in last",
    "payoff": "the steam fogs your glasses like a hug you can eat",
}


def flatten(card: dict[str, str]) -> str:
    line = f"{card['dish']}: {card['trick']} \u2014 {card['payoff']}."
    assert 1 <= len(line) <= 200, len(line)
    # Coordinator revision: trick stays doable, payoff stays last.
    # Dish first, so a reader knows whose soup this is before the trick.
    assert line.startswith("Mom's chicken soup:")
    assert "one second shy of burnt" in line
    assert line.endswith("hug you can eat.")
    return line


def main() -> None:
    line = flatten(CARD)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(exist_ok=True)
        fallback.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
