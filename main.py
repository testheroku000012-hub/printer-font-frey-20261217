"""Write the printer's defence to /output/entry.txt.

The office printer, jammed five minutes before the big deadline, explains
itself in the first person: the report arrived in a font it does not own,
so it panicked and translated page one into tiny symbols.
"""

import os

ENTRY = (
    "I didn't jam your deadline — you sent it in a font I don't own, so I "
    "panicked and translated page one into tiny bicycles, moons, and one "
    "very confident arrow."
)


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
