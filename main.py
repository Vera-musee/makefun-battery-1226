"""Entry for make.fun bounty: Battery at 12 Percent: The Funniest One-Line Excuse."""

import os

LIMIT = 140
LINE = "I didn't die at 12%; I retired early after you filmed with the flashlight on, opened 40 tabs, and called that light use."


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, over the {LIMIT}-char limit"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
