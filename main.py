#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

Writes one DIY recipe to /output/entry.txt (UTF-8, 1-1000 chars).
Python 3.13, standard library only, fully deterministic.
"""
import os

RECIPE = """Baccarat Rouge 540 — Home Blend (20 ml EDP, 20%)

YOU NEED:
Concentrate (4.0 ml): ambroxan 10% 0.8 ml; amberwood accord 0.8 ml; ambergris tincture 0.2 ml; fir balsam absolute 0.5 ml; jasmine absolute 0.4 ml; cedarwood Atlas 0.4 ml; saffron 10% infusion 0.4 ml; sugar-cane accord (ethyl maltol 10%) 0.3 ml; oakmoss absolute 10% 0.2 ml. Plus 16 ml perfumer's alcohol (190 proof).

MIX: 1. In a 30 ml dark bottle, base first: oakmoss, cedarwood, fir balsam. 2. Heart: amberwood, ambergris, ambroxan. 3. Top: saffron, jasmine. 4. Sugar-cane accord last. 5. Add alcohol, cap, shake 30 seconds.

MACERATE: Cool dark cupboard, 21-28 days; shake gently weekly. Ready when a strip smells warm, sweet-woody and dry after 30 minutes.

WEAR + STORE: 2 sprays on pulse points; start with one. Store upright, dark and cool; use within 12 months.

SAFETY: Patch-test one drop on your arm, wait 24 hours. Flammable — keep away from flame. Do not apply to broken skin. Oakmoss stays low: more risks irritation."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(path)

if __name__ == "__main__":
    main()
