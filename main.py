"""An original inspired-by scented candle recipe, built only from
the public notes: rich mahogany, black teakwood, dark oak and
frosted lavender.
"""

import os

ENTRY = """Inspired-by mahogany teakwood candle (original blend from public notes only)
Makes one 216g candle in a heatproof jar about 7cm wide.
Soy wax 200g. Fragrance oils 16g total (8% load): mahogany 6g, black teakwood 5g, dark oak 3g, frosted lavender 2g.
Wick: one CD-12 cotton wick, centred and held straight.
1. Melt the wax in a bain-marie to 75C. Never leave it unattended.
2. Take off the heat, cool to 60C, stir in the fragrance oils for 2 minutes.
3. Pour slowly at about 55C, tap the jar to release bubbles, and cool undisturbed.
4. Cure 7 days before first burn so the scent binds to the wax.
Burn safety: trim the wick to 5mm before each burn, burn at most 4 hours at a time, and never leave a lit candle alone."""


def candle_recipe() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)  # the entry: 716 characters (limit 1000)


if __name__ == "__main__":
    candle_recipe()
