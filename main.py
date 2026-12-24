#!/usr/bin/env python3
"""One-line excuse a Wi-Fi router gives for dropping your call.

Writes the line to /output/entry.txt (gate: UTF-8, 1-160 characters,
single line) and prints it to stdout.
"""

import os

LINE = (
    "I didn't drop your call, I forwarded it to the printer — "
    "it's hated you since that 47-page PDF you cancelled at page 46."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")  # gate requires UTF-8 text
    # On-subject ingredients: a call, the router's forwarding logic,
    # and the specific grudge that supplies the punchline.
    for ingredient in ("call", "forwarded", "printer", "page 46"):
        if ingredient not in line:
            raise ValueError(f"entry is missing ingredient: {ingredient!r}")


def main() -> None:
    validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
