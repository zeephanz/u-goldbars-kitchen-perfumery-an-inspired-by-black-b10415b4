import os
from pathlib import Path
ENTRY = "Midnight Roast (original inspired-by, not the proprietary formula) — 30g batch\nConcentrate: coffee absolute 1.20g, vanilla absolute 1.80g, jasmine absolute 0.45g, orange blossom absolute 0.30g, pear accord 0.35g, pink pepper oil 0.15g, patchouli oil 0.45g, cedarwood oil 0.30g. Perfumer's alcohol 25.00g.\nMix: in glass, blend patchouli+cedar, then coffee+vanilla until dark and bitter-sweet; add jasmine, orange blossom, pear; finish pink pepper. Rest 24h, stir into alcohol, bottle amber.\nMacerate 4 weeks cool/dark, shake daily week 1, then weekly; cure 1 more week before wearing. Bitter coffee should lead, vanilla warm underneath, florals/pear only lift.\nSafety: check each material's IFRA/supplier limit first. Patch-test one spray on inner elbow, wait 24-48h; stop if red/itchy. Flammable, keep from eyes, children, broken skin."
LIMIT = 1000
def validate(entry):
    assert entry == entry.strip()
    assert 1 <= len(entry) + 1 <= LIMIT
def main():
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    validate(ENTRY)
    out.write_text(ENTRY + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
