"""Notes on writing a mom who has just discovered texting.

The comedy is in the format mismatch: she treats the message box
like a formal letter and a grocery list at the same time, signs
her own name like the phone might not know, and still manages to
sneak in a health check before the period. Warm first, funny second.
"""

import os

FIRST_TEXT = (
    "Dear child, this is your mother. I am texting now. "
    "Have you eaten? Reply yes. Love, Mom (sent from my phone)"
)

LIMIT = 120


def deliver() -> str:
    assert len(FIRST_TEXT) <= LIMIT, f"{len(FIRST_TEXT)} chars exceeds {LIMIT}"
    assert "Mom" in FIRST_TEXT, "she would absolutely sign it"
    assert FIRST_TEXT.count("?") == 1, "exactly one check-in question"
    folder = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FIRST_TEXT + "\n")
    return path


if __name__ == "__main__":
    saved_to = deliver()
    print(FIRST_TEXT)
    print(f"length={len(FIRST_TEXT)} saved={saved_to}")
