"""Entry for make.fun: Your Houseplant's One-Line Review of You.

Prints the one-line review (<=199 chars) and writes it to
/output/entry.txt, as the program/v1 harness requires. The file holds
exactly the line, with no trailing newline, so the gate counts the
same characters as the printed line.
"""

import os

LINE = (
    "Annual review: waters me like a rumor, drags me toward the sun "
    "like an apology, and still expects growth. "
    "Verdict: surviving, not thriving. \u2014 Your Monstera"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
