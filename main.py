"""Write a short inspired-by perfume recipe to /output/entry.txt."""

import os

ENTRY = """Good Girl, Inspired: Kitchen Perfumery (50 g)

Cosmetic-grade fragrance oils/absolutes, only these notes: almond
1.2 g, coffee 1.0 g, tuberose 1.8 g, jasmine sambac 1.6 g, tonka
bean 1.4 g, cacao 1.2 g, vanilla 1.8 g. Carrier (not a note):
perfumer's alcohol 40.0 g. Total 50.0 g, 20% concentrate.
Tuberose/jasmine sambac: bright floral heart; coffee/cacao:
middle; almond/tonka bean/vanilla: sweet warm base.

Mix: gloves, ventilated, no flame. In clean glass on a 0.1 g
scale weigh vanilla, tonka bean, almond, cacao,
then coffee, then tuberose and jasmine sambac. Swirl 1 minute,
add alcohol slowly, cap, shake gently 30 seconds.

Macerate/cure: label the date, store dark and cool 3 weeks,
shaking gently daily in week 1, then twice weekly. Rest 48 hours,
decant to a spray bottle, leaving sediment behind.

Safety: obey each supplier's max use rate. Patch test: one spray
inside the elbow, wait 24-48 hours; skip if red/itchy/sore.
Avoid eyes, broken skin, children; stop if irritated.
"""


def main() -> None:
    """Write the recipe, checking the gate limits before saving."""
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka bean", "cacao", "vanilla"):
        assert note in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        assert handle.read() == text


if __name__ == "__main__":
    main()
