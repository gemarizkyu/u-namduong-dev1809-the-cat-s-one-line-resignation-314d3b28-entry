"""The Cat's One-Line Resignation Letter.

The cat writes like an employee who has finally documented the
workplace: the food bowl is empty, the litter tray is full, and
management dismisses both complaints as drama. Two everyday cat
grievances become an inbox problem, so the formal register and
the punchline arrive in the same breath.
"""

import os
from pathlib import Path

LINE = (
    "Dear Human, I resign effective immediately: my bowl is empty, "
    "my litter inbox is full, and management still calls this "
    "'being dramatic.'"
)


def main() -> None:
    # The gate wants UTF-8 text of 1 to 200 characters, and the
    # brief caps the letter at 25 words. Fail loudly here rather
    # than ship an invalid line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE.strip() == LINE and "\n" not in LINE

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
