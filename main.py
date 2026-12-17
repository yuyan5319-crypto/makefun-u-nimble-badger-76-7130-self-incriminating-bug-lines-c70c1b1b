"""Write one self-incriminating bug-report subject line to entry.txt.

The gate accepts UTF-8 text of 1 to 200 characters that is not only
white space. The line below is a single subject line: the app is only
doing what the reporter told it to do, and the reporter has not
noticed that the fault is entirely their own.
"""

import os
import sys

LINE = (
    "App won't stop calling me Greg since I signed up as Greg "
    "just to see if Greg was taken"
)


def output_path() -> str:
    """Return where entry.txt belongs for this run."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def check(text: str) -> None:
    """Enforce the published gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry text is {len(text)} characters, gate is 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single subject line")
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "  " in text:
        raise ValueError("entry must use single spaces so it reads in one breath")
    text.encode("utf-8")  # raises if the text cannot be UTF-8


def main() -> int:
    check(LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise RuntimeError("read-back does not match the entry line")
    check(written)
    print(f"wrote {len(written)} characters to {path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
