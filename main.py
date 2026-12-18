"""The cat resigns: overtime, understaffing, and one meeting too many."""

import os
from pathlib import Path

RESIGNATION = (
    "I resign: the 6 a.m. yowling was overtime, the litter box was "
    "understaffed, and you still call me 'just a cat' in meetings."
)
MAX_CHARS = 200
MAX_WORDS = 25


def check(line: str) -> str:
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars, limit {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"{len(line.split())} words, limit {MAX_WORDS}")
    if "\n" in line:
        raise ValueError("a resignation letter, but one line")
    if not line.startswith("I resign:"):
        raise ValueError("lead with the resignation")
    return line


def main() -> None:
    line = check(RESIGNATION)
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
