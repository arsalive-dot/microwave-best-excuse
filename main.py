"""The Microwave's Best Excuse.

Writes one line -- the excuse the microwave offers when the food comes
out cold but the plate has been turning the whole time -- to
/output/entry.txt.
"""

import os

LINE = (
    "Three minutes, one full rotation every ten seconds, a beep so "
    "confident it echoed off the fridge and startled the cat off the "
    "counter, and your pasta is still cold, so at this point I am "
    "fairly sure the pasta is just doing this to hurt me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text:
        raise ValueError("entry line must be a single line")
    if len(text) > 280:
        raise ValueError("entry line exceeds 280 characters")
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
