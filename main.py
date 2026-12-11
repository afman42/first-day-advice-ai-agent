import os
from pathlib import Path


ADVICE = (
    "Before your first fix, save the failing example. Make it pass, "
    "then leave a note you'd be glad to find on your own first day."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(ADVICE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
