import os

TEXT = """Midnight Ledger — inspired-by Black Opium, 30.00 g batch
Perfumer's alcohol 25.50 g; black coffee absolute 1.20 g; vanilla absolute 1.00 g; jasmine absolute 0.45 g; orange blossom absolute 0.35 g; pear fragrance oil 0.30 g; pink pepper essential oil 0.12 g; patchouli essential oil 0.55 g; cedarwood essential oil 0.53 g.
Method: weigh patchouli, cedar, coffee and vanilla into a clean amber bottle; swirl until blended. Add jasmine, orange blossom, pear and pink pepper, then the alcohol. Cap, shake 30 seconds. The extra coffee over vanilla keeps it bitter-dark, not dessert-sweet; florals and pear only lift the top.
Macerate 14 days in a dark cupboard, shaking daily, then cure 7 more days untouched before use. If cloudy, chill overnight and coffee-filter once.
Patch test: one drop on inner elbow, wait 24-48 hours; stop if red or itchy. External use only, keep from eyes, flames and children."""

def validate(text):
    assert 0 < len(text) <= 1000, len(text)
    assert "30.00 g" in text
    return text

def main():
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
