"""Cold-email subject-line formula entry for make.fun.

Writes one reusable fill-in subject-line formula plus one filled example
to /output/entry.txt: under 40 words, 1-280 characters, UTF-8.
Stdlib only; no imports of sibling modules (the grader runs
`python3 -P -s main.py`, so main.py must be self-contained).
"""

import os

ENTRY = (
    'Formula: "How [Company] can [Specific result] in [Timeframe]"\n'
    'Example: "How Acme can cut churn 20% in 30 days"'
)

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space, and the entry is under 40 words total.
# Refuse to write anything that would fail the gate instead of emitting it.
MAX_CHARS = 280
MAX_WORDS = 39


def validate(text: str) -> None:
    body = text.strip()
    if not body:
        raise SystemExit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the 280-char gate")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit("entry is over the 40-word limit")


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
