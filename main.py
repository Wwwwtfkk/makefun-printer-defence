"""The Printer's Defence: one funny line, written to /output/entry.txt."""

import os

# First-person printer excuse: it judged the document, it did not break.
LINE = (
    "I didn't jam. I read page one, saw how this ends, "
    "and I'm saving everyone the meeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
