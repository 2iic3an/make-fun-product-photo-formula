# The Product Photo Prompt Formula
# One reusable fill-in formula: every photographic decision is a
# locked slot (surface, backdrop, angle, light, shadow, lens,
# aperture, colour fidelity, negative space, exclusions), so a whole
# catalogue shot with it looks like one studio session. Only the
# bracketed slots change per product. Fixed light and lens are what
# stop a shop grid from looking like forty different photographers.
import os

ENTRY = """FORMULA: '[product, color/material] on [surface], [background] seamless studio backdrop, [45-degree hero angle / top-down flat lay], softbox light upper left, gentle shadow lower right, 85mm lens, f/8, crisp label, true colors, generous negative space, premium e-commerce photo, no props, no hands, no text.' Swap only the bracketed slots; keep light, lens and shadow fixed so every listing matches.
EXAMPLE: 'Matte black ceramic mug on pale oak, warm beige seamless backdrop, 45-degree hero angle, softbox upper left, gentle shadow, 85mm, f/8, crisp glaze, true color, negative space, premium e-commerce photo, no props, no hands, no text.'"""

def main():
    # The formula out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
