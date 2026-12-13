#!/usr/bin/env python3
"""Entry program: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "Last Friday at 6:42 p.m., your 'quick sync' ate my anniversary "
    "dinner reservation; I smiled on camera while my resignation draft "
    "learned your middle name."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
