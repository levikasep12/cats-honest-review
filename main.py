#!/usr/bin/env python3
"""Entry program for One Line Only: Your Cat's Honest Review of You.

One line, at most 120 characters, in the cat's own voice:
late dinner, shut doors, an occupied laptop-bed, and outrage
at the 3 a.m. zoomies ban. Four grievances, one breath. The
script counts every character against the cap before writing
entry.txt to the output directory.
"""

import os
from pathlib import Path

REVIEW = (
    "1/5: dinner late, doors shut, my laptop-bed occupied, and "
    "he dares ban 3 a.m. zoomies. Unforgivable."
)

MAX_CHARS = 120


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned.startswith("1/5"):
        raise ValueError("the cat gives one star out of five")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the review spills onto a second line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the review runs to {len(cleaned)} characters")
    for grievance in ("dinner", "doors", "laptop-bed", "zoomies"):
        if grievance not in cleaned:
            raise ValueError(f"the review lost its {grievance} grievance")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(REVIEW) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
