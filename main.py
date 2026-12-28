"""The Second Guitar Answers.

One line for "The Song on Repeat in Your Headphones the Longest":
the radio static and cough I never skip, and the second guitar
answering the first.
"""

import os

ENTRY = (
    "For years, Pink Floyd's \"Wish You Were Here\" has looped in my "
    "headphones on winter walks home; I never skip the radio static "
    "and cough, waiting for the second guitar to answer the first."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
