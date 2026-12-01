"""Write the 1 kg high-protein pizza pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure stdlib. Deterministic: the same single-line pitch every run.
"""

import os
import sys

MAX_CHARS = 600


def acceptable(text):
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if len(text) > MAX_CHARS:
        return False
    return all(c.isprintable() for c in text)

ENTRY = (
    "One kilo of pizza, around 135 g of protein, zero guilt. "
    "Mix 200 g flour with 200 g Greek yoghurt for a no-yeast dough that rolls out in minutes, "
    "spread 200 g tomato passata, then pile on 250 g low-fat mozzarella and 150 g shredded chicken breast. "
    "Twenty minutes in a home oven at 220\u00b0C and the crust turns golden and crisp, the cheese bubbles, the chicken stays juicy. "
    "Slice it into four and dinner is sorted \u2014 pizza night that eats like a cheat meal and fuels like meal prep."
)


def main() -> None:
    if not acceptable(ENTRY):
        sys.exit("entry fails the gate: not 1-600 printable chars, one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY or not acceptable(written):
        sys.exit("read-back mismatch: entry.txt is not the pitch")
    print("wrote %d chars to %s (gate: 1-%d printable chars)"
          % (len(ENTRY), path, MAX_CHARS))


if __name__ == "__main__":
    main()
