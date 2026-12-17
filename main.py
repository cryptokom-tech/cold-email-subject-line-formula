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


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
