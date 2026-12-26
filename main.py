#!/usr/bin/env python3
"""Write the inspired-by Black Opium DIY perfume recipe to entry.txt.

The recipe is an original small-batch formula built from the publicly
known notes only. Coffee is weighed slightly ahead of vanilla so the
blend stays bitter and dark instead of turning into a sweet cafe drink.
"""
import os

RECIPE = """No Sugar in the Cup (inspired-by, not the original formula)
30g eau de parfum, 15% fragrance, 0.01g scale:
coffee absolute 1.35g, vanilla absolute 1.26g, jasmine absolute 0.45g,
orange blossom absolute 0.36g, pear fragrance oil 0.27g,
patchouli oil 0.32g, cedarwood oil 0.31g, pink pepper oil 0.18g,
perfumer's alcohol 25.50g.
1) In a glass vial add patchouli, cedar, vanilla, then coffee; swirl
to blend. Coffee leads, vanilla underneath: bitter first, no cafe sugar.
2) Add jasmine, orange blossom, pear, pink pepper last. Cap; rest the
concentrate 48h in the dark.
3) Add alcohol, shake 1 min, amber bottle. Macerate cool/dark 14 days,
shake daily week 1; cure 7 more days before wearing. If vanilla swamps
the bitterness, add 0.05g coffee absolute, rest 3 days; never sweeten.
Patch test: 1 drop, inner elbow, 24-48h; stop if red/itchy. Check each
supplier's skin/IFRA limit; keep from eyes/flame; never use neat.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {path}")


if __name__ == "__main__":
    main()
