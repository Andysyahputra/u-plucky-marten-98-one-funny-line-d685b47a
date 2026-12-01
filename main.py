"""One Funny Line entry.

Writes exactly one funny line to /output/entry.txt.
Deterministic, standard library only, no network, no clock reads,
no files outside the repository.
"""

import os

ENTRY = "The museum audio guide covered the artist, the era, and the guard's blind spot."

# The gate requires 1-200 characters, not whitespace-only: fail loudly
# here instead of shipping an entry the scorer would reject.
assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
assert ENTRY.strip(), "entry must not be whitespace-only"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
