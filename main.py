#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
``entry.txt``. Pure standard library, deterministic, no network, no
randomness. The recipe is an enriched brioche-style dough: butter, eggs
and milk give a tender, well-risen crumb that stays soft, while the
strong flour is handled with a full knead to windowpane and two
controlled proofs.

Output resolution, in order: $MAKEFUN_OUTPUT_DIR, then /output, then
out/ next to this file. Each attempt is guarded by try/except OSError
so a missing or unwritable directory falls through to the next.
"""

RECIPE = (
    "1 KG HIGH-PROTEIN DONUTS (24 x ~73 g)\n"
    "\n"
    "DOUGH (total ~1.76 kg): 1000 g high-protein flour \u00b7 420 ml milk, "
    "35\u00b0C \u00b7 120 g sugar \u00b7 100 g soft butter \u00b7 2 eggs (~100 g) \u00b7 "
    "12 g instant yeast \u00b7 12 g fine salt \u00b7 2 tsp vanilla.\n"
    "\n"
)

RECIPE += (
    "1. Bloom yeast in warm milk + 1 tbsp sugar, 5 min.\n"
    "2. Mix in flour, sugar, eggs, vanilla, salt. Knead 12-15 min; add "
    "butter in 3 parts, knead 5 min to windowpane.\n"
    "3. Proof 60-75 min at 27\u00b0C until doubled.\n"
    "4. Divide 24 x 73 g; shape rings, 2 cm thick, 3 cm hole.\n"
    "5. Proof 30-40 min until puffy; poke test: slow spring-back.\n"
    "6. Fry 175\u00b0C, 3-4 at a time, 60-75 s/side, golden. Drain on a rack.\n"
    "\n"
    "TOPPINGS: A) Vanilla glaze: 150 g icing sugar + 3 tbsp milk + "
    "1 tsp vanilla; dip warm. B) Cinnamon sugar: 100 g sugar + "
    "2 tsp cinnamon; toss warm.\n"
    "\n"
)

RECIPE += (
    "TIPS: 1) Hold oil at 175\u00b0C - cooler = greasy, hotter = raw inside. "
    "2) Never over-proof: donuts collapse and drink oil. "
    "3) Glaze/sugar while warm; rest on a rack, never paper, to stay soft.\n"
)


def _candidate_dirs():
    """Output directories to try, in order."""
    import os

    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def main():
    import os

    last_error = None
    for directory in _candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(RECIPE)
            print("wrote %s (%d chars)" % (path, len(RECIPE)))
            return 0
        except OSError as error:  # pragma: no cover - fallback path
            last_error = error
            continue
    raise last_error  # noqa: B904 - every candidate failed


if __name__ == "__main__":
    raise SystemExit(main())
