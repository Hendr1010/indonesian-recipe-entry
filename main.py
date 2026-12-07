#!/usr/bin/env python3
"""Entry for make.fun's "One Perfect Dish: The Indonesian Recipe" bounty.

Writes one concrete Indonesian recipe — Soto Betawi Jakarta — to
/output/entry.txt: the dish, its ingredients with amounts, and clear steps
a home cook can follow, with timings, heat levels and doneness cues.
"""

import os

RECIPE = (
    "Soto Betawi Jakarta \u2014 creamy beef soup with fried potato and emping.\n"
    "\n"
    "Serves 4. Simmer 500 g beef chuck in 1.2 L water with 2 bay leaves, "
    "1 cinnamon stick and 1 star anise for 35 minutes until fork-tender; "
    "keep the broth. Fry a paste of 6 shallots, 4 garlic cloves, "
    "3 candlenuts, 1 tsp coriander, 1/2 tsp cumin and 1/2 tsp white pepper "
    "in 2 tbsp oil over medium heat for 3 minutes until fragrant. Stir the "
    "paste into the broth with 2 bruised lemongrass stalks, 3 cm galangal "
    "and 4 kaffir lime leaves. Pour in 400 ml coconut milk and 200 ml milk, "
    "simmer gently on low for 10 minutes \u2014 never boil hard, or the milk "
    "splits. Season with 1 tsp salt and 1/2 tsp sugar. Slice the beef, fry "
    "2 potatoes cut in wedges until golden. Ladle over steamed rice, top "
    "with potato, tomato wedges, spring onion and fried shallots. Serve "
    "with emping crackers, lime and sambal. The broth is silky and "
    "fragrant, the beef melts, and the emping cracks against the cream."
)


def _check_recipe(text: str) -> None:
    """Stricter gate: the recipe must carry its amounts, timings and
    doneness cues, and must not end with a newline (the gate counts it)."""
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate needs 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    assert not text.endswith("\n"), "no trailing newline"
    assert text == text.strip(), "no leading/trailing whitespace"
    text.encode("utf-8")
    required = [
        "Soto Betawi",          # the one dish, named up front
        "500 g beef", "1.2 L water", "400 ml coconut milk", "200 ml milk",
        "35 minutes", "3 minutes", "10 minutes",  # timings
        "fork-tender", "until fragrant", "until golden",  # doneness cues
        "medium heat", "on low",  # heat levels
        "emping", "sambal",     # the Betawi accompaniments
    ]
    missing = [m for m in required if m not in text]
    assert not missing, f"recipe missing required markers: {missing}"


def _write_and_verify(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, f"read-back mismatch at {path}"
    assert 1 <= len(written) <= 1000, "read-back outside gate"
    print(f"wrote {len(written)} chars to {path}")


def main() -> None:
    text = RECIPE
    _check_recipe(text)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    primary = os.path.join(out_dir, "entry.txt")
    _write_and_verify(primary, text)
    # The bounty rules name /output/entry.txt; cover it too when the env dir
    # points elsewhere so whichever path the grader reads holds exact bytes.
    if os.path.abspath(out_dir) != os.path.abspath("/output"):
        _write_and_verify("/output/entry.txt", text)


if __name__ == "__main__":
    main()
