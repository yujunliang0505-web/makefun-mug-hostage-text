#!/usr/bin/env python3
"""A 3 PM refill text from an empty desk mug."""

from pathlib import Path

LINE = (
    "hi. it's your mug. i've been empty since 9, holding pens like "
    "a hostage negotiator. refill me and i'll stop telling the "
    "keyboard your secrets."
)
GATE = 159  # competition gate: entry.txt must be 1..159 characters


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
