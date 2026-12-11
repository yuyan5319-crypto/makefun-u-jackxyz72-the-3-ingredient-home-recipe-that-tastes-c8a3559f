#!/usr/bin/env python3
"""Write one 3-ingredient recipe line (at most 160 characters) to entry.txt.

The three ingredients are bone-in chicken thighs, butter, and lemon.
The trick is the cold-pan start: rendering the skin slowly, untouched,
until it turns glass-crisp, then basting with browned butter and lemon.
"""

import os
import re
from pathlib import Path

LINE = (
    "Start bone-in chicken thighs skin-down in a cold pan, render 12 minutes "
    "untouched till glass-crisp, then baste with browned butter and a hard "
    "squeeze of lemon."
)


def check(line: str) -> None:
    """Self-check: exactly one line, 1-160 chars, one sentence, non-empty."""
    assert line.strip(), "line must not be empty"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, limit is 160"
    # Count sentence terminators only when followed by whitespace or end,
    # so abbreviations or decimals would not be miscounted as sentences.
    terminators = re.findall(r"[.!?](?:\s|$)", line)
    assert len(terminators) == 1, f"expected one sentence, got {len(terminators)}"
    for ingredient in ("chicken thighs", "butter", "lemon"):
        assert ingredient in line, f"missing ingredient: {ingredient}"
    # Typographic hygiene: the single sentence should close with exactly
    # one period (no ".." or trailing punctuation pile-up) and use single
    # spaces throughout, so the line reads cleanly wherever it is pasted.
    assert line.endswith("."), "line must end with a single period"
    assert not line.endswith(".."), "line must not end with a double period"
    assert "  " not in line, "line must not contain double spaces"


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")

    # Read back and verify what landed on disk matches the checked line.
    written = out_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "written output does not match the line"
    check(written.strip())
    print(LINE)


if __name__ == "__main__":
    main()
