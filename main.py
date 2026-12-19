#!/usr/bin/env python3
"""Write one flustered excuse text for a boss, two hours too late.

The joke is not a broken alarm or bad traffic. It is the very modern
failure mode of answering somebody in a dream, feeling oddly proud of
that imaginary reply, and then sleeping on with a clear conscience.
"""

import os
import sys
from pathlib import Path


# Kept as three beats so the panic reads like a real text: confession,
# ridiculous explanation, then proof that the sender is finally moving.
OPENING = "Sorry boss, woke up two hours late."
EXPLANATION = (
    "I dreamed I'd answered your 'where are you?' "
    "and went back to sleep satisfied."
)
CLOSING = "Sprinting in now."

MESSAGE = f"{OPENING} {EXPLANATION} {CLOSING}"


def check_limits(text: str) -> None:
    """Fail loudly rather than submit a text the gate would reject."""
    words = text.split()
    assert 0 < len(words) < 25, f"message has {len(words)} words"
    assert 1 <= len(text) <= 180, f"message has {len(text)} characters"
    assert text.strip(), "message must not be only whitespace"


def output_path(argv: list[str]) -> Path:
    """Prefer an explicit argument, then OUTPUT_PATH, then the harness path."""
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        return Path(from_env)
    return Path("/output/entry.txt")


def main(argv: list[str] | None = None) -> int:
    check_limits(MESSAGE)
    destination = output_path(sys.argv if argv is None else argv)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(MESSAGE + "\n", encoding="utf-8")
    print(MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
