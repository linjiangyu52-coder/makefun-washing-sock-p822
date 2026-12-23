"""Write the washing machine's one-line excuse to /output/entry.txt.

The excuse is written in the machine's own first-person voice: a short
list of concrete grievances (ignored beeps, laundry left sitting wet,
a filter nobody cleans) that lands on a petty punchline in the back
half of the line. It stays inside the competition's 160-character cap.
"""

import os

LINE = (
    "You ignore my beeping, leave wet jeans in me till Thursday and "
    "haven't cleaned my filter since 2021, so I kept your left grey "
    "sock as my first union member."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not line.strip():
        raise ValueError("the excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} characters, over {MAX_CHARS}")
    if line[0] in "\"'" and line[-1] in "\"'":
        raise ValueError("the excuse must not be wrapped in quotation marks")
    lowered = f" {line.lower()} "
    if " i " not in lowered and " my " not in lowered:
        raise ValueError("the excuse must be in the machine's first-person voice")
    if "sock" not in lowered:
        raise ValueError("the excuse must mention the sock it ate")
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Validate the excuse and write it, with no trailing newline."""
    line = validate(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return line


def main() -> None:
    line = write_entry()
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
