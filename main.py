#!/usr/bin/env python3
"""Write a short, warm letter to a friend after their first crypto mistake
to /output/entry.txt. One letter, 1-700 characters, no trailing newline so
the file holds exactly the letter and nothing else.
"""

import os

LETTER = (
    "Dear friend,\n"
    "\n"
    "I know that sick feeling — you trusted something, it went wrong, and now\n"
    "the loss is all you can see. I have been there too.\n"
    "\n"
    "Here is the one thing I wish someone had told me after my first mistake:\n"
    "never put in money you need to live on. Crypto moves fast, and the only\n"
    "way to learn calmly is when a loss cannot touch your rent, your food, or\n"
    "your sleep.\n"
    "\n"
    "You didn't fail. You paid for a lesson most people learn the expensive\n"
    "way. Take the lesson, leave the shame, and keep going — slower, smaller,\n"
    "and wiser this time.\n"
    "\n"
    "I'm here, and I'm proud of you for telling me.\n"
    "\n"
    "— A friend"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
