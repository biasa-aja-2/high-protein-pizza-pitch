"""Write the 1 kg high-protein pizza pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure stdlib. Deterministic: the same single-line pitch every run.
"""

import os

ENTRY = (
    "One kilo of pizza, around 135 g of protein, zero guilt. "
    "Mix 200 g flour with 200 g Greek yoghurt for a no-yeast dough that rolls out in minutes, "
    "spread 200 g tomato passata, then pile on 250 g low-fat mozzarella and 150 g shredded chicken breast. "
    "Twenty minutes in a home oven at 220\u00b0C and the crust turns golden and crisp, the cheese bubbles, the chicken stays juicy. "
    "Slice it into four and dinner is sorted \u2014 pizza night that eats like a cheat meal and fuels like meal prep."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
