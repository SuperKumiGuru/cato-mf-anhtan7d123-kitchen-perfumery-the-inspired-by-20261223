#!/usr/bin/env python3
# A concise Santal 33-inspired perfume oil formula with sandalwood core, creamy iris-rose heart, and citrus-spice top; dilutes into jojoba at ~27 % w/w EDP strength.
"""Kitchen Perfumery: Inspired-by Santal 33 Formula."""

import os


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)

    entry = """--- Inspired-by Santal 33 | ready-to-wear perfume oil ---
GRAMS
Top: pink peppercorn CO2 0.15 g | citrus zest EO       0.10 g
Hrt: rose absolute         0.30 g | iris butter        0.40 g
Bs: sandalwood (Santalum)  1.90 g | guaiac wood        0.80 g
    vetiver root           0.75 g

Concentrate total: 4.40 g
Carrier: 10.60 g jojoba oil (~15 mL).

Dilution: ~27 % w/w perfume in jojoba (Eau de Parfum).

Blend:
  1. Warm jojoba to 40 °C; stir in sandalwood, guaiac, iris butter until clear.
  2. Cool; fold in rose absolute then volatile top notes last (keep brightness).
  3. Decant into a dark glass vial with an air-tight cap.

Macerate: seal tightly and rest at room temperature for 14 days.
Turn daily — creamier sandalwood-amber depth emerges as accords marry.

Patch test: apply behind the ear daily ×3 days before wider use. Stop if itching/redness.
Caution (IFRA): sandalwood and rose absolutes contain natural sensitizers; obey stated dilution."""

    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
