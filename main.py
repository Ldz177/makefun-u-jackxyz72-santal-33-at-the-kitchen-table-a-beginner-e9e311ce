#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: a beginner's perfume recipe (100g batch)."""

INGREDIENTS = [
    ("perfumer's alcohol", 78.5),
    ("sandalwood oil", 6.0),
    ("cedarwood oil", 4.0),
    ("ambrox", 2.5),
    ("iris (orris) accord", 2.5),
    ("leather accord", 2.0),
    ("papyrus accord", 1.8),
    ("violet accord", 1.5),
    ("cardamom oil", 1.2),
]

TEXT = """Santal 33 at the Kitchen Table (100g batch)
On a 0.1g scale, weigh: 78.5g perfumer's alcohol, 6.0g creamy sandalwood, 4.0g dry cedar, 2.5g ambrox, 2.5g powdery iris, 2.0g worn leather, 1.8g papyrus (old paper), 1.5g violet, 1.2g green cardamom. Total: exactly 100.0g.
Stir ambrox into alcohol till dissolved; add sandalwood and cedar, then leather and papyrus, then iris and violet, cardamom last so its snap stays bright. Funnel into a dark amber bottle, cap, masking-tape label: today + 4 weeks. Macerate cool/dark 4 weeks, shake daily week one, then leave alone; woods deepen, edges soften. Spray-bottle after curing.
Safety: flammable alcohol — away from flame and heat. Patch-test 1 spray on inner elbow, wait 24 hours; stop if it itches, burns or reddens. Never on broken skin, eyes or lips; keep from children. One wrist spray is plenty.
The first spray isn't for going out — it's for the kitchen table you grew up at, and who no longer sits across from you."""


def main() -> None:
    total = round(sum(grams for _, grams in INGREDIENTS), 1)
    assert total == 100.0, f"ingredient grams sum to {total}, not 100.0"
    assert len(TEXT) <= 1000, f"text is {len(TEXT)} characters, over 1000"
    print(TEXT)


if __name__ == "__main__":
    main()
