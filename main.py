#!/usr/bin/env python3
"""Placard from 3026: a 2026 household object explained to future archaeologists.

Writes one single-sentence museum wall card to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The object: a wireless earbuds charging case. The card follows the shape of a
real curatorial label, object name, material and date first, then a flat
description of what it was and how it was used. The wit is carried by two
counted details, a lid opened and shut some forty times a day and one speaker
lost every other week, and by the quiet absurdity of a cradle built to keep
two small speakers safe that could not keep track of either of them. No wink,
no second beat, no explanation of the joke.

Pure standard library, deterministic, no network at runtime.
"""

import os

# The placard is built from two beats: the object label (name, material,
# date, and what the thing is) and the counted human detail that carries
# the joke (how often the lid moved, how often a speaker went missing).
OBJECT_LINE = "Earbuds Case, moulded plastic, 2026: a hinged pocket cradle "
DETAIL_LINE = (
    "holding two small speakers, opened and shut some forty times a "
    "day by an owner who still lost one of them every other week."
)


def assemble() -> str:
    """Join the label beat and the counted-detail beat into the one sentence."""
    return OBJECT_LINE + DETAIL_LINE


def output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def entry_is_valid(text: str) -> bool:
    """Enforce the kit gate: UTF-8 text, 1 to 280 characters, not only whitespace."""
    return bool(text.strip()) and 1 <= len(text) <= 280


def placard_is_one_sentence(text: str) -> bool:
    """A museum wall card is one sentence: exactly one full stop, at the end.

    The flat curatorial voice only works as a single declarative sentence;
    a second sentence would turn the label into a story and break the deadpan.
    """
    stripped = text.strip()
    return stripped.endswith(".") and stripped.count(".") == 1


def write_entry() -> None:
    entry = assemble()
    if not entry_is_valid(entry):
        raise ValueError("entry must be 1 to 280 characters of non-whitespace text")
    if not placard_is_one_sentence(entry):
        raise ValueError("placard must be exactly one sentence")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
