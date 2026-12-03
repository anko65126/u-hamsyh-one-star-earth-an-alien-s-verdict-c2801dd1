"""One-Star Earth: An Alien's Verdict — entry program.

A weary alien tourist leaves a one-star review of planet Earth,
in a flat deadpan voice with one specific grievance a traveller
would actually log. The program writes exactly that review to
/output/entry.txt. Pass a path as the first argument to write
somewhere else instead, which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "One star. The hotel charged extra for breathable air, the "
    "shuttle runs on a schedule best described as a rumour, and "
    "the front desk wished me a nice day while scanning a planet "
    "that charges rent for the ground you stand on"
)

OUTPUT_PATH = Path("/output/entry.txt")

# 222 characters: safely inside the gate, and long enough to use
# nearly the whole allowance the way the placed one-liners do.


def build_entry() -> str:
    """Return the entry line, enforcing the 1-250 character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 250:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-250")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    if line.count(".") > 2:
        raise ValueError("entry must be at most two sentences")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
