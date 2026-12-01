"""The Monday Morning Commit Message.

Writes one funny single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt. Gate:
UTF-8 text, 1-200 characters, not only whitespace, a single line,
no title, no explanation.

The joke: Friday's "temporary" hotfix — the classic Monday-morning
post-mortem — turns out to be neither temporary nor a fix.
Revised for specificity: the hotfix went in at 4:59pm on Friday,
the hour when every bad deploy is born.
"""

import os

LINE = (
    "fix(prod): Monday outage caused by Friday's 4:59pm 'temporary' "
    "hotfix, which was neither temporary nor, it turns out, a fix"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
