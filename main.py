#!/usr/bin/env python3
"""Vanilla-coffee room scent recipe (make.fun judged-text entry).

Built only from ordinary kitchen ingredients, assembled from structured
quantities so the balance (coffee to vanilla to spice) and the
800-character gate are verified before the text is written. Room scent
only: no skin application, no flammable solvents.
"""

import os

# --- Recipe data (one simmer pot, one room) --------------------------------
COFFEE_G = 30        # coarse coffee grounds
VANILLA_SUGAR_G = 10  # or 1 split vanilla pod
BROWN_SUGAR_G = 15
COCOA_G = 5
CINNAMON_G = 3       # 1 stick
ORANGE_PEEL_G = 5    # dried
WATER_ML = 500
SIMMER_MIN = 10
TOPUP_ML = 100

MAX_CHARS = 800  # gate: entry.txt must be 1..800 characters


def build_text() -> str:
    lines = [
        "Vanilla-Coffee Room Scent (simmer pot, 1 room)",
        (
            f"{COFFEE_G}g coarse coffee grounds, 1 split vanilla pod "
            f"(or {VANILLA_SUGAR_G}g vanilla sugar), {BROWN_SUGAR_G}g "
            f"brown sugar, {COCOA_G}g cocoa powder, 1 cinnamon stick "
            f"({CINNAMON_G}g), {ORANGE_PEEL_G}g dried orange peel, "
            f"{WATER_ML}ml water."
        ),
        (
            "1. Add everything to a small saucepan; bring to a bare "
            "simmer on low heat, never a rolling boil."
        ),
        (
            f"2. Simmer uncovered {SIMMER_MIN} minutes, then keep on the "
            f"lowest heat up to 2 hours, topping up with {TOPUP_ML}ml "
            f"hot water every hour."
        ),
        (
            "3. Dry version: mix the dry ingredients in a small open "
            "jar near a radiator; stir and refresh weekly."
        ),
        (
            "Scent: warm cafe coffee softened by vanilla and cocoa, "
            "cinnamon-orange warmth behind it \u2014 cosy and grown-up, "
            "never sweet-shop. Room scent only: do not apply to skin, "
            "and never leave it simmering unattended."
        ),
    ]
    return "\n".join(lines) + "\n"


def validate(text: str) -> None:
    # Balance: coffee leads, vanilla softens, spice stays in the back.
    assert COFFEE_G == 3 * VANILLA_SUGAR_G, "coffee:vanilla must stay 3:1"
    assert CINNAMON_G < COCOA_G < BROWN_SUGAR_G < COFFEE_G
    assert WATER_ML >= 10 * COFFEE_G, "enough water to simmer safely"
    # Required content: quantities, steps, scent, safety.
    for needle in ("coffee grounds", "vanilla", "Scent:", "Room scent only",
                   "do not apply to skin", "unattended"):
        assert needle in text, f"missing element: {needle}"
    for i in range(1, 4):
        assert f"\n{i}. " in text, f"missing step {i}"
    # No flammable solvents or skin use anywhere in the recipe.
    for banned in ("vodka", "rubbing alcohol", "essential oil on skin"):
        assert banned not in text.lower(), f"banned ingredient: {banned}"
    # Gate: UTF-8 text of 1..800 characters, not only whitespace.
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= MAX_CHARS, f"gate: {len(text)} chars > {MAX_CHARS}"


def main() -> None:
    text = build_text()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == text, "read-back mismatch"
    print(written, end="")
    print(f"[{len(written)} characters, gate <= {MAX_CHARS}: OK]")


if __name__ == "__main__":
    main()
