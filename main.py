#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One Funny Line": adulting defined as the annual,
escalating ritual of Googling 'is this normal' about body, car and taxes -
a setup that pays off in the rhythm of the list and the 'forever' closer.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Adulting is just Googling 'is this normal' about your body, your car, and your taxes, in that order, every year, forever."
TEXT = LINE + "\n"
MAX_CHARS = 200


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def line_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    lowered = body.lower()
    return {
        "characters": len(body),
        "words": len(lowered.split()),
        "searches_named": lowered.count("is this normal"),
        "topics_listed": sum(topic in lowered for topic in ("body", "car", "taxes")),
        "closes_forever": lowered.rstrip(".").endswith("forever"),
    }


def main() -> None:
    validate(TEXT)
    profile = line_profile(TEXT)
    if profile["topics_listed"] != 3 or not profile["closes_forever"]:
        raise ValueError("line lost its three topics or its forever closer")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
