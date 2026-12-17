"""Iced matcha latte in grams: whisk, layer, sip."""
from pathlib import Path

ENTRY = """Iced Matcha Latte, in grams (1 tall glass)
Sift 4 g ceremonial matcha. Whisk with 60 g water at 75°C in a fast W for 20 seconds until glossy, lump-free, with fine foam; stir in 12 g honey while warm so it fully dissolves.
Fill the glass with 120 g ice, pour in 160 g cold milk, then float the matcha slowly over the back of a spoon for clean green-and-white layers.
Tip: 75°C, never boiling — hotter water makes matcha bitter and dull; 4:60:160 keeps it vivid, sweet, and milky, not watery."""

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
