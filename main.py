"""The 2024 TODO Alibi: one line, spoken by the TODO itself.

The comment was never fixed because the bug underneath it got promoted:
features were built on it, tests were written to protect it, and by the
time anyone looked again the TODO had seniority. The program writes that
single excuse to entry.txt in the output directory, deterministically,
with no input and no network.
"""

import os
from pathlib import Path

# The line: a non-human narrator (the TODO), a named person (Greg), an
# escalation in two numbers (3 features, then 14 tests), and a deadpan
# four-word final beat. 123 characters, inside the 1-200 gate.
LINE = (
    "I'm the TODO from 2024 in payments.py: Greg built 3 features on my "
    "bug, QA wrote 14 tests protecting it. HR gave me tenure."
)


def output_path() -> Path:
    """Where the grader expects the entry text."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def check_gate(line: str) -> str:
    """Hold the line to the sealed gate before anything is written.

    The gate wants UTF-8 text of 1 to 200 characters, not only white
    space, on one line. Fail loudly here rather than ship an entry the
    judge never sees.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    line = check_gate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
