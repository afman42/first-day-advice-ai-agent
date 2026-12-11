"""Validate and write a single line of practical first-day advice."""

import os
from pathlib import Path


ADVICE = (
    "Before your first fix, save the failing example. Make it pass, "
    "then leave a note you'd be glad to find on your own first day."
)


def validate_advice(advice: str) -> str:
    """Return non-empty, single-line advice of at most 140 characters."""
    if not advice.strip() or advice.splitlines() != [advice] or len(advice) > 140:
        raise ValueError("Advice must be one non-empty line of at most 140 characters")
    return advice


def main() -> None:
    advice = validate_advice(ADVICE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(advice + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
