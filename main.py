#!/usr/bin/env python3
"""Write one original Libre-inspired kitchen perfume recipe to entry.txt.

Standard library only, deterministic. The output directory comes from the
OUTPUT_DIR environment variable and defaults to /output.
"""

import os
from pathlib import Path

# 788 characters including the trailing newline (gate: 1-800).
# Fragrance materials total 4.00g; plus 26.00g perfumer's alcohol = 30.00g.
ENTRY = """\
Libre-inspired kitchen perfume — original blend, not the proprietary formula: bright lavender-citrus, white flowers, warm musk-vanilla drydown. One clean 50ml bottle, 30.00g total.
Top: lavender oil 0.60g, mandarin oil 0.50g, blackcurrant bud absolute 0.10g, petitgrain oil 0.30g.
Heart: lavender oil 0.40g, orange blossom absolute 0.35g, jasmine absolute 0.30g.
Base: white musk accord 0.60g, vanilla absolute 0.40g, cedarwood oil 0.35g, ambergris accord (ambroxan) 0.10g.
Solvent: perfumer's alcohol (ethanol) 26.00g.
Method: weigh all into the bottle on a 0.01g scale (tare first); cap, shake 30 seconds. Macerate 14 days in a dark cupboard, shaking gently daily in week 1; rest 2 days.
Patch test before wearing: dab on inner elbow, wait 24 hours; skip if redness or itching appears.
"""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
