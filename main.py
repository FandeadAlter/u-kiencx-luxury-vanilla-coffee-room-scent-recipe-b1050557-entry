"""Luxury vanilla-coffee room scent recipe entry.

Writes one short recipe text (1-800 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable locally.
Assembled from named sections so quantities and safety stay explicit.
"""
import os

TITLE = "45-Minute Pandan-Vanilla Coffee Simmer: 18g Beans, One Pod"

INGREDIENTS = (
    "750ml water; 18g coffee beans; 1 vanilla pod (3g), split/scraped; "
    "12g palm sugar; 2 pandan leaves (10g), knotted; 2g cinnamon stick; "
    "2 cloves; 4g orange peel, no pith; 1g salt."
)

METHOD = (
    "1 Crack beans; toast dry 90s on medium-low, shaking, till nutty, not "
    "smoking. 2 Add all else; heat to 90C, bare-simmer 75-85C for 45min, "
    "topping up 100ml hot water every 20min. 3 Set pan on heatproof mat; "
    "steam drifts 30min."
)

SCENT = (
    "Scent: roasted coffee softened by creamy vanilla and caramel palm "
    "sugar, lifted green by pandan-orange, warm spice below - a quiet hotel "
    "lounge, never bitter or sugary."
)

REUSE_AND_SAFETY = (
    "Strain, refrigerate, reheat once next day to 80C, then discard. Room "
    "only: never drink or apply to skin. Never leave unattended; ventilate; "
    "keep from children/pets."
)

SECTIONS = [TITLE, INGREDIENTS, METHOD, SCENT, REUSE_AND_SAFETY]


def build_entry() -> str:
    return "\n".join(SECTIONS) + "\n"


def main() -> None:
    text = build_entry()
    assert 1 <= len(text) <= 800, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
