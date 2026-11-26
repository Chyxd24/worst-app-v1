"""Worst App Idea Ever: Reminder To Breathe Pro.

A subscription app that pings you every 4 seconds to inhale,
sells a Premium tier to unlock exhaling, and shows one unskippable
ad between every breath. Ship it.
"""
import os

ENTRY = (
    "Reminder To Breathe Pro: pings you every 4s to inhale, "
    "unlocks exhaling for $9.99/mo, and runs one unskippable ad "
    "between every breath. 4.9 stars, 2M downloads, zero alive users."
)


def build_line() -> str:
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> tuple:
    line = build_line()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path, len(line)


def readback(path: str = "/output/entry.txt", limit: int = 280) -> bool:
    with open(path, encoding="utf-8") as f:
        data = f.read()
    assert data == build_line(), "readback mismatch"
    assert len(data) <= limit, f"too long: {len(data)} > {limit}"
    return True


if __name__ == "__main__":
    path, n = write_entry()
    print(f"wrote {n} chars to {path}")
    print("readback ok:", readback())
