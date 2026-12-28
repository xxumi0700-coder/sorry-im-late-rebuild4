"""Sorry I'm Late — one-line excuse entry for make.fun.

Writes the exact approved sentence to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

SENTENCE = (
    "Sorry for the late reply — you saw 'typing...' 4 times: "
    "I deleted 3 drafts for sounding rude and 1 for sounding honest."
)


def validate(sentence: str) -> str:
    """Check the entry fits the bounty gate: 1-160 characters, one line."""
    if not 1 <= len(sentence) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(sentence)}")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if not sentence.strip():
        raise ValueError("entry must not be only whitespace")
    return sentence


def excuse() -> str:
    """Return the validated excuse sentence."""
    return validate(SENTENCE)


def write_entry(sentence: str, path: str = OUTPUT_PATH) -> None:
    """Write the exact sentence to the output file, no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence)


def main() -> None:
    sentence = excuse()
    write_entry(sentence)
    print(sentence)


if __name__ == "__main__":
    main()
