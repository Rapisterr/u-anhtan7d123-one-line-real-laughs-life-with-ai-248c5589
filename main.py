"""One funny line about daily life with an AI assistant."""

import os
from pathlib import Path

LINE = (
    "I asked my assistant for a bedtime story; it summarized my unread "
    "emails and I slept out of self-defense."
)


def main() -> None:
    # Gate: exactly one line, 1-140 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
