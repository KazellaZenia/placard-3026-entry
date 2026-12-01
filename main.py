#!/usr/bin/env python3
"""Placard from 3026 — make.fun entry.

Writes one single-sentence museum wall card to /output/entry.txt
(MAKEFUN_OUTPUT_DIR when the kit defines it).

The card explains an ordinary 2026 household object to future
archaeologists, in the flat voice of a real curatorial label: a remote
control, named with its concrete particulars — black plastic, rubber
buttons, pointed at the television from the sofa — and the small absurd
ritual it imposed, evenings lost searching for it down the sides of
the cushions it had slipped between. Dry, exact, quietly absurd; the
joke is never announced or explained.
"""

import os

# One sentence, no internal periods: the object, its material and date,
# what households did with it, and the ritual it imposed.
LINE = (
    "Remote control, black plastic, 2026: households pointed it at the "
    "television from the sofa, pressed its rubber buttons to change the "
    "channel and raise the volume, and spent whole evenings searching for "
    "it down the sides of the cushions it had slipped between."
)


def main() -> None:
    # The gate allows 1-280 characters; fail loudly instead of
    # submitting an over-long card.
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
