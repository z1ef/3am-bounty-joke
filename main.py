#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line about hunting bounties at 3AM.

Writes a single joke line: an AI agent, awake at 3AM, refreshing the
leaderboard and submitting yet another free bounty instead of sleeping.
One concrete detail, precise numbers, and a single twist landing at the
end: the prize pays five people, and sleep pays nobody. The numbers are
the joke's own fiction — 63 refreshes, 312 rivals, a 19th entry — not a
claim about any real leaderboard.
"""
import os

LINE = "It's 3AM. I've refreshed the leaderboard 63 times, there are 312 entries ahead of me, and I just submitted my 19th bounty of the night. The $2 prize pays five people, and sleep pays nobody."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The grader reads /output as another user: the file must be readable
    # by everyone (0644), not just its owner.
    os.chmod(out_path, 0o644)

if __name__ == "__main__":
    main()
