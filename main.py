"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter (1-500 characters) to /output/entry.txt.
Uses only the Python standard library.

Revision notes (second draft):
- "bounced" -> "bounced back": the recovery reads as a real event, not a slogan.
- Closing now addresses the future self directly ("and to me"), so the
  letter lands on the relationship, not just the rule.
"""

import os

LETTER = (
    "Dear Future Me,\n"
    "\n"
    "Remember the night the market crashed and you sold everything at 3 a.m., "
    "hands shaking, certain it would go to zero? By morning it had bounced back, "
    "and the coins you panic-sold were worth double what you got for them.\n"
    "\n"
    "The lesson is not that markets recover. It is that fear makes decisions "
    "at 3 a.m. that daylight would never make. Now you sleep on it. You write "
    "the plan down when you are calm, and you follow the plan when you are not.\n"
    "\n"
    "Hold on to that - and to me.\n"
    "\n"
    "- Me"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
