"""Write one short DIY recipe that rebuilds the Dior Sauvage scent at
home from its public notes to /output/entry.txt.

Notes: Calabrian bergamot on top; Sichuan pepper, lavender and star
anise in the heart; ambroxan and vanilla at the base. An original
inspired-by formula, not the commercial one, with measurable
proportions, mixing order, maceration, dilution and safety notes.

Deterministic: the same recipe, byte for byte, on every run. No network,
no extra files, no randomness. Pure Python 3.13 standard library.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 1000

# The recipe as titled sections, joined with a blank line between them.
# The text itself is unchanged by this layout: same bytes on every run.
SECTIONS = (
    "SAUVAGE-STYLE DIY COLOGNE (inspired-by, not the commercial formula)",
    "CONCENTRATE - 10 ml: bergamot oil 12 drops, lavender oil 8 drops, Sichuan pepper oil 3 drops, star anise oil 2 drops, ambroxan 0.15 g, vanilla absolute 0.10 g, perfumer's alcohol to 10 ml.",
    "MIX: dissolve ambroxan and vanilla in 5 ml alcohol; add the oils in order - bergamot, lavender, pepper, anise - then top up to 10 ml and stir.",
    "MACERATE: sealed amber bottle, 3 weeks in a cool dark place; shake once a week.",
    "DILUTE: 10 ml concentrate + 40 ml perfumer's alcohol = 50 ml, about 3% fragrance (eau de cologne strength).",
    "SAFETY: patch-test on the inner arm and wait 24 h; alcohol is flammable - no flame or heat nearby; mix with ventilation; store cool, dark, away from children; bergamot is phototoxic, so keep sprayed skin out of sun; never on broken skin.",
)


def build_recipe():
    """Return the entry text, validated against the 1-1000 char gate."""
    text = "\n\n".join(SECTIONS).strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    return text


def main():
    text = build_recipe()
    if os.path.isdir(OUTPUT_DIR):
        with open(os.path.join(OUTPUT_DIR, OUTPUT_FILE), "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
