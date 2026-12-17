"""Iced matcha latte in grams: whisk, layer, sip."""
from pathlib import Path

ENTRY = """Iced Matcha Latte (1 glass)
Sift 4 g ceremonial matcha into a bowl. Add 60 g water at 75°C and whisk in a fast W motion for 20 seconds, until glossy with fine foam and no lumps.
Fill a glass with ice. Pour in 160 g cold milk and 12 g honey or sugar syrup; stir once. Slowly pour the matcha over the back of a spoon so it layers on top. Stir before drinking.
Tip: keep the water at 75°C, never boiling, or the matcha turns bitter; the 4:60:160 ratio stays vivid, not milky."""

assert 1 <= len(ENTRY) <= 500

def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output"); out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY), "chars")

if __name__ == "__main__":
    main()
