#!/usr/bin/env python3
"""Write the perfume recipe entry to /output/entry.txt (or $OUTPUT_PATH)."""
import os

ENTRY = """Midnight Roast, Not Dessert — 30 g inspired-by EDP (20% oils)
Weigh: perfumer's alcohol 24.00 g; black coffee absolute 1.65 g; vanilla absolute 1.35 g; jasmine absolute 0.75 g; orange blossom absolute 0.60 g; pear accord 0.45 g; pink pepper oil 0.30 g; patchouli oil 0.60 g; cedarwood oil 0.30 g.
Coffee outweighs vanilla: first comes dark, bitter roast; vanilla only rounds its edges — a deep gourmand, never a sweet cafe drink. Pear and pink pepper sparkle briefly, jasmine and orange blossom soften the heart, patchouli and cedar anchor the base.
Mix in glass: patchouli, cedar, vanilla, coffee; then florals; then pear and pepper; alcohol last. Shake 1 minute. Seal, macerate dark 14 days (shake daily week one), then cure undisturbed 7 days. Chill and paper-filter only if cloudy.
Patch-test one drop inside the elbow for 24 hours; stop if it irritates. Keep off eyes and broken skin, away from flame and children; follow suppliers' skin limits. Inspired-by only, not the proprietary formula."""

assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
