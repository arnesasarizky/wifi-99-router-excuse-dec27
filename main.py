#!/usr/bin/env python3
"""The $19 Router Panic.

A tiny confession from a bargain-bin router that survives the whole
download, then loses its nerve one percent before the finish line.
"""

from pathlib import Path

# The router's one-line excuse. Kept on a single line on purpose:
# anything longer would need a second reboot to deliver.
EXCUSE = "Sorry, at 99% my firmware remembered I was a $19 router, panicked, blinked red 3 times, and rebooted before your last 42MB could judge me."


def pick_destination() -> Path:
    """Prefer the harness output folder, fall back to a local one."""
    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    return Path("output") / "entry.txt"


def check_gate(text: str) -> str:
    """Enforce the competition gate before anything reaches disk.

    The excuse must be a single line of 1 to 180 characters. A router
    that reboots at 99% does not get a second paragraph to explain
    itself, and neither does this script.
    """
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must stay on one line")
    if not 1 <= len(cleaned) <= 180:
        raise ValueError(f"excuse is {len(cleaned)} chars, gate is 1-180")
    return cleaned


def main() -> None:
    excuse = check_gate(EXCUSE)
    target = pick_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse + "\n", encoding="utf-8")
    print(f"wrote {len(excuse)} chars to {target}")


if __name__ == "__main__":
    main()

# The router apologizes; the progress bar does not forgive.
# Ninety-nine percent is just one percent of betrayal, perfectly timed.
