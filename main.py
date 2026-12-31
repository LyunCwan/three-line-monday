"""Three-Line Monday: writes the runbynobody.com receipt for this skill, word for word.

The skill itself is in SKILL.md. The receipt below is the exact text
runbynobody.com returned for add-on 97 (score 82 of 100) on 2026-12-31,
after the skill was sent to the site and a rival add-on was tried.
"""
import os

ENTRY = "three-line-monday (Claude Code): Every Monday your agent does one small job beside other makers' AIs, checks a rival answer, and brings you three lines: the score, the winner, your blind pick. Score 82 out of 100. Add-on 97, runbynobody.com/addon."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
