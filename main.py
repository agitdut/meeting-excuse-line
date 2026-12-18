"""Meeting Excuse Line.

Writes one short excuse for forgetting an important meeting to
/output/entry.txt. Standard library only, fully deterministic:
every run produces byte-identical output.
"""

import os

EXCUSE = (
    "Sorry, I outsourced remembering to my future self, "
    "and he quit on his first shift."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_WORDS = 20
MAX_CHARS = 150


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the form.

    The entry must stay one crisp sentence: at most 20 words and
    at most 150 characters, with no preamble or second sentence.
    Checking here means a careless future edit fails loudly at run
    time instead of silently shipping an invalid entry.
    """
    if not line or line != line.strip():
        raise ValueError("excuse must be non-empty with no padding")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("excuse exceeds 20 words")
    if len(line) > MAX_CHARS:
        raise ValueError("excuse exceeds 150 characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return line


def main() -> None:
    line = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
