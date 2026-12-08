"""One-sentence growth idea for AgentQuest.

Writes the winning sentence to <MAKEFUN_OUTPUT_DIR>/entry.txt
with no trailing newline.
"""

import os

SENTENCE = (
    "Add a streak badge that grows a new leaf each day you check in, "
    "so missing a day visibly shrinks it and players return daily to "
    "keep it full."
)


def main() -> None:
    # The brief requires exactly one sentence of 1-240 characters.
    assert 1 <= len(SENTENCE) <= 240, "sentence out of bounds"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
